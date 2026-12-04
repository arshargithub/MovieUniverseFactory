"""Frozen, independent appearance review for the current unit; no Director handoff."""
import argparse,sys,tempfile
from pathlib import Path
from order import *
sys.path.insert(0,str(Path('results/sikh553-rider-beard').resolve()))
from contact import board
from adjudicate import write_once
from movie_factory import output_review485 as eyes
from PIL import Image

def prepare(slug,cycle,unit,*,diagnostic_hold=False):
    folder=D5/f'{slug}-{cycle}-review';folder.mkdir(exist_ok=True)
    native=load(OUT/f'{slug}-c{cycle}-dress-run.json')['artifacts']['native']
    def image_for(name):
        r=load(OUT/f'{slug}-c{cycle}-{name}-run.json')
        assert r['status']=='RETURNED' and r['parent']==native
        return Path(r['artifacts']['frame']['path'])
    def sheet(key,rows,cols,width,crop=None):
        path=folder/(key+'.jpg');board(path,[(image_for(n),s) for n,s in rows],cols,width,crop)
        return bind(path)
    if unit['name']=='beard':
        portrait_rows=[('front','Front'),('reveal','Reveal light'),('left','Right cheek'),('right','Left cheek')]
        if cycle>=96:
            portrait_rows[2]=('profile','True profile | lower jaw and hem')
        portrait=sheet('portrait',portrait_rows,2,370)
        form=sheet('profile',[('profile','True side silhouette'),('front','Front silhouette')],2,440)
        roots=sheet('junction',[('left','Right cheek and upper lip'),('right','Left cheek and upper lip')],2,435,(164,286,613,650))
        views={'portrait':portrait,'profile':form,'junction':roots}
        if cycle>=96:
            from groom_comparison import compare
            views['profile']=bind(compare(folder,image_for,G/'actor-turnaround.png'))
        if (OUT/f'{slug}-c{cycle}-sideburn-under-wrap-run.json').exists():
            rows=[('sideburn-under-wrap','Wrap removed | pinna and sideburn'),('sideburn-worn','Same side | turban worn')]
            record=OUT/f'{slug}-c{cycle}-sideburn-worn-run.json'
            if diagnostic_hold and record.exists() and load(record)['status']=='FAILED':
                rows=[('sideburn-under-wrap','Wrap removed | matching worn control unavailable')]
            views['attachment']=sheet('sideburn',rows,len(rows),430,(261,141,544,424))
        if (OUT/f'{slug}-c{cycle}-low-frontal-worn-run.json').exists():
            path=folder/'nose-and-lip.jpg'
            from covered_proof import photo, BG
            canvas=Image.new('RGB',(870,850),BG)
            photo(canvas,image_for,'low-frontal-worn',(0,0),430,'Low wearing view')
            photo(canvas,image_for,'low-frontal-worn',(435,0),430,'Nose and upper lip',(245,255,495,505))
            pair=Image.open(folder/'junction.jpg').convert('RGB')
            pair.thumbnail((870,357),Image.Resampling.LANCZOS);canvas.paste(pair,(0,486))
            canvas.save(path,quality=95);views['junction']=bind(path)
    elif unit['name']=='shoulder':
        compact=not (OUT/f'{slug}-c{cycle}-shoulder-profile-run.json').is_file()
        if compact:
            from inspection_plate import shoulder
            shoulder(folder,image_for,board,mesh_window='wear_visibility' in load(Path(native['path']).parent/'patch-evidence.json'))
            views={'portrait':bind(folder/'worn-and-origin.jpg'),'ear':bind(folder/'revealing-origin.jpg'),
                'rear':sheet('rear',[('shoulder-rear','Full cloth from the rear'),('rear','Turban from behind')],2,470),
                'exposed':sheet('exposed',[('reveal','Revealed face and facial groom')],1,480)}
        else:
            portrait=sheet('drape',[('shoulder-released','Released, right shoulder'),('shoulder-profile','Right side of shoulder')],2,510)
            back=sheet('rear',[('shoulder-rear','Over the right shoulder'),('rear','True rear, turban exit')],2,480)
            face=sheet('exposed',[('reveal','Exposed in warm light'),('left','Side of the revealed face')],2,380)
            views={'portrait':portrait,'rear':back,'exposed':face}
            if (OUT/f'{slug}-c{cycle}-root-cutaway-run.json').exists():
                views['ear']=sheet('ear',[('root-detail','Worn | right rear exit'),('root-cutaway','Inspection | crown and sideburn hidden'),('root-anatomy','Inspection | underlying right ear')],3,315)
                if (Path(native['path']).parent/'patch-evidence.json').is_file() and 'pinna_fit' in load(Path(native['path']).parent/'patch-evidence.json'):
                    from PIL import ImageDraw
                    # One registered inspection plate includes the actual dressed view
                    # and its cutaway detail, alongside the whole released drape.
                    full=Image.open(folder/'drape.jpg').convert('RGB');detail=Image.open(folder/'ear.jpg').convert('RGB')
                    combo=Image.new('RGB',(max(full.width,detail.width),full.height+detail.height),(31,37,45))
                    combo.paste(full,(0,0));combo.paste(detail,(0,full.height))
                    path=folder/'worn-and-exit.jpg';combo.save(path,quality=94);views['portrait']=bind(path)
            if (OUT/f'{slug}-c{cycle}-full-ear-inspection-run.json').is_file():
                from inspection_plate import shoulder
                shoulder(folder,image_for,board,mesh_window='wear_visibility' in load(Path(native['path']).parent/'patch-evidence.json'))
                views['portrait']=bind(folder/'worn-and-origin.jpg')
                views['ear']=bind(folder/'revealing-origin.jpg')
    elif unit['name']=='cover':
        views={
            'portrait':sheet('fits-and-tuck',[('shoulder-released','Released on the shoulder'),('shoulder-covered','Raised over the lower face'),('ear-cutaway','Inspection opening at the far ear'),('rear','Released | rear crown')],2,470),
            'close':sheet('covered-and-revealed',[('reveal','Released | reveal light'),('covered','Covered | left three-quarter'),('face-frontal','Covered | front'),('ear-covered','Worn | left ear')],2,440),
            'material':sheet('same-cotton',[('released-tail','Released | marked material'),('covered-tail','Covered | same marked material'),('ear-covered','Far ear | as worn'),('ear-cutaway','Same camera | outer fold opened for inspection')],2,460)}
    else:raise ValueError('Missing review views for the requested unit.')
    if unit['name']=='shoulder' and (OUT/f'{slug}-c{cycle}-low-frontal-worn-run.json').is_file():
        from pinna_probe import review_plate
        views['exposed']=bind(review_plate(folder,image_for,registered=cycle>=79))
        if (OUT/f'{slug}-c{cycle}-temple-bare-ids-run.json').exists():
            from inspection_plate import layer_comparison
            views['exposed']=bind(layer_comparison(folder,image_for))
        if (OUT/f'{slug}-c{cycle}-source-oblique-worn-run.json').is_file():
            from inspection_plate import ear_camera_comparison
            views['exposed']=bind(ear_camera_comparison(folder,image_for,G/'fit-oblique.png'))
    if unit['name']=='shoulder' and (OUT/f'{slug}-c{cycle}-full-ear-inspection-run.json').exists() and cycle>67:
        from inspection_plate import matched_profiles
        views['portrait'],views['ear'],views['rear']=matched_profiles(folder,image_for,bind)
        if (OUT/f'{slug}-c{cycle}-released-weave-run.json').is_file():
            views['rear']=sheet('rear-and-weave',[('shoulder-rear','Released | rear shoulder'),('rear','Rear crown'),('shoulder-released','Released | full fall'),('released-weave','Released cloth | yarn-scale detail')],2,425)
        if (OUT/f'{slug}-c{cycle}-profile-components-run.json').is_file():
            views['ear']=sheet('ears-and-collar',[('full-ear-drape','Right temple as worn'),('full-ear-inspection','Same right view; rear exit opened'),('profile','Left ear, lower jaw and collar'),('profile-components','Same left view | green hair, tan skin, blue cloth, grey form')],2,505)
    native_proof=load(Path(native['path']).parent/'patch-evidence.json')
    references=load(Path('results/sikh553-rider-beard/retained-cheek/independent-input.json'))['references']
    if unit['name']=='cover':
        references=[references[0],references[1],dict(id='face-cover',image=bind('.runtime/art-direction/series01-sikh256/references/IMG_0260.jpeg'),role='Director-supplied visual direction for the lower-face wrapping and eye opening on the exposed-to-covered rider.',limits='Not the facial likeness, fabric colour or an engineering diagram of the tucked corner.')]
        if (OUT/f'{slug}-c{cycle}-ear-terminal-run.json').is_file():
            from covered_proof import tuck_plate, fabric_plate
            views['ear']=bind(tuck_plate(folder,image_for,native_proof))
            views['material']=bind(fabric_plate(folder,image_for,native_proof))
            if cycle>=96:
                from covered_proof import complete_fit_plates
                worn,inside=complete_fit_plates(folder,image_for,native_proof)
                views['portrait']=bind(worn)
                views['ear']=bind(inside)
                if 'retaining_fold' in native_proof:
                    from covered_proof import seated_fit_plate,wearing_and_construction
                    views['portrait']=bind(wearing_and_construction(folder,image_for,native_proof))
                    views['ear']=bind(seated_fit_plate(folder,image_for,native_proof))
            if (OUT/f'{slug}-c{cycle}-profile-run.json').is_file():
                views['close']=sheet('groom-and-face-cover',[('reveal','Released | reveal light'),('profile','Released | true profile'),('face-frontal','Covered | front'),('covered','Covered | three-quarter')],2,460)
                if cycle>=96:
                    from groom_comparison import compare
                    views['close']=bind(compare(folder,image_for,G/'actor-turnaround.png',covered=True))
                if (OUT/f'{slug}-c{cycle}-profile-components-run.json').is_file():
                    views['close']=sheet('cheeks-and-profile',[('reveal','Released | full portrait'),('face-frontal','Covered | front and eye opening'),('covered','Covered | left cheek'),('covered-opposite','Covered | right cheek'),('profile','Released | left crown, jaw and collar'),('profile-components','Same profile | green hair, tan skin, blue cloth, grey form')],2,470)
            references.append(dict(id='native-groom-baseline',image=upstream_groom_profile(),
                role='The exposed profile before wardrobe fitting. Judge the original painted likeness together with the Director’s later request to reduce busy, outward-projecting facial hair. Check the moustache roots, beard breadth, waves and chin in the filmed views.',
                limits='A control for comparing the exposed groom. It cannot verify the wardrobe fit or excuse any visible defect.'))
    if unit['name']=='shoulder' and 'pinna_fit' in native_proof:
        references[2]=dict(id='pinna-form',image=bind(D5/'actor-ear-reference.png'),role='Crop of the actor’s original approved oblique face-fit input. Use its ear anatomy, concha and folds when inspecting the deliberately exposed ear.',limits='Does not define identity, dye, turban silhouette or the facial groom.')
    if unit['name']=='shoulder' and 'wear_visibility' in native_proof:
        references[3]=dict(id='original-face',image=bind(G/'fit-oblique.png'),
            role='This oblique study was the reference for fitting the face. Use it to check anatomical landmarks and believable form. The paired pre-fitting and wearing renders in the same camera show whether the costume changes the cleared actor.',
            limits='The approved illustrated portrait governs identity. Differences in photographic lighting and skin grain are expected. A distorted feature, lost facial landmark or visible defect in the dressed head still blocks the fit.')
    if unit['name']=='beard':
        references=[references[0],references[1],references[3]]
        if 'attachment' in views:
            references.append(dict(id='actor-ear',image=bind(D5/'actor-ear-reference.png'),role='Direct crop of the approved facial-fit reference showing the helix, inner folds and lobe.',limits='Establishes local ear anatomy. Does not prescribe beard density.'))
        if (OUT/f'{slug}-c{cycle}-source-oblique-worn-run.json').is_file():
            from inspection_plate import ear_camera_comparison
            views['attachment']=bind(ear_camera_comparison(folder,image_for,G/'fit-oblique.png',groom=True))
    if unit['name']=='beard' and ('registered_nasal_tissue' in native_proof or 'original_face_control' in native_proof):
        from actor_interfaces import lip_and_tip
        views['junction']=bind(lip_and_tip(folder,image_for,G/'fit-oblique.png'))
        if (OUT/f'{slug}-c{cycle}-nasal-clay-run.json').is_file():
            from actor_interfaces import exposed_actor
            views['portrait']=bind(exposed_actor(folder,image_for,G/'fit-oblique.png'))
        if (OUT/f'{slug}-c{cycle}-source-front-worn-run.json').is_file():
            from paired_nose_studies import paired
            views['junction']=bind(paired(folder,image_for('source-front-bare'),image_for('source-oblique-bare'),image_for,
                                         show_layers='original_face_control' not in native_proof))
    if unit['name']=='shoulder' and (OUT/f'{slug}-c{cycle}-sideburn-under-wrap-run.json').is_file() and 'left_temple_course' in native_proof.get('temple_hem',{}):
        from actor_interfaces import shoulder
        with closing(c.connect()) as con:
            _,_,chain=ordered_units555.chain(ROOT,con,c.state(TASK))
        groom=next(row for row in chain if row['unit']=='beard')
        assert groom['native']['sha256']==native_proof['cleared_beard']
        runs=[load(path) for path in OUT.glob(f'*-c{groom["cycle"]}-source-oblique-worn-run.json')]
        baseline,=[row for row in runs if row['parent']==groom['native'] and row['status']=='RETURNED']
        face_original=G/'fit-oblique.png'
        one,two,three=shoulder(folder,image_for,face_original,baseline['artifacts']['frame']['path'])
        views['portrait'],views['rear']=bind(one),bind(two)
        views['exposed']=bind(three)
        if (OUT/f'{slug}-c{cycle}-source-front-worn-run.json').is_file():
            from paired_nose_studies import paired
            from actor_interfaces import BG,card,read
            comparisons=paired(folder,image_for('source-front-worn'),image_for('source-oblique-worn'),image_for,
                               prior_oblique=baseline['artifacts']['frame']['path'])
            proof=Image.new('RGB',(1380,2225),BG);proof.paste(read(comparisons),(0,0))
            for j,(path,label,region) in enumerate((
                (image_for('source-oblique-sideburn'),'Actual ear | crown removed',(445,198,677,430)),
                (image_for('source-oblique-worn'),'Same camera | costume on',(445,198,677,430)),
                (image_for('low-frontal-worn'),'Low wearing camera | nostrils and lip',(271,280,449,458)))):
                card(proof,read(path),460*j,1785,398,label,region)
            proof.save(folder/'face-and-ear-in-both-cameras.jpg',quality=96)
            views['exposed']=bind(folder/'face-and-ear-in-both-cameras.jpg')
    if 'reference_beard' in native_proof:
        # Couple the painted authority to the closest native sightline. Keep the
        # previous version out of the critic's first read.
        guide=Image.open(MASTER).convert('RGB')
        w,h=guide.size
        source=folder/'approved-portrait-crop.png'
        guide.crop((round(.16*w),round(.064*h),round(.84*w),round(.55*h))).save(source)
        plate=folder/'portrait-in-reference-angle.jpg'
        board(plate,[(source,'Approved painted portrait'),(image_for('left'),'Native three-quarter view'),
                     (image_for('front'),'Straight frontal'),(image_for('right'),'Opposite three-quarter')],2,480)
        views['portrait']=bind(plate)
        references[0]={**references[0],'role':'The painted actor governs the facial hair. Inspect whether the jaw carries natural, dark interlocking waves and an uneven, tapered perimeter. Check if lower corners feel blocky, interior curls repeat, the edge forms a shelf, or isolated spikes make the beard busy. Preserve cheek roots, moustache continuity and the visible chin.'}
        if {'lofted_locks','reference_volume'} & native_proof['reference_beard'].keys():
            # Retain the ear control and its open finding. Compare the hair at
            # equivalent magnification in both original studies and this render.
            study=Image.open(G/'actor-turnaround.png').convert('RGB')
            w,h=study.size
            study.crop((round(w*.048),round(h*.50),round(w*.213),round(h*.968))).save(folder/'frontal-hair-reference.png')
            with Image.open(image_for('front')) as im:
                im.crop((215,391,547,718)).save(folder/'frontal-hair-native.png')
            with Image.open(image_for('left')) as im:
                im.crop((266,346,622,705)).save(folder/'oblique-hair-native.png')
            board(folder/'frontal-growth.jpg',[(folder/'frontal-hair-reference.png','Front study | lower face'),
                  (folder/'frontal-hair-native.png','Native | same region'),
                  (source,'Painted oblique portrait'),(folder/'oblique-hair-native.png','Native oblique | jaw and cheek')],2,420)
            views['junction']=bind(folder/'frontal-growth.jpg')
            references[-1]={**references[-1],'limits':'Earlier independent review already flagged the exposed ear as a separate open whole-head issue. Preserve this finding. For the beard, evaluate the hair-to-skin junction in the actual worn and inspection images. Report any additional defect in its anatomical region.'}
    if native_proof.get('reference_beard',{}).get('near_cheek560'):
        references[1]={**references[1],'role':references[1]['role']+
            ' Assess the sideburn-to-cheek slope in the true profile and oblique. Does skin show between the first short hairs? Do these blend into the longer coat? Look for a shelf, flat patch or collision under the turban. Report the local result separately from moustache shape and internal beard locks.'}
    if native_proof.get('reference_beard',{}).get('neighbors562'):
        crop=Path('results/sikh562-groom')/f'local-{cycle}.jpg'
        with Image.open(views['profile']['path']) as whole, Image.open(crop) as detail:
            plate=Image.new('RGB',(max(whole.width,detail.width),whole.height+detail.height),'#202831')
            plate.paste(whole,(0,0));plate.paste(detail,(0,whole.height))
            combined=folder/'profile-and-neighbors.jpg';plate.save(combined,quality=96)
        views['profile']=bind(combined)
        references[1]={**references[1],'role':references[1]['role']+
            ' Evaluate the continuous near-cheek region in the bottom row of the profile plate. Give a specific LOCAL PASS or FAIL on natural short-to-long growth and overlapping distinct groups with visible strand ends at both the side and near three-quarter views. Does skin show between short roots, is there a stripe or a pasted area? Judge the whole beard separately in the other plates, including its moustache and lower outline. An unrelated open finding must not decide the local verdict.'}
    if native_proof.get('reference_beard',{}).get('mouth_window562'):
        detail=Path('results/sikh562-groom')/f'mouth-local-{cycle}.jpg'
        if cycle>=190:detail=Path('results/sikh562-groom')/f'mouth-critic-{cycle}.jpg'
        with Image.open(views['junction']['path']) as whole, Image.open(detail) as close:
            plate=Image.new('RGB',(max(whole.width,close.width),whole.height+close.height),'#202831')
            plate.paste(whole,(0,0));plate.paste(close,(0,whole.height))
            path=folder/'mouth-and-growth.jpg'
            plate.save(path,quality=96)
        views['junction']=bind(path)
        references[0]={**references[0],'role':references[0]['role']+
            ' Give a separate localized verdict for the latest mouth at right against the registered frontal study at left in the junction plate. Can you read both upper and lower lip, the central cleft and corners between naturally seated moustache wings? Check the other angles and the entire beard separately.'}
        if cycle>=199:
            references[0]['role']=references[0]['role'].replace('latest mouth at right','worn candidate in the MIDDLE column of the bottom plate')+' The right-hand column labeled moustache hidden is only an anatomical control. Judge the worn native middle column, front and obliques.'
    if native_proof.get('reference_beard',{}).get('fringe562'):
        references[0]={**references[0],'role':references[0]['role']+
            ' Give an explicit beard-only verdict including chin continuity, depth of interlocking groups and the free silhouette. Compare the native frontal, both obliques, and true profile against the source plates. Identify the view and anatomical landmark of any visibly blocking defect. Distinguish a structural defect from normal differences in hair density, lighting or expression. Preserve prior whole-head findings separately.'}
    if native_proof.get('reference_beard',{}).get('jaw_lock561'):
        detail=Path('results/sikh561-jaw-lock')/f'critic-detail-{cycle}.jpg'
        with Image.open(views['profile']['path']) as whole, Image.open(detail) as close:
            plate=Image.new('RGB',(max(whole.width,close.width),whole.height+close.height),'#202831')
            plate.paste(whole,(0,0));plate.paste(close,(0,whole.height))
            path=folder/'profile-and-lock.jpg'
            plate.save(path,quality=96)
        views['profile']=bind(path)
        references[1]={**references[1],'role':references[1]['role']+
            ' Specifically inspect the lower panel of profile-and-lock. Can you follow one group from cheek roots to a free overlapping end over the jaw in BOTH the profile and enlarged near oblique? Give an explicit localized verdict with visible evidence. Check for a stripe, isolated tuft, bare groove, or change that vanishes in the second view. Evaluate the whole beard separately.'}
    if native_proof.get('reference_beard',{}).get('chin_depth559'):
        from PIL import ImageDraw
        with Image.open(views['portrait']['path']) as original, Image.open(image_for('reveal')) as reveal:
            plate=Image.new('RGB',(original.width,original.height+158),'#202831')
            plate.paste(original,(0,0))
            plate.paste(reveal.resize((132,132),Image.Resampling.LANCZOS),(8,original.height+14))
            ImageDraw.Draw(plate).text((152,original.height+67),'Warm reveal at approximate entrance scale',fill='white')
        path=folder/'portrait-with-reveal-scale.jpg'
        plate.save(path,quality=96)
        views['portrait']=bind(path)
        references[1]={**references[1],'role':references[1]['role']+
            ' Give a separate visual finding on the visible chin, where the beard changes direction below the lip, and its fall in the true profile. Check the same form in oblique light, the straight frontal width and whether the lower coat splits into comb-like points. Distinguish defects visible in the small reveal from those visible only in closeup. Report the chin result independently of the whole beard verdict.'}
    if native_proof.get('reference_beard',{}).get('portrait_growth_real_fibres'):
        detail=Path('results/sikh562-groom')/f'oblique-{cycle}.jpg'
        with Image.open(views['portrait']['path']) as original, Image.open(detail) as matched:
            plate=Image.new('RGB',(max(original.width,matched.width),original.height+matched.height),'#202831')
            plate.paste(original,(0,0));plate.paste(matched,(0,original.height))
            path=folder/'matched-portrait-and-views.jpg';plate.save(path,quality=96)
        views['portrait']=bind(path)
        references[0]['role']+=' The last pair also registers the original painted portrait and the native near three-quarter using eyes, nose and mouth. Inspect the fall from sideburn to lower jaw, overlap and ends of the hair in this sightline alongside the independent frontal and profile studies.'
    if native_proof.get('reference_beard',{}).get('skin_control559'):
        evidence=Path('results/sikh559-chin')/f'underlying-chin-{cycle}.jpg'
        with Image.open(views['profile']['path']) as original, Image.open(evidence) as cutaway:
            plate=Image.new('RGB',(max(original.width,cutaway.width),original.height+cutaway.height),'#202831')
            plate.paste(original,(0,0))
            plate.paste(cutaway,(0,original.height))
        path=folder/'profile-with-skin-control.jpg'
        plate.save(path,quality=95)
        views['profile']=bind(path)
        references[1]={**references[1],'role':references[1]['role']+
            ' The mint line is the registered underlying skin contour. Base the artistic verdict on the clean, unmarked groom.'}
    if native_proof.get('reference_beard',{}).get('registered_beard_width'):
        overlays=Path('results/sikh558-silhouette')
        for key, extra in [('portrait','painting'), ('junction','overlay')]:
            with Image.open(views[key]['path']) as original, Image.open(overlays/f'{extra}-{cycle}.jpg') as overlay:
                plate=Image.new('RGB',(max(original.width,overlay.width),original.height+overlay.height),'#202832')
                plate.paste(original,(0,0))
                plate.paste(overlay,(0,original.height))
            path=folder/f'{key}-with-{extra}.jpg'
            plate.save(path,quality=95)
            views[key]=bind(path)
        references[0]={**references[0],'role':references[0]['role']+' Separately describe whether the revised width matches the frontal study at cheeks, lower sides and taper. Inspect the clean views as well as the contour overlay. Distinguish a width discrepancy from internal lock pattern or jaw profile.'}
    if native_proof.get('reference_beard',{}).get('opposite_cheek563'):
        views['portrait']=bind(Path('results/sikh563-groom')/f'critic-{cycle}.jpg')
        references[0]['role']+=' The portrait plate shows both actual obliques, front, an enlarged crop of the opposite far side, frontal reference and actual moustache. Give separate explicit verdicts for two director requirements. (1) Is the far silhouette below and beside the far mouth corner in the OPPOSITE three-quarter free of an artificial bulge, projecting card, shelf, notch or isolated side clump? Compare the portrait side. (2) In each moustache wing do the individual visible hairs grow downward and outward from the middle like the reference? A downward outline with internal horizontal strokes, a pasted ribbon and visible skin gaps under the entire wing all fail. Check visible lips, cheek joins, depth and other protected regions. Use the actual pixels, regardless of whether any correction is observable.'
    q=dict(candidate=dict(version=f'{unit["name"]} unit, native {cycle}',artifacts={'native':native,**views}),
        domain=unit['target'],references=references,criteria=[CRIT],views=[dict(id=k,role='intended' if k=='portrait' else 'revealing',cells=[CRIT+':source'],image=b) for k,b in views.items()])
    write_once(folder/'independent-input.json',q)
    controls={k:native_proof[k] for k in ('beard_profiles','shared_attachment_edges','central_length','mid_breadth','released_collisions','shoulder_gap_min','shoulder_gap_p10','cleared_beard','material_edge_ratio','covered_collisions','covered_clearance') if k in native_proof}
    if unit['name']=='beard' and (OUT/f'{slug}-c{cycle}-ear-bare-run.json').is_file():
        controls['bare_left_ear']=bind(image_for('ear-bare'))
        landmark_file=D5/f'{slug}-c{cycle}-helix.json'
        if landmark_file.is_file():
            helix=load(landmark_file)
            assert helix['native']==native and helix['frame']==controls['bare_left_ear']
            controls['upper_helix_landmark']=bind(landmark_file)
    if unit['name']=='cover':
        import numpy as np
        from material_fit import cloth_metric
        from panel_checks import crossings
        before=load(load(OUT/f'{slug}-c{cycle}-dress-run.json')['parent']['path'].replace('scene.blend','patch-evidence.json'))
        poses=native_proof['cloth_controls']
        assert poses['Uncovered']==before['cloth_controls']['Uncovered']
        p,q=[np.asarray(poses[k]).reshape(78,11,3) for k in ('Uncovered','Cover tucked above left ear')]
        metric=cloth_metric(p,q);controls['material_metric']=metric
        assert metric['yarn_ratio'][0]>.992 and metric['yarn_ratio'][1]<1.005
        assert .95<metric['area_ratio']<1.05 and not len(crossings(q)[0])
        assert not any(native_proof['covered_collisions'].values()) and native_proof['central_hair_clearance']>.012
        assert len(native_proof['terminal'])>=4 and native_proof['tuck_depth_min']>.008
        if 'retaining_fold' in native_proof:
            fold=native_proof['retaining_fold']
            guide=before['temple_hem']['guide_check']
            assert [(r['row'],r['col']) for r in fold['samples']]==[(r['row'],r['col']) for r in guide['samples']]
            for measured,fitted in zip(fold['samples'],guide['samples']):
                assert measured['point']==fitted['point']
                for wall in ('inner','outer','inner_with_thickness','outer_with_thickness'):
                    assert abs(measured[wall]-fitted[wall])<1e-5, 'Receiving fold moved between the two native fits'
            assert guide['seam_vertices']==fold['seam_vertices']
            tip=fold['tip'];x,y,z=tip['point']
            assert np.array_equal(q[-1,-1],tip['point'])
            assert tip['inner_with_thickness']<x<tip['outer_with_thickness']
            assert fold['seam_vertices']>=14 and not any(fold['penetration'].values())
            controls['temple_fold']={key:fold[key] for key in ('tip','seam_vertices','penetration')}
        if 'outer_wrap_crossing_rows' in native_proof:
            controls['outer_wrap_crossing_rows']=native_proof['outer_wrap_crossing_rows']
            assert not controls['outer_wrap_crossing_rows']
        if 'groom_readback' in native_proof:
            controls['groom_readback']=native_proof['groom_readback']
            assert controls['groom_readback']['parent']==controls['groom_readback']['covered']
        if (OUT/f'{slug}-c{cycle}-ear-terminal-run.json').exists() and (OUT/f'{slug}-c{cycle}-profile-run.json').exists():
            from covered_proof import terminal_landmark
            with closing(c.connect()) as con:
                _,_,chain=ordered_units555.chain(ROOT,con,c.state(TASK))
            cleared=next(row for row in chain if row['unit']=='beard')
            groom_folder=Path(cleared['report']['path']).parent
            cleared_tech=load(groom_folder/'technical.json')
            assert cleared_tech['native']==cleared['native']
            old_ear=cleared_tech['checks'].get('bare_left_ear') or load(OUT/'earwitness-c92-ear-bare-run.json')['artifacts']['frame']
            patch=(342,274,445,336)
            def pixels(path):
                with Image.open(path) as source_image:return np.asarray(source_image.convert('RGB').crop(patch),float)
            ear_delta=float(np.abs(pixels(old_ear['path'])-pixels(image_for('ear-bare'))).mean())
            assert ear_delta<1.5,'Bare-ear reference camera or anatomical landmark changed'
            landmark=terminal_landmark(image_for,native_proof,cleared_tech['checks'].get('upper_helix_landmark'))
            controls['above_left_helix']=dict(**landmark,reference=old_ear,landmark_mean_difference=ear_delta)
            assert landmark['minimum_gap_px']>=10,'The marked terminal patch must clear the top of the actual ear'
        controls['terminal']=native_proof['terminal'];controls['covered_clearance']=native_proof['central_hair_clearance']
    if unit['name']=='shoulder':
        from panel_checks import crossings
        import numpy as np
        p=np.asarray(native_proof['cloth_controls']['Uncovered']).reshape(78,11,3)
        a,b=crossings(p)
        if 'wear_visibility' in native_proof:
            vis=native_proof['wear_visibility']
            controls['wear_visibility']=vis
            assert native_proof['unchanged_actor_pinna'] and max(vis['bare_visible'].values())>12
            if (OUT/f'{slug}-c{cycle}-pinna-bare-control-run.json').exists():
                from pinna_probe import extent
                samples={k:extent(image_for(k)) for k in ('pinna-bare-control','pinna-worn-worst','pinna-worn-side','pinna-worn-reveal')}
                controls['pinna_camera_ray_test']=samples
                assert samples['pinna-bare-control']['pixels']>=100, 'Native positive control did not expose the intended ear'
                if any(row['pixels'] for key,row in samples.items() if key!='pinna-bare-control'):
                    # There is genuine exposed skin at the low-front angle.
                    # It must be inspected by both reviewers in the ordinary
                    # native camera, with the ID result retained beside it.
                    name='low-frontal-worn';controls['actually_exposed_wearing_view']=bind(image_for(name))
                    assert (folder/'worn-and-ear-controls.jpg').is_file(), 'Direct worn evidence missing'
            else:
                assert max(vis['worn_exposed'].values())==0, 'A camera-ray exposure test is required'
        controls['released_self_crossings']=len(a)
        yarn=np.linalg.norm(np.diff(p,axis=0),axis=2).sum(0)
        controls['released_warp_lengths_native_units']=yarn.tolist()
        controls['width_at_half_length_native_units']=float(np.linalg.norm(np.diff(p[39],axis=0),axis=1).sum())
        if cycle>=60:
            from fabric import lookup
            face=np.asarray(native_proof['facial_surface'])
            angle=np.linspace(np.arctan2(p[0,5,0],-p[0,5,1]),1.55,256)
            lengths=[]
            for z in (-.5,-.3,-.1,.05):
                radius=lookup(face,np.full_like(angle,z),angle)
                path=np.column_stack((radius*np.sin(angle),-radius*np.cos(angle)))
                lengths.append(float(np.linalg.norm(np.diff(path,axis=0),axis=1).sum()))
            controls['face_arc_at_four_heights_native_units']=lengths
            lowest=-3.34+.026*int(np.flatnonzero(face[:,0]>.58)[0])
            bridge=.18
            controls['nose_bridge_to_lowest_beard_height']=bridge-lowest
            assert controls['width_at_half_length_native_units']>np.hypot(bridge-lowest,.42)+.12, 'The panel must unfold beyond the visible beard'
            assert yarn.min()>max(lengths)+.25, 'Insufficient material before the opposite-ear tuck'
        assert controls['shared_attachment_edges']==11 and not any(controls['released_collisions'].values())
        assert not len(a) and controls['mid_breadth']>1.0 and controls['shoulder_gap_min']<.06
    write_once(folder/'technical.json',dict(native=native,checks=controls,same_head_snapshot=load(load(OUT/f'{slug}-c{cycle}-dress-run.json')['artifacts']['snapshot']['path'])['Sikh rider head']['positions'],
                                                  evidence='Verified the file owner on all camera images; shape readback is independent of visual review.'))
    return folder

