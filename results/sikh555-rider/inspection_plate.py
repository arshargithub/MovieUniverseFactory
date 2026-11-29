"""A registered cutaway of just the ear, preserving the entire dressed silhouette."""
from PIL import Image,ImageDraw,ImageFont

def shoulder(folder,image_for,board,mesh_window=False):
    source=Image.open(image_for('full-ear-drape')).convert('RGB')
    underlying=Image.open(image_for('full-ear-inspection')).convert('RGB')
    assert source.size==underlying.size==(768,768)
    window=(311,198,445,357)
    alpha=Image.new('L',source.size)
    ImageDraw.Draw(alpha).ellipse(window,fill=255)
    registered=Image.composite(underlying,source,alpha)
    ImageDraw.Draw(registered).ellipse(window,outline=(175,185,195),width=1)
    if mesh_window:
        registered=underlying
    registered.save(folder/'registered-origin.png')
    board(folder/'worn-and-origin.jpg',[(image_for('shoulder-released'),'Worn on the right shoulder'),(folder/'registered-origin.png','Actual shared fabric marked in warm thread' if mesh_window else 'Same garment, ear inspection window')],2,595)
    # Show the entire garment and keep the junction visible at inspection scale.
    # Camera transform and framing are identical on both sides of the aperture.
    full=registered.resize((530,530),Image.Resampling.LANCZOS)
    close=Image.open(image_for('root-cutaway')).convert('RGB').crop((172,94,573,536)).resize((480,530),Image.Resampling.LANCZOS)
    canvas=Image.new('RGB',(1010,568),(31,37,45));canvas.paste(full,(0,0));canvas.paste(close,(530,0))
    d=ImageDraw.Draw(canvas);font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',17)
    d.text((8,540),'Worn geometry with seam trace' if mesh_window else 'Whole fall with registered inspection window',fill='white',font=font)
    d.text((539,540),'Mesh on both sides of the selvage' if mesh_window else 'Same exit and ear viewed in close-up',fill='white',font=font)
    canvas.save(folder/'revealing-origin.jpg',quality=94)


def matched_profiles(folder,frame,bind):
    ordinary=frame('full-ear-drape');aperture=frame('full-ear-inspection')
    def panels(key,cards,w,box=None):
        write=folder/(key+'.jpg')
        if not write.exists():
            thumbs=[]
            for path,title,region in cards:
                im=Image.open(path).convert('RGB')
                thumb=(im.crop(region) if region else im).resize((w,w),Image.Resampling.LANCZOS)
                thumbs.append((thumb,title))
            canvas=Image.new('RGB',(len(cards)*w,w+42),(31,37,45))
            d=ImageDraw.Draw(canvas);font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',16)
            for k,(pic,label) in enumerate(thumbs):
                canvas.paste(pic,(k*w,0));d.text((k*w+5,w+10),label,font=font,fill='white')
            canvas.save(write,quality=96)
        return bind(write)
    wide=panels('wear-and-inspect',[(frame('shoulder-released'),'Wearing | three-quarter',None),(ordinary,'Wearing | right profile',None),(aperture,'Inspection opening | same right profile',None)],465)
    xy=(236,154,538,456)
    detail=panels('profile-pair',[(ordinary,'Unaltered right profile',xy),(aperture,'Inspection opening at identical pixels',xy),(frame('root-cutaway'),'Close inspection of interior construction',(165,88,636,559))],430)
    rear=panels('back-and-shared-edge',[(frame('shoulder-rear'),'Wearing | rear shoulder',None),(frame('rear'),'Wearing | rear crown',None),(aperture,'Inspection | rear exit and full fall',None)],465)
    return wide,detail,rear


