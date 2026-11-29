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
    # Each dot is one actual edge read back from the two native shape keys.
    # The left plot shows absolute dimensions; the right expands discrepancies
    # that would be subpixel on a one-to-one plot.
    sets=[]
    for axis,col,label in ((0,'#8bd5e6','Warp'),(1,'#e1ad71','Weft')):
        before=np.linalg.norm(np.diff(a,axis=axis),axis=2).ravel()
        after=np.linalg.norm(np.diff(b,axis=axis),axis=2).ravel()
        sets.append((before,after,col,label))
    extent=np.ceil(10*max(max(x.max(),y.max()) for x,y,*_ in sets))/10
    limit=max(.001,np.ceil(1000*max(abs(y/x-1).max()*100 for x,y,*_ in sets))/1000)
    text(d,(20,443),'Paired yarn lengths in the saved mesh',22)
    text(d,(605,443),'Length change on a magnified scale',22)
    ax0,ax1=86,545
    bx0,bx1=667,1148
    top,bottom=513,701
    for x0,x1 in ((ax0,ax1),(bx0,bx1)):
        d.rectangle((x0,top,x1,bottom),outline='#6e8894',width=1)
        for j in range(5):
            x=x0+(x1-x0)*j/4
            d.line((x,top,x,bottom),fill='#344455')
            text(d,(int(x)-13,bottom+5),f'{extent*j/4:.2f}',15)
        text(d,(x0+72,bottom+32),'Released edge length (native units)',16)
    d.line((ax0,bottom,ax1,top),fill='#c5ccce',width=3)
    text(d,(ax0,482),'Tucked edge length (native units)',17)
    text(d,(bx0,482),'Tucked minus released, % of released length',17)
    for j in (0,1,2):
        y=bottom-(bottom-top)*j/2
        d.line((bx0,y,bx1,y),fill='#46586c')
        text(d,(3,int(y)-8),f'{extent*j/2:.2f}',15)
        text(d,(594,int(y)-8),f'{(j-1)*limit:+.3f}%',15)
    for before,after,col,label in sets:
        for r,t in zip(before,after):
            x=ax0+(ax1-ax0)*r/extent;y=bottom-(bottom-top)*t/extent
            d.ellipse((x-1,y-1,x+1,y+1),fill=col)
            x=bx0+(bx1-bx0)*r/extent;y=(top+bottom)/2-(bottom-top)/2*(t/r-1)*100/limit
            d.ellipse((x-1,y-1,x+1,y+1),fill=col)
    for i,(before,after,col,label) in enumerate(sets):
        largest_change=100*np.max(np.abs(after/before-1))
        text(d,(20+595*i,772),f'{label}  •  {len(before)} paired edges  •  max change {largest_change:.4f}%',18,col)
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

