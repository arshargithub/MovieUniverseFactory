import json
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import pytest

from movie_factory import storage545 as s, backup_service545 as service, active_backup397 as backup


@pytest.fixture
def staged(tmp_path, monkeypatch):
    monkeypatch.setattr(s,'not_open',lambda p:None)
    old=tmp_path/'internal/cache';old.mkdir(parents=True)
    (old/'weights.bin').write_bytes(b'known weights')
    dst=tmp_path/'drive/cache';receipt=tmp_path/'receipt.json'
    s.stage(old,dst,receipt,kind='cache',rebuild='Pinned package/model checksums retained')
    return old,dst,receipt


def test_staged_files_and_directories_read_back(staged):
    old,dst,receipt=staged
    assert s.inventory(old)==s.inventory(dst)
    assert not json.loads(receipt.read_text())['cutover']


def test_exact_cache_cutover_retains_rollback_and_path(staged,tmp_path):
    old,dst,receipt=staged
    rollback=tmp_path/'drive/rollback';s.cutover(receipt,rollback)
    assert old.is_symlink() and (old/'weights.bin').read_bytes()==b'known weights'
    assert (rollback/'weights.bin').read_bytes()==b'known weights'
    m=json.loads(receipt.read_text())
    assert not json.loads(Path(m['staged_receipt']).read_text())['cutover']
    (old/'new-cache-file').write_text('new')
    assert (dst/'new-cache-file').read_text()=='new'


def test_changed_source_cannot_cut_over(staged,tmp_path):
    old,dst,receipt=staged;(old/'weights.bin').write_bytes(b'changed')
    with pytest.raises(ValueError,match='DIGEST_MISMATCH'):
        s.cutover(receipt,tmp_path/'drive/rollback')
    assert old.is_dir() and not old.is_symlink()


def test_changed_destination_cannot_cut_over(staged,tmp_path):
    old,dst,receipt=staged;(dst/'weights.bin').write_bytes(b'changed')
    with pytest.raises(ValueError,match='DIGEST_MISMATCH'):
        s.cutover(receipt,tmp_path/'drive/rollback')
    assert not old.is_symlink()


def test_history_requires_bound_offdevice_proof(staged,tmp_path):
    old,dst,receipt=staged;m=json.loads(receipt.read_text());m['kind']='history';backup.save(receipt,m)
    with pytest.raises(ValueError,match='OFFDEVICE_RECOVERY_REQUIRED'):
        s.cutover(receipt,tmp_path/'drive/rollback')
    fake=tmp_path/'recovery.json';backup.save(fake,dict(verified=True,migration_manifest_sha256='wrong'))
    with pytest.raises(ValueError,match='RECOVERY_NOT_BOUND'):
        s.cutover(receipt,tmp_path/'drive/rollback',recovery_receipt=fake)


def test_open_or_unknown_source_refused(tmp_path,monkeypatch):
    monkeypatch.setattr(s.subprocess,'run',lambda *a,**k:SimpleNamespace(returncode=0,stdout='123',stderr=''))
    with pytest.raises(ValueError,match='SOURCE_OPEN'):
        s.not_open(tmp_path)
    monkeypatch.setattr(s.subprocess,'run',lambda *a,**k:SimpleNamespace(returncode=1,stdout='',stderr='permission denied'))
    with pytest.raises(ValueError,match='OPEN_CHECK_UNKNOWN'):
        s.not_open(tmp_path)


def test_external_symlink_rejected(tmp_path):
    folder=tmp_path/'cache';folder.mkdir();(tmp_path/'private').write_text('not cache')
    (folder/'escape').symlink_to('../private')
    with pytest.raises(ValueError,match='EXTERNAL_CACHE_SYMLINK'):s.inventory(folder)


def test_internal_relative_symlink_preserved(tmp_path,monkeypatch):
    monkeypatch.setattr(s,'not_open',lambda p:None)
    folder=tmp_path/'cache';folder.mkdir();(folder/'weight').write_bytes(b'weight')
    (folder/'alias').symlink_to('weight')
    s.stage(folder,tmp_path/'copy',tmp_path/'r.json',kind='cache',rebuild='model redownload')
    assert (tmp_path/'copy/alias').is_symlink()


