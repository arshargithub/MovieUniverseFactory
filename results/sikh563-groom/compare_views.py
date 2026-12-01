"""Paired views and a mouth detail from one and the same native revision."""
import sys
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
D=Path(__file__).resolve().parent
sys.path.insert(0,str(Path('results/sikh562-groom').resolve()))
from mouth import frame,REF,M,B,warp
font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',17)
def board(path,rows,w=325,h=254):
    out=Image.new('RGB',(w*len(rows[0]),(h+28)*len(rows)),'#21262c');dr=ImageDraw.Draw(out)
    for j,row in enumerate(rows):
        for i,(label,im) in enumerate(row):
            x=w*i;y=(h+28)*j
            dr.text((x+6,y+4),label,font=font,fill='white')
            im=im.copy();im=im.resize((round(im.width*min((w-6)/im.width,h/im.height)),round(im.height*min((w-6)/im.width,h/im.height))),Image.Resampling.LANCZOS)
            out.paste(im,(x+(w-im.width)//2,y+28+(h-im.height)//2))
    out.save(path,quality=96)
def build(slug,n):
    def read(view,old=False):
        return frame('lowerattached562',219,view) if old else frame(slug,n,view)
    mouth=(288,389,481,491);left=(240,332,590,699);right=(162,332,512,699)
    study=warp(REF,M,B)
    board(D/f'comparison-{n}.jpg',[
        [('Before · opposite side',read('right',True).crop(right)),(f'C{n} · opposite side',read('right').crop(right)),(f'C{n} · portrait side',read('left').crop(left))],
        [('Before · moustache',read('front',True).crop(mouth)),('Frontal reference',study.crop(mouth)),(f'C{n} · moustache',read('front').crop(mouth))]])
    board(D/f'critic-{n}.jpg',[
        [('Opposite three-quarter',read('right').crop(right)),('Painted portrait angle',read('left').crop(left)),('Straight frontal',read('front').crop((199,332,549,699)))],
        [('Opposite · far edge left of lip',read('right').crop((171,424,307,646))),('Frontal reference · growth',study.crop(mouth)),('Native moustache · growth',read('front').crop(mouth))]])
    board(D/f'mouth-{n}.jpg',[[('Before · C219',read('front',True).crop(mouth)),('Frontal reference',study.crop(mouth)),(f'Current · C{n}',read('front').crop(mouth))]],360,195)
    read('front').save(D/f'front-{n}.png')
    read('right').save(D/f'opposite-{n}.png')
    read('left').save(D/f'portrait-{n}.png')
if __name__=='__main__':build(sys.argv[1],int(sys.argv[2]))
