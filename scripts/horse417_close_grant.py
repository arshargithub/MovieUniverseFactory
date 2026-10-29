"""Close the finite grant's records without granting further production authority."""
from pathlib import Path
import hashlib,json,numpy as np
from PIL import Image,ImageDraw,ImageFont
from movie_factory import production_workflow as w,production_governance as g
r=Path(__file__).resolve().parents[1];o=r/'results/horse417/closure';
if (o/'release-status-before417.json').exists():raise SystemExit('CLOSURE_ALREADY_CAPTURED_PRESERVE_BEFORE_VERSIONS')
o.mkdir(exist_ok=True);c=w.Controller(r,'.runtime/factory-entry.sqlite3');s=c.state('sikh335-supporting-appearance')
with c.connect() as con:pr=g.task_progress(g.snapshot(con),s['task'])
assert s['cycle']==315 and pr['remaining']==0
bindings=json.loads((r/'docs/knowledge/context/current397.json').read_text())['protected'];rows=[]
for key,b in bindings.items():
 p=r/b['path'];h=hashlib.sha256(p.read_bytes()).hexdigest();rows.append(dict(id=key,path=b['path'],sha256=h,expected=b['sha256'],match=h==b['sha256']))
assert all(x['match'] for x in rows);(o/'protected-check.json').write_text(json.dumps(rows,indent=2)+'\n')
font=ImageFont.load_default(size=16);z=np.load(r/'.runtime/factory-native/horse412-c271-source/forward412.npz');canvas=Image.new('RGB',(1110,670),'white');d=ImageDraw.Draw(canvas)
for col,(f,n) in enumerate([(336,312),(337,314),(338,315)]):
 case=json.loads((r/f'results/horse417/cases/c{n}.json').read_text());j=list(z['times']).index(f);row=next(x for x in json.loads((r/f'.runtime/factory-native/horse416-c{n}-side/frames.json').read_text()) if x['frame']==f);M=np.linalg.inv(np.array(row['camera_matrix']))@z['horse_world'][j];q=M@np.r_[z['posed'][j,case['primary_witnesses']].mean(0),1];cx=480+q[0]*200;cy=480-q[1]*200;box=tuple(map(int,(cx-100,cy-75,cx+100,cy+85)));d.text((col*370+12,5),f'Frame {f} - cycle {n}',fill='black',font=font)
 for rr,(label,p) in enumerate([('Original',r/f'.runtime/factory-native/horse412-c279-side/frame-{f:04d}.png'),('Retained local correction',r/f'.runtime/factory-native/horse416-c{n}-side/frame.png')]):
  canvas.paste(Image.open(p).crop(box).resize((355,284)),(col*370+7,rr*310+44));d.text((col*370+12,rr*310+24),label,fill='black',font=font)
d.text((12,650),'Partial geometry proofs; frame 339 onward and full motion remain open.',fill='black',font=font);canvas.save(o/'progress-336-338.jpg')
frames=[]
for label,p in [('Original frame 338',r/'.runtime/factory-native/horse412-c279-side/frame-0338.png'),('Retained central-outline correction',r/'.runtime/factory-native/horse416-c315-side/frame.png')]:
 im=Image.new('RGB',(500,460),'white');im.paste(Image.open(p).crop(box).resize((480,384)),(10,48));ImageDraw.Draw(im).text((10,14),label,fill='black',font=font);frames.append(im)
frames[0].save(o/'frame338-ab.gif',save_all=True,append_images=frames[1:],duration=[1400,1400],loop=0,disposal=2)
with Image.open(o/'frame338-ab.gif') as im:assert im.n_frames==2
status_path=r/'docs/planning/RELEASE_01_STATUS.json';before=status_path.read_bytes();(o/'release-status-before417.json').write_bytes(before);status=json.loads(before);status.update(updated_date='2026-10-29',substantive_exchange_count=417,current_authority_path='results/horse417/DIRECTOR.md',current_next_action='417originalhorse manualgrant through315 exhausted. Retainedscopedcentraloutline336/337/338 via312/314/315, actual3angles andprefixcontrols;339+andwholejunction/motion/coat remainopen. Progressaudit inresults/horse417/closure. No furthernativecycles; nextfinitegrantrequired for339control andchronologicalcontinuation. AWSparked.');status['next']=status['current_next_action'];status['horse_manual417']=dict(task=s['task'],cycle=315,remaining=0,retained_frames=[336,337,338],proofs=['horse416-c312-reverse:0','horse416-c314-reverse:0','horse416-c315-reverse:0'],scope='Centralanterioroutline only, not fullforequarter/continuousmotion/productionreadiness.',next_frame=339,master='.runtime/factory-native/horse416-c315-apply/scene.blend',progress='results/horse417/closure/progress-336-338.jpg',report='results/horse417/closure/GRANT_SUMMARY.md',remote_protection='AWSparked; no push/upload thispass.');status_path.write_text(json.dumps(status,indent=2)+'\n')
engineering=r/'docs/engineering-intelligence/events.json';(o/'engineering-events-before-outcome.json').write_bytes(engineering.read_bytes());e=json.loads(engineering.read_text());ident='horse417-sol-outcome-20261029';assert not any(x.get('event_id')==ident for x in e['events']);e['events'].append(dict(event_id=ident,event_type='engineering_outcome',recorded_date='2026-10-29',reported_model='gpt-6.1-sol',reported_reasoning_effort='high',runtime_verified=True,attribution='Director-reported Sol6.1 High; runtime model identifies Sol6.1. Sameagent planning/execution/review, no separateLLM calls.',scope='Originalhorse same315grant; actualtarget336..338partialgeometry proofs.',outcome='Retainedcentral336/337/338; 308/309/310/311/313failures preserved. Originalprojection localized correctly onlyafteractualsilhouette mapping. Wholehorse remains unqualified; no modelcomparison/savings claim.',evidence=['results/horse417/closure/GRANT_SUMMARY.md','results/horse417/latest-proof.json'],engineering_subscription_usage=None,engineering_cost_usd=None));engineering.write_text(json.dumps(e,indent=2)+'\n')
(o/'cycle-state.json').write_text(json.dumps(dict(task=s['task'],cycle=s['cycle'],progress=pr,proofs=status['horse_manual417']['proofs'],authority='results/horse416/ADDITIONAL_25.md',remaining_native_authority=0),indent=2)+'\n')
print('Verified',len(rows),'protectedbindings; wroteprogress andclosurestatus. No authorityadded.')
