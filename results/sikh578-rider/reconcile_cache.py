"""Refresh only the missing projection of the recorded ordered-unit transfer."""
import copy,json,sys
from pathlib import Path
import cloth
from movie_factory import production_governance as g, production_knowledge as pk
p=cloth.p
with p.scope(),p.c.transaction() as con:
    cache=g.snapshot(con);ledger=g.snapshot(con,full=True)
    a=cache['checkpoint_tasks'][p.TASK];b=ledger['checkpoint_tasks'][p.TASK]
    method='fixed-material-on-qualified-seated-coat'
    assert method in b['ordered_handoffs']
    updated=copy.deepcopy(cache)
    updated['checkpoint_tasks'][p.TASK]['ordered_handoffs']=b['ordered_handoffs']
    assert pk.digest(updated)==pk.digest(ledger), 'Retain cache; broader replay difference needs investigation.'
    row=con.execute('SELECT seq,digest FROM governance_cache397 WHERE slot=1').fetchone()
    assert row[0]==ledger['sequence'] and row[1]==pk.digest(cache)
    changed=con.execute('UPDATE governance_cache397 SET state=?,digest=? WHERE slot=1 AND seq=? AND digest=?',(json.dumps(ledger),pk.digest(ledger),*row))
    assert changed.rowcount==1 and g.snapshot(con)==ledger
    p.write(Path('results/sikh578-rider/ordered-replay.json'),dict(sequence=row[0],before=row[1],after=pk.digest(ledger),method=method,restored=b['ordered_handoffs'][method],source='Full replay of the immutable canonical governance events. Only the missing handoff projection differed.'))
