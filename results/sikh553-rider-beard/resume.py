from pathlib import Path
import sys
sys.path.insert(0,str(Path('results/sikh552-head').resolve()))
from package import *
D=Path("results/sikh553-rider-beard")
def emit(n,data):
    p=D/n
    content=json.dumps(data,indent=2)+"\n"
    if p.exists() and p.read_text()!=content:raise ValueError("immutable "+n)
    p.write_text(content)
    return bind(p)
if __name__=='__main__':
  with scope():
    st=c.state(TASK)
    packet=pk.task_packet(ROOT,load(OUT/'knowledge-task.json'))
    old=load('.runtime/knowledge-pilot213/sikh552-head-planning.json')
    changed=[k for k in packet if packet[k]!=old.get(k)]
    if set(changed)!={'current_authority511','packet_digest'}:raise ValueError(changed)
    current=emit("packet.json",packet)
    reason='Exchange 552 retained the actual C19 derivative and C20 failure. Only the status authority and its packet digest changed. All retrieved sources and requirements agree. Director chooses the cheek and lower-groom replacement and requests direct inspection of the rear free end.'
    rec=emit('reconciliation.json',dict(previous=bind('.runtime/knowledge-pilot213/sikh552-head-planning.json'),current=current,changed=changed,reason=reason,evidence=bind(OUT/'retained-outcome.json'),director=bind(D/'director.txt'),additional_grant=50))
    r=load('.runtime/requests/sikh553-beard.json');r['text']=(D/'director.txt').read_text();r['authority']=bind(D/'director.txt');r['rationale']=reason
    emit('request.json',r)
    if st['direction']['knowledge_digest']!=packet['packet_digest']:
        st=c.reground(TASK,st['direction']['context_sources'],st['direction']['knowledge_task'],packet['packet_digest'],reason,TASK+'-reground553')
    print(st['stage'],st['cycle'])
