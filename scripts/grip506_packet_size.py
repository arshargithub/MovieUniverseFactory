"""Read-only transport measurement; cannot reserve, submit or dispatch work."""
import json,copy
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,planning_pipeline as pp,production_contracts as pc,retrospective as rt,production_governance as gov,expert_planning as ep,reference_readiness as rr
from movie_factory.hash_validation479 import scope
R=Path.cwd();T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3')
with scope():
 s=C.state(T)
 with C.connect() as con:g=gov.snapshot(con);retro=rt.packet(con,s)
 q={k:s[k] for k in ['task','stage','cycle','max_corrections','offline_only','direction','authority']};q.update(actor='reviewer',ticket='MEASUREMENT_ONLY_NOT_A_TICKET',frozen_evidence_only=s.get('frozen_evidence_only',False),retrospective=retro,reference_contract=rr.contract(),source_context=pp.source_context(R,s['direction']));_,fresh=pp.sources(R,s['direction']);q['grounding_knowledge']=dict(packet_digest=fresh['packet_digest'],obligations=fresh['obligations']);q['direction_revision']=dict(reason=s['revision_reason'],source_context=pp.source_context(R,dict(context_sources=[dict(id='revision',binding=s['revision_authority'])])));q.update(pp.packet(s));q.update(expert_instruction=pp.GOALS[s['planning_step']],expert_contract=ep.contract());cap=g['tasks'][T]['profile']['context_bytes'];out=[]
 for trial_cap in [cap,cap+1024,cap+4096,cap+8192,cap+16384,cap+65536]:
  try:
   packed=pc.compact_packet(q,gov.task_progress(g,T),maximum=trial_cap,source_transport402=True);dynamic={k:v for k,v in packed.items() if k not in {'source_context','grounding_knowledge'}};out.append(dict(measurement_parameter=trial_cap,bytes=len(json.dumps(dynamic,sort_keys=True,ensure_ascii=False).encode()),fields={k:len(json.dumps(v,ensure_ascii=False).encode()) for k,v in dynamic.items()},planning_fields={k:{kk:len(json.dumps(vv,ensure_ascii=False).encode()) for kk,vv in v.items()} for k,v in dynamic.get('planning_inputs',{}).items()},long_texts=sorted([dict(bytes=len(v['text'].encode()),start=v['text'][:180]) for v in dynamic.get('shared_text402',[])],key=lambda v:-v['bytes'])[:12]));break
  except ValueError as e:out.append(dict(measurement_parameter=trial_cap,error=str(e)))
 pth=R/'results/grip506-wrist-form/PACKET_MEASUREMENT.json';pth.write_text(json.dumps(dict(actual_unchanged_cap=cap,measurement_only_no_authority=True,results=out),indent=2)+'\n');print(pth.read_text())
