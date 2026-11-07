"""Refresh concise current finding responses; no gate closure/history deletion/cap change."""
import json
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,retrospective as rt
from movie_factory.hash_validation479 import scope
R=Path.cwd();T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3');D=R/'results/drop523-initial-side'
with scope():
 s=C.state(T);N=s['cycle'];assert s['stage']=='BRIEFING' and not s.get('planning_artifacts');assert 'brief' not in s
 bind=lambda q:dict(path=q,sha256=p.file_hash(R/q));b=p.read_json(R,f'results/drop523-initial-side/brief{N}.json')
 with C.connect() as con:v=rt.snapshot(con,T)
 assert not any(x['effect_required'] and 'result' not in x for x in v['interventions'].values())
 ev=dict(authority=bind('results/drop523-initial-side/DIRECTOR523_524.md'),cause=bind('results/drop523-initial-side/DIAGNOSIS581.md'),actual=bind('.runtime/factory-native/drop524-c583-dropRimOnly/drop524-trial.json'),proposal=bind(f'results/drop523-initial-side/brief{N}.json'))
 items=[]
 for key,gate in v['gates'].items():
  if gate['status']!='OPEN':continue
  response=dict(cause='Complete48point rim fixed main seam; two intermediate distal-only numeric cracks remain.',uncertainty='Can20umattachment-only merge close291/295while keeping exact accepted fist?',change_or_retain_rationale='Retain fixed45/20drop and actual full48/501rims. Candidate584is only a proposal; not admitted or artistically accepted.',preserve='Canonical fist/UV/material, other arm, horse/rear/tail/cameras/world/audio, all original authority/history/limits.',test='Every31frame strict zero-seam and canonical/rigid-hand/frozen-bone checks, then revealing images; actual ground hover still blocks full drop.',expected='Connected unchanged hand, then separate ground-contact fit; no current art PASS.',failure_response='Reject actual failed interface, retain evidence and finite cap591.',target_stage='GROUNDING',plan=p.digest(None),gate_digest=p.digest(gate),evidence=ev,reference_assessment=dict(readiness_digest=p.digest(b['reference_readiness']),diagnosis='representation',disposition='retain',reason='Original supplied film governs drop; accepted571governs hand form. Source553and actual581trace establish complete physical endpoints.',aspects=list(b['reference_readiness']['decisions']),evidence=list(ev.values())),scope_assessment=dict(decision='keep',unit_digest=p.digest(b['work_unit']),reason='One attachment interface inside initial-drop microtask; no broad anatomy or hoist.'),causal_assessment=dict(category='integration',method_family='leader-finish429',changed_prediction='Endpoint-only20umcovers independent float envelope; broad hand remeshing stays retired.',previous_result='582main seam corrected;583only291/295three-edge numeric holes remain. Ground hover is still open.'))
  items.append(dict(id=f'drop524-{N}-bounded-bootstrap-'+key,action='response',data=dict(key=key,response=response)))
 C.retrospective_batch(T,items,f'drop524-{N}-bounded-bootstrap-responses')
 with C.connect() as con:q=rt.packet(con,C.state(T))
 (D/f'RETRO_PACKET{N}.json').write_text(json.dumps(dict(bytes=len(json.dumps(q)),meaning='Only current responses refreshed, identical common payload deduplicates losslessly. Original gates/triggers/history retained; no admission, effect, cap or quality change.',responses=len(items)),indent=2)+'\n')
 print('Retrospective packet',len(json.dumps(q)),'bytes; no cap/gate/history changes.')
