"""Main-chat authored serial source-owner planning; no extra runtime calls."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,production_contracts as pc,expert_planning as ep,planning_pipeline as pp,retrospective as rt,production_governance as gov
from movie_factory.hash_validation479 import scope
R=Path.cwd();T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3');N=C.state(T)['cycle'];D=R/f'results/grip521-connection-interface/c{N}';D.mkdir(exist_ok=True);b=p.read_json(R,str((D/'brief.json').relative_to(R))) if (D/'brief.json').exists() else p.read_json(R,'results/grip519-moving-connection/c557/brief.json');steps=p.read_json(R,str((D/'steps.json').relative_to(R))) if (D/'steps.json').exists() else p.read_json(R,'results/grip519-moving-connection/c557/steps.json')
bind=lambda x:dict(path=x,sha256=p.file_hash(R/x))
def save(n,x):(D/n).write_text(json.dumps(x,indent=2)+'\n')
def load(n):return copy.deepcopy(p.read_json(R,'results/grip508-wrist-alignment/c556/'+n+'.json')['artifact'])
g,der,st=[load(n) for n in ['grounding','deriving','strategizing']]
s=C.state(T);sources={x['id']:x for x in s['direction']['context_sources']}
# Keep preserved source statements/roles, explicitly discriminate historical context from current authority.
g['uses']={i:dict(disposition='apply' if x['required'] else 'context_only',reason=('Current519source-only child; original '+x['category']+' role and '+x['status']+' status preserved.'),implication='Retain historical failures/limits and protected sources. Apply actual-owner readback before moving binding; no broad anatomy fitting or accepted-motion edits.') for i,x in sources.items()}
g['reconciliation']='Director509accepted exact static hand/wrist only; upper-arm torsion and moving connection remain open. Director519grants10total557..566. First read actual owners264..288without source edits.517found fixed hand/bridge and pose-dependent merged topology; do not compare differently indexed meshes. All-stageSol501; no separate model calls/spend. Historical source statements retain role/status; no old PASS or old Astra assignment is renewed.'
g['reference_readiness']=b['reference_readiness'];packet=p.task_packet(R,p.read_json(R,b['knowledge_task']));g['knowledge_uses']={o['id']:'Apply the exact obligation through its requirement mapping: inspect actual current owners before construction, preserve accepted shape/action and qualify anatomy/contact separately from transport. The complete obligation text remains in the mandatory knowledge packet.' for o in packet['obligations']}
der.update(requirements=b['requirements'],beats=b['expert_plan']['beats'],derivations={i:{key:v[key] for key in pp.DERIVATION_FIELDS} for i,v in b['expert_plan']['realizations'].items()},reference_readiness=b['reference_readiness'],reference_mapping=b['reference_mapping'],knowledge_mapping=b['knowledge_mapping'])
der['context_mapping']={i:dict(requirements=[x['id'] for x in b['requirements']],reason='Retained source constraints inform519owner/coupling proof; historical methods are evidence, not current construction prescriptions.') for i in sources}
st.update(brief=b,steps=steps,method_choice=dict(chosen=b['strategy'],alternatives='Blind rigid parenting hides a disconnected bridge and retains deferred arm twist; new digit fitting would destroy accepted form. First stable evaluated correspondence, then a separately admitted connection.',evidence_status='hypothesis',discriminating_test=b['early_proof']),resource_scope='Ten total557..566on original task; current557read-onlyowner proof. One worker; no calls/spend/remote.',replan_triggers='Changed source/restoration, missing owner, unstable correspondence: no fitting; diagnose actual issue. Two ineffective interventions trigger scope review.')
if N>=561:
 g['reconciliation']='Director519connection proof, preserving exact509local hand shape. Actual560readback exposed an isolated276arm key. Test a small elbow-led arc with accepted form and coordinated support before constructing the full reference gesture. Input form remains exact static acceptance only; flag finish invalidated and excluded, whole-arm naturalness must be checked rather than inherited. No artist/reviewer or Director AV acceptance from numeric transport.'
 for value in g['uses'].values():value['implication']='Apply retained authority/failure scope to the new hand/shaft/whole-arm connection. No source-shape reconstruction or full gesture claim; typed source acceptance excludes moving contact and deferred arm twist.'
 st['resource_scope']=f'Director519ten total slots, current{N}connection proof. No new calls/spend; one native worker; exact source/recipe/view guards.'
if N>=563:
 g['reconciliation']='520render-only completion from frozen562connection source; no new construction, form promotion or whole-leader acceptance. Actual562hand/shaft/seam guards and partial images retained; missing reverse-chain and contiguous evidence remain mandatory. Actual native clock is exported, not inferred. Preserve all original history and remaining519grant.'
 st['resource_scope']='Original519ten-cycle ceiling,520approved task cap81920. Same frozen source, no constructor replay, no new LLM calls/spend. One native worker.'
if N==566:
 g['reconciliation']='520final original519slot: actual565continuous images exposed unsupported source pre-roll275to276. Preserve that failure; same exact509rigid form carry now276..300inside accepted action. No finger edits. Valid-window marker and hand-centroid-follow diagnostic cameras only. All actual-frame support/seam/source/outside-bone guards precede views. No artistic qualification or full drop/hoist claim.'
 st['resource_scope']='Last original519slot566, max566, profile81920. Same accepted556source and static509form input. No extra calls/spend. One worker.'
g['reconciliation']='Director521adds ten slots567..576to same task. Exact509accepted hand shape stays frozen. Actual566fails only300local boundary guard. This child reproduces that same carry, exports actual boundary ownership and saves only a failed diagnostic marker. No verified motion permission or contact/anatomy PASS; inspect300and276/299controls before repair.'
st['resource_scope']='Original task,521grant567..576, existing81920packet cap, one worker, Sol6.1High; no extra calls/spend. Failed diagnostic export does not consume or promote art.'
g['uses']={i:dict(row,implication='Preserve source authority/failures and apply actual-owner evidence to the first failing connection interface. No accepted local hand edits or broad anatomy renewal.') for i,row in g['uses'].items()}
if N==568:
 g['reconciliation']='521second child after actual567diagnosis: only existing local weld distance changes1e-5to3e-5on exact556source. Accepted source mesh coordinates and other bones fixed. Zero-open-edge veto remains, with same-pose final-fist/outside-wrist surface controls at all25frames. Actual300revealing images then full intended/reverse sequence; no full gesture or automatic art acceptance.'
 st['resource_scope']='521ten slots567..576, current568single-parameter correction, no new calls/spend/model; source meshes unchanged, one worker.'
if N in {569,570}:
 g['reconciliation']='568closed the seam but failed the strict evaluated-fist preservation guard, so it is rejected.569keeps original broad weld unchanged and applies a second merge only to actual567source-proven proximal body/bridge rim tags. No hand coordinate/attribute edits. Full25frame connectivity and same-pose final-fist/outside-wrist controls remain strict.'
 st['resource_scope']='521ten slots567..576, current569proximal-interface correction, no extra calls/spend/escalation. Source-proven selection, same original task/history.'
if N==570:
 g['reconciliation']='569mapping aborted before a candidate: visible forearm differs from armature-only base.570maps the actual pre504join input with upstream modifiers retained and propagated raw source IDs, then verifies rim-tag positions/count/ID set before the same restricted second weld. All source/final-surface/zero-edge guards remain strict.'
if N==571:
 g['reconciliation']='570raw-ID mapping rejected before native after confirming source subdivision.571selects actual evaluated prejoin rim indices, verifies physical tag propagation and all-frame topology/UV identity, retains original broad weld and strict source/final-surface/seam guards. Body raw attributes and hand data stay unchanged.'
with scope():
 for stage,artifact in [('GROUNDING',g),('DERIVING',der),('STRATEGIZING',st)]:
  s=C.state(T)
  if s['stage']!='BRIEFING' or s.get('planning_step')!=stage:continue
  q=pc.expand_packet402(C.packet(T));response=dict(input_digest=q['planning_input_digest'],outcome='complete',artifact=artifact);save(stage.lower()+'.json',response);C.submit(T,q['actor'],q['ticket'],response,f'grip519-{N}-'+stage.lower())
 if C.state(T).get('planning_step')=='CHALLENGING':
  q=pc.expand_packet402(C.packet(T));q.pop('ticket',None);save('challenge-input.json',q)
 print(C.state(T)['stage'],C.state(T).get('planning_step'),'Fresh challenge required before native execution.')
