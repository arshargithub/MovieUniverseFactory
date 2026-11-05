"""Create next same-grant local index trial; never execute or extend allowance."""
from pathlib import Path
import sys
n=int(sys.argv[1]);assert 481<=n<=488
method=Path(f'results/grip499-index-form/METHOD{n}.txt').read_text().strip()
s=Path('scripts/grip499_prepare480.py').read_text().replace('c480',f'c{n}').replace('==479',f'=={n-1}').replace('revise480',f'revise{n}').replace('scope480',f'scope{n}').replace('EXCEPTION480',f'EXCEPTION{n}').replace('exact480',f'exact{n}').replace('limit=9',f'limit={489-n}').replace('results/grip498-thumb-index/C478_REVIEW.json',f'results/grip499-index-form/C{n-1}_REVIEW.json').replace('print("480 prepared',f'print("{n} prepared')
s=s.replace('src.append(new_authority)',"if not any(x['id']=='director499' for x in src):src.append(new_authority)")
a=s.index("method='");z=s.index('\nearly=',a);s=s[:a]+'method='+repr(method)+s[z:]
s=s.replace("b=copy.deepcopy(pk.read_json(R,'results/grip498-thumb-index/c478/brief.json'))","b=copy.deepcopy(s['brief'])")
Path(f'scripts/grip499_prepare{n}.py').write_text(s)
for kind in ['stage','dispatch','transport']:
 s=Path(f'scripts/grip499_{kind}480.py').read_text().replace('480',str(n)).replace('results/grip498-thumb-index/C478_REVIEW.json',f'results/grip499-index-form/C{n-1}_REVIEW.json')
 if kind=='stage':
  a=s.index("reconcile='Director499");z=s.index("\ng['reconciliation']",a);s=s[:a]+'reconcile='+repr('Director499 ten logical slots479..488; isolated index form, no new critic/spend. '+method)+s[z:]
 if kind=='stage':
  marker="for o in b['production_contract397']['operations']:"
  current='''# Fresh499 stage-specific challenge: inherited history is retained, not a current method.
st['resource_scope']='Director499slots479..488, one native worker, no critic calls/new spend/model change.'
notes.update(authority=st['resource_scope'],efficient_quality='Only the index control named in the current hypothesis changes. Thumb/shaft/other fingers/wrist stay fixed.')
for key in ['authority','efficient_quality']:ch['checks'][key]['observation']=notes[key]
counter='An index joint change can improve silhouette yet collide with the shaft or pull contact away from the fixed thumb. Actual evaluated skin and revealing views independently veto.'
ch['strongest_counterexample']=counter;ch['unit_scope_challenge']['counterexample']=counter
ch['unit_scope_challenge']['checks']['coupled_context']['observation']='Index articulation versus fixed thumb/shaft contact; test coupling explicitly, no broad refit.'
'''
  s=s.replace(marker,current+marker)
  marker="eid='grip499-"
  a=s.index(marker,s.index("response['causal_assessment'].update"))
  s=s[:a]+'''response.update(cause='Previous local index test failed the required visible form or actual skin contact.',scope_assessment=dict(decision='keep',unit_digest=pk.digest(b['work_unit']),reason='Smallest physical coupling now tested is index articulation with fixed thumb/shaft; no unrelated domains.'),causal_assessment=dict(category='representation',method_family='leader-finish429',changed_prediction=b['strategy'],previous_result=pk.read_json(R,ev['failure']['path'])['observation']))
    '''+s[a:]
  s=s.replace('Retain original source role/status;497renewal and495coupled fit supersede expired grants and thumb-only method.','Retain source role/status and failure history; current499method and finite grant override expired methods only.')
 Path(f'scripts/grip499_{kind}{n}.py').write_text(s)
print(n,'prepared scripts only')
