"""Install the tested scope in the canonical ledger. This does not reserve a cycle."""
import hashlib
import json
from pathlib import Path

from movie_factory.production_workflow import Controller
from movie_factory.progress_checkpoints import REGISTRY

ROOT = Path.cwd()
OUT = Path('results/workflow569')
TASK = 'sikh552-rider-face-turban'


def binding(path):
    return {'path': str(path), 'sha256': hashlib.sha256(Path(path).read_bytes()).hexdigest()}


def main():
    test = json.loads((OUT/'qualification.json').read_text())
    assert test['implemented_decisions']['turban'][-1] == [309, 'retired']
    assert test['live_shadow']['eligible_for_retention'] is False
    c = Controller(ROOT, '.runtime/factory-entry.sqlite3')
    before = c.governance_status(TASK)
    snapshot = test['live_shadow']
    assert (before['spent'], before['remaining']) == (snapshot['reserved'], snapshot['remaining'])
    assert c.state(TASK)['cycle'] == 309
    c.governance(TASK, 'checkpoint_enroll', {'policy':binding(REGISTRY)}, 'workflow569-rider-enroll')
    args = {'method':'continuous-winding','limit':4,'plan':binding(OUT/'winding-window.json')}
    after = c.governance(TASK, 'checkpoint_open', args, 'workflow569-winding-initial')
    assert c.governance(TASK,'checkpoint_open',args,'workflow569-winding-initial') == after
    assert c.governance_status(TASK,full=True) == after
    assert after['checkpoint']['action'] == 'continue'
    assert all(before[k]==after[k] for k in ('spent','remaining','proof_stamps','unresolved_cycles','retirement','ancestor_spent'))
    result = {k:after[k] for k in ('decision','legacy_decision','spent','remaining','checkpoint','unresolved_cycles')}
    result.update(task=TASK, cycle=c.state(TASK)['cycle'], replay_equal=True,
                  idempotent=True, qualification=binding(OUT/'qualification.json'))
    (OUT/'activation.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result))


if __name__=='__main__':
    main()
