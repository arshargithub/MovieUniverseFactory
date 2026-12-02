"""Probe the actual next-cycle governance boundary without reserving or dispatching work."""
import json
from contextlib import closing
from pathlib import Path

from movie_factory import production_governance as gov
from movie_factory import production_knowledge as pk
from movie_factory.production_workflow import Blocked, Controller
from activate import ROOT, OUT, TASK, binding


def main():
    c=Controller(ROOT,'.runtime/factory-entry.sqlite3')
    before=c.governance_status(TASK)
    s=c.state(TASK)
    s.update(cycle=s['cycle']+1,stage='EXECUTING',brief={'checkpoint569':before['checkpoint']['window']})
    rule=json.loads(Path(gov.checkpoints.REGISTRY).read_text())['tasks'][TASK]
    old={'operation':'nihang_patch','edits':[{'kind':'sikh_rider_surface_loft','target':'Sikh rider head','phase':'fitted-shell'}]}
    variants={'winding':rule['methods']['continuous-winding']['recipe'],'retired-shell':old}
    results={}
    with closing(c.connect()) as con:
        for name,recipe in variants.items():
            path=OUT/(name+'-operation.json')
            path.write_text(json.dumps(recipe,indent=2)+'\n')
            try:
                p=gov.guard(con,s,root=ROOT,recipe_digest=pk.digest(recipe),recipe_binding=binding(path))
                gov.checkpoints.native_parent(ROOT,con,s,rule['baseline'],binding(path))
                results[name]={'admitted_by_governance':p['checkpoint_lane'],'features':p['active_features']}
            except Blocked as exc:
                results[name]={'blocked':str(exc)}
    assert results['winding'].get('admitted_by_governance') is True, results
    assert 'CHECKPOINT_WRONG_RECIPE' in results['retired-shell'].get('blocked',''),results
    assert before==c.governance_status(TASK)
    (OUT/'admission.json').write_text(json.dumps(results,indent=2)+'\n')
    print(results)


if __name__=='__main__':
    main()