def seated_fit_plate(folder, frame, native):
    """Registered render and section through the two actual lining returns."""
    canvas=Image.new('RGB',(1280,860),BG)
    d=ImageDraw.Draw(canvas)
    for i,(key,title,crop) in enumerate([
        ('ear-covered','Left temple | worn',(210,130,625,545)),
        ('ear-cutaway','Open window | outer return cut back',(210,130,625,545)),
        ('continuous-tuck','Lining removed | cloth path exposed',None)]):
        photo(canvas,frame,key,(8+426*i,4),402,title,crop)
    fold=native['retaining_fold']
    records=fold['section'];point=np.array(fold['tip']['point'])
    panel=np.array(native['cloth_controls']['Cover tucked above left ear']).reshape(78,11,3)
    qs=np.stack((panel[:-1,:-1],panel[1:,:-1],panel[1:,1:],panel[:-1,1:]),axis=2).reshape(-1,4,3)
    x0=68;x1=770;y0=801;y1=506
    lower=.508;upper=.802
    active=[r for r in records if lower<=r['z']<=upper]
    lo=min(r['head'] for r in active if r['head'] is not None)-.012
    hi=max(r['crown'] for r in active if r['crown'] is not None)+.012
    def xy(x,z):return x0+(x1-x0)*(x-lo)/(hi-lo),y0-(z-lower)/(upper-lower)*(y0-y1)
    def trace_line(p,q,c,width):
        # Trim to the anatomical cross-section; distant geometry is irrelevant.
        if all(lo<=v[0]<=hi and lower<=v[1]<=upper for v in (p,q)):
            d.line([xy(*p),xy(*q)],fill=c,width=width)
    text(d,(28,457),'Cross-section at the terminal corner',24)
    d.rectangle((x0,y1,x1,y0),outline='#607582')
    for j in range(4):
        zz=.53+.08*j
        _,yy=xy(lo,zz)
        text(d,(11,int(yy)-10),f'{zz:.2f}',15)
        d.line((x0,yy,x1,yy),fill='#293944')
    palette={'head':'#d09176','Inner':'#c6a1d4','Outer':'#76abf2','crown':'#92969f'}
    for key,colour in palette.items():
        previous=None
        for rec in active:
            pos=None if rec[key] is None else (rec[key],rec['z'])
            if pos is not None and previous is not None:trace_line(previous,pos,colour,4)
            previous=pos
    for triangle in np.concatenate((qs[:,[0,1,2]],qs[:,[0,2,3]])):
        hits=[]
        for u,v in zip(triangle,np.roll(triangle,-1,axis=0)):
            if abs(u[1]-point[1])<1e-8:hits.append(u)
            if (u[1]-point[1])*(v[1]-point[1])<0:
                hits.append(u+(point[1]-u[1])/(v[1]-u[1])*(v-u))
        if len(hits)==2:trace_line(*[(v[0],v[2]) for v in hits],'#52d2b3',3)
    xx,yy=xy(point[0],point[2])
    d.ellipse((xx-6,yy-6,xx+6,yy+6),fill='#ffcc69',outline='black',width=2)
    text(d,(114,818),'Transverse section in native units   •   skin to exterior',17)
    text(d,(814,479),'Layers along this section',23)
    for j,(title,col) in enumerate([('Head surface',palette['head']),('Inner lining return',palette['Inner']),
                                  ('Wrapped face cloth','#52d2b3'),('Outer lining return',palette['Outer']),
                                  ('Outside of turban',palette['crown']),('Actual end corner','#ffcc69')]):
        yy=535+43*j
        d.line((826,yy+9,871,yy+9),fill=col,width=5)
        text(d,(886,yy-4),title,19,col)
    path=folder/'receiving-fold-section.jpg';canvas.save(path,quality=96)
    return path

def wearing_and_construction(folder,frame,native):
    """Keep the intended portrait readable beside a registered strip of interfaces."""
    from actor_interfaces import card,read
    sheet=Image.new('RGB',(1370,1376),BG)
    for i,(key,title) in enumerate((('shoulder-released','Released at the right shoulder'),
                                    ('shoulder-covered','Same length drawn over the face'),
                                    ('face-frontal','Covered from the front'))):
        card(sheet,read(frame(key)),i*455,0,439,title)
    for i,(key,title,crop) in enumerate((('ear-covered','Left temple | worn',(210,115,622,527)),
                                         ('ear-cutaway','Return fold opened | tip in gold',(210,115,622,527)),
                                         ('continuous-tuck','Inside | traced edge and corner',None))):
        card(sheet,read(frame(key)),i*455,484,439,title,crop)
    fabric=Image.open(folder/'same-material-and-yarns.jpg').crop((0,438,1200,815))
    fabric.thumbnail((1020,348),Image.Resampling.LANCZOS)
    sheet.paste(fabric,(0,1016))
    card(sheet,read(frame('reveal')),1030,1020,318,'Released face and beard')
    path=folder/'wearing-and-construction.jpg';sheet.save(path,quality=96)
    return path
