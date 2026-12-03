"""Freeze the two biker views and reverse controls for the separate visual critic."""
from pathlib import Path
import importlib.util,sys,json
cycle=int(sys.argv[1]);mode=sys.argv[2];sys.argv[1:]=['definitions']
spec=importlib.util.spec_from_file_location('jacket_work',Path(__file__).with_name('work.py'))
f=importlib.util.module_from_spec(spec);spec.loader.exec_module(f)
p=f.p;d=f.D;base=d/f'c{cycle}';folder=base if cycle<345 else d/f'c{cycle}-matched';folder.mkdir(exist_ok=True)
from PIL import Image
from movie_factory import production_knowledge as pk
import review as critic
with p.scope():
    c=p.c;s=c.state(p.TASK);assert s['cycle']==cycle
    unit=p.load(f.prior/'order.json')['units'][0]
    if mode=='pack':
        runs={k:p.load(p.OUT/f'drape577-c{cycle}-{k}-run.json') for k in f.names}
        assert all(r['status']=='RETURNED' for r in runs.values())
        native=runs['dress']['artifacts']['native']
        cand={'native':native};views=[];rows=['two_view_fit:'+k for k in ('source','portrait_form','opposite_form','brow')]
        for k,role in [('front','intended'),('left','intended'),('right','revealing'),('rear','revealing'),('high-rear','revealing'),('covered','revealing')]:
            r=runs[k];assert r['parent']==native
            if k=='high-rear': k='mid_reach'
            if k=='covered': k='approach_close'
            image=r['artifacts']['frame'];assert image==p.bind(image['path'])
            cand[k]=image;views.append(dict(id=k,image=image,role=role,cells=rows))
        if len(views)>5:
            from PIL import ImageDraw,ImageFont
            panel=Image.new('RGB',(864,1090 if cycle>=354 else 804),(32,32,32));draw=ImageDraw.Draw(panel)
            font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',20)
            for i,(label,name) in enumerate([('Riding / source f13','front'),('At the tuck / source f208','left')]):
                panel.paste(Image.open(cand[name]['path']).convert('RGB').crop((168,0,600,768)),(432*i,36))
                draw.text((432*i+8,6),label,font=font,fill='white')
                if cycle>=354:
                    # Preserve the film frame above a marked detail of its actual pixels.
                    crop=(260,248,507,407) if name=='front' else (257,267,504,426)
                    if cycle>=356:
                        crop=(254,205,515,373) if name=='front' else (250,224,511,392)
                    detail=Image.open(cand[name]['path']).convert('RGB').crop(crop).resize((432,278),Image.Resampling.LANCZOS)
                    panel.paste(detail,(i*432,812))
                    draw.text((i*432+8,784),'Same frame / upper-body detail',font=font,fill='white')
            sheet=folder/'film-cameras.png';panel.save(sheet)
            cand['film_cameras']=p.bind(sheet);views=views[2:]+[dict(id='film_cameras',image=cand['film_cameras'],role='intended',cells=rows)]
        ref1,ref2,ref3=unit['references']
        refs=[dict(id='film_portrait',image=ref1,role='Dark, layered cross-front jacket with sleeves, leather bandolier, rugged and broad shoulders. Compare the shirt seam over both shoulders with the reference; inspect the leather width, twist and attachment and the exposed nape. Judge the middle of the reach as well as its endpoints. A flat painted stripe, shell, floating strap, crease through the face or near-side opening fails. Image approach_close is the illuminated upper-costume view at the bars. The labelled film camera diptych shows frames 13 and 208, right is a close ear-side view, rear is from behind the raised shoulder and mid_reach is an inspection from the ear side halfway through the diagnostic reach. Cell source judges the full costume silhouette; portrait_form judges the approach; opposite_form judges the reach; brow judges protected head and collar. For each PASS name at least one intended and one revealing view in its views list. If unobservable use NOT_RUN.',limits='Style and layering only. Temporary fitting light, stationary controls, unfinished hand clasp and a future cloth release are outside this still-wardrobe proof.',whole_form_authority=True,whole_form_cells=rows),
              dict(id='current_cut',image=ref2,role='Actual camera framing and right arm reaching across. Direction and framing only.',limits='The old actor is a stand-in.'),
              dict(id='donor_pose',image=ref3,role='Seated reach and elbow bend, shoulder build. Verify that the clothing actually follows the body.',limits='Diagnostic gray body only.')]
        if cycle>=357:
            refs[0]['role']+=' In the supplied costume portrait, inspect the lit shoulder on the viewer’s right. Follow the actual boundary of the cloth from the top of that shoulder down toward the armpit. At the front, ear and rear distinguish a draped armhole from a detached cap. Differences in wrinkles or stitching alone are allowed if the garment reads coherently as that design.'
        p.write(folder/'technical.json',dict(source=native,views={k:v for k,v in cand.items() if k!='native'},readback=p.bind(Path(native['path']).parent/'patch-evidence.json')))
        p.write(folder/'independent-input.json',dict(domain=f.target,candidate=dict(version=f'C{cycle} riding costume',artifacts=cand),references=refs,views=views,criteria=['two_view_fit']))
    else:
        checks=p.load(base/'findings.json')
        checks=[dict(criterion='two_view_fit',cell=k,status=a,observation=b,mismatches=[b] if a=='FAIL' else []) for k,(a,b) in checks.items()]
        critic.D5=d
        critic.execute(folder,s,unit,'Inspected the two motorcycle sight lines, opposite front and rear shoulder and the mid-reach; judged the exact shirt and collar against the film portrait.',held=any(a['status']!='PASS' for a in checks),checks=checks)
