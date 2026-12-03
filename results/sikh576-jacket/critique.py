"""Freeze the two biker views and reverse controls for the separate visual critic."""
from pathlib import Path
import importlib.util,sys,json
cycle=int(sys.argv[1]);mode=sys.argv[2];sys.argv[1:]=['definitions']
spec=importlib.util.spec_from_file_location('jacket_work',Path(__file__).with_name('run.py'))
f=importlib.util.module_from_spec(spec);spec.loader.exec_module(f)
p=f.p;d=f.D;folder=d/f'c{cycle}';folder.mkdir(exist_ok=True)
from PIL import Image
from movie_factory import production_knowledge as pk
import review as critic
with p.scope():
    c=p.c;s=c.state(p.TASK);assert s['cycle']==cycle
    unit=p.load(d/'order.json')['units'][0]
    if mode=='pack':
        runs={k:p.load(p.OUT/f'jacket576-c{cycle}-{k}-run.json') for k in f.names}
        assert all(r['status']=='RETURNED' for r in runs.values())
        native=runs['dress']['artifacts']['native']
        cand={'native':native};views=[];rows=['two_view_fit:'+k for k in ('source','portrait_form','opposite_form','brow')]
        for k,role in [('front','intended'),('left','intended'),('right','revealing'),('rear','revealing')]:
            r=runs[k];assert r['parent']==native
            image=r['artifacts']['frame'];assert image==p.bind(image['path'])
            cand[k]=image;views.append(dict(id=k,image=image,role=role,cells=rows))
        ref1,ref2,ref3=unit['references']
        refs=[dict(id='film_portrait',image=ref1,role='Dark, layered cross-front jacket with sleeves, leather bandolier, rugged and broad shoulders. Check neckline, deltoid, sleeve articulation and material. Cell source judges the full costume silhouette; portrait_form judges the approach; opposite_form judges the reach; brow judges protected head and collar. For each PASS name at least one intended and one revealing view in its views list. If unobservable use NOT_RUN.',limits='Style and layering only. Temporary fitting light, stationary controls, unfinished hand clasp and a future cloth release are outside this still-wardrobe proof.',whole_form_authority=True,whole_form_cells=rows),
              dict(id='current_cut',image=ref2,role='Actual camera framing and right arm reaching across. Direction and framing only.',limits='The old actor is a stand-in.'),
              dict(id='donor_pose',image=ref3,role='Seated reach and elbow bend, shoulder build. Verify that the clothing actually follows the body.',limits='Diagnostic gray body only.')]
        p.write(folder/'technical.json',dict(source=native,views={k:v for k,v in cand.items() if k!='native'},readback=p.bind(Path(native['path']).parent/'patch-evidence.json')))
        p.write(folder/'independent-input.json',dict(domain=f.target,candidate=dict(version=f'C{cycle} riding costume',artifacts=cand),references=refs,views=views,criteria=['two_view_fit']))
    else:
        checks=p.load(folder/'findings.json')
        checks=[dict(criterion='two_view_fit',cell=k,status=a,observation=b,mismatches=[b] if a=='FAIL' else []) for k,(a,b) in checks.items()]
        critic.D5=d
        critic.execute(folder,s,unit,'Inspected the two motorcycle sight lines, opposite front and rear shoulder; judged the exact shirt and collar against the film portrait.',held=any(a['status']!='PASS' for a in checks),checks=checks)