def layer_comparison(folder,frame):
    """Inspect both temple margins with one native camera, pose, scale and light."""
    cols=3;size=474;crop=(180,240,595,528)
    cards=[('low-frontal-worn','As worn'),('temple-without-cotton','Same pose | cotton removed'),
           ('temple-without-groom','Same pose | hair removed'),('pinna-worn-worst','As worn | ear-region tracer'),
           ('pinna-bare-control','Bare | same ear-region tracer'),('reveal','As worn | ordinary reveal angle')]
    image=Image.new('RGB',(cols*size,2*(size+35)+38),'#20252d');draw=ImageDraw.Draw(image)
    font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',17)
    for i,(name,caption) in enumerate(cards):
        elem=Image.open(frame(name)).convert('RGB')
        if name!='reveal':
            elem=elem.crop(crop)
            elem=elem.resize((size,round(elem.height*size/elem.width)),Image.Resampling.LANCZOS)
        else:elem.thumbnail((size,size),Image.Resampling.LANCZOS)
        ox=(i%cols)*size;oy=(i//cols)*(size+35)
        image.paste(elem,(ox,oy+(size-elem.height)//2))
        draw.text((ox+7,oy+size+5),caption,font=font,fill='white')
    draw.text((8,2*(size+35)+7),'Pink marks the sampled ear skin. The clothed and bare cameras use the same marker and projection.',font=font,fill='white')
    f=folder/'temple-and-cheek-layers.jpg';image.save(f,quality=96);return f


def ear_camera_comparison(folder, frame, source, groom=False):
    """Compare the original fit and the lower wearing angle without mixing projections."""
    first=[(source,'Facial study | original camera'),(frame('source-oblique-bare'),'Fitted head | original camera'),(frame('source-oblique-worn'),'Turban worn | original camera')]
    if groom:
        second=[(frame('sideburn-under-wrap'),'Right ear and sideburn | wrap removed'),(frame('sideburn-worn'),'Same side with turban'),(frame('low-frontal-worn'),'Reveal from below')]
    else:
        second=[(frame('temple-without-cotton'),'Cotton removed | low camera'),(frame('low-frontal-worn'),'Turban worn | low camera'),(frame('pinna-worn-worst'),'Ear skin marked | same low camera')]
    from pathlib import Path
    import json
    try: under_path=frame('source-oblique-sideburn')
    except FileNotFoundError:
        under_path=None
    middle=[]
    if under_path:
        worn_path=frame('source-oblique-worn')
        def matrix(p):
            return json.loads((Path(p).parent/'frames.json').read_text())['frames'][0]['camera_matrix']
        assert matrix(under_path)==matrix(worn_path)==matrix(frame('source-oblique-bare'))
        worn=Image.open(worn_path).convert('RGB')
        under=Image.open(under_path).convert('RGB')
        # Only a local section of the opaque textile is opened. Sideburn,
        # skin, camera, lights and head position come from the same native.
        window=Image.new('L',worn.size)
        ImageDraw.Draw(window).ellipse((483,227,646,450),fill=255)
        opened=Image.composite(under,worn,window)
        ImageDraw.Draw(opened).ellipse((483,227,646,450),outline='#c8b480',width=2)
        zoom=(433,188,684,439)
        middle=[(opened,'Local opening | groom stays in place'),(under.crop(zoom),'Under cotton | helix, lobe and roots'),(worn.crop(zoom),'Identical crop | cotton worn')]
    rows=[first,middle,second] if middle else [first,second]
    width=450; stride=width+44
    canvas=Image.new('RGB',(3*width,len(rows)*stride),'#20252d')
    draw=ImageDraw.Draw(canvas)
    font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',17)
    for y, row in enumerate(rows):
        for x,(path,label) in enumerate(row):
            if isinstance(path,Image.Image): image=path
            else:
                with Image.open(path) as src:image=src.convert('RGB')
            if y==len(rows)-1 and not groom:
                image=image.crop((151,150,644,643))
            image=image.resize((width,width),Image.Resampling.LANCZOS)
            canvas.paste(image,(x*width,y*stride))
            draw.text((x*width+5,y*stride+width+8),label,font=font,fill='white')
    path=folder/'registered-ear-cameras.jpg'
    canvas.save(path,quality=95)
    return path