def execute(folder,state,unit,observation,*,held=False,checks=None):
    q=load(folder/'independent-input.json');prefix='sikh555-'+folder.name;cycle=state['cycle']
    builder=dict(task=TASK,unit=unit['name'],cycle=cycle,candidate=q['candidate'],
                 checks=checks if checks is not None else [dict(criterion=CRIT,cell='source',status='FAIL' if held else 'PASS',observation=observation,mismatches=[])])
    report=folder/'builder-review.json';write_once(report,builder)
    if not held:
        from movie_factory.blind_form_review import require_declared_comparison
        require_declared_comparison(folder,q['candidate']['artifacts']['native'],load,bind)
        ordered_units555.builder(c,TASK,bind(report),prefix+'-builder')
    base=folder/'independent';base.mkdir(exist_ok=True);grant=base/'assignment.json'
    write_once(grant,dict(task=TASK,cycle=cycle,director_request=bind(D5/'director.txt'),authority=bind(D5/'director.txt'),
        native=q['candidate']['artifacts']['native'],scope=q['domain'],calls=1,purpose='production',provider='Existing tool-free ChatGPT-authenticated Sol 6.1 High runtime.'))
    with closing(c.connect()) as con:events=eyes.events(con)
    if not any(e['id']==prefix for e in events):eyes.authorize_calls(c,bind(grant),1,'production',prefix)
    dest=base/'request.json'
    if dest.exists():
        req=load(dest)['request']
        packet=next(e['data']['packet'] for e in events if e['kind']=='request' and e['data']['request']==req)
        if packet['candidate']!=q['candidate']:
            raise ValueError('Frozen independent request belongs to a different native candidate')
    else:
        from movie_factory.blind_form_review import comparison_references
        packet=eyes.packet_from_state(state,q['candidate'],q['domain'],'01a0878c-e7a2-75e0-873c-c31d97f879a1',q['views'],comparison_references(q['references']),set(q['criteria']))
        req=eyes.prepare(c,packet,prefix+'-packet');write_once(dest,dict(request=req))
    prompt,images=eyes.model_input(packet);write_once(base/'input.json',dict(prompt=prompt,images=images))
    raw=base/'raw.json'
    if not raw.exists():eyes.run_frozen(c,prefix,prompt,images,Path(tempfile.mkdtemp(dir='/private/tmp',prefix='rider555-')),ROOT/raw,prefix+'-call',request=req)
    result=load(raw)['result']
    with closing(c.connect()) as con:events=eyes.events(con)
    if not any(e['kind']=='observations' and e['data'].get('request')==req for e in events):
        eyes.observe(c,req,result,prefix+'-call',prefix+'-observation')
    if not any(e['kind']=='technical' and e['data'].get('request')==req for e in events):
        eyes.technical(c,req,[dict(status='PASS',evidence=bind(folder/'technical.json'),observation='Each frozen camera view reopens the same native character. Geometry checks are recorded separately.')],prefix+'-technical')
    receipt=base/'receipt.json'
    if not receipt.exists():write_once(receipt,eyes.seal(c,req,prefix+'-seal'))
    r=load(receipt)
    print(r['visual_verdict'],result.get('outcome_review517'),flush=True)
    if r['visual_verdict']=='PASS' and not held:
        ordered_units555.clear(c,TASK,bind(report),dict(id=r['id'],digest=pk.digest(r)),prefix+'-clear')
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('slug');a.add_argument('cycle',type=int)
    verdict=a.add_mutually_exclusive_group();verdict.add_argument('--builder-observation');verdict.add_argument('--builder-hold');ns=a.parse_args()
    with scope():
        state=c.state(TASK);unit=next(u for u in load(definition)['units'] if u['name']==state['brief']['micro_unit555']['unit'])
        assert state['cycle']==ns.cycle
        d=prepare(ns.slug,ns.cycle,unit,diagnostic_hold=bool(ns.builder_hold))
        if ns.builder_observation:execute(d,state,unit,ns.builder_observation)
        if ns.builder_hold:execute(d,state,unit,ns.builder_hold,held=True)
