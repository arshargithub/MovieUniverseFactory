"""Place the governing portrait and the native source-side view on the same facial registration."""
from pathlib import Path
import sys
from PIL import Image,ImageDraw,ImageFont
import numpy as np
from mouth import frame
sys.path.insert(0,str(Path('results/sikh558-silhouette').resolve()))
from overlay import warp,similarity
D=Path(__file__).resolve().parent
def proof(slug,cycle):
    src=Image.open('.runtime/art-direction/series01-sikh257/sikh-uncovered-concept-v03.png').convert('RGB')
    m,b=similarity(np.array([(221,185),(269,185),(261,216),(250,248)])*1024/453,[(416,335),(505,334),(478,400),(465,452)])
    art=warp(src,m,b);current=frame(slug,cycle,'left')
    out=Image.new('RGB',(720,425),'#202831');d=ImageDraw.Draw(out)
    f=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',17)
    for i,(title,img) in enumerate([('Approved painted portrait',art),(f'Native three-quarter · C{cycle}',current)]):
        d.text((360*i+6,5),title,fill='white',font=f)
        out.paste(img.crop((249,310,600,699)),(360*i+4,33))
    out.save(D/f'oblique-{cycle}.jpg',quality=97)
if __name__=='__main__':proof(sys.argv[1],int(sys.argv[2]))
