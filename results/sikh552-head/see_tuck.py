"""Inspect the retained assembly with a registered window and native depth traces."""
import math,shutil
from PIL import Image,ImageDraw,ImageFont
import numpy as np
from fit import *
from adjudicate import examine


def make_window():
    src=OUT/'jaw-19';dest=OUT/'jaw-19-junction';dest.mkdir(exist_ok=True);new=load(src/'independent-input.json');native=new['candidate']['artifacts']['native'];r=load(Path(native['path']).parent/'patch-evidence.json');points=r['section'];probe=r['probe']
    def im(n):return Image.open(load(OUT/f'jaw-c19-{n}-run.json')['artifacts']['frame']['path']).convert('RGB')
    cover=im('ear-covered');inside=im('ear-cutaway');bare=im('ear-bare');scale=768/(2.1*1.15);a=math.radians(87);tilt=math.atan(.05/3)
    def proj(p):
        x,y,z=p[0]-.83,p[1],p[2]-.1
        return (384+scale*(x*math.cos(a)+y*math.sin(a)),384-scale*(z*math.cos(tilt)-math.sin(tilt)*(x*math.sin(a)-y*math.cos(a))))
    ctr=proj(probe);out=Image.new('RGB',(1200,710),'#20252d');d=ImageDraw.Draw(out);font=lambda sz:ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',sz)
    d.text((19,12),'Left ear · assembled face covering',font=font(27),fill='white')
    cut=cover.copy();aperture=Image.new('L',cover.size);m=ImageDraw.Draw(aperture);m.ellipse((288,200,515,469),fill=255)
    cut.paste(Image.blend(inside,cover,.15),mask=aperture);mark=ImageDraw.Draw(cut);mark.ellipse((288,200,515,469),outline='#e7d9b0',width=2)
    # The section is viewed edge-on by the ear camera. Mark the actual
    # projection of its terminal sample and adjacent rows, without shifting
    # the buckle or postulating any geometry under the cloth.
    xs,ys=ctr;mark.line((xs,ys-40,xs,ys+63),fill='#fcd675',width=2);mark.ellipse((xs-4,ys-4,xs+4,ys+4),fill='#fbd36c')
    box=(179,146,615,582);cut=cut.crop(box).resize((510,510),Image.Resampling.LANCZOS);out.paste(cut,(14,74));d.text((18,601),'Native view with an inspection window',font=font(20),fill='white');d.text((18,633),'Outer folds remain visible around the opening.',font=font(17),fill='#d2d5d8');d.text((18,660),'Gold dot locates the section at the free end.',font=font(17),fill='#d2d5d8')
    d.text((555,20),'Cross-section at the gold mark',font=font(25),fill='white');d.text((555,54),'One plane through the fully dressed native geometry',font=font(18),fill='#cbd0d6')
    inks=dict(skin='#ebad82',cotton='#ffd061',crown='#a9bcff');xmin=.63;zmin=min(v['z'] for v in points);factor=930.;left=558;base=550
    for key,col in inks.items():
        line=[]
        for row in points:
            if row[key] is None:
                if len(line)>1:d.line(line,fill=col,width=6)
                line=[];continue
            line.append((left+(row[key]-xmin)*factor,base-(row['z']-zmin)*factor))
        if len(line)>1:d.line(line,fill=col,width=6)
    for key,targetz,title,xy in [('skin',.36,'Ear and skin',(551,134)),('cotton',.25,'Face-cover end',(680,503)),('crown',.52,'Outer turban fold',(915,92))]:
        row=min((rr for rr in points if rr[key] is not None),key=lambda v:abs(v['z']-targetz));pt=(left+(row[key]-xmin)*factor,base-(row['z']-zmin)*factor);w=d.textlength(title,font=font(19));d.line((xy[0]+w*.55,xy[1]+24,*pt),fill=inks[key],width=2);d.ellipse((pt[0]-4,pt[1]-4,pt[0]+4,pt[1]+4),fill=inks[key]);d.text(xy,title,font=font(19),fill=inks[key]);
    d.text((555,602),'The outer wrap and free end are parts of one cloth mesh.',font=font(18),fill='white');d.text((555,633),'Each trace uses intersections at the same heights and depth.',font=font(17),fill='#d2d5d8');d.text((555,660),'Within this cut, toward the face is to the left.',font=font(17),fill='#d2d5d8');px=dest/'assembled-ear-section.jpg';out.save(px,quality=95)
    # A second perspective on the same numerical evidence: all 44 measured
    # radial triplets across the last four rows, rendered as native 3-D strips.
    # Aligned direct-visibility images remain available on the main view.
    w,h=1050,660;plate=Image.new('RGB',(w,h),'#20252d');draw=ImageDraw.Draw(plate);draw.text((18,13),'Mounted end · four native rows across the full width',font=font(23),fill='white');pts=r['terminal'];arr=np.array([v[k] for v in pts for k in ('head','cloth','crown')]);origin=np.mean(arr,axis=0)
    def screen(q):
        x,y,z=np.array(q)-origin;return (490+1360*(x*.98+y*.44),330-1360*(z+.23*y-.085*x))
    mapping={(v['row'],v['col']):v for v in pts}
    for label,color in [('head',inks['skin']),('cloth',inks['cotton']),('crown',inks['crown'])]:
        for rr in range(73,77):draw.line([screen(mapping[rr,k][label]) for k in range(11)],fill=color,width=3)
        for k in range(11):draw.line([screen(mapping[rr,k][label]) for rr in range(73,77)],fill=color,width=2)
    for n,(word,color) in enumerate([('Ear / scalp',inks['skin']),('Cloth end',inks['cotton']),('Outer turban',inks['crown'])]):
        x=110+n*302;draw.line((x,578,x+37,578),fill=color,width=5);draw.text((x+45,565),word,font=font(21),fill='white')
    draw.text((28,614),'Each grid intersection comes from a single ray through the actual assembled model.',font=font(18),fill='#d2d5d8');py=dest/'terminal-native-patches.jpg';plate.save(py,quality=95)
    # Keep the direct hip-to-portrait sheet; supply the hidden interface at
    # its own resolution in both orthogonal and patch projections.
    old=load(src/'independent/raw.json')['result'];assert old['cells'][0]['status']=='NOT_RUN' and old['outcome_review517']['unlisted_findings'][0]['region']=='ears'
    # The four reference inputs plus four review views are the runtime bound.
    # Place the eye test and portraits on one sheet, freeing an entire view
    # for the assembly section. Original uncombined captures remain bound.
    def grid(imgs):
        pic=Image.new('RGB',(1200,800),'#20252d');dy=0
        for v in imgs:
            v=v.copy();v.thumbnail((1200,400),Image.Resampling.LANCZOS);pic.paste(v,((1200-v.width)//2,dy));dy+=400
        return pic
    orbit=grid([Image.open(src/'neutral-face.jpg'),Image.open(src/'blink-and-gaze.jpg')]);por=dest/'face-with-orbits.jpg';orbit.save(por,quality=95)
    for v in new['views']:
        if v['id']=='neutral':v['image']=bind(por)
        if v['id']=='eyes':v.update(id='assembled_section',image=bind(px))
        if v['id']=='reverse':
            rev=grid([Image.open(src/'reverse.jpg'),plate]);pp=dest/'reverse-and-measured-patches.jpg';rev.save(pp,quality=95);v['image']=bind(pp)
    new['candidate']['artifacts'].update(assembled_section=bind(px),terminal_patches=bind(py),reverse_and_patches=bind(pp),face_with_orbits=bind(por));(dest/'independent-input.json').write_text(json.dumps(new,indent=2)+'\n');shutil.copyfile(src/'technical.json',dest/'technical.json');rec=load(src/'builder-review.json');rec['additional_evidence']='Registered inspection window and magnified sections of the fully assembled left-ear interface. Exact native and existing frames retained.';(dest/'builder-review.json').write_text(json.dumps(rec,indent=2)+'\n');return dest

if __name__=='__main__':
    with scope():examine(make_window(),suffix='-assembled-section')
