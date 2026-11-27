"""Display measured geometry returned by the scene alongside the cut and rider passage."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from assemble import D, NATIVE, bind, get, read, write, make_sheet

SUB=D/'support-review'
SUB.mkdir(exist_ok=True)
patch=read(get(read(NATIVE/'step-run.json')['artifacts']['patch']))
road={r['frame']:r for r in patch['foot_clearance']['frames']}
surface={r['frame']:r for r in patch['traced_cloth']['frames']}
font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',18)


def shoe_view():
    # Draw horizontal cross sections in registered world space. Only vertices
    # of the actual projected sole and the part nearest the road are available.
    # The boot is labelled by colour across all frames; no synthetic limb or
    # estimated ground-reaction force is introduced.
    w,h=236,276
    fs=[357,361,364,367,369,371,373,375,377,379,381,385]
    pic=Image.new('RGB',(w*6,100+2*h),(27,31,36))
    draw=ImageDraw.Draw(pic)
    for n,line in enumerate(['Guard at verge / evaluated geometry, top view / constant world origin and scale',
        'Blue and ochre outlines: boot soles. Solid areas: sole vertices within 1 cm of the actual road.',
        'White dot: waist vertex. Pale bar: two shoulder vertices. Left to right in time.']):
        draw.text((9,7+26*n),line,font=font)
    for i,f in enumerate(fs):
        r=road[f];s=surface[f];l=w*(i%6);top=95+(i//6)*h
        # Preserve the ground plane's aspect ratio in every panel.
        def xy(p):
            return (l+int(10+(p[0]-.48)*257),top+int(26+(-18.19-p[1])*257))
        draw.rectangle((l+2,top+2,l+w-3,top+h-4),outline=(75,80,88),width=1)
        for refx in (.61,.87,1.08):
            a=xy((refx,-18.19));b=xy((refx,-18.90));draw.line([a,b],fill=(60,66,73))
        for foot,color in zip(r['actual_sole_regions'],[(104,180,226),(241,163,70)]):
            outline=list(map(xy,foot['outsole_xy']));near=list(map(xy,foot['within_one_cm_xy']))
            if len(near)>2:draw.polygon(near,fill=tuple(int(v*.7) for v in color))
            draw.line(outline+[outline[0]],fill=color,width=3)
        draw.line([xy(s['left_shoulder']),xy(s['right_shoulder'])],fill=(196,197,187),width=4)
        u,v=xy(s['waist']);draw.ellipse([u-4,v-4,u+4,v+4],fill='white')
        draw.text((l+8,top+h-32),f'Scene {f}',font=font)
    pic.save(SUB/'sole-and-waist-projection.jpg',quality=94)


def passage():
    edit={r['sikh']:get(r['after']) for r in read(D/'edit-receipt.json')['frames']}
    later={r['sikh_clip']:Path(r['image']) for r in read(D.parent/'cast-pigment/cast-in-cut-map.json')['frames']}
    keys=(396,403,404,418,438,449,457,470)
    make_sheet(SUB/'rider-corridor.jpg','Same timeline / earlier cut and subsequent frames from the existing Sikh edit',
               [(edit.get(n,later[n]),f'Sikh {n}',None) for n in keys],4,(220,370))
    write(SUB/'source-traces.json',dict(native_contact_geometry=read(NATIVE/'step-run.json')['artifacts']['patch'],
           receipt=bind(D/'edit-receipt.json'),continuing_edit=bind(D.parent/'cast-pigment/cast-in-cut-map.json'),
           passage=[dict(sikh=n,source=bind(edit.get(n,later[n]))) for n in keys]))


def main():
    shoe_view();passage()
    q=read(D/'independent-input.json');art=q['candidate']['artifacts']
    for ident,role,name in [('registered-soles-and-torso','control','sole-and-waist-projection.jpg'),('establish-and-pass','control','rider-corridor.jpg')]:
        art[ident]=bind(SUB/name)
        q['views'].append(dict(id=ident,role=role,cells=['supported_read:body'],image=art[ident]))
    write(SUB/'independent-input.json',q)


if __name__=='__main__':
    main()
