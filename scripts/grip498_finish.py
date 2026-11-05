"""Close the exact ten-slot grant without artistic promotion or renewed authority."""
import json,sys
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/grip498-thumb-index';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');T='sikh335-supporting-appearance';best=int(sys.argv[1])
bind=lambda p:dict(path=p,sha256=pk.file_hash(R/p));write=lambda n,x:(D/n).write_text(json.dumps(x,indent=2)+'\n')
with scope():
 s=C.state(T);assert s['cycle']==478
 ev={f'cycle{n}':bind(f'results/grip498-thumb-index/C{n}_REVIEW.json') for n in range(470,479)}
 ev.update(authority=bind('results/grip498-thumb-index/DIRECTOR498.md'),gallery=bind('results/grip498-thumb-index/GALLERY.json'),tests=bind('.runtime/context-hygiene/runs/grip498-c478-tests-ok/stdout.log'),learnings=bind('results/grip498-thumb-index/LEARNINGS.md'))
 rows=[]
 for n in range(470,479):
  x=pk.read_json(R,f'.runtime/factory-native/grip498-c{n}-gripTarget/power482.json');q=x['quality'];rows.append(dict(cycle=n,status='UNQUALIFIED',numeric_status=x.get('status','see_quality'),shaft_penetration_mm=1000*q['shaft_penetration'],enclosure_deficit_mm=1000*q['enclosure_deficit'],thumb_overlap_proxy_mm=1000*q['bone_overlap']))
 note='Director498ten logical slots469..478completed:469source/continuation repair and nine native trials470..478.476/477pass unchanged numeric contact/enclosure but remain visually unqualified. Best retained visible progress is'+str(best)+'. Thumb/index are primary concerns. Accepted masters preserved. No new external critic call, spend, upload, model change or production promotion.'
 g=C.governance_status(T)
 write('FINAL_STATE.json',dict(task=T,cycle=478,status='BLOCKED_SCOPE_EXCEPTION_EXHAUSTED',approved_cycles=[469,478],cycles_used=10,native_trials=9,continuation_repairs=1,logical_remaining=0,governance_remaining=g['remaining'],historical_counter_ceiling=s['max_corrections'],slack_is_not_authority=True,retained_render_cycle=best,artistic_acceptance=False,motion_acceptance=False,observation=note,trials=rows,evidence=ev,next_package='Isolate index form: establish whether the visible hook comes from joint-axis/pivot placement or skin deformation using matched side/oblique reference and native controls. Then make one bounded local correction preserving retained thumb/shaft/other fingers. Exit: natural index enclosure in revealing and shot views plus unchanged contact/preservation checks. No drop/hoist or automatic additional solver campaign; new native grant required.'))
 ev['assessment']=bind('results/grip498-thumb-index/FINAL_STATE.json')
 packet=pk.task_packet(R,pk.read_json(R,s['brief']['knowledge_task']))
 review=dict(packet_digest=packet['packet_digest'],checks=[dict(id=o['id'],kind=o['check_kind'],status='NOT_RUN' if o['id']=='visual_gate' else 'PASS',action_taken='Applied to the local static experiment; no promotion of failed art.',observation=note if o['id'] in ['visual_gate','au_contact','stopping','anticipation','strategy'] else 'Original authority, positive-reference roles, frozen interfaces and actual failed evidence preserved.',evidence=list(ev.values())) for o in packet['obligations']],hypotheses=[dict(prediction='Inside-palm placement and slimmer shaft enable contact without external tangency.',observation='476/477 meet unchanged native guards; revealing images retain index-form defect.',response='Retain technical and partial visible progress only.',result='unresolved')],adjacent_regressions='471/472 worsened penetration;473 seated pole outside palm despite low proximity distances. All preserved and rejected. Source masters untouched; moving contact remains unqualified.',stopping_reason='Exact ten-slot grant exhausted at478. No use of historical slack.')
 write('knowledge-review.json',review);write('knowledge-gate.json',pk.check_review(R,packet,review))
 write('HANDOFF.json',C.handoff438(T,'method_stop',dict(state=ev['assessment'],gallery=ev['gallery'],failure=ev['cycle478']),'grip498-ten-exhausted'))
 print(json.dumps(dict(cycle=478,best=best,logical_remaining=0,artistic_acceptance=False)))
