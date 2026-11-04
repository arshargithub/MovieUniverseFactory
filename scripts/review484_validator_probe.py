"""Offline comparison-validator probe only; never registers/revives any proof."""
import copy,json,sqlite3
from pathlib import Path
from movie_factory import production_knowledge as pk,outcome_review463 as o
from movie_factory.native_admission import subproof_artifacts
R=Path.cwd();D=R/'results/review484-critical';b=pk.read_json(R,'results/grip481-joint/c451-brief.json');steps=pk.read_json(R,'results/grip481-joint/c451-steps.json');v=pk.read_json(R,'results/grip481-joint/c451-form-proof.json');s=dict(brief=b,planning_artifacts=dict(STRATEGIZING=dict(steps=steps)))
c=sqlite3.connect(R/'.runtime/factory-entry.sqlite3');runs={}
for row in c.execute('select record from native_runs where task=? and cycle=?',('sikh335-supporting-appearance',451)):
 x=json.loads(row[0]);runs[x['step']]=x
run=runs['formGate'];a=subproof_artifacts(s,'formGate',run,runs);candidate=dict(version=run['id'],artifacts=a);sub=v['subproofs397'][0];assert all(e['candidate_digest']==pk.digest(candidate) for e in sub['evidence'].values())
results=[]
for label,blocking in [('historical_optional_declaration',False),('same_images_declared_blocking',True)]:
 trial=copy.deepcopy(sub)
 if blocking:
  for cell in trial['contract_checks397'][0]['cells']:cell['comparison463']['mismatch_status']='blocking'
 try:o.review(R,b,candidate,trial,subset={'grasp_form475'});outcome='COMPARISON_SCHEMA_ACCEPTED';error=None
 except ValueError as e:outcome='COMPARISON_SCHEMA_REJECTED';error=str(e)
 results.append(dict(case=label,outcome=outcome,error=error))
print(json.dumps(results),flush=True)
assert results[0]['outcome']=='COMPARISON_SCHEMA_ACCEPTED' and results[1]['error']=='GOV397_OUTCOME463_KNOWN_DEFECT_PASS'
(D/'validator-probe.json').write_text(json.dumps(dict(scope='Offline outcome463comparison validator only. Not full Bridge/current-engine admission, perceptual evaluation, new qualification or restoration of invalidated451proof.',same_candidate_and_images=True,changed_field='comparison463.mismatch_status only',results=results,conclusion='Whether this image defect blocks PASS is delegated to the supplied semantic judgment. The validator checks declared severity consistency; it does not classify shape or severity itself.'),indent=2)+'\n');print(json.dumps(results))
