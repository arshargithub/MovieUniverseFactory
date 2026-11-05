"""Generate same-task continuation records; never executes native work."""
from pathlib import Path
import sys
n=int(sys.argv[1]);assert 472<=n<=478
method=Path(f'results/grip498-thumb-index/METHOD{n}.txt').read_text().strip()
s=Path('scripts/grip498_prepare471.py').read_text().replace('c471',f'c{n}').replace('==470',f'=={n-1}').replace('revise471',f'revise{n}').replace('scope471',f'scope{n}').replace('exact471',f'exact{n}').replace('EXCEPTION471',f'EXCEPTION{n}').replace('limit=8',f'limit={479-n}').replace('C470_REVIEW',f'C{n-1}_REVIEW').replace('c471-tests-ok',f'c{n}-tests-ok')
a=s.index("method='");z=s.index('\nearly=',a);s=s[:a]+'method='+repr(method)+s[z:]
s=s.replace("unknown='Does reducing index abduction and increasing proximal curl produce compact natural index enclosure?'",'unknown='+repr(method))
s=s.replace('print("471 prepared',f'print("{n} prepared')
Path(f'scripts/grip498_prepare{n}.py').write_text(s)
for kind in ['stage','dispatch','transport']:
 s=Path(f'scripts/grip498_{kind}471.py').read_text().replace('471',str(n)).replace('C470_REVIEW',f'C{n-1}_REVIEW')
 if kind=='stage':
  a=s.index("reconcile='Director498");z=s.index("\ng['reconciliation']",a);s=s[:a]+'reconcile='+repr('Director498 ten slots469..478; no new critic/spend. Static276only. '+method)+s[z:]
 Path(f'scripts/grip498_{kind}{n}.py').write_text(s)
print(n,'scripts prepared; no task/cycle or native mutation')
