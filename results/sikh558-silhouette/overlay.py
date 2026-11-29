"""Measure silhouettes in the same image coordinates after a face-only similarity fit."""
from pathlib import Path
import json
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import median_filter
from scipy.interpolate import PchipInterpolator
D=Path(__file__).resolve().parent
FILE='.runtime/factory-native/sikh552-rider-face-turban-c{}-{}-{}/frame.png'
def native(cycle,slug,angle):
    return Image.open(FILE.format(cycle,slug,angle)).convert('RGB')
def similarity(ref,actual):
    src=np.array(ref,float);dst=np.array(actual,float);s=src-src.mean(0);t=dst-dst.mean(0)
    dot=(s*t).sum()/(s*s).sum();cross=(s[:,0]*t[:,1]-s[:,1]*t[:,0]).sum()/(s*s).sum()
    m=np.array([[dot,-cross],[cross,dot]]);return m,dst.mean(0)-m@src.mean(0)
def warp(im,m,b):
    inv=np.linalg.inv(m);params=np.column_stack([inv,-inv@b]).ravel()
    return im.transform((768,768),Image.Transform.AFFINE,params,Image.Resampling.BICUBIC,fillcolor=(99,108,119))
FR=[(235,310.8),(351.5,311.4),(275,387),(318,387.5)]
FC=[(328.5,335.8),(435.4,335.2),(360.8,408.2),(404,408.2)]
REF=Image.open('.runtime/art-direction/sikh552-head/guides/actor-turnaround.png').convert('RGB').crop((0,0,520,724))
M,B=similarity(FR,FC)
def edges(im,rows):
    p=np.array(im,dtype=float);lum=p@np.array([.25,.59,.16])
    mask=(lum<73)&(p[:,:,0]-p[:,:,2]<42)&(p[:,:,2]-p[:,:,0]<8)
    out=[]
    for y in rows:
        # Ignore isolated flyaways. Trace the visible body of the beard.
        xx=np.arange(195,567);score=mask[y-2:y+3,195:567].mean(0)
        keep=xx[np.convolve(score,np.ones(5)/5,mode='same')>.65]
        if len(keep)<8:raise ValueError(f'No reliable silhouette at row {y}')
        out.append([keep.min(),keep.max()])
    return np.asarray(out)
# Hand traced the outer dense locks in the registered positive. Dark collar
# and isolated pale flyaways are deliberately excluded at the bottom corners.
REF_Y=[480,495,510,525,540,555,570,585,600,615,630,645,660,675,682,687]
REF_L=[231,231,232,234,237,242,247,250,259,269,280,292,306,326,344,369]
REF_R=[507,507,506,506,508,509,503,499,497,492,484,473,459,444,428,396]
def reference_outline(rows):
    return np.column_stack([PchipInterpolator(REF_Y,edge)(rows) for edge in (REF_L,REF_R)]).round().astype(int)
def run(cycle=166,slug='skinroots166'):
    before=native(166,'skinroots166','front');after=native(cycle,slug,'front');ref=warp(REF,M,B)
    rows=np.arange(495,688);target=reference_outline(rows);prior=median_filter(edges(before,rows),size=(7,1));now=median_filter(edges(after,rows),size=(7,1))
    def trace(im,lines,color):
        d=ImageDraw.Draw(im)
        for side in [0,1]:d.line([(int(x),int(y)) for y,x in zip(rows,lines[:,side])],fill=color,width=3)
    teal='#53f4d2';gold='#ffb64c';blue='#88b8ff'
    # Literal 50/50 facial superposition. Never use the beard to fit the faces.
    ghost=Image.blend(before,ref,.50);trace(ghost,prior,gold);trace(ghost,target,teal)
    base=after.copy();trace(base,target,teal);trace(base,now,blue)
    strip=Image.new('RGB',(1044,646),'#202832');draw=ImageDraw.Draw(strip)
    font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',18)
    for col,(im,title) in enumerate([(ghost,'Reference over C166 · 50/50'),(base,'Reference over revised outline' if cycle!=166 else 'Registered reference outline'),(after,'Revised · straight frontal' if cycle!=166 else 'C166 · straight frontal')]):
        x=col*348;strip.paste(im.crop((185,185,573,735)).resize((342,486)),(x,60))
        draw.text((x+5,24),title,font=font,fill='white')
    draw.text((10,570),'Mint   reference         Amber   C166         Blue   measured native outline',font=font,fill='white')
    draw.text((10,605),'Aligned at eyes and nostrils. Outlines follow the beard mass, excluding stray hairs.',font=font,fill='white')
    strip.save(D/f'overlay-{cycle}.jpg',quality=96)
    report={'anchors':{'reference':FR,'candidate':FC},'alignment_rms_px':float(np.sqrt(((np.array(FR)@M.T+B-np.array(FC))**2).sum(1).mean())), 'rows':{}}
    for y in (500,525,550,575,600,625,650,665):
        i=y-rows[0];report['rows'][y]={'reference':target[i].tolist(),'C166':prior[i].tolist(),'candidate':now[i].tolist()}
    for label,lo,hi in [('cheeks',500,550),('lower_sides',550,625),('taper',625,665)]:
        sel=(rows>=lo)&(rows<hi);report[label]=dict(before_mean_edge_error_px=float(abs(prior[sel]-target[sel]).mean()),after_mean_edge_error_px=float(abs(now[sel]-target[sel]).mean()))
    (D/f'outline-{cycle}.json').write_text(json.dumps(report,indent=2)+'\n')
    print(report['rows'],report['alignment_rms_px'])
if __name__=='__main__':
    import sys
    run(int(sys.argv[1]),sys.argv[2]) if len(sys.argv)>1 else run()
