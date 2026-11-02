"""Finish already-applied470grant; do not apply allocation a second time."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk
R=Path.cwd();D=R/'results/spear470-continuation';O=R/'results/spear469-opening-fix';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==412 and s['max_corrections']==420 and C.governance_status(T)['remaining']==8
bind=lambda p:dict(path=str(p.relative_to(R)),sha256=pk.file_hash(p));write=lambda p,x:p.write_text(json.dumps(x,indent=2)+'\n')
auth=bind(D/'DIRECTOR.md');ab=bind(D/'ALLOWANCE.json');b=pk.read_json(R,str((D/'c412-brief.json').relative_to(R)));src=copy.deepcopy(s['direction']['context_sources'])
src.append(dict(id='director470',binding=auth,lines=[3,5],category='direction',status='adopted',required=True,statement='Five additional spear-correction cycles and scoped restart of the prepared closer-carry path; discovery of spear work does not erase rein progress. No blanket reset or full AV acceptance.',scope='Same opening spear unit/history, no new spend/model/remote operation.'))
for row in src:
 if row['id']=='carry469b':row['lines']=[2,6]
write(D/'SOURCE_SELECTION.json',dict(selections=dict(director470=[3,5],carry469b=[2,6]),reason='Read exact470full reply and full469Bstrategy. Preserve all IDs/statuses/roles/full hashes. Selected470literal quote and469Bcausal target; full tests/grasp/cache/limits remain bound and manually read. No cap increase or dropped authority.'))
next(x for x in src if x['id']=='controls')['binding']=bind(D/'c412-knowledge-task.json')
C.refresh_unstarted_bindings438(T,b,src,s['revision_authority'],dict(director470=auth,allowance=ab,method=bind(O/'STRATEGY_B.md'),selection=bind(D/'SOURCE_SELECTION.json')),'spear470-refresh-unreserved412-selected')
a=copy.deepcopy(pk.read_json(R,str((O/'EXCEPTION_PROPOSAL412.json').relative_to(R)))['assignment']);a.update(limit=5,scope='Director470up to five charged cycles for fixed prepared closer-carry recipe path and necessary integration proof. Original409source/right/reins/horse/303+actor/pole preserved. No unrelated method restart/spend.',expiry='After five charges or completed scoped proof. No automatic renewal/new recipe variants; different method needs decision.',reason='470explicitly resumes identified additional spear work following the no-progress explanation. Preserve historical stop, failures and pending AV.')
p=D/'EXCEPTION_APPROVAL.json';write(p,dict(decision='approve_governance_exception',task=T,human_source=auth,director_reply=pk.read_json(R,ab['path'])['director_reply'],assignment=a));C.governance(T,'exception',dict(authority=bind(p),assignment=a),'spear470-exception-five')
write(D/'RESUME_RECEIPT.json',dict(cycle=C.state(T)['cycle'],max_corrections=C.state(T)['max_corrections'],governance=C.governance_status(T),no_native_started=True,history_retained=True,exception=bind(p)))
print('Five-cycle extension applied once; remaining8. Scoped fixed-recipe exception active;412unreserved.')
