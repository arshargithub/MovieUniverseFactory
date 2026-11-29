"""Registered camera details and physical sections for the two wearing states."""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import json
import numpy as np

BG = '#18212b'
INK = '#e5e9ea'


def terminal_landmark(frame, native,observed=None):
    """Screen-space control for the actual gold corner, registered to the bare ear."""
    # The upper helix first becomes visible around y=292 in the bare 768px
    # native control. Take the higher (more conservative) edge of that contour.
    matrix=lambda k:np.array(json.loads((Path(frame(k)).parent/'frames.json').read_text())['frames'][0]['camera_matrix'])
    m=matrix('ear-bare')
    if not np.array_equal(m,matrix('ear-terminal')):
        raise ValueError('Ear and terminal landmark cameras differ')
    panel=np.array(native['cloth_controls']['Cover tucked above left ear']).reshape(78,11,3)
    vertices=panel[74:78,8:11].reshape(-1,3)
    camera_space=(vertices-m[:3,3])@m[:3,:3]
    ys=384-768*camera_space[:,1]/(2.1*1.15)
    top=290
    if observed:
        import hashlib
        raw=Path(observed['path']).read_bytes()
        if hashlib.sha256(raw).hexdigest()!=observed['sha256']:
            raise ValueError('Changed ear landmark')
        top=json.loads(raw)['upper_rim_y']
    return dict(bare_helix_top_px=top,corner_lowest_px=float(ys.max()),minimum_gap_px=top-float(ys.max()))


def text(draw, xy, s, size=19, colour=INK):
    font = ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', size)
    draw.text(xy, s, font=font, fill=colour)


def photo(canvas, frame, key, xy, wh, caption, region=None):
    pic = Image.open(frame(key)).convert('RGB')
    if region:
        pic=pic.crop(region)
    pic.thumbnail((wh,wh),Image.Resampling.LANCZOS)
    canvas.paste(pic, xy)
    text(ImageDraw.Draw(canvas), (xy[0]+6,xy[1]+wh+5),caption)


