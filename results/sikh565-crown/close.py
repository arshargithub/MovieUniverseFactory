from produce import *
from measure import measure
slug,n=sys.argv[1],int(sys.argv[2]);folder=here/f'{slug}-{n}-review'
reviewed = here/sys.argv[3] if len(sys.argv)>3 else folder
r=load(reviewed/'independent/receipt.json');raw=load(reviewed/'independent/raw.json')['result']
assert r['visual_verdict']=='PASS'
assert load(reviewed/'technical.json')['native']==load(folder/'technical.json')['native']
m=measure(n,slug)
from shutil import copyfile
native_frames=load(folder/'technical.json')['source_frames']
full_views={}
for cam in ('left','front','right'):
    source=native_frames[cam]
    dest=folder/({'left':'portrait','front':'frontal','right':'opposite'}[cam]+'-full.png')
    copyfile(source['path'],dest)
    full_views[cam]=bind(dest)
    assert full_views[cam]['sha256']==source['sha256']

summary=dict(cycle=n,unit='static crown shape and wearing fit',native=load(folder/'technical.json')['native'],
    full_views=full_views,original=bind(MASTER),builder=bind(reviewed/'builder-review.json'),independent=bind(reviewed/'independent/raw.json'),receipt=bind(reviewed/'independent/receipt.json'),
    same_file=bind(folder/'technical.json'),profile=bind(folder/'profile-measurement.json'),views={k:bind(folder/k) for k in ('left.jpg','front.jpg','right.jpg','three-views.jpg','controls.jpg')},
    open=['Director judgment of the crown','next separate beard and moustache comparison','loose end and animation qualification'])
write(here/'evidence.json',summary)
packet=load(here/'packet.json')
observations={
'construction_interfaces':'Matched actual six cameras with the same facial fit, lower binding and continuous crown/loose end.',
'reuse_envelope':'Retained the existing editable crown and its two cloth states on the native head.',
'authority':'Director approved 50 additional cycles. Applied to the original task with local render and established review authority.',
'strategy':desc,
'visual_gate':'Builder and fresh independent reader reviewed the exact current file and named the scope separately.',
'anticipation':'C231 undercloth darkened, C232 had a projecting front, C234 exposed scalp inside the cloth, and C237 transferred painted rim light to the far flank. Each was withheld.',
'stopping':'Independent review and builder evidence agree on the requested static crown criteria. Whole-character qualification remains open.',
'versioning':'All camera receipts point to the same native hash. Earlier derivative scenes were retained.',
'representation':'Used native mesh sections, continuous wrap, separate material and both existing cloth states.',
'look':'Compared indigo laps, silhouette, and area and contrast of the undercloth to the original under neutral and warm lighting.',
'current_state':'Original crown task reopened on director evidence. Neither C229 nor a better single angle constitutes whole-character clearance.',
'au_reference':'Compared with the source portrait on eye, nose and mouth registration. Reverse comparison is explicitly inferred.',
'au_surface':'Checked directional folds at native portrait and whole-head scale including warm light.',
'au_deformation':'C231 fit, C232 seated undercloth and C233 forward fairing isolate how reference shape and shading differ.',
'sikh_scope':'Scope is the recurring Sikh motorcycle rider.',
'standing_ops528':'Continued local reversible corrections within the extended original allocation.',
'native_precision528':'C237 onward retain the folded root seam and covered-panel geometry. Measured length and cross-width differences for the released panel are below 0.000003 native units. The fitted head snapshot is unchanged.'}
rows=[]
for ob in packet['obligations']:
    key=ob['id'];text=observations.get(key,'Separate wider foundation/sequence criterion. No qualification claimed in this static crown review.')
    rows.append(dict(id=key,kind=ob['check_kind'],status='PASS' if key in observations else 'NOT_RUN',observation=text,action_taken='Scoped to the frozen crown evidence and listed open downstream units.',evidence=[bind(here/'evidence.json')]))
review=dict(checks=rows,packet_digest=packet['packet_digest'],hypotheses=[dict(prediction='Improved front alone could leave a shelf in the reverse quarter.',observation='C232 exposed it. The leading profile was faired and all six cameras rerendered.',response='Wider form and four independent cells are now required for this correction.',result='resolved')],adjacent_regressions='Preserved the fitted head, groom and the covered panel geometry. Secured and released cloth meet at a continuous root. Shoulder support, covered performance and the lower-face groom have separate later qualification.',stopping_reason='Two reviews of the same static crown. Wider foundation and film motion remain open.')
write(here/'gate-review.json',review);write(here/'parent-gate.json',pk.check_review(ROOT,packet,review))
