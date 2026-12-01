import sys
sys.path.insert(0,'results/sikh565-crown')
from produce import *
with scope():
 s=c.state(TASK)
 print(s['cycle'],s['stage'],s['max_corrections'])
 with c.connect() as con: db=articulate.gov.snapshot(con)
 print(list(db))
 for k,v in db.items():
    if isinstance(v,dict):
        for name in ['release01','trailer01','sikh-rider-identity','sikh-rider-facebuilder-fit',TASK]:
            if name in v and k not in ['reviews','exceptions']: print(k,name,str(v[name])[:255])
 print(c.governance_status(TASK)['remaining'])
