"""Stage a declared same-scope trial; no dispatch or allowance renewal."""
from pathlib import Path
import sys
n=int(sys.argv[1]);assert 487<=n<=494
D=Path('results/grip500-whole-grip');method=(D/f'METHOD{n}.txt').read_text().strip()
for kind in ['prepare','stage','dispatch','transport']:
 s=Path(f'scripts/grip500_{kind}486.py').read_text().replace('c486',f'c{n}').replace('==486',f'=={n}').replace('cycle=486',f'cycle={n}').replace('500-486',f'500-{n}').replace('revise486',f'revise{n}').replace('scope486',f'scope{n}').replace('exact486',f'exact{n}').replace('EXCEPTION486',f'EXCEPTION{n}').replace('486 prepared',f'{n} prepared').replace("'486;",f"'{n};")
 s=s.replace('results/grip499-index-form/C484_REVIEW.json',f'results/grip500-whole-grip/C{n-1}_REVIEW.json')
 if kind=='prepare':
  s=s.replace('==485',f'=={n-1}').replace("b=copy.deepcopy(pk.read_json(R,'results/grip499-index-form/c484/brief.json'))","b=copy.deepcopy(s['brief'])")
  a=s.index("method='");z=s.index('\nearly=',a);s=s[:a]+'method='+repr(method)+s[z:]
  s=s.replace('src.append(new_authority)',"if not any(x['id']=='director500' for x in src):src.append(new_authority)")
  s=s.replace('limit=9,expiry=',f'limit={495-n},expiry=')
 s=s.replace("efficient_quality='Pose coherent native fist first, then seat shaft and thumb; no whole-finger search.'","efficient_quality=b['strategy']")
 Path(f'scripts/grip500_{kind}{n}.py').write_text(s)
print('Scripts only',n)