def test_symlink_source_and_existing_destination_refused(tmp_path,monkeypatch):
    monkeypatch.setattr(s,'not_open',lambda p:None)
    file=tmp_path/'file';file.write_text('x');link=tmp_path/'link';link.symlink_to(file)
    with pytest.raises(ValueError,match='REAL_SOURCE'):s.inventory(link)
    with pytest.raises(ValueError,match='DESTINATION_ALREADY'):s.stage(file,file,tmp_path/'r',kind='asset')


def test_root_escape_and_missing_mount_fail_before_creation(tmp_path,monkeypatch):
    with pytest.raises(ValueError,match='PATH_ESCAPE'):s.child(tmp_path,'../escape')
    monkeypatch.setattr(s,'ROOT',tmp_path);monkeypatch.setattr(s.os.path,'ismount',lambda p:False)
    with pytest.raises(ValueError,match='NOT_MOUNTED'):s.initialize(tmp_path)
    assert not (tmp_path/'.scratch').exists()


def test_symlink_failure_restores_original(staged,tmp_path,monkeypatch):
    old,dst,receipt=staged
    with patch.object(Path,'symlink_to',side_effect=OSError('fixture failure')):
        with pytest.raises(OSError):s.cutover(receipt,tmp_path/'drive/rollback')
    assert old.is_dir() and not old.is_symlink() and (old/'weights.bin').exists()


@pytest.mark.parametrize('path',['.cache/hub/weights.bin','.scratch/j/frame.png',
                                 '.backup-staging/x/manifest.json','production-history/raw-private/chat.jsonl'])
def test_new_storage_exclusions(path):
    assert backup.excluded(path)


@pytest.mark.parametrize('path',['asset-library/horse.blend','production-inbox/song.wav',
 'production-history/git/snapshot.bundle','.runtime/factory-native/scene.blend','results/failed-proof/frame.png'])
def test_recoverable_roles_remain_included(path):
    assert not backup.excluded(path)


@pytest.fixture
def svc(tmp_path):
    (tmp_path/'.runtime/storage545').mkdir(parents=True)
    backup.save(tmp_path/'.runtime/storage545/backup-config.json',dict(schema=1,enabled=True,
        interval_seconds=14400,profile='hindsight-sso',max_new_bytes=None))
    calls=[]
    def prepare(root,work,**kwargs):
        manifest=dict(path_count=1,unique_bytes=20,objects=[dict(key='key',bytes=20)])
        backup.save(work/'manifest.json',manifest);return manifest
    client=SimpleNamespace(inventory=lambda prefix:{})
    obj=service.Service(tmp_path,clock=lambda:100000,guard=lambda r:None,idle=lambda r:True,
        auth=lambda p:True,client_factory=lambda p:client,prepare=prepare,
        upload=lambda c,w:calls.append('upload') or {'verified':True},
        retention=lambda c,w:calls.append('retention'),
        cleanup=lambda c,w:calls.append('cleanup') or dict(one_active_generation=True,newest_restore_verified_after_cleanup=True),
        make_bundle=lambda r,p:'fixture-sha')
    obj.calls=calls
    return obj


def test_prepare_only_never_contacts_cloud(svc):
    svc.auth=lambda p:pytest.fail('auth call');svc.client_factory=lambda p:pytest.fail('client call')
    r=svc.tick(prepare_only=True)
    assert r['status']=='PREPARED_NOT_UPLOADED' and not svc.calls


def test_unknown_or_large_transfer_scope_blocks(svc,monkeypatch):
    monkeypatch.setattr(backup,'inspect_controls',lambda c:{})
    svc.prepare=lambda *a,**k:pytest.fail('unreviewed baseline must not prepare')
    r=svc.tick();assert r['status']=='TRANSFER_SCOPE_DECISION_REQUIRED' and not svc.calls


