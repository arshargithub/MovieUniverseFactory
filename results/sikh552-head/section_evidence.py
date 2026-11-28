"""Render a true same-plane section through the assembled head and cloth endpoint."""
from PIL import Image, ImageDraw, ImageFont
from fit import *
from ear_evidence import make as ear_plates
import sys


def chart(data):
    W,H=580,578; img=Image.new('RGB',(W,H),'#20252d');draw=ImageDraw.Draw(img)
    title=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',22);label=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',17)
    draw.text((15,14),'Cross-section through the tuck',fill='white',font=title)
    draw.text((15,50),'Same assembled pose · looking from the front',fill='#ced4d9',font=label)
    zmin=min(r['z'] for r in data);zmax=max(r['z'] for r in data)
    valid=[r[k] for r in data for k in ('skin','crown','cotton') if r[k] is not None];xmin=min(valid)-.07;xmax=max(valid)+.03
    scale=min(500/(xmax-xmin),376/(zmax-zmin));left=39;bottom=471
    colors=dict(skin='#dea680',cotton='#fbc85b',crown='#91a6ff')
    for k,col in colors.items():
        points=[]
        for r in data:
            if r[k] is None:
                if len(points)>1:draw.line(points,fill=col,width=5)
                points=[];continue
            points.append((left+(r[k]-xmin)*scale,bottom-(r['z']-zmin)*scale))
        if len(points)>1:draw.line(points,fill=col,width=5)
    for i,(n,c) in enumerate([('Skin / ear',colors['skin']),('Free end',colors['cotton']),('Outer wrap',colors['crown'])]):
        x=20+i*175;draw.line((x,510,x+23,510),fill=c,width=5);draw.text((x+29,499),n,font=label,fill='white')
    draw.text((17,542),'Traces sampled from the three native surfaces',font=label,fill='#ced4d9');return img


def assemble(slug,cycle):
    d=ear_plates(slug,cycle);q=load(d/'independent-input.json');native=q['candidate']['artifacts']['native'];p=Path(native['path']).parent/'patch-evidence.json';samples=load(p)
    shape=chart(samples['section']);shape.save(d/'terminal-section.png')
    def view(n):return Image.open(load(OUT/f'{slug}-c{cycle}-{n}-run.json')['artifacts']['frame']['path']).convert('RGB')
    def sheet(name,items):
        W,H=376,376;im=Image.new('RGB',(3*W,2*(H+34)),'#20252d');draw=ImageDraw.Draw(im);font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',17)
        for i,(pic,caption) in enumerate(items):
            pic=pic.copy();pic.thumbnail((W,H),Image.Resampling.LANCZOS);x=(i%3)*W;y=(i//3)*(H+34);im.paste(pic,(x+(W-pic.width)//2,y+(H-pic.height)//2));draw.text((x+7,y+H+6),caption,font=font,fill='white')
        out=d/(name+'.jpg');im.save(out,quality=95);return bind(out)
    base=[(view('ear-covered'),'Wearer’s left · as dressed'),(view('ear-cutaway'),'Same pose · outer crown hidden'),(shape,'Section through this same pose')]
    wr=sheet('dressed-junction',[(view('reveal'),'Released · three-quarter'),(view('covered'),'Covered · three-quarter'),(view('rear'),'Direct rear')]+base)
    rx=sheet('reverse-junction',[(view('front'),'Front · entire hair silhouette'),(view('high-rear'),'Elevated rear'),(view('profile'),'Profile')]+[(view('ear-bare'),'Same geometry · bare ear'),base[1],base[2]])
    for v in q['views']:
        if v['id']=='covered_reveal':v['image']=wr
        if v['id']=='reverse':v['image']=rx
    q['candidate']['artifacts'].update(dressed_junction=wr,reverse_junction=rx,section_data=bind(p));(d/'independent-input.json').write_text(json.dumps(q,indent=2)+'\n')

if __name__=='__main__':assemble(sys.argv[1],int(sys.argv[2]))
