"""Inspect the full-size encoded frames from the delivered cut, including at its interfaces."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from proof import D,rows,sheet,bind,read,write
from assemble import run

def prepare():
    cache=Path('.runtime/art-direction/quiet-pose114')
    all_frames={}
    for n in ('load','plant','matched'):all_frames.update(rows(D/(n+'-run.json')))
    sheet('all-twenty-poses.jpg',[(str(f+27),Image.open(pic).convert('RGB').crop((170,315,343,674)))
         for f,(pic,_) in sorted(all_frames.items())],10,153,304)
    # The same camera, same stable crop and same phase samples on both rows.
    # A fixed mark above the first pose makes the scale of movement visible.
    from proof import P
    previous={}
    for n in ('load','plant','matched'):previous.update(rows(P/'receiving-step'/(n+'-run.json')))
    matched=[]
    for label,movie in [('Previous',previous),('Current',all_frames)]:
        for f in (357,361,365,369,372,376):
            im=Image.open(movie[f][0]).convert('RGB').crop((164,304,340,665))
            draw=ImageDraw.Draw(im)
            draw.line((88,4,88,30),fill=(240,200,90),width=2)
            matched.append((f'{label} {f+27}',im))
    sheet('head-and-sash.jpg',matched,6,176,361)
    font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',20)
    for index,frames in enumerate(((384,389,394),(396,400,403)),1):
        board=Image.new('RGB',(1620,998),(20,23,28));draw=ImageDraw.Draw(board)
        for j,f in enumerate(frames):
            pic=cache/f'actual-native-film-{f}.png'
            run(['-i',D/'crowd-clearance-clean.mp4','-vf',f'select=eq(n\\,{f-360})','-frames:v',1,pic])
            im=Image.open(pic).convert('RGB')
            assert im.size==(540,960)
            board.paste(im,(j*540,0));draw.text((j*540+12,966),f'Sikh {f} / 540 x 960',font=font)
        board.save(D/f'native-cut-{index}.png')

if __name__=='__main__':prepare()
