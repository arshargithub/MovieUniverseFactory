"""Visual projection check against the approved painted three-quarter portrait."""
from overlay import *
def make(cycle,slug):
    ref=Image.open('.runtime/art-direction/series01-sikh257/sikh-uncovered-concept-v03.png').convert('RGB')
    factor=ref.height/1100
    marks=np.array([(367,298),(434,304),(400,356),(429,354)],float)*factor
    m,b=similarity(marks,[(406,336),(494,335),(453,407),(492,407)])
    art=warp(ref,m,b);after=native(cycle,slug,'left');before=native(166,'skinroots166','left')
    out=Image.new('RGB',(1170,600),'#202832');draw=ImageDraw.Draw(out)
    font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',18)
    for i,(im,label) in enumerate([(art,'Approved painting'),(Image.blend(after,art,.50),'Painting over revised face · 50/50'),(after,f'C{cycle} · clean three-quarter')]):
        cropped=im.crop((169,156,615,735));cropped.thumbnail((384,500),Image.Resampling.LANCZOS);out.paste(cropped,(390*i,47));draw.text((390*i+5,15),label,font=font,fill='white')
    draw.text((8,564),'Face-aligned oblique check. The camera angle differs slightly from the painting.',font=font,fill='white')
    out.save(D/f'painting-{cycle}.jpg',quality=94)
if __name__=='__main__':
    import sys
    make(int(sys.argv[1]),sys.argv[2])
