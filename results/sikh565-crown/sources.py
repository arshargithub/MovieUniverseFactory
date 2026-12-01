from pathlib import Path
import sys
import numpy as np
from PIL import Image,ImageDraw
sys.path.insert(0,'results/sikh558-silhouette')
from overlay import M,B,REF,warp,similarity
d=Path('results/sikh565-crown')
def refs():
    art=Image.open('.runtime/art-direction/series01-sikh257/sikh-uncovered-concept-v03.png').convert('RGB')
    m,b=similarity(np.array([(221,185),(269,185),(261,216),(250,248)])*1024/453,[(416,335),(505,334),(478,400),(465,452)])
    return warp(REF,M,B),warp(art,m,b)
def view(n,k,slug='quarters564'):
    return Image.open(f'.runtime/factory-native/sikh552-rider-face-turban-c{n}-{slug}-{k}/frame.png').convert('RGB')
if __name__=='__main__':
 f,l=refs()
 for name,img in [('front',f),('left',l),('native',view(229,'left'))]:
    im=img.copy();dr=ImageDraw.Draw(im)
    for x in range(0,768,40):
        dr.line((x,0,x,500),fill='#7a8080');dr.text((x+2,18),str(x))
    for y in range(40,500,40):
        dr.line((0,y,768,y),fill='#7a8080');dr.text((70,y),str(y))
    im.crop((65,0,660,505)).save('/private/tmp/565-'+name+'.png')
