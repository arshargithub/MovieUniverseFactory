from pathlib import Path
import sys
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0,str(Path('results/sikh559-chin').resolve()))
from compare import frame
D=Path('results/sikh562-groom');font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',17)
study=Image.open('results/sikh555-rider/graduated560-180-review/reference-and-native-profile.jpg').convert('RGB').crop((0,0,488,654))
def sheet(rows,out):
    w,h=255,280
    canvas=Image.new('RGB',(w*len(rows[0]),h*len(rows)),'#212830');draw=ImageDraw.Draw(canvas)
    for j,row in enumerate(rows):
        for i,(name,im) in enumerate(row):
            x,y=i*w,j*h;draw.text((x+5,y+6),name,font=font,fill='white')
            im=im.copy();im.thumbnail((w-7,h-33),Image.Resampling.LANCZOS)
            canvas.paste(im,(x+(w-im.width)//2,y+30))
    canvas.save(out,quality=96)
def build(slug,n):
    box=(55,292,267,560)
    def pic(a,b,v):
        im=frame(a,b,v)
        if v=='profile':return im.crop((200,351,412,619))
        if v=='right':return im.crop((309,365,545,619))
        return im.crop((211,380,550,699))
    obref=Image.open('results/sikh555-rider/graduated560-180-review/approved-portrait-crop.png').convert('RGB')
    w,h=obref.size
    ref=study.crop(box)
    old='jawrelief561'
    sheet([[('Profile study',ref),('Starting cheek · C185',pic(old,185,'profile')),(f'Profile · C{n}',pic(slug,n,'profile'))],
           [('Approved portrait',obref),('Starting three-quarter',pic(old,185,'right')),(f'Three-quarter · C{n}',pic(slug,n,'right'))]],D/f'comparison-{n}.jpg')
    sheet([[('Side study',ref),('Native · profile',pic(slug,n,'profile')),('Native · three-quarter',pic(slug,n,'right'))]],D/f'local-{n}.jpg')
    sheet([[('Straight frontal',frame(slug,n,'front')),('Three-quarter',frame(slug,n,'right')),('Warm reveal',frame(slug,n,'reveal'))]],D/f'actor-{n}.jpg')
if __name__=='__main__':build(sys.argv[1],int(sys.argv[2]))
