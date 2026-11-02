"""Close our cancelled render coordinator after verified process termination; no replay."""
import json,subprocess
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,retrospective as rt,production_governance as gov
R=Path.cwd();D=R/'results/spear471-side-drop/recovery1';T='sikh335-supporting-appearance';ident='spear473-r1-c415-phaseL';C=wf.Controller(R,'.runtime/factory-entry.sqlite3')
ps=subprocess.run(['ps','-axo','pid,args'],capture_output=True,text=True,check=True).stdout
assert not any('spear473_dispatch.py phaseL' in x or ('Blender' in x and 'worker.py' in x) for x in ps.splitlines()),'Process still active'
p=R/'.runtime/factory-native'/ident;assert json.loads((p/'worker-status.json').read_text())['ok'] is True
receipt=D/'CANCELLED_RENDER.json';receipt.write_text(json.dumps(dict(run=ident,status='TERMINATION_VERIFIED',scope='Stopped coordinator to avoid further known-bad pole renders. Child transport was interrupted; worker completed. Pixels retained unqualified; no replay/refund.',worker=dict(path=str((p/'worker-status.json').relative_to(R)),sha256=pk.file_hash(p/'worker-status.json'))),indent=2)+'\n');ev=dict(path=str(receipt.relative_to(R)),sha256=pk.file_hash(receipt))
with C.transaction() as con:
 s=C._state(con,T);row=con.execute('SELECT record FROM native_runs WHERE id=?',(ident,)).fetchone();r=json.loads(row[0]);assert r['status']=='RESERVED' and r['cycle']==415;r.update(status='FAILED',error='INTERRUPTED_TRANSPORT_AFTER_CANCELLED_BATCH; worker pixels retained, no replay',termination_evidence=ev)
 con.execute('UPDATE native_runs SET record=? WHERE id=?',(json.dumps(r),ident));rt.auto_outcome(con,s,'worker:'+ident,[dict(requirement='__worker__',status='FAIL',observation=r['error'])],origin='worker',evidence=dict(termination=ev));gov.finish_cycle(con,s,'TECHNICAL_FAILURE','worker-cycle:'+ident)
C.job(T,ident,'release','native-release:'+ident)
print('Cancelled transport closed;415source master and unqualified images retained. No active worker/lease, no replay.')
