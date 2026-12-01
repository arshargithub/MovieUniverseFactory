"""Present matched, unretouched camera crops and source-bound checks."""
from run import *
from PIL import Image,ImageDraw,ImageFont
sys.path.insert(0,'results/sikh558-silhouette')
from overlay import warp,M,B,REF

def board(path,tiles,width=420):
    bg=Image.new('RGB',(width*len(tiles),width+35),'#23282d')
    draw=ImageDraw.Draw(bg)
    font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',18)
    for idx,(name,im) in enumerate(tiles):
        im=im.copy()
        im.thumbnail((width,width),Image.Resampling.LANCZOS)
        x=idx*width
        draw.text((x+10,8),name,font=font,fill='white')
        bg.paste(im,(x+(width-im.width)//2,35))
    bg.save(path,quality=96)

def build(slug,n):
    folder=here/f'{slug}-{n}-review';folder.mkdir(exist_ok=True)
    def receipt(key):return load(OUT/f'{slug}-c{n}-{key}-run.json')
    native=receipt('dress')['artifacts']['native']
    frames={}
    names=('front','left','right','rear') if slug=='seat564' else ('front','left','right','rear','covered','reveal')
    for name in names:
        rec=receipt(name)
        assert rec['status']=='RETURNED' and rec['parent']==native
        frames[name]=Image.open(rec['artifacts']['frame']['path']).convert('RGB')
    old=Image.open('results/sikh563-groom/front-222.png').convert('RGB')
    ref=warp(REF,M,B)
    crop=(150,0,615,335)
    board(folder/'comparison.jpg',[('Original frontal study',ref.crop(crop)),('C222',old.crop(crop)),(f'C{n}',frames['front'].crop(crop))],430)
    board(folder/'angles.jpg',[(label,frames[k]) for k,label in [('left','Portrait'),('front','Frontal'),('right','Opposite')]])
    frames['rear'].save(folder/'rear.png')
    if 'covered' in frames:board(folder/'wearing.jpg',[(name,frames[name]) for name in ('covered','reveal','rear')])
    frames['front'].save(folder/'front.png')
    refs=load(new)['units'][0]['references']
    q=dict(domain=target,candidate=dict(version=f'Crown C{n}',artifacts={'native':native}),criteria=[CRIT],views=[],references=[
        dict(id='original',image=refs[0],role='Governing portrait for the identity and folded indigo crown.',limits='Painted three-quarter angle.'),
        dict(id='turnaround',image=refs[1],role='Inspect the frontal upper-right courses, footprint and ochre band. Use the reverse for continuity.',limits='Construction study. Compare structure and shadow rather than exact lighting.')])
    for key,filename,role in [('front','front.png','intended'),('angles','angles.jpg','revealing'),('rear','rear.png','revealing')]:
        if key=='rear' and 'covered' in frames:filename='wearing.jpg'
        item=bind(folder/filename)
        q['views'].append(dict(id=key,image=item,role=role,cells=[CRIT+':source']))
        q['candidate']['artifacts'][key]=item
    region=(390,42,588,252)
    board(folder/'upper-right.jpg',[('Frontal study',ref.crop(region)),('Same native frontal',frames['front'].crop(region))],240)
    detail=bind(folder/'upper-right.jpg')
    q['views'].append(dict(id='upper_right',image=detail,role='revealing',cells=[CRIT+':source']))
    q['candidate']['artifacts']['upper_right']=detail
    write(folder/'independent-input.json',q)
    proof=load(Path(native['path']).parent/'patch-evidence.json')
    snapshot=load(receipt('dress')['artifacts']['snapshot']['path'])
    source=load(OUT/'liplocks563-c222-dress-run.json')
    original_snapshot=load(source['artifacts']['snapshot']['path'])
    assert snapshot['Sikh rider head']==original_snapshot['Sikh rider head']
    from seam import measure
    if slug=='seat564':
        seam=measure(Path(parent['path']),Path(native['path']))
        assert not proof['free_end_moved'] and seam['maximum_root_change'] < .004
    elif slug in ('winding564','cotton564','quarters564'):
        seam=dict(maximum_root_change=proof['forehead_seam_displacement'],distal_end_delta=proof['free_end_displacement'])
        assert not any(seam.values())
    else:
        seam=dict(peak_root_row_difference=proof['root_first_row_distortion'],distal_end_delta=proof['terminal_delta'])
        assert seam['peak_root_row_difference']<.002 and seam['distal_end_delta']==0
    write(folder/'technical.json',dict(native=native,fit=proof,seam_readback=seam,head_equal=True,source_frames={v:receipt(v)['artifacts']['frame'] for v in frames}))
    return folder
if __name__=='__main__':
    with scope():
        folder=build(sys.argv[1],int(sys.argv[2]))
        if len(sys.argv)>3:
            from review import execute
            execute(folder,c.state(TASK),load(new)['units'][0],sys.argv[3])
