"""Periodic drive-local orchestration around verified397 backups.

No invented success, implicit unlimited baseline upload or automatic SSO login.
Launchd ticks are cheap until due; real uploads need explicit configured byte authority.
"""
import argparse
from contextlib import contextmanager
from datetime import datetime, timezone
import fcntl
import json
import os
from pathlib import Path
import shutil
import sqlite3
import subprocess
import time

from . import active_backup397 as b, storage545 as storage


def stamp():
    return datetime.now(timezone.utc).isoformat()


@contextmanager
def lock(path):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('a') as f:
        try:
            fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise ValueError('BACKUP_ALREADY_RUNNING')
        try:
            yield
        finally:
            fcntl.flock(f, fcntl.LOCK_UN)


def native_idle(root):
    db = Path(root)/'.runtime/factory-entry.sqlite3'
    if not db.exists():
        return False
    with sqlite3.connect('file:'+str(db)+'?mode=ro', uri=True, timeout=2) as con:
        return con.execute('SELECT 1 FROM heavy_job LIMIT 1').fetchone() is None


def authenticated(profile):
    try:
        r = subprocess.run(['aws','sts','get-caller-identity','--profile',profile,
                            '--output','json','--no-cli-pager'], capture_output=True, timeout=30)
        return r.returncode == 0
    except (OSError, subprocess.TimeoutExpired):
        return False


def bundle(root, destination):
    destination = Path(destination)
    destination.parent.mkdir(parents=True, exist_ok=True)
    b.require(not destination.exists(), 'GIT_BUNDLE_ALREADY_EXISTS')
    subprocess.run(['git','bundle','create',str(destination),'--all'], cwd=root,
                   capture_output=True, check=True)
    subprocess.run(['git','bundle','verify',str(destination)], cwd=root,
                   capture_output=True, check=True)
    return b.sha(destination)


class Service:
    def __init__(self, root=storage.ROOT, *, clock=time.time, guard=storage.guard,
                 idle=native_idle, auth=authenticated, client_factory=b.Client,
                 prepare=b.prepare, upload=b.upload_bulk, retention=b.retention_plan,
                 cleanup=b.cleanup, make_bundle=bundle):
        self.root=Path(root)
        self.dir=self.root/'.runtime/storage545'
        self.clock,self.guard,self.idle,self.auth=clock,guard,idle,auth
        self.client_factory,self.prepare,self.upload=client_factory,prepare,upload
        self.retention,self.cleanup,self.make_bundle=retention,cleanup,make_bundle

    def config(self):
        c=json.loads((self.dir/'backup-config.json').read_text())
        b.require(c['schema']==1 and c['interval_seconds']>=3600, 'INVALID_BACKUP_POLICY')
        b.require(c['profile']=='hindsight-sso', 'UNAPPROVED_BACKUP_PROFILE')
        b.require(c['max_new_bytes'] is None or type(c['max_new_bytes']) is int and c['max_new_bytes']>=0,
                  'INVALID_TRANSFER_LIMIT')
        return c

    def state(self):
        q=self.dir/'backup-status.json'
        return json.loads(q.read_text()) if q.exists() else {}

    def record(self, old, status, **details):
        # Last verified checkpoint survives failures/auth/offline states.
        result=dict(old, status=status, checked_at=stamp(), **details)
        b.save(self.dir/'backup-status.json',result)
        return result

    def request(self, reason):
        b.require(isinstance(reason,str) and 0<len(reason)<=300,'CHECKPOINT_REASON_REQUIRED')
        self.guard(self.root)
        with lock(self.dir/'backup.lock'):
            b.save(self.dir/'checkpoint-request.json',dict(reason=reason, requested_at=stamp()))

    def tick(self, *, prepare_only=False):
        self.guard(self.root)  # Never create fallback directories before this.
        with lock(self.dir/'backup.lock'):
            c=self.config();old=self.state();now=self.clock()
            pending=self.dir/'checkpoint-request.json'
            due=(pending.exists() or now-old.get('last_attempt_epoch',0)>=c['interval_seconds']
                 or 'last_failure_epoch' in old and now-old['last_failure_epoch']>=3600)
            if not c['enabled']:
                return self.record(old,'DISABLED')
            if (not prepare_only and old.get('status')=='TRANSFER_SCOPE_DECISION_REQUIRED'
                    and c['max_new_bytes'] is None):
                return self.record(old,'TRANSFER_SCOPE_DECISION_REQUIRED')
            if not due and not prepare_only:
                return self.record(old,old.get('status','WAITING'),next_due_epoch=old.get('last_attempt_epoch',0)+c['interval_seconds'])
            if not self.idle(self.root):
                return self.record(old,'WAITING_FOR_NATIVE_IDLE')
            # Failed attempts retry hourly, not every15-minute timer tick.
            if not prepare_only and 'last_failure_epoch' in old and now-old['last_failure_epoch']<3600:
                return self.record(old,old.get('status','RETRY_PENDING'),next_retry_epoch=old['last_failure_epoch']+3600)
            old=dict(old,last_attempt_epoch=now)
            if not prepare_only and not self.auth(c['profile']):
                return self.record(old,'AUTHENTICATION_REQUIRED',last_failure_epoch=now)
            if not prepare_only and c['max_new_bytes'] is None:
                return self.record(old,'TRANSFER_SCOPE_DECISION_REQUIRED',last_failure_epoch=now,
                    required='Inspect a locally prepared initial scope and remote reuse inventory, then configure finite byte authority before unattended capture/transfer.')
            sid=datetime.fromtimestamp(now,timezone.utc).strftime('storage545-%Y%m%dT%H%M%SZ')
            work=self.root/'.backup-staging'/sid
            b.require(not work.exists(), 'SNAPSHOT_ID_ALREADY_USED')
            work.mkdir(parents=True)
            try:
                self.record(old,'PREPARING_LOCAL_SNAPSHOT',work=str(work),snapshot_id=sid)
                git_file=self.root/'production-history/git'/f'{sid}.bundle'
                git_sha=self.make_bundle(self.root,git_file)
                cache=self.root/'.backup-staging/hash-cache.json'
                if cache.exists():
                    shutil.copy2(cache,work/'hash-cache.json')
                # Scanner exceptions are never silently inherited or renewed.
                manifest=self.prepare(self.root,work,snapshot_id=sid)
                if (work/'hash-cache.json').exists():
                    shutil.copy2(work/'hash-cache.json',cache)
                summary=dict(snapshot_id=sid,work=str(work),path_count=manifest['path_count'],
                             total_unique_bytes=manifest['unique_bytes'],git_bundle_sha256=git_sha,
                             manifest_sha256=b.sha(work/'manifest.json'))
                if prepare_only:
                    return self.record(old,'PREPARED_NOT_UPLOADED',prepared=summary)
                client=self.client_factory(c['profile'])
                b.inspect_controls(client)
                remote=client.inventory(b.OBJECTS)
                for o in manifest['objects']:
                    if o['key'] in remote:
                        b.require(remote[o['key']]['Size']==o['bytes'],'REMOTE_SIZE_COLLISION')
                new_bytes=sum(o['bytes'] for o in manifest['objects'] if o['key'] not in remote)
                summary['new_bytes']=new_bytes
                b.save(work/'scope-summary.json',summary)
                if c['max_new_bytes'] is None or new_bytes>c['max_new_bytes']:
                    return self.record(old,'TRANSFER_SCOPE_DECISION_REQUIRED',prepared=summary,
                                       last_failure_epoch=now)
                receipt=self.upload(client,work)
                b.require(receipt.get('verified') is True,'NO_VERIFIED_REPLACEMENT')
                # Record verified recovery independently from retention status.
                old=self.record(old,'VERIFIED_RETENTION_PENDING',prepared=summary,
                                last_verified_epoch=now,last_verified_at=stamp(),
                                last_verified_receipt=str(work/'verification.json'))
                self.retention(client,work)
                result=self.cleanup(client,work)
                b.require(result.get('one_active_generation') and result.get('newest_restore_verified_after_cleanup'),
                          'RETENTION_NOT_VERIFIED')
                if pending.exists():
                    pending.unlink()  # Only the consumed own control request, no production file.
                # Avoid an obsolete throttle suppressing a subsequent real checkpoint.
                old.pop('last_failure_epoch',None)
                return self.record(old,'VERIFIED',retention=result)
            except Exception as exc:
                # No raw stderr, credentials, transcripts or environment in status.
                return self.record(old,'FAILED_RETAIN_PREVIOUS_VERIFIED',last_failure_epoch=now,
                                   failure_type=type(exc).__name__,failure_code=str(exc)[:180]
                                   if isinstance(exc,ValueError) else 'See private local worker evidence',
                                   failed_work=str(work))


