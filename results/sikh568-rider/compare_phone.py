from pathlib import Path
import sys
sys.path.insert(0,'results/sikh565-crown')
from boards import *
d=Path('results/sikh568-rider');tag=sys.argv[1];n=int(sys.argv[2])
board(d/f'phone-test-{n}.jpg',[('Original frontal study',refs()[0]),('Current',view(n,'front',tag))],(120,28,597,462),365)
if Path(f'.runtime/factory-native/sikh552-rider-face-turban-c{n}-{tag}-rear/frame.png').is_file():
    src=Image.open('.runtime/art-direction/sikh552-head/guides/actor-turnaround.png').convert('RGB').crop((1086,0,1629,724))
    native=view(n,'rear',tag)
    im=Image.new('RGB',(752,450),'#23252a');ink=ImageDraw.Draw(im)
    for j,(k,v,b) in enumerate([('Rear study',src,(20,0,526,515)),('Native rear',native,(105,42,664,505))]):
        a=v.crop(b);a.thumbnail((365,400));im.paste(a,(j*376+(376-a.width)//2,30))
        ink.text((j*376+8,9),k,fill='white')
    im.save(d/f'rear-test-{n}.jpg')
