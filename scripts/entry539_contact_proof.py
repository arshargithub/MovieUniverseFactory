"""Early source-clock proof: distinguish first loaded lift from hoof plant."""
import json
import numpy as np
from scipy.io import wavfile
from scipy import ndimage
from movie_factory import production_knowledge as p
from entry539_compose import R,D,O,SR,SPF,COUNT,bind,load,fade,save

inventory=R/'.runtime/factory-native/entry536-c775-host-afterDiag/inventory536.json'
v=json.loads(inventory.read_text());rows=v['owners']['horse.rig']['frames'];z={str(f):rows[str(f)]['landmarks']['f_hoof.L'][2]for f in range(290,314)}
rest=z['291'];assert z['292']>rest+.02 and z['299']>rest+.02 and abs(z['300']-rest)<1e-4
assert all(abs(z[str(f)]-rest)<1e-4 for f in range(300,310))
clock=dict(source=bind(inventory),left_hoof_landmark_z=z,first_loaded_motion=292,plant_after_lift=300,visual_evidence=[bind(R/'.runtime/factory-native/entry536-c775-host-view00_02/frame-0299.png'),bind(R/'.runtime/factory-native/entry536-c775-host-view00_03/frame.png')],observation='Actual299and300intendedimageswereinspected: raised hoof returns down at300and remains planted during loading. Native full-frame landmarks corroborate contact;292is lift initiation, not a footfall. Correct the provisional planning event value, keeping the actual-contact requirement, method, scope, timing map and picture unchanged.',superseded_audio=bind(D/'audio-timing.json'),artistic_acceptance=False)
save(D/'OBSERVED_CONTACT_CLOCKS539.json',clock)
old=p.read_json(R,'results/entry539/audio-timing.json')
for k in ['music','engine','friction']:assert p.file_hash(R/old['stems'][k]['path'])==old['stems'][k]['sha256']
music,engine,friction=[load(R/old['stems'][k]['path'])for k in ['music','engine','friction']];n=COUNT*SPF;horse=np.zeros((n,2),np.float32);hoof=load(R/'.runtime/art-direction/series01-sikh305/sound-sources/hoof-foley.mp3');events=[]
def hit(peak):
 x=fade(hoof[round((peak-.018)*SR):round((peak+.22)*SR)]);x/=max(1e-8,float(abs(x).max()));t=np.arange(len(x))/SR;body=np.sin(2*np.pi*(88*t-26*t*t))*np.exp(-17*t)*(1-np.exp(-800*t));x=.65*x+.65*body[:,None];return(x/max(1e-8,float(abs(x).max()))).astype(np.float32)
def put(x,f,g,label):
 out=f+24;sample=(out-1)*SPF;end=min(n,sample+len(x));horse[sample:end]+=x[:end-sample]*g;events.append(dict(event=label,native_frame=f,output_frame=out,sample=sample,seconds=sample/SR,gain=g))
for f,g,label,pk in [(289,.15,'spear ground strike',8.05),(300,.10,'single preparatory hoof plant',9.45),(309,.13,'hind drive support',10.06),(342,.34,'left forehoof landing',8.05),(343,.289,'right forehoof landing',9.45)]:put(hit(pk),f,g,label)
x=fade(load(R/'.runtime/art-direction/series01-sikh305/sound-sources/horse-neigh.wav'),.008,.07);x/=max(1e-8,float(abs(x).max()));put(x,310,.31,'neigh on drive')
pre=music+engine+friction+horse;peak=ndimage.maximum_filter1d(np.max(abs(pre),axis=1),481);gain=ndimage.minimum_filter1d(np.minimum(1,.94/np.maximum(peak,1e-9)),241);mix=pre*gain[:,None];mix*=np.clip((n/SR-np.arange(n)/SR)/.35,0,1)[:,None];pas=load(R/'.runtime/art-direction/series01-finish248/audio02/unfaded-trailer-join.wav');joined=np.concatenate((pas,mix)).astype(np.float32)
assert len(mix)==COUNT*SPF and float(abs(joined).max())<.99
for name,data in [('horse-v2',horse),('sikh-mix-v2',mix),('combined-mix-v2',joined)]:
 target=O/(name+'.wav');assert not target.exists();wavfile.write(target,SR,data.astype(np.float32))
assert np.array_equal(wavfile.read(O/'combined-mix-v2.wav')[1][:20*SR],pas)
assert np.array_equal(mix[:275*SPF],load(R/'.runtime/art-direction/sikh422-context/sikh-context.wav')[:275*SPF])
new=dict(old,events=events,supersedes=bind(D/'audio-timing.json'),observed_contact_correction=bind(D/'OBSERVED_CONTACT_CLOCKS539.json'),early_rejected_event=dict(native_frame=292,reason='Lift is not a hoof impact.',correct_native_plant=300,rejected=True),stems=dict(old['stems'],horse=bind(O/'horse-v2.wav'),**{'sikh-mix':bind(O/'sikh-mix-v2.wav'),'combined-mix':bind(O/'combined-mix-v2.wav')}))
save(D/'audio-timing-v2.json',new);save(D/'PREPARED_V2.json',dict(original=bind(D/'PREPARED.json'),timeline=bind(D/'timeline.json'),audio=bind(D/'audio-timing-v2.json'),clock=bind(D/'OBSERVED_CONTACT_CLOCKS539.json'),native_calls=0,method_unchanged='Same actual-contact-driven event placement; corrected one provisional lift/plant parameter during early proof before final encoding. All original/prepared evidence retained.'))
print('Actual contact proof corrected preparatory plant300; picture, other event clocks, selected music, native tasks and original evidence retained.')
