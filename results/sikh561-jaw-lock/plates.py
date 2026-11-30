"""Align actual profiles and crop the corresponding region on the near oblique."""
from pathlib import Path
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import gaussian_filter
sys.path.insert(0,str(Path('results/sikh559-chin').resolve()))
from compare import frame
folder=Path('results/sikh561-jaw-lock')
font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',17)
def boards(slug,n):
    ref=Image.open('results/sikh555-rider/graduated560-180-review/reference-and-native-profile.jpg').crop((0,0,488,654))
    base='graduated560'
    old=frame(base,180,'profile').crop((145,59,633,713));new=frame(slug,n,'profile').crop((145,59,633,713))
    def row(items):
        canvas=Image.new('RGB',(280*len(items),309),'#202831');d=ImageDraw.Draw(canvas)
        for i,(label,im) in enumerate(items):
            canvas.paste(im.resize((272,265),Image.Resampling.LANCZOS),(i*280+4,36));d.text((i*280+8,8),label,font=font,fill='white')
        return canvas
    box=(72,316,271,510)
    row([('Profile reference',ref.crop(box)),('Before · C180',old.crop(box)),(f'Lock trial · C{n}',new.crop(box))]).save(folder/f'profile-{n}.jpg',quality=96)
    side=frame(slug,n,'right');before=frame(base,180,'right')
    delta=np.mean(abs(np.array(side,float)-np.array(before,float)),axis=2)
    mask=gaussian_filter(delta[390:630,200:590],3)
    y,x=np.unravel_index(mask.argmax(),mask.shape);x+=200;y+=390
    # Include context around both the root and the free ends.
    box2=(x-98,y-40,x+98,y+151)
    row([('Near oblique · C180',before.crop(box2)),(f'Near oblique · C{n}',side.crop(box2))]).save(folder/f'oblique-{n}.jpg',quality=96)
    row([('Reference growth',ref.crop(box)),('Native in profile',new.crop(box)),('Same cheek in oblique',side.crop(box2))]).save(folder/f'critic-detail-{n}.jpg',quality=96)
    print(x,y,mask.max())
if __name__=='__main__': boards(sys.argv[1],int(sys.argv[2]))