def configure(root=storage.ROOT):
    storage.initialize(root)
    q=Path(root)/'.runtime/storage545/backup-config.json'
    if not q.exists():
        b.save(q,dict(schema=1,enabled=True,interval_seconds=4*3600,profile='hindsight-sso',
                      max_new_bytes=None,
                      authority='results/storage545/DIRECTOR545.md',
                      note='Initial byte scope must be inspected before unattended transfer.'))
    return str(q)


def launchagent(root=storage.ROOT):
    """A local OS timer, no model/session/token use and no embedded credentials."""
    import plistlib
    root=Path(root)
    storage.guard(root)
    value=dict(Label='com.moviefactory.verified-backup545',
        ProgramArguments=[str(root/'.venv/bin/python'),'-m','movie_factory.backup_service545','tick'],
        WorkingDirectory=str(root),StartInterval=900,RunAtLoad=True,
        ProcessType='Background',ThrottleInterval=900,
        EnvironmentVariables=dict(PATH='/usr/local/bin:/opt/homebrew/bin:/usr/bin:/bin:/usr/sbin:/sbin'),
        StandardOutPath='/dev/null',StandardErrorPath='/dev/null')
    q=root/'.runtime/storage545/com.moviefactory.verified-backup545.plist'
    q.write_bytes(plistlib.dumps(value))
    return str(q)


def main():
    p=argparse.ArgumentParser()
    p.add_argument('action',choices=['configure','tick','prepare','status','checkpoint'])
    p.add_argument('--reason',default='production checkpoint')
    a=p.parse_args();s=Service()
    if a.action=='configure':value=dict(config=configure())
    elif a.action=='status':value=s.state()
    elif a.action=='checkpoint':s.request(a.reason);value=dict(requested=True)
    else:value=s.tick(prepare_only=a.action=='prepare')
    print(json.dumps(value,indent=2))


if __name__=='__main__':main()
