"""Reduce duplicated plan prose/operations, not mandatory reference/quality content."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,production_governance as g,expert_planning as ep
R=Path.cwd();C=w.Controller(R,'.runtime/factory-entry.sqlite3');T='sikh335-supporting-appearance';s=C.state(T);assert s['cycle']==561;b=copy.deepcopy(s['planning_artifacts']['STRATEGIZING']['brief']);D=R/'results/grip519-moving-connection/c562';D.mkdir(exist_ok=True);bind=lambda x:dict(path=x,sha256=p.file_hash(R/x));auth=bind('results/grip519-moving-connection/DIRECTOR519.md')
# Keep complete references/readiness/cells and full required source records. Each
# reference's fidelity/exclusions already remain inline in the source metadata.
for ref in b['references']:
 b['reference_plan'][ref['id']]=dict(reference_digest=p.digest(ref),application='Apply the exact declared role, fidelity, scope and exclusions to the connection only. Accepted form is static; reference performance/full gesture remains a later claim.')
steps=copy.deepcopy(s['planning_artifacts']['STRATEGIZING']['steps']);steps=[x for x in steps if x['id'] not in {'clipA','clipB'}]
b['production_contract397']['operations']=[x for x in b['production_contract397']['operations'] if x['id'] not in {'clipA','clipB'}]
b['work_unit']['causal_experiment']['failed_alternatives']=['World-fixed fist/bridge cannot follow a moving arm (actual517/560).','The isolated276support correction snaps against neighboring source keys (actual560).','Historical broad grasp-fitting failures remain in original task/context; no digit reconstruction.']
u=b['work_unit'];u['scope_decision']['considered_outcomes'][0].update(id='connection',criterion=u['primary_outcome'],reason='One connected interface; full gesture and flag finish stay deferred.')
b['early_proof']+=' Contiguous clip generation follows these endpoint/anchor checks in the same overall grant; not a final handoff after stills.'
b=ep.seal_planner_response(b);w.validate_brief(R,b,'production','local_native');(D/'brief.json').write_text(json.dumps(b,indent=2)+'\n');(D/'steps.json').write_text(json.dumps(steps,indent=2)+'\n')
C.revise(T,b,auth,'561challenge packet exceeds67584dynamic cap. Retain complete sources/requirements/reference roles/quality cells; replace duplicated reference-application prose with exact-role application and defer only dense clip render recipes until endpoint proof. No native job/candidate existed.','grip519-lean562')
sc=b['production_contract397']['scope'];op=b['production_contract397']['operations'][0]
with C.connect() as con:z=g.snapshot(con);pr=g.task_progress(z,T);old=z['reviews'].get(T,{})
C.governance(T,'scope_review',dict(task=T,decision='keep',diagnostic=sc,effect_counts={k:v+old.get('effect_counts',{}).get(k,0) for k,v in pr['ineffective_interventions'].items()},next_operation=op['id'],next_operation_binding=op),'grip519-scope562')
a=p.read_json(R,'results/grip519-moving-connection/c561/EXCEPTION561.json');a['assignment'].update(expiry='End562connection/endpoint views only, no automatic variants.',recipes=[p.digest(p.read_json(R,x['native_recipe']['path'])) for x in steps]);path='results/grip519-moving-connection/c562/EXCEPTION562.json';(R/path).write_text(json.dumps(a,indent=2)+'\n');C.governance(T,'exception',dict(authority=bind(path),assignment=a['assignment']),'grip519-exact562')
print('562lean current plan; original ten-cycle authority/history unchanged.')
