import sys,json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,retrospective as rt
from movie_factory.native_admission import Bridge
R=Path.cwd();c=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=c.state('sikh335-supporting-appearance');br=Bridge(c);run=br.runs(s)['leader-proof'];note=sys.argv[1];v=dict(verdict='FAIL',observation=note,comparison='423 same-place/night anchors, accepted80 body and camera-only424 scope.',open_defects=[note],evidence=run['artifacts'],run_digest=pk.digest(run),cycle_disposition=dict(category='art_rejected',observation='Camera framing fails; original motion/body preserved.'),proof_kinds397=[]);br.record_review(s['task'],'leader-proof',v);p=R/'results/shot424'/f'c{s["cycle"]}'/'leader-proof-review.json';p.write_text(json.dumps(v,indent=2));ev=dict(review=dict(path=str(p.relative_to(R)),sha256=pk.file_hash(p)))
with c.connect() as con:a=rt.snapshot(con,s['task'])['interventions']
a={k:v for k,v in a.items() if v['effect_required'] and 'result' not in v and v['plan']==pk.digest(s['brief'])}
if a:
 event=f'shot424-c{s["cycle"]}-profile-outcome';c.retrospective(s['task'],'outcome',dict(role='diagnostic',attempt=event,observations=[dict(requirement=x['key'],status='FAIL' if x['key']=='leader' else 'NOT_TESTED',observation=note if x['key']=='leader' else 'Only leader profile tested; other broader trial effects not established.') for x in a.values()],evidence=ev),event)
 for k,v in a.items():c.retrospective(s['task'],'evaluate',dict(key=v['key'],evaluation=dict(admission_event=k,outcome_event=event,result='ineffective' if v['key']=='leader' else 'inconclusive',observation='Profile test only; all actual failures retained. '+note,evidence=ev)),f'shot424-c{s["cycle"]}-effect-'+v['key'])
print('Profile rejected and trial effects retained')
