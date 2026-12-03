"""Compare the same mounted cloth with its governing references and its flat pattern."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageOps
import cloth
p=cloth.p;D=cloth.D
n=int(sys.argv[1]);mode=sys.argv[2];folder=D/f'c{n}-shamla'
folder.mkdir(exist_ok=True)
sys.path.insert(0,'results/sikh555-rider')
from panel_checks import crossings
import review as critic
def plate(label,items):
    w=420;im=Image.new('RGB',(w*len(items),w+36),(31,31,31));draw=ImageDraw.Draw(im)
    font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',18)
    for i,(title,image) in enumerate(items):
        im.paste(ImageOps.contain(image.convert('RGB'),(w,w)),(i*w,36))
        draw.text((i*w+7,8),title,font=font,fill='white')
    f=folder/(label+'.jpg');im.save(f,quality=96);return p.bind(f)
with p.scope():
    s=p.c.state(p.TASK);assert s['cycle']==n
    if mode in ('pack','pack-incomplete'):
        runs={v:p.load(p.OUT/f'mounted578-c{n}-{v}-run.json') for v in cloth.views if (p.OUT/f'mounted578-c{n}-{v}-run.json').exists()}
        pending=[v for v in cloth.views if v not in runs or runs[v]['status']!='RETURNED']
        if pending:
            assert mode=='pack-incomplete' and all(x in ('ear-cutaway','root-detail','root-cutaway') for x in pending)
            runs={v:r for v,r in runs.items() if r['status']=='RETURNED'}
        assert all(r['status']=='RETURNED' for r in runs.values())
        native=runs['dress']['artifacts']['native'];files={};imgs={};frames={}
        for k,r in runs.items():
            if k=='dress':continue
            assert r['parent']==native
            q=r['artifacts']['frame'];assert p.bind(q['path'])==q
            imgs[k]=Image.open(q['path']).convert('RGB')
            frames[k]=p.load(Path(q['path']).parent/'frames.json')
            files[k]=q
        unit=cloth.unit;photo,concept,*notes=unit['references']
        full=Image.open(photo['path']);mirror=ImageOps.mirror(full.crop((491,74,782,461)))
        out={'native':native}
        # Compare at equal apparent crown width. Preserve the full native in
        # returned_views; the matched crop includes ear, shoulder and hem.
        if n>=370:
            release=imgs['front'].crop((146,117,527,623))
        else:
            release=imgs['front']
        out['comparison']=plate('comparison',[('Shamla reference, side mirrored',mirror),('Mounted rider, frontal release',release)])
        out['mounted']=plate('mounted',[('Approach, face covered',imgs['covered']),('At the tuck, film camera',imgs['left'])])
        out['near']=files['right'];out['back']=files['rear'];out['opposite']=files['high-rear']
        if 'ear-covered' in imgs:
            ear=[('Covered reverse, actual left ear',imgs['ear-covered'])]
            if 'ear-cutaway' in imgs:ear.append(('Inspection, outer crown opened',imgs['ear-cutaway']))
            ear.append(('Released, opposite quarter',imgs['high-rear']))
            out['opposite']=plate('ear-comparison',ear)
        if 'root-cutaway' in imgs:
            out['back']=plate('root-comparison',[('Released, rear shoulder',imgs['rear']),('Sewn side as worn',imgs['root-detail']),('Inspection opening',imgs['root-cutaway'])])
        evidence=p.load(Path(native['path']).parent/'patch-evidence.json')
        if 'actual_clothing_distances_m' in evidence and 'root-cutaway' in imgs:
            from cloth_section import rear_board
            out['back']=p.bind(rear_board(folder,imgs,evidence))
        if 'evaluated_sections' in evidence:
            from cloth_section import section_board
            out['sections']=p.bind(section_board(folder,imgs,evidence,frames))
        fixed=np.load('results/sikh574-cloth/native-pattern.npz')['rest']
        stats={}
        for k in ('released','covered'):
            a=np.array(evidence.get('native_render_paths',evidence['native_paths'])[k])
            if a.shape[1]!=fixed.shape[1]:
                mult=(a.shape[1]-1)//(fixed.shape[1]-1);base=fixed
                mix=np.arange(mult)[None,None,:,None]/mult
                fixed=np.concatenate([(base[:,:-1,None]*(1-mix)+base[:,1:,None]*mix).reshape(len(base),-1,3),base[:,-1:]],axis=1)
            warp=np.linalg.norm(np.diff(a,axis=0),axis=2)/np.maximum(1.e-9,np.linalg.norm(np.diff(fixed,axis=0),axis=2))
            weft=np.linalg.norm(np.diff(a,axis=1),axis=2)
            stats[k]=dict(width_range=weft.sum(1)[[weft.sum(1).argmin(),weft.sum(1).argmax()]].tolist(),warp_ratio_range=[float(warp.min()),float(warp.max())],warp_percentiles=np.percentile(warp,[1,50,99]).tolist(),self_crossings=len(crossings(a)[0]))
        if 'native_render_paths' in evidence and n>=374:
            from fabric_proof import actual_crossings
            for k,v in evidence['native_render_paths'].items():
                a=np.array(v)
                stats[k]['self_crossings']=len(actual_crossings(a)[0])
                w=np.linalg.norm(np.diff(a,axis=0),axis=2)/(4.17/77)
                measured=np.r_[w[:16,::3].ravel(),w[16:].ravel()]
                stats[k]['warp_ratio_range']=[float(measured.min()),float(measured.max())]
                stats[k]['warp_percentiles']=np.percentile(measured,[1,50,99]).tolist()
            d=np.array(evidence['actual_clothing_distances_m'])
            stats['shoulder_bearing']={'nearest_mm_by_material_course_24_to_45':(1000*d[24:46].min(1)).round(1).tolist()}
        p.write(folder/'technical.json',dict(native=native,returned_views=files,frames=frames,material=stats,wearing_states='Still endpoints only.',preserved_upper_body=cloth.parent,unreturned_inspections=pending))
        cells=['two_view_fit:'+key for key in ('source','portrait_form','opposite_form','brow')]
        views=[dict(id=k,image=v,role='intended' if k in ('comparison','mounted') else 'revealing',cells=cells) for k,v in out.items() if k!='native']
        role='The seated man on the right controls the material fall and broken hem. The sheet mirrors only the photograph. Judge the whole released shape in comparison, both obliques and back, and examine seated collar contact. The two images in mounted show the covered state. For each PASS give both intended and revealing view IDs. Use the director photograph for the cloth. The approved film portrait supplies the rider identity; the film camera and seated pose can differ.'
        for b in notes:role+='\n\n'+Path(b['path']).read_text().strip()
        refs=[dict(id='director_photo',image=photo,role=role,role_sources=notes,limits='Mirror direction only. The photograph does not show the hidden attachment or motion.',whole_form_authority=True,whole_form_cells=cells),dict(id='film_portrait',image=concept,role='Use for actor, separate dark leather and layered riding coat, beard, indigo turban and exposed face.',limits='The reference photograph governs the fall.')]
        if n>=392:
            masked=p.bind('.runtime/art-direction/series01-sikh257/sikh-moonlit-concept-v01.png')
            masked_img=Image.open(masked['path'])
            out['masked_comparison']=plate('masked-comparison',[('Arrival concept, costume direction',masked_img),('Mounted native, covered',imgs['covered'])])
            film=plate('film-designs',[('Arrival, lower face covered',masked_img),('Exposed actor, identity',Image.open(concept['path']))])
            if n>=396:
                detail=masked_img.crop((353,245,643,641))
                film=plate('film-designs',[('Masked rider, complete design',masked_img),('Cheek, jaw and neck folds',detail),('Exposed rider',Image.open(concept['path']))])
                refs[0]['role']+=' The free end is held at the receiving ear by its upper corner. The rest of that edge follows the jaw. Use the cutaway to see that actual corner and the worn view to judge the silhouette.'
            refs[-1].update(image=film,role='The arrival illustration governs the covered lower-face silhouette. The exposed design governs identity and garment. Compare each to its corresponding actual wearing state.',limits='These illustrations do not prove the concealed beard arrangement, fabric length, attachment, or movement.')
        p.write(folder/'independent-input.json',dict(domain=unit['target'],candidate=dict(version=f'C{n} mounted shamla',artifacts=out),references=refs,views=views,criteria=['two_view_fit']))
        print(stats)
    else:
        vals=p.load(folder/'findings.json')
        checks=[dict(criterion='two_view_fit',cell=k,status=a,observation=obs,mismatches=[obs] if a=='FAIL' else []) for k,(a,obs) in vals.items()]
        critic.D5=D
        critic.execute(folder,s,cloth.unit,'Compared both released and wrapped states on the actual cleared shoulder, including straight front, both obliques and reverse.',held=any(v['status']!='PASS' for v in checks),checks=checks)
