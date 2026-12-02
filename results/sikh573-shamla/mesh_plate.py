"""Plot both exact shape keys using the admitted Blender mesh readback."""
from PIL import Image, ImageDraw,ImageFont
import numpy as np

def plate(data):
    paths={k:np.array(v) for k,v in data['native_paths'].items()}
    actual_root=np.array(data['root'])
    for v in paths.values():np.testing.assert_array_equal(v[0],actual_root)
    assert data['seam_edge_count']==len(actual_root)==11
    image=Image.new('RGB',(830,540),'#23272c')
    pen=ImageDraw.Draw(image)
    font=lambda n:ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',n)
    pen.text((20,12),'Native mesh readback · same connected panel in two poses',font=font(25),fill='white')
    pen.text((20,48),'Blue = material grid. Gold = the same 11 shared crown vertices in both shape keys.',font=font(18),fill='#ffe2a6')
    for j,(name,a) in enumerate(paths.items()):
        screen=np.stack((a[:,:,0]-.50*a[:,:,1],-a[:,:,2]+.09*a[:,:,1]),axis=2)
        offset=screen[0].mean(0)
        scale=84 if name=='released' else 103
        screen=(screen-offset)*scale+[180+330*j,143 if name=='released' else 278]
        for line in list(screen[1::3])+list(screen.transpose(1,0,2)):
            pen.line([tuple(x) for x in line],fill='#7599bc',width=1)
        pen.line([tuple(x) for x in screen[-1]],fill='#8bd8ff',width=3)
        for pt in screen[0]:
            x,y=pt
            pen.ellipse((x-1.5,y-1.5,x+1.5,y+1.5),fill='#ffb84b')
        pen.text((30+j*405,90),name.capitalize()+' shape key',font=font(23),fill='white')
    pen.text((20,492),'Object  Pagg | continuous wrapped cloth and tucked end',font=font(20),fill='#eee')
    pen.text((20,518),'Static topology witness. The intervening fabric motion and material strain require their own proof.',font=font(15),fill='#c9d5dc')
    return image
