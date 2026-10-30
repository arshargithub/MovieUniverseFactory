import sys,json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,retrospective as rt
R=Path.cwd();c=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=c.state('sikh335-supporting-appearance');passed=set(sys.argv[1:]);paths=list((R/'results/shot425'/f'c{s["cycle"]}').glob('*-proof-review.json'));ev={p.stem:dict(path=str(p.relative_to(R)),sha256=pk.file_hash(p)) for p in paths}
with c.connect() as con:a=rt.snapshot(con,s['task'])['interventions']
a={k:v for k,v in a.items() if v['effect_required'] and 'result' not in v and v['plan']==pk.digest(s['brief'])}
if a:
 event=f'shot425-c{s["cycle"]}-actual-effects';c.retrospective(s['task'],'outcome',dict(role='diagnostic',attempt=event,observations=[dict(requirement=v['key'],status='PASS' if v['key'] in passed else 'NOT_TESTED',observation='Actual scoped representative image proof passed; no full-motion/audio or universal asset pass.' if v['key'] in passed else 'This requirement not established by the available representative images; keep trial inconclusive.') for v in a.values()],evidence=ev),event)
 for k,v in a.items():c.retrospective(s['task'],'evaluate',dict(key=v['key'],evaluation=dict(admission_event=k,outcome_event=event,result='effective' if v['key'] in passed else 'inconclusive',observation='Scoped source-bound image effect only; retained failures and pending AV not cleared.',evidence=ev)),f'shot425-c{s["cycle"]}-effect-'+v['key'])
print('Recorded',len(a),'actual trial effects')
