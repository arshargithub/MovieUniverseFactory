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
