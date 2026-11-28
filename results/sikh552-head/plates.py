"""Compose unchanged native frames for a registered, four-view independent read."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import numpy as np
from fit import *
def plates(slug,cycle):
    d=OUT/f"{slug}-{cycle}";d.mkdir(exist_ok=True)
    def r(n):return Path(load(OUT/f"{slug}-c{cycle}-{n}-run.json")["artifacts"]["frame"]["path"])
    def plate(name,cells,height,columns,crop=None):
        width=height if crop is None else round(height*(crop[2]-crop[0])/(crop[3]-crop[1]))
        im=Image.new("RGB",(columns*width,(height+39)*((len(cells)+columns-1)//columns)),"#21272f");draw=ImageDraw.Draw(im)
        font=ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc",max(15,height//25))
        for i,(n,label) in enumerate(cells):
            view=Image.open(r(n)).convert("RGB")
            if crop:view=view.crop(crop)
            pos=(i%columns*width,i//columns*(height+39));im.paste(view.resize((width,height),Image.Resampling.LANCZOS),pos);draw.text((pos[0]+12,pos[1]+height+8),label,fill="#f2f1eb",font=font)
        dest=d/(name+".jpg");im.save(dest,quality=93);return bind(dest)
    gray=plate("neutral-face",[("front","Front"),("left","Three-quarter"),("right","Opposite three-quarter")],440,3)
    back=plate("reverse",[("profile","Profile"),("rear","Direct rear"),("high-rear","Elevated rear three-quarter")],440,3)
    wear=plate("cloth-and-reveal",[("covered","Tucked above the ear"),("reveal","Released · warm key"),("rear-oblique","Released · reverse")],440,3)
    eyes=plate("eye-controls",[("return-front","Neutral · front"),("gaze-front","Gaze · front"),("blink-front","Blink · front"),("returned","Neutral · oblique"),("gaze","Gaze · oblique"),("blink","Blink · oblique")],190,3,(185,245,565,480))
    master=load(OUT/f"{slug}-c{cycle}-dress-run.json")["artifacts"]["native"]
    views={k:bind(r(k)) for k in ("reveal","rear","high-rear","covered","front")}
    candidate=dict(version=f"Rider head and wrapped cloth · native cycle {cycle}",artifacts=dict(native=master,neutral=gray,reverse=back,covered_reveal=wear,eyes=eyes,**{f"native_{k}":v for k,v in views.items()}))
    cell=CRIT+":source"
    q=dict(candidate=candidate,domain="Recurring Sikh motorcycle rider. Uncovered face, rooted wavy beard, an authentic indigo Punjabi crown around the nape and above-ear face-cover tuck. Separate facial expression controls are diagnostic; full-body acting is downstream.",
         criteria=[CRIT],views=[dict(id=n,role=role,cells=[cell],image=candidate["artifacts"][n]) for n,role in (("neutral","intended"),("reverse","revealing"),("covered_reveal","intended"),("eyes","revealing"))],
         references=[dict(id="approved-identity",image=bind(MASTER),role="Director-approved likeness and costume. Judge facial character, mature angular features, broad natural beard and asymmetrically crossed indigo turban.",limits="Painted angle provides identity and direction. It does not depict every side or prescribe identical lighting."),
         dict(id="turnaround",image=bind(G/"actor-turnaround.png"),role="Four-view construction reference for wrap volume, diagonal folds and wavy facial hair through both sides and the nape.",limits="Derived guide. Original approved character portrait has highest identity authority."),
         dict(id="period-wrap",image=bind(G/"falcon-paired-wrap-p129.png"),role="Historical construction context for how a tied Sikh turban resolves around the back.",limits="One historical example, not an exact turban or a required motif for the rider."),
         dict(id="film-reference",image=bind(PASHTUN),role="Previous recurring principal sets the film's illustrated surface detail and anatomical believability.",limits="Different individual. She does not supply facial anatomy, hair or costume design for this rider.")])
    (d/"independent-input.json").write_text(json.dumps(q,indent=2)+"\n")
    return d
if __name__=="__main__":
    import sys
    plates(sys.argv[1],int(sys.argv[2]))
