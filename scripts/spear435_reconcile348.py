import copy,json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,expert_planning as ep,production_governance as gov
R=Path.cwd();O=R/'results/nihang429-leader';D=R/'results/nihang431-grip';T='sikh335-supporting-appearance';c=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=c.state(T);assert s['cycle']==347;b=copy.deepcopy(s['planning_artifacts']['STRATEGIZING']['brief']);steps=json.loads((O/'c347-steps.json').read_text())
# Museum drawing is a loose horizontal grip, not necessary to the current tight
# shaft target. Keep it in the research journal, not active execution authority.
b['references']=[r for r in b['references'] if r['id']!='rod435'];b['reference_plan'].pop('rod435',None)
for x in b['expert_plan']['realizations'].values():x['reference_ids']=[r for r in x['reference_ids'] if r!='rod435']
if 'rod435' in b.get('reference_mapping',{}):b['reference_mapping'].pop('rod435')
b['scope']='348HL2afour-digit/palm shaft proof and coupled arm support.347challenge exceeded65536bytes by497before native work. Keep the stronger real power-grip photograph; loose horizontal museum drawing stays research-only. Original355cap/history unchanged.'
b['work_unit']['id']='spear435-HL2a-c348';b['expert_plan']['challenge']['omission_probe']='Skin/palm veto; thumb separate. Grasp shift rechecks arm/cuff; actual shaft/horse/right/torso fixed.'
b=ep.seal_planner_response(b);(O/'c348-brief.json').write_text(json.dumps(b,indent=2));(O/'c348-steps.json').write_text(json.dumps(steps,indent=2));wf.validate_brief(R,b,'production','local_native');authority=dict(path='results/nihang431-grip/DIRECTOR433_SPEAR_WRIST.md',sha256=pk.file_hash(D/'DIRECTOR433_SPEAR_WRIST.md'))
c.revise(T,b,authority,'Actual read-only packet diagnosis66033vs65536. Current power-grip photo is stronger than loose horizontal drawing; retain drawing in research, remove only its active reference application. No cap/rule/authority change; failed347history retained.', 'spear435-HL2a348')
with c.connect() as con:g=gov.snapshot(con);pr=gov.task_progress(g,T);old=g['reviews'].get(T,{})
sc=b['production_contract397']['scope'];c.governance(T,'scope_review',dict(task=T,decision='split',diagnostic=sc,effect_counts={k:v+old.get('effect_counts',{}).get(k,0) for k,v in pr['ineffective_interventions'].items()},next_operation='target435',next_operation_binding=b['production_contract397']['operations'][0]),'spear435-HL2a348-scope');print('348same native candidate, stronger single grip reference, unchanged65536cap')