def test_expired_auth_preserves_previous_verified(svc):
    svc.auth=lambda p:False
    backup.save(svc.dir/'backup-status.json',dict(last_verified_at='earlier',last_verified_epoch=1))
    r=svc.tick();assert r['status']=='AUTHENTICATION_REQUIRED' and r['last_verified_at']=='earlier'


def test_native_busy_and_mount_failure_never_prepare(svc):
    svc.idle=lambda r:False;svc.prepare=lambda *a,**k:pytest.fail('prepare')
    assert svc.tick()['status']=='WAITING_FOR_NATIVE_IDLE'
    svc.guard=lambda r:(_ for _ in ()).throw(ValueError('NOT_MOUNTED'))
    with pytest.raises(ValueError,match='NOT_MOUNTED'):svc.tick()


def test_not_due_and_concurrent_lock_never_prepare(svc):
    backup.save(svc.dir/'backup-status.json',dict(status='VERIFIED',last_attempt_epoch=99900))
    svc.prepare=lambda *a,**k:pytest.fail('prepare');assert svc.tick()['status']=='VERIFIED'
    with service.lock(svc.dir/'backup.lock'):
        with pytest.raises(ValueError,match='ALREADY_RUNNING'):svc.tick()


def test_failed_upload_never_runs_cleanup(svc,monkeypatch):
    monkeypatch.setattr(backup,'inspect_controls',lambda c:{})
    c=svc.config();c['max_new_bytes']=20;backup.save(svc.dir/'backup-config.json',c)
    svc.upload=lambda *a:(_ for _ in ()).throw(ValueError('FAIL_TRANSFER'))
    r=svc.tick();assert r['status']=='FAILED_RETAIN_PREVIOUS_VERIFIED' and not svc.calls


def test_verified_then_retention_order_and_checkpoint_consumption(svc,monkeypatch):
    monkeypatch.setattr(backup,'inspect_controls',lambda c:{})
    c=svc.config();c['max_new_bytes']=20;backup.save(svc.dir/'backup-config.json',c)
    svc.request('accepted production pass');r=svc.tick()
    assert r['status']=='VERIFIED' and svc.calls==['upload','retention','cleanup']
    assert not (svc.dir/'checkpoint-request.json').exists()


def test_retention_failure_keeps_new_verified_receipt(svc,monkeypatch):
    monkeypatch.setattr(backup,'inspect_controls',lambda c:{})
    c=svc.config();c['max_new_bytes']=20;backup.save(svc.dir/'backup-config.json',c)
    svc.cleanup=lambda *a:(_ for _ in ()).throw(ValueError('RETENTION_FAIL'))
    r=svc.tick();assert r['status']=='FAILED_RETAIN_PREVIOUS_VERIFIED' and r['last_verified_epoch']==100000


def test_failed_auth_retries_hourly_instead_of_waiting_four_hours(svc):
    svc.auth=lambda p:False
    backup.save(svc.dir/'backup-status.json',dict(status='AUTHENTICATION_REQUIRED',last_attempt_epoch=95000,last_failure_epoch=95000))
    assert svc.tick()['last_attempt_epoch']==100000


def test_missing_production_mount_blocks_runner_before_output_creation(monkeypatch):
    from movie_factory.adapters.blender import runner
    import movie_factory.production_knowledge as knowledge
    job={'output_dir':str(s.ROOT/'.runtime/factory-native/storage545-must-not-create')}
    permit=object();runner._ONE_PERMITS[id(permit)]=(permit,knowledge.digest(job))
    def fail(root):raise ValueError('PRODUCTION_DRIVE_NOT_MOUNTED')
    monkeypatch.setattr(s,'guard',fail)
    with patch.object(Path,'mkdir',side_effect=AssertionError('mkdir before guard')):
        with pytest.raises(ValueError,match='DRIVE_NOT_MOUNTED'):
            runner._run_one(job,blender_bin='unused',_permit=permit)
