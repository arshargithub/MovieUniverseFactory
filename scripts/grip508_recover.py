"""Director508exact unchanged startup recovery; no artistic refund."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,native_startup_recovery as sr
from movie_factory.native_admission import Bridge,engine_digest
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/grip508-wrist-alignment';T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3');b=lambda q:dict(path=q,sha256=p.file_hash(R/q));write=lambda n,x:(D/n).write_text(json.dumps(x,indent=2)+'\n')
with scope():
 s=C.state(T);assert s['cycle']==552 and s['technical_recoveries']==5;steps=s['planning_artifacts']['STRATEGIZING']['steps'];run=Bridge(C).runs(s)['inspectGrip'];step=next(x for x in steps if x['id']=='inspectGrip');ev=sr.verify(R,run,step,engine_digest());write('STARTUP_FAILURE552.json',dict(run_id=run['id'],cycle=552,status='VERIFIED_BEFORE_PYTHON_SCENE_LOAD',evidence=ev,no_artistic_candidate=True))
 q='results/grip508-wrist-alignment/STARTUP_APPROVAL.md';(R/q).write_text('# Director508startup extension\n\nQuestion: May I allow up to three startup recoveries for this wrist-alignment task and retry the unchanged admitted diagnostic outside the restricted launcher? No extra artistic cycles, spending, installation or model change.\nDirector: Approve three startup recoveries\nScope: exact552unchanged recipe set; three recoveries from5to8, expires on changed artistic cycle/recipes.\n');auth=b(q)
 a=dict(version=2,decision='approve_startup_recoveries',task=T,cycle=552,original_max_corrections=s['max_corrections'],starting_count=5,additional_recoveries=3,maximum_count=8,failed_run=run['id'],recipe_sha256s=[x['native_recipe']['sha256'] for x in steps],human_source=auth,failure=b('results/grip508-wrist-alignment/STARTUP_FAILURE552.json'),expires='Exact552unchanged recipes only; no artistic reset/postPythonretry.')
 write('startup-allowance552.json',a);C.route_request('grip508-startup552',dict(text='Approved three startup recoveries for exact552unchanged wrist diagnostic.',operations=['native_inspect','edit','render'],continuation=True,authority=auth,rationale='Verified beforePython failure; exact unchanged source/recipes, original task/history/counters.'),continuation=T)
 C.recover_native_control(T,'grip508-startup552',copy.deepcopy(s['direction']),'Verified Metal/WM_init crash before Python; exact552recipes and source unchanged; Director508grants three startups5to8. No artistic refund or extra cycles.','grip508-recover552-1',startup_allowance=b('results/grip508-wrist-alignment/startup-allowance552.json'))
 print('552retained; startup count6; same exact recipes')