def tuck_plate(folder, frame, native):
    im = Image.new('RGB',(1140,835),BG)
    for i,(key,caption) in enumerate([
        ('ear-bare','Left ear | cloth removed'),('ear-terminal','Same ear | terminal corner only'),
        ('ear-covered','Wearing | complete turban'),('ear-cutaway','Outer crown opened | terminal in gold')]):
        photo(im,frame,key,((i%2)*365,(i//2)*410),360,caption,(205,165,585,545))
    d=ImageDraw.Draw(im)
    text(d,(750,18),'Section through the tucked corner',22)
    text(d,(750,52),'Left side, through the terminal vertex',17)
    section=native['section']
    colours={'head':'#efa987','crown':'#91a6e2','panel':'#55ccb8'}
    xs=[r[k] for r in section for k in colours if r[k] is not None]
    xlo,xhi=min(xs)-.03,max(xs)+.03
    def xy(x,z): return 770+(x-xlo)/(xhi-xlo)*336, 728-(z+.64)/1.42*570
    for j,(key,c) in enumerate(colours.items()):
        text(d,(755+j*117,92),{'head':'Skin','crown':'Crown','panel':'Free end'}[key],18,c)
        if key=='panel':
            # Intersect the native quads with the actual cut plane. A coarse
            # ray stack can miss a short terminal fold or the tip itself.
            p=np.array(native['cloth_controls']['Cover tucked above left ear']).reshape(78,11,3)
            y=native['plane_y']
            quads=np.stack((p[:-1,:-1],p[1:,:-1],p[1:,1:],p[:-1,1:]),axis=2).reshape(-1,4,3)
            for tri in np.concatenate((quads[:,[0,1,2]],quads[:,[0,2,3]])):
                pts=[]
                for u,v in zip(tri,np.roll(tri,-1,axis=0)):
                    if abs(u[1]-y)<1e-8:pts.append(u)
                    if (u[1]-y)*(v[1]-y)<0:pts.append(u+(y-u[1])/(v[1]-u[1])*(v-u))
                if len(pts)==2 and all(xlo<=a[0]<=xhi and -.64<=a[2]<=.78 for a in pts):
                    d.line([xy(a[0],a[2]) for a in pts],fill=c,width=3)
            continue
        prev=None
        for r in section:
            pt=None if r[key] is None else xy(r[key],r['z'])
            if pt and prev:d.line([prev,pt],fill=c,width=3)
            prev=pt
    x,_,z=native['probe'];px,py=xy(x,z)
    d.ellipse((px-7,py-7,px+7,py+7),fill='#ffc54d',outline='black',width=2)
    text(d,(750,748),'Gold dot = actual terminal vertex',17,'#ffc54d')
    text(d,(750,777),'Outward from skin to the right',17)
    path=folder/'registered-ear-section.jpg';im.save(path,quality=95)
    return path


def fabric_plate(folder, frame, native):
    im=Image.new('RGB',(1200,815),BG)
    for i,(key,caption) in enumerate([('released-tail','Original panel | released'),('covered-tail','Same marked threads | tucked'),('cotton-macro','Surface of the covered cheek | enlarged')]):
        photo(im,frame,key,(400*i,0),394,caption)
    d=ImageDraw.Draw(im)
    a,b=[np.array(native['cloth_controls'][k]).reshape(78,11,3) for k in ('Uncovered','Cover tucked above left ear')]
    for panel,base,legend in ((a,20,'Released material | threads laid flat'),(b,615,'Covered material | threads laid flat')):
        text(d,(base,451),legend,21)
        longitudinal = np.linalg.norm(np.diff(panel,axis=0),axis=2)
        transverse = np.linalg.norm(np.diff(panel,axis=1),axis=2)
        x=np.vstack((np.zeros((1,11)),np.cumsum(longitudinal,axis=0)))
        y=np.column_stack((np.zeros(78),np.cumsum(transverse,axis=1)))
        def point(i,j):return base+16+94*x[i,j],505+94*y[i,j]
        for j in range(11):
            d.line([point(i,j) for i in range(78)],fill='#a6bfdf',width=2)
        for i in range(0,78,3):
            d.line([point(i,j) for j in range(11)],fill='#7591b1',width=2)
    text(d,(20,752),'Each drawing places the same sewn threads along two flat axes, following the actual cloth surface.',18)
    text(d,(20,781),'Both drawings use the same scale. The photographs above show how the panel folds on the rider.',18)
    path=folder/'same-material-and-yarns.jpg';im.save(path,quality=95)
    return path


def complete_fit_plates(folder,frame,native):
    """Show the compared wearing states, concealed endpoint and yarns together."""
    results=[]
    for name,keys in [('worn-fit',('shoulder-released','face-frontal','ear-covered')),
                      ('inside-fit',('released-tail','covered-tail','ear-cutaway'))]:
        canvas=Image.new('RGB',(1260,1160),BG)
        captions=dict(zip(('shoulder-released','face-frontal','ear-covered','released-tail','covered-tail','ear-cutaway'),
                          ('Released over right shoulder','Drawn across the face','Left temple as worn','Released cloth marked','Covered cloth marked','Outer fold opened')))
        if name=='inside-fit':
            try:frame('continuous-tuck')
            except FileNotFoundError:pass
            else:
                keys=('covered-tail','continuous-tuck','ear-cutaway')
                captions['continuous-tuck']='Crown open | actual edge to gold corner'
        for i,key in enumerate(keys):
            photo(canvas,frame,key,(i*420,0),409,captions[key])
        for i,(key,caption) in enumerate([('ear-bare','Bare left ear'),('ear-terminal','Same camera with corner isolated')]):
            photo(canvas,frame,key,(i*318,467),300,caption,(232,155,552,475))
        section=Image.open(folder/'registered-ear-section.jpg').crop((746,0,1140,810))
        section.thumbnail((315,655),Image.Resampling.LANCZOS)
        canvas.paste(section,(916,466))
        if 'tucked_edge_trace' in native:
            trace=native['tucked_edge_trace']
            sub=[r for r in trace if r['row']>=62]
            values=[r[k] for r in sub for k in ('skin','radius','crown') if r[k] is not None]
            lo=min(values)-.02;hi=max(values)+.02
            left,right=934,1238;bottom,top=948,632
            d=ImageDraw.Draw(canvas);d.rectangle((915,455,1259,1158),fill=BG)
            text(d,(925,466),'Along the actual outer selvage',20)
            text(d,(925,507),'Left to right: cheek to tucked tip',17)
            text(d,(925,540),'Higher: farther from the skull',17)
            for j,(key,label,col) in enumerate([('skin','Skin','#efa987'),('radius','Cloth','#55ccb8'),('crown','Crown','#91a6e2')]):
                text(d,(925+100*j,579),label,18,col)
                prev=None
                for r in sub:
                    x=left+(right-left)*(r['distance']-sub[0]['distance'])/(sub[-1]['distance']-sub[0]['distance'])
                    val=r[key];pt=None if val is None else (x,bottom-(bottom-top)*(val-lo)/(hi-lo))
                    if prev and pt:d.line([prev,pt],fill=col,width=4)
                    prev=pt
                if key=='radius':
                    d.ellipse((pt[0]-5,pt[1]-5,pt[0]+5,pt[1]+5),fill='#ffc54d')
            text(d,(924,976),'All three traces follow the same',17)
            text(d,(924,1000),'path around the temple.',17)
            text(d,(924,1040),'Gold marks the end of the cloth.',17,'#ffc54d')
        weave=Image.open(frame('cotton-macro')).convert('RGB')
        weave.thumbnail((253,253),Image.Resampling.LANCZOS)
        canvas.paste(weave,(649,483))
        text(ImageDraw.Draw(canvas),(647,768),'Weave on covered cheek',18)
        traces=Image.open(folder/'same-material-and-yarns.jpg').crop((0,438,1200,815))
        traces.thumbnail((895,302),Image.Resampling.LANCZOS)
        canvas.paste(traces,(0,844))
        path=folder/(name+'.jpg');canvas.save(path,quality=95);results.append(path)
    return results
