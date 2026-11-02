"""Truthful failed-scope evidence gate, accounting and durable continuation."""
import json
from pathlib import Path
from movie_factory import production_knowledge as pk,production_workflow as wf
R=Path.cwd();D=R/'results/grip474-low-arm';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==419 and C.governance_status(T)['remaining']==0
bind=lambda p:dict(path=str(p),sha256=pk.file_hash(R/p));write=lambda p,x:(R/p).write_text(json.dumps(x,indent=2)+'\n')
ev=bind('results/grip474-low-arm/GRANT_END_REVIEW.md');geo=bind('.runtime/factory-native/grip474-c419-static474/grip474.json');left=bind('.runtime/factory-native/grip474-c419-poseL/frame.png');reverse=bind('.runtime/factory-native/grip474-c419-poseLB/frame.png');manifest=bind('.runtime/factory-native/grip474-c419-poseL/frames.json');test=bind('.runtime/context-hygiene/runs/grip474-tests419.log');native=bind('.runtime/factory-native/grip474-c419-static474/scene.blend')
rows=[]
for p in sorted((R/'.runtime/factory-native').glob('grip474-c4*/*worker-status.json')):
 x=json.loads(p.read_text());rows.append(dict(path=str(p.relative_to(R)),ok=x.get('ok'),timings=x.get('timings')))
account=dict(cycles=[417,418,419],allocated=3,used=3,remaining=0,original_max_corrections=s['max_corrections'],governance=C.governance_status(T),workers=rows,worker_seconds=sum((r['timings'] or {}).get('worker_total_seconds',0) for r in rows),note='Observed worker durations only; not total effort, render-only time or wall-clock production time. Controller/admission/review time and tokens unknown. No inferred Director idle subtraction.',total_effort_seconds=None,tokens=None,spend=0,spend_scope='No paid calls/cloud/install in474',active_jobs=False,native=native,artistic_approval=False,fullspeed_motion_not_run=True)
write('results/grip474-low-arm/ACCOUNTING.json',account)
packet=pk.read_json(R,'results/grip474-low-arm/c419-knowledge-packet.json');checks=[]
process={
'authority':('Three specific allocated cycles used; no extension/spend/escalation/installation/upload. Original task/history/masters retained.',[bind('results/grip474-low-arm/DIRECTOR.md'),bind('results/grip474-low-arm/ACCOUNTING.json')]),
'strategy':('Source-bound serial plans and reference reassessment used;417failed contact,418open-hand failure and419residual guide trigger stop/reassess instead of blind propagation.',[ev]),
'stopping':('No qualified moving grasp; stopped at zero allocated slots, proposed bounded different enclosing-contact proof only. No generic renewal or art approval.',[ev,bind('results/grip474-low-arm/ACCOUNTING.json')]),
'versioning':('Exact416source and reversible417–419derivatives bound; failures and independent reopen controls retained. Local records are not remote protection.',[native,geo,manifest]),
'economics':('Measured worker time recorded separately; no new provider/cloud cost, total effort/tokens unknown. No dense motion render of failed grip.',[bind('results/grip474-low-arm/ACCOUNTING.json')]),
'render_profile':('Actual432pixel4sample CPU static controls use admitted original view rules; no Metal/phone/fullspeed/release qualification claimed.',[manifest]),
'cache_safety':('Original source preserved, one serial worker; stale flag explicitly omitted in303static target, not promoted as current cloth or animation.',[geo,ev]),
'rights':('New public photographs serve internal physical reference only; no photograph pixels/likeness/costume used in movie and no asset/export rights inferred.',[bind('results/grip474-low-arm/REFERENCE_QUALIFICATION.json')]),
'current_state':('Recovered current canonical authority; latest474three-slot exception supersedes outdated397catalog limits only within its exactscope.419closed,0remaining; no Director AV pass.',[bind('results/grip474-low-arm/ACCOUNTING.json')]),
'sikh_scope':('Work only on leader spear hand, preserving accepted horse/right/reins/Pashtun; crowd/principal/motorcycle remain outside474.',[ev]),
'reuse_envelope':('416is adaptation source, not inherited grasp approval; native hand identity reused and task-relative contact reworked. No general portable asset qualification.',[ev])}
fails={'construction_interfaces','visual_gate','representation','anatomy','au_contact'}
for o in packet['obligations']:
 k=o['id']
 if k in process:obs,e=process[k];status='PASS';action='Applied only the stated scoped process/control.'
 elif k in fails:obs='419actual left/reverse/film still reads as loose guiding pinch, not secure enclosing spear grip. Numeric proximity does not close visible contact failure.';e=[ev,left,reverse,geo];status='FAIL';action='Compared actual views and withheld complete grasp/motion qualification.'
 elif k=='anticipation':obs='Predicted neutral wrist plus nearest contact could still be an empty grasp.418failed actual image review;419still withheld. Diagnostic renderer bug417also retained.';e=[ev,left,reverse];status='FAIL';action='Tested the predicted mismatch; no ready result generated.'
 else:obs='No new qualification of '+k+' in this303static hand unit. Domains preserved or deferred; fullspeed motion, cloth, whole-leader and whole-sequence review NOT_RUN.';e=[ev];status='NOT_RUN';action='Retained original scope/status; did not fabricate coverage from static renders.'
 checks.append(dict(id=k,kind=o['check_kind'],status=status,action_taken=action,observation=obs,evidence=e))
review=dict(packet_digest=packet['packet_digest'],scope='Failed303hand target/progress audit, not production or AVhandoff',checks=checks,hypotheses=[dict(prediction='Native-neutral wrist plus minimum index/thumb contact can still produce an open or empty grasp.',observation='418contact passed while fingers hung open.419closed fingers but secure shaft enclosure remains insufficient.',response='Withhold, retain negative controls and stop longitudinal-guide fitting; next proposed target must be enclosing loaded hold.',result='resolved')],adjacent_regressions='140source frames compared for frozen bones/horse/reins;303wrist/shaft changes and hidden stale flag declared. Underarm garment hole inherited and unresolved. No new wholeleader/motion/cloth pass.',stopping_reason='All3allocated cycles used; incomplete grasp outcome FAIL. No automatic extension or production handoff.')
write('results/grip474-low-arm/KNOWLEDGE_REVIEW.json',review);gate=pk.check_review(R,packet,review);write('results/grip474-low-arm/KNOWLEDGE_GATE.json',gate);assert not gate['ready_for_review'];print('Expected knowledge handoff BLOCKED; failed progress audit only.',len(gate['failures']),'failures/NOT_RUN. Worker observations:',len(rows),round(account['worker_seconds'],1),'seconds')
