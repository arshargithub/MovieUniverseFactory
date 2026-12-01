from produce import *
from boards import make,refs as registered_views,view,board
from review import execute
from PIL import Image
slug=sys.argv[1];cycle=int(sys.argv[2])
folder=make(cycle,slug)
def receipt(name):return load(OUT/f'{slug}-c{cycle}-{name}-run.json')
native=receipt('dress')['artifacts']['native']
evidence={}
for k in ('left','front','right','rear','reveal','covered'):
    rr=receipt(k);assert rr['parent']==native and rr['status']=='RETURNED'
    evidence[k]=rr['artifacts']['frame']
snap=load(receipt('dress')['artifacts']['snapshot']['path'])
baseline=load(load(OUT/'quarters564-c229-dress-run.json')['artifacts']['snapshot']['path'])
changes=[name for name in sorted(set(snap)|set(baseline)) if baseline.get(name)!=snap.get(name)]
assert changes==['dressing'] and [k for k in snap['dressing'] if snap['dressing'][k]!=baseline['dressing'][k]]==['crown'],changes
proof=load(Path(native['path']).parent/'patch-evidence.json')
assert proof['forehead_seam_displacement']==0.
if cycle>=237:
    assert proof['root_seam']==proof['covered_panel_geometry_change']==0 and proof['material_width_error']<2e-6 and proof['centerline_length_error']<3e-6
else:
    assert proof['free_end_displacement']==0.
write(folder/'technical.json',dict(native=native,changed_meshes=changes,fit=proof,source_frames=evidence))
unit=load(crown_plan.new)['units'][0]
refs=[dict(id='original',image=unit['references'][0],role='Governing painted appearance and silhouette. Match the forward crest, leftward descending flank and temporal close fit in its own portrait view. Compare band prominence in relation to adjacent forehead and indigo cloth.',whole_form_authority=True,limits='Original is a three-quarter painting. The unseen side is inferred. Lighting and linework differ.'),dict(id='turnaround',image=unit['references'][1],role='Construction guide for wrap direction, rear and undercloth.',limits='The original portrait governs the outer shape if the studies differ. In the covered view inspect the crown and brow interface. The lower-face drape and groom are separate units.')]
if cycle>=234:
    refs[0]['role']+=' The source cell judges the straight frontal crown silhouette, crossing laps and taper into the temples. The portrait_form and opposite_form cells judge crest shape, descending flank and low rear corner. The brow cell judges undercloth contact and visual contrast.'
    refs[1]['limits']+=' The current physical unit includes the entire secured crown, nape, base of the loose end and brow in both wearing states. Width and styling of the hanging panel below its secured root are tracked in the separate downstream shoulder unit. Record a defect in the crown even if it affects that attachment.'
if cycle>=239:
    refs[0]['whole_form_cells']=[CRIT+':'+cell for cell in ('source','portrait_form','opposite_form')]
    refs[0]['role']+=' Judge overall size and height in the original portrait at registered face scale. The front still must read as a sharp laid-over wrap when viewed head-on.'
    refs[1]['limits']+=' The generated frontal study and original illustration have different crown-to-brow heights. The frontal study governs turn direction and temple contact. For absolute size and summit height use the original. Identify the governing evidence for any shape finding.'
q=dict(domain=unit['target'],candidate=dict(version=f'Native crown C{cycle}',artifacts=dict(native=native)),criteria=[CRIT],views=[],references=refs)
mapping=[('portrait','pair-left.jpg','intended',['portrait_form','brow']),('front','pair-front.jpg','revealing',['source','brow']),('opposite','pair-right.jpg','revealing',['opposite_form','brow']),('wearing','controls.jpg','control',['opposite_form','source']),('full','three-views.jpg','intended',list(cells))]
if cycle>=239:
    mapping=[(k,f,role,covered+['brow'] if k=='wearing' else covered) for k,f,role,covered in mapping]
if cycle>=235:
    from PIL import ImageDraw
    art=registered_views()[1];cur=view(cycle,'left',slug)
    blocks=[]
    detail_height=565 if cycle>=241 else 430
    for title,img in [('Governing portrait',art),('Same native portrait',cur)]:
        result=Image.new('RGB',(455,detail_height),'#262a32')
        result.paste(img.crop((290,70,545,208)).resize((358,194)),(40,0))
        result.paste(img.crop((132,290,354,487)).resize((252,224)),(90,201))
        if cycle>=241:
            result.paste(img.crop((170,341,369,480)).resize((187,131)),(112,430))
        blocks.append((title,result))
    board(folder/'crest-and-nape.jpg',blocks,(0,0,455,detail_height),455)
    mapping.append(('crest_and_nape','crest-and-nape.jpg','revealing',['portrait_form','source']))
if cycle>=236:
    from edge_board import make_trace
    make_trace(folder,cycle,slug)
    mapping=[row for row in mapping if row[0]!='full']
    mapping.append(('registered_contour','portrait-trace.jpg','revealing',['portrait_form']))
    refs[0]['limits']+=' In the registered_contour plate the same orange trace of the painted upper and lower-rear edges is drawn on each image at facial landmark scale. The unmarked pair is the authority; use both the visible outline and the actual surface.'
for k,f,role,covered in mapping:
    image=bind(folder/f);q['candidate']['artifacts'][k]=image
    q['views'].append(dict(id=k,image=image,role=role,cells=[CRIT+':'+key for key in covered]))
write(folder/'independent-input.json',q)
if len(sys.argv)>3:
    notes=load(Path(sys.argv[3]))
    assert set(notes)==set(cells)
    checks=[dict(criterion=CRIT,cell=k,status='PASS',observation=val,mismatches=[]) for k,val in notes.items()]
    with scope():execute(folder,c.state(TASK),unit,'See individual view findings.',checks=checks)
