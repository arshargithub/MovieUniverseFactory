import json
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,retrospective as rt
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/staging527';T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3')
with scope():
 bind=lambda q:dict(path=q,sha256=p.file_hash(R/q))
 ev={k:bind(q) for k,q in dict(report='results/staging527/REPORT527.md',media='results/staging527/MEDIA601.json',progress='results/staging527/PROGRESS600.jpg',wrist='.runtime/factory-native/staging527-c600-dorsal/frame-0296.png',boundaries='results/staging527/BOUNDARIES601.jpg',storage='results/staging527/STORAGE_RECONCILIATION.json',preservation='results/staging527/STORAGE_ASSET_CHECK.json').items()}
 note='601acquired read-only source600progress evidence: complete26matched/reverse frames; partial252..315camera context. Wrist remains failed; actual boundary attachments unqualified; final9frames missing after stopped startup. No new art trial or pass. Retain low-arm/body progress separately.'
 for label in ['before','after']:(D/f'601-{label}.json').write_text(json.dumps(dict(reference_body_frame527=False,evidence=ev,observation=note))+'\n')
 ev.update(before=bind('results/staging527/601-before.json'),after=bind('results/staging527/601-after.json'))
 with C.connect() as con:pending={i:x for i,x in rt.snapshot(con,T)['interventions'].items() if i.startswith('staging527-601-') and 'result' not in x}
 if pending:
  C.retrospective(T,'outcome',dict(attempt='staging527-601-evidence',role='diagnostic',origin='grant_end_existing_frame_failure_audit',observations=[dict(requirement=x['key'],status='NOT_TESTED',observation=note) for x in pending.values()],evidence=ev),'staging527-601-result')
  for ident,x in pending.items():
   C.retrospective(T,'evaluate',dict(key=x['key'],evaluation=dict(result='inconclusive',admission_event=ident,outcome_event='staging527-601-result',observation=note,evidence=ev,quality511=dict(signal='reference_body_frame527',actual=note,witness=ev['after']),intervention517=dict(category='implementation',hypothesis='Existing600evidence will expose retained progress and the actual interfaces without new posing.',prediction='Complete source-rate comparison and actual context; no new performance pass.',counterfactual='Missing context and known wrist failure still block readiness regardless of source preservation.',signal='reference_body_frame527',before=dict(evidence=ev['before'],selector=['reference_body_frame527'],observed=False),after=dict(evidence=ev['after'],selector=['reference_body_frame527'],observed=False)))),ident+'-effect')
 print('601diagnostic closure retained; no artistic qualification.',len(pending))
