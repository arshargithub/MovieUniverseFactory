"""Drive-first infrastructure. No native dispatch, credentials or cloud calls."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import plistlib
import shutil
import subprocess
import time

from .active_backup397 import save, sha

MOUNT = Path('/Volumes/MovieFactorySSD')
UUID = 'B9B76D54-D06F-4EA3-8BD0-470945BE8EF1'
ROOT = MOUNT / 'MovieUniverseFactory'
ROLES = {
    'production-inbox': 'recoverable', 'asset-library': 'recoverable',
    'production-history': 'selected_sanitized_records_only',
    '.scratch': 'disposable_only', '.cache': 'reproducible_only',
    '.backup-staging': 'backup_staging_only',
}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def guard(root=ROOT):
    """Fail before creating paths if the actual mounted volume is wrong/absent."""
    root = Path(root)
    require(root == ROOT and root.is_dir() and not root.is_symlink(), 'EXPECTED_PROJECT_REQUIRED')
    require(os.path.ismount(MOUNT), 'PRODUCTION_DRIVE_NOT_MOUNTED')
    r = subprocess.run(['/usr/sbin/diskutil', 'info', '-plist', str(MOUNT)],
                       capture_output=True, check=True, timeout=15)
    info = plistlib.loads(r.stdout)
    require(info.get('VolumeUUID') == UUID and info.get('MountPoint') == str(MOUNT),
            'PRODUCTION_VOLUME_IDENTITY_MISMATCH')
    require(root.stat().st_dev == MOUNT.stat().st_dev, 'PROJECT_ON_WRONG_DEVICE')
    require(os.access(root, os.W_OK), 'PROJECT_NOT_WRITABLE')
    return dict(root=str(root), volume_uuid=UUID,
                free_bytes=shutil.disk_usage(root).free,
                internal_free_bytes=shutil.disk_usage('/private/tmp').free)


def child(root, rel):
    root = Path(root).resolve(strict=True)
    target = root / rel
    require(target.resolve().is_relative_to(root), 'STORAGE_PATH_ESCAPE')
    return target


def initialize(root=ROOT):
    facts = guard(root)
    for rel in ROLES:
        child(root, rel).mkdir(exist_ok=True, mode=0o700)
    # Raw application records may contain secrets: never infer upload eligibility.
    raw = child(root, 'production-history/raw-private')
    raw.mkdir(exist_ok=True, mode=0o700)
    raw.chmod(0o700)
    paths = {
        'TMPDIR': '.scratch/temp', 'UV_CACHE_DIR': '.cache/uv',
        'PIP_CACHE_DIR': '.cache/pip', 'HF_HUB_CACHE': '.cache/hf-hub',
        'XDG_CACHE_HOME': '.cache',
    }
    env = {}
    for name, rel in paths.items():
        q = child(root, rel)
        q.mkdir(parents=True, exist_ok=True, mode=0o700)
        env[name] = str(q)
    # Deliberately no HOME, CODEX_HOME, HF_HOME, tokens or credential variables.
    save(child(root, '.runtime/storage545/layout.json'),
         dict(schema=1, volume=facts, roles=ROLES, tool_environment=env))
    import shlex
    env_file = child(root, '.runtime/storage545/tool-env.sh')
    env_file.write_text('# Source for production-owned tools; does not alter host HOME/auth.\n' +
                        ''.join(f'export {k}={shlex.quote(v)}\n' for k, v in env.items()))
    return dict(volume=facts, roles=ROLES, environment_file=str(env_file))


def inventory(source):
    """Private local manifest, no file content returned. Symlinks stay in scope."""
    source = Path(source)
    require(source.exists() and not source.is_symlink(), 'REAL_SOURCE_REQUIRED')
    rows = []
    paths = [source] if source.is_file() else sorted(source.rglob('*'))
    for q in paths:
        rel = '.' if q == source else str(q.relative_to(source))
        s = q.lstat()
        if q.is_symlink():
            target = os.readlink(q)
            require(not os.path.isabs(target) and q.resolve().is_relative_to(source.resolve()),
                    'EXTERNAL_CACHE_SYMLINK')
            rows.append(dict(path=rel, kind='symlink', target=target))
        elif q.is_file():
            before = (s.st_size, s.st_mtime_ns, s.st_ino, s.st_dev)
            digest = sha(q)
            after = q.stat()
            require(before == (after.st_size, after.st_mtime_ns, after.st_ino, after.st_dev),
                    'SOURCE_CHANGED_WHILE_HASHING')
            rows.append(dict(path=rel, kind='file', bytes=s.st_size, sha256=digest,
                             mode=s.st_mode & 0o777))
        elif q.is_dir():
            rows.append(dict(path=rel, kind='directory'))
        else:
            raise ValueError('UNSUPPORTED_SOURCE_ENTRY')
    return rows


def not_open(source):
    source = Path(source)
    args = ['/usr/sbin/lsof', '-t']
    args += ['+D', str(source)] if source.is_dir() else [str(source)]
    r = subprocess.run(args, capture_output=True, text=True, timeout=90)
    require(r.returncode == 1 and not r.stdout.strip() and not r.stderr.strip(),
            'SOURCE_OPEN_OR_OPEN_CHECK_UNKNOWN')


def stage(source, destination, receipt, *, kind, rebuild=None):
    require(kind in {'cache', 'history', 'asset'}, 'MIGRATION_KIND')
    source, destination, receipt = map(Path, (source, destination, receipt))
    require(not destination.exists() and not destination.is_symlink(), 'DESTINATION_ALREADY_EXISTS')
    require(not destination.resolve().is_relative_to(source.resolve()), 'DESTINATION_INSIDE_SOURCE')
    require(not receipt.exists(), 'RECEIPT_ALREADY_EXISTS')
    not_open(source)
    before = inventory(source)
    destination.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    if source.is_dir():
        shutil.copytree(source, destination, symlinks=True, copy_function=shutil.copy2)
    else:
        shutil.copy2(source, destination)
    copied = inventory(destination)
    require(before == copied == inventory(source), 'COPY_OR_SOURCE_MISMATCH')
    if kind == 'cache':
        require(isinstance(rebuild, str) and rebuild.strip(), 'CACHE_REBUILD_RECIPE_REQUIRED')
    result = dict(schema=1, source=str(source), destination=str(destination), kind=kind,
                  rebuild=rebuild, entries=before, staged=True, cutover=False,
                  source_identity=list(source_identity(source)))
    save(receipt, result)
    return dict(staged=True, files=sum(x['kind']=='file' for x in before),
                bytes=sum(x.get('bytes',0) for x in before))


def source_identity(source):
    s = Path(source).stat()
    return s.st_dev, s.st_ino, s.st_mtime_ns, s.st_size


def cutover(receipt, rollback, *, recovery_receipt=None):
    """Move exact old data to drive rollback; no permanent deletion command."""
    receipt, rollback = Path(receipt), Path(rollback)
    m = json.loads(receipt.read_text())
    require(m.get('staged') and not m.get('cutover'), 'STAGED_UNCUT_SOURCE_REQUIRED')
    source, dest = Path(m['source']), Path(m['destination'])
    require(not source.is_symlink() and list(source_identity(source)) == m['source_identity'],
            'SOURCE_IDENTITY_CHANGED')
    require(not rollback.exists() and not rollback.is_symlink(), 'ROLLBACK_ALREADY_EXISTS')
    require(rollback.parent.stat().st_dev == dest.stat().st_dev, 'ROLLBACK_NOT_ON_DESTINATION_DRIVE')
    require(not rollback.resolve().is_relative_to(dest.resolve()), 'ROLLBACK_INSIDE_DESTINATION')
    not_open(source)
    require(inventory(source) == m['entries'] == inventory(dest), 'CUTOVER_DIGEST_MISMATCH')
    if m['kind'] != 'cache':
        require(recovery_receipt is not None, 'OFFDEVICE_RECOVERY_REQUIRED')
        recovery = json.loads(Path(recovery_receipt).read_text())
        require(recovery.get('verified') is True and recovery.get('migration_manifest_sha256') == sha(receipt),
                'MIGRATION_RECOVERY_NOT_BOUND')
    frozen=receipt.with_name(receipt.stem+'.staged.json')
    original_receipt=receipt.read_bytes()
    if frozen.exists():
        require(frozen.read_bytes()==original_receipt,'STAGED_RECEIPT_CONFLICT')
    else:
        frozen.write_bytes(original_receipt)
    tmp = source.with_name(source.name+'.mf545-cutover')
    require(not tmp.exists() and not tmp.is_symlink(), 'CUTOVER_STAGING_EXISTS')
    os.rename(source, tmp)
    try:
        source.symlink_to(dest, target_is_directory=dest.is_dir())
        require(inventory(dest) == m['entries'] and source.resolve() == dest.resolve(), 'LINK_READBACK_FAILED')
        require(inventory(tmp) == m['entries'], 'OLD_SOURCE_CHANGED_DURING_CUTOVER')
    except BaseException:
        if source.is_symlink() and source.resolve() == dest.resolve():
            source.unlink()
        if not source.exists():
            os.rename(tmp, source)
        raise
    # Explicit exact migration of the old copy, retaining both new and rollback on drive.
    # A failure here leaves tmp intact or partial rollback; do not delete either.
    shutil.move(str(tmp), str(rollback))
    require(inventory(rollback) == m['entries'], 'ROLLBACK_VERIFY_FAILED')
    m.update(cutover=True, rollback=str(rollback), cutover_epoch=time.time(),
             staged_receipt=str(frozen),staged_receipt_sha256=sha(frozen))
    save(receipt, m)
    return dict(cutover=True, source=str(source), destination=str(dest), rollback=str(rollback))


def main():
    p = argparse.ArgumentParser()
    p.add_argument('action', choices=['status','init'])
    a = p.parse_args()
    print(json.dumps(initialize() if a.action=='init' else guard(), indent=2))


if __name__ == '__main__':
    main()
