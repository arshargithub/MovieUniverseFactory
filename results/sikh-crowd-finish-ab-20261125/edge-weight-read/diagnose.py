"""Read only the signed 20-frame camera proof and the original evaluated motion."""
import hashlib,json
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont

root=Path.cwd()
d=Path(__file__).resolve().parent.relative_to(root)
base=d.parent/'two-bank-opening'
def read(p):return json.loads(Path(p).read_text())
def bind(p):
    p=Path(p)
    with p.open('rb') as fp:h=hashlib.file_digest(fp,'sha256').hexdigest()
    return dict(path=str(p),sha256=h)
def check(binding):
    assert bind(binding['path'])==binding
    return Path(binding['path'])
photo={r['sikh']:r for r in read(base/'all-camera-checks.json')}
source=read(d.parent/'quiet-edge/native96/step-run.json')['artifacts']
b=read(base/'foot-timing.json')['source'];check(b)
assert b in source.values()
trace=read(b['path'])
cloth={r['frame']:r for r in trace['traced_cloth']['frames']}
def measurements(row):
    c=cloth[row['frame']]
    return dict(sikh=row['frame']+27,
                right_boot=row['ankles'][1][0],left_boot=row['ankles'][0][0],
                waist=c['waist'][0],coat_shoulders=(c['left_shoulder'][0]+c['right_shoulder'][0])*.5,
                root_shoulder_proxy=row['shoulder_center'][0],right_sole_mm=row['sole_height_over_road'][1]*1000)
rows=[measurements(r) for r in trace['foot_clearance']['frames'] if r['frame']+27 in photo]
series=['right_boot','waist','coat_shoulders','root_shoulder_proxy']
for r in rows:
    for k in series:r[k+'_travel_cm']=round(100*(r[k]-rows[0][k]),2)
assert [r['sikh'] for r in rows]==list(range(384,404))
(d/'diagnosis.json').write_text(json.dumps(dict(units='World X, across the road to screen right. Travel relative to the opening. Garment landmarks are not a centre of mass. Knee cannot be isolated under the coat.',source=b,camera_frames=bind(base/'all-camera-checks.json'),rows=rows),indent=2)+'\n')
w,h=1052,600
canvas=Image.new('RGB',(w,h),'#14191f');pen=ImageDraw.Draw(canvas)
fontpath='/System/Library/Fonts/Supplemental/Arial.ttf'
def font(size):return ImageFont.truetype(fontpath,size)
pen.text((20,12),'Edge guard  /  where the weight appears to go',font=font(25),fill='white')
for i,n in enumerate([384,390,394,396,403]):
    im=Image.open(check(photo[n]['shifted'])).convert('RGB').crop((150,322,354,665))
    x=16+i*206
    canvas.paste(im,(x,49));pen.text((x+4,398),f'Sikh {n}   /   Clip {n-360:02}',font=font(15),fill='#e4e6e7')
pen.text((20,439),'Travel across the road since Sikh 384',font=font(18),fill='white')
# A common scale and baseline let the viewer read opposed directions directly.
X=lambda n: 415+(n-384)*30
Y=lambda cm: 550-cm*4
for cm in [-5,0,10,20]:
    y=Y(cm);pen.line((410,y,993,y),fill='#55606b' if cm==0 else '#343c45')
    pen.text((362,y-8),f'{cm:+} cm',font=font(12),fill='#c8cbd0')
for k,label,y,col in [('right_boot','Right boot',470,'#ffbf56'),('waist','Visible waist',500,'#8cc8ed'),('coat_shoulders','Visible shoulders',530,'#ef829e')]:
    pen.line((22,y+9,51,y+9),fill=col,width=3);pen.text((61,y),label,font=font(15),fill=col)
    pen.line([(X(r['sikh']),Y(r[k+'_travel_cm'])) for r in rows],fill=col,width=3)
for n in [384,390,394,396,403]:
    pen.text((X(n)-10,576),str(n),font=font(12),fill='#dbe0e3')
canvas.save(d/'edge-guard-weight.jpg',quality=95)
