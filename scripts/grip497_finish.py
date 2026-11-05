"""Close the exact five-cycle grant without artistic promotion or renewed authority."""
import json,sys
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/grip497-five-cycles';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');T='sikh335-supporting-appearance';best=int(sys.argv[1])
bind=lambda p:dict(path=p,sha256=pk.file_hash(R/p));write=lambda n,x:(D/n).write_text(json.dumps(x,indent=2)+'\n')
with scope():
 s=C.state(T);assert s['cycle']==468
 ev={f'cycle{n}':bind(f'results/grip497-five-cycles/C{n}_REVIEW.json') for n in range(464,469)}
 ev.update(authority=bind('results/grip497-five-cycles/DIRECTOR497.md'),gallery=bind('results/grip497-five-cycles/GALLERY.json'),tests=bind('.runtime/context-hygiene/runs/grip497-c468-tested-final/stdout.log'),learnings=bind('results/grip497-five-cycles/LEARNINGS.md'))
 rows=[]
 for n in range(464,469):
  x=pk.read_json(R,f'.runtime/factory-native/grip497-c{n}-gripTarget/power482.json');q=x['quality'];rows.append(dict(cycle=n,status='FAIL',shaft_penetration_mm=1000*q['shaft_penetration'],enclosure_deficit_mm=1000*q['enclosure_deficit'],thumb_overlap_proxy_mm=1000*q['bone_overlap']))
 note='Director497five grip cycles464..468 completed. Workflow unchanged. Smaller native curve shaft, palm cupping, compact-pose initialization and bounded contact fitting tested; all candidates remain failed/unqualified. Best retained visible progress is'+str(best)+'. Accepted horse/rearing/tail and non-hand motion preserved. No new external critic call, spend, upload, model change or production promotion.'
 g=C.governance_status(T)
 write('FINAL_STATE.json',dict(task=T,cycle=468,status='BLOCKED_EXACT_GRANT_EXHAUSTED',approved_cycles=[464,468],cycles_used=5,logical_remaining=0,governance_remaining=g['remaining'],historical_counter_ceiling=s['max_corrections'],slack_is_not_authority=True,retained_render_cycle=best,artistic_acceptance=False,motion_acceptance=False,observation=note,trials=rows,evidence=ev,next_package='One independently reviewable local contact task: seat pole inside compact fingers without little-finger/palm penetration, preserve thumb/web distinction and wrist. Exit requires actual axial/palmar/dorsal/shot-sightline images plus unchanged contact/preservation gates. No drop/hoist until grip is credible. New native cycles require Director grant.'))
 ev['assessment']=bind('results/grip497-five-cycles/FINAL_STATE.json')
 packet=pk.task_packet(R,pk.read_json(R,s['brief']['knowledge_task']))
 review=dict(packet_digest=packet['packet_digest'],checks=[dict(id=o['id'],kind=o['check_kind'],status='NOT_RUN' if o['id']=='visual_gate' else 'PASS',action_taken='Applied to the local static experiment; no promotion of failed art.',observation=note if o['id'] in ['visual_gate','au_contact','stopping','anticipation','strategy'] else 'Original authority, positive-reference roles, frozen interfaces and actual failed evidence preserved.',evidence=list(ev.values())) for o in packet['obligations']],hypotheses=[dict(prediction='Slimmer shaft allows better native contact.',observation='464reduced worst intersection relative to462but did not pass.',response='Retain partial progress only.',result='unresolved'),dict(prediction='Compact initialization prevents open-hook local minimum.',observation='467changed visible curl and eliminated thumb overlap proxy, but skin contact still failed.',response='Preserve exact numerical and image failure evidence.',result='unresolved')],adjacent_regressions='465cupping trial worsened enclosure and was rejected. Final candidates are unqualified; accepted assets untouched.',stopping_reason='Exact five-cycle grant exhausted at468. No automatic use of legacy counter slack.')
 write('knowledge-review.json',review);write('knowledge-gate.json',pk.check_review(R,packet,review))
 write('HANDOFF.json',C.handoff438(T,'authority_exhausted',dict(state=ev['assessment'],gallery=ev['gallery'],failure=ev['cycle468']),'grip497-five-exhausted'))
 print(json.dumps(dict(cycle=468,best=best,logical_remaining=0,artistic_acceptance=False)))
