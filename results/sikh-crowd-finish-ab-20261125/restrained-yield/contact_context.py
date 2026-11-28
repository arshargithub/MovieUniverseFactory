from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from proof import D,read,rows,bind,write,sheet
from assemble import run
from support import shoe_view

def make():
    patch=read(read(D/'step-run.json')['artifacts']['patch']['path'])
    contacts={r['frame']:r for r in patch['foot_clearance']['frames']}
    waist={r['frame']:r['waist'][0] for r in patch['traced_cloth']['frames']}
    shoe_view()
    base=Image.open(D/'support-phases.jpg').convert('RGB')
    board=Image.new('RGB',(base.width,base.height+153),(27,31,36))
    board.paste(base,(0,0));g=ImageDraw.Draw(board)
    font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',19)
    seq=[357,360,362,365,367,369,371,373,375,376]
    for i,vals in enumerate([
        ['Sikh frame']+[str(n+27) for n in seq],
        ['Left / road (mm)']+[f"{1000*contacts[n]['sole_height_over_road'][0]:.1f}" for n in seq],
        ['Right / road (mm)']+[f"{1000*contacts[n]['sole_height_over_road'][1]:.1f}" for n in seq],
        ['Waist right (cm)']+[f"{100*(waist[n]-waist[357]):.1f}" for n in seq]]):
        for j,val in enumerate(vals):
            g.text(((9 if j==0 else 145+106*(j-1)),base.height+4+i*29),val,font=font,fill='white')
    g.text((9,board.height-28),'Source-space geometry at each exposure. The sole has a 0.7 mm road clearance at rest. No force sensor.',font=font)
    board.save(D/'contact-control.jpg',quality=94)
    cache=Path('.runtime/art-direction/quiet-pose114')
    # The full frame is shown wherever the rider and bank appear in the same shot.
    tiles=[]
    for n in [394,403,418,442,453,457,462,469,477,488]:
        p=cache/f'passage-{n}.png'
        run(['-i',D/'sikh-full-clean.mp4','-vf',f'select=eq(n\\,{n})','-frames:v',1,p])
        tiles.append((f'Sikh {n}',Image.open(p).convert('RGB')))
    sheet('passage-frames.jpg',tiles,5,255,453)
    img=Image.open(D/'passage-frames.jpg').convert('RGB')
    out=Image.new('RGB',(img.width,img.height+68),(20,23,28));out.paste(img,(0,68));g=ImageDraw.Draw(out)
    row={}
    for k in ('load','plant','matched'):row.update(rows(D/(k+'-run.json')))
    dist=[v['guard_facing']['0']['distance_m'] for _,v in row.values()]
    g.text((9,6),'Registered guard eye to rider head during the revised shot, %.2f to %.2f m.'%(min(dist),max(dist)),font=font,fill='white')
    g.text((9,35),'Sikh 404 onward uses the existing cut. Successive frames show the actual rider and the bank as he passes.',font=font,fill='white')
    out.save(D/'passage-control.jpg',quality=94)
    write('additional-review-evidence.json',dict(first_result=bind(D/'native-size-critic/raw.json'),same_cut=bind(D/'crowd-clearance-numbered.mp4'),contacts=bind(D/'contact-control.jpg'),passage=bind(D/'passage-control.jpg'),limits='Shoe support is inferred from measured stance, road proximity and transfer. The subsequent shot establishes bike passage visually. Full-speed artistic approval remains with the Director.'))
if __name__=='__main__':make()
