"""One bounded fresh Astra advisory review; no automatic artistic acceptance."""
import json,tempfile
from pathlib import Path
from movie_factory import output_review485 as o,production_workflow as wf,production_knowledge as pk
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/grip494-native/c460/critic';D.mkdir(exist_ok=True)
C=wf.Controller(R,'.runtime/factory-entry.sqlite3');T='sikh335-supporting-appearance'
bind=lambda p:dict(path=p,sha256=pk.file_hash(R/p))
write=lambda n,v:(D/n).write_text(json.dumps(v,indent=2)+'\n')
with scope():
 s=C.state(T);assert s['cycle']==460 and s['stage']=='EXECUTING'
 grant='grip494-static-critic-grant'
 a=dict(decision='approve_bounded_grip_static_review',task=T,human_source=bind('results/review492-astra-screen/DIRECTOR494.md'),human_excerpt='i would use astra for everything for now, until I explicitly ask you to switch back to sol 6.1',cycle_window=[454,463],max_calls=2,criteria=['grasp_form475'],call_grant=grant)
 ap='results/grip494-native/STATIC_REVIEW_AUTHORITY494.json'
 if (R/ap).exists():assert json.loads((R/ap).read_text())==a
 else:(R/ap).write_text(json.dumps(a,indent=2)+'\n')
 authority=bind(ap)
 candidate=dict(version='grip494-c460-native-thumb-cap',artifacts=dict(native=bind('.runtime/factory-native/grip494-c460-sourceSave/scene.blend')))
 cells=['grasp_form475:'+x for x in ['enclosure','thumb','wrist']]
 views=[]
 for v in ['palmar','dorsal','axial','thumb','context']:
  image=bind(f'.runtime/factory-native/grip494-c460-{v}/frame.png');candidate['artifacts'][v]=image
  views.append(dict(id=v,role='intended' if v=='context' else 'revealing',cells=cells,image=image))
 refs=[dict(id=k,image=bind('results/review487-acceptance-set/sources/'+p),role='anatomical grasp mechanics',limits='Director-approved reference for hand enclosure, thumb opposition and finger anatomy. Different object diameter and camera angle; not a photographic or film-style target.') for k,p in [('R1','lincoln-grip.jpg'),('R2','artist-grip.jpg')]]
 packet=o.packet_from_state(s,candidate,'hand-form','main-chat-grip494',views,refs,{'grasp_form475'})
 write('packet.json',packet)
 with C.connect() as con:existing=[e for e in o.events(con) if e['id']==grant]
 if not existing:o.authorize_calls(C,authority,2,'production',grant)
 request=o.prepare(C,packet,'grip494-c460-critic-prepare');write('request.json',dict(request=request))
 prompt,images=o.model_input(packet)
 # Standing Director491 media authority is separate from494model/call limits.
 media_authority=bind('results/grip490-reference-led/DIRECTOR491.md')
 write('transfer.json',dict(authority=media_authority,images=images,payload_bytes=sum((R/x['path']).stat().st_size for x in images),destination='Existing OpenAI tool-free ChatGPT-authenticated review runtime',exclusions=['credentials','unrelated files','API-key fallback','new spending']))
 response=o.run_frozen(C,grant,prompt,images,Path(tempfile.mkdtemp(prefix='mf-grip494-',dir='/private/tmp')),D/'response.json','grip494-c460-critic-call',request=request)
 o.observe(C,request,response['result'],'grip494-c460-critic-call','grip494-c460-critic-observe')
 print(json.dumps(dict(request=request,runtime=response['runtime'],result=response['result'])))
