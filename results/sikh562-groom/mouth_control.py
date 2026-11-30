from pathlib import Path
import sys,json
from PIL import Image,ImageDraw,ImageFont
import numpy as np
from mouth import frame,warp,REF,M,B
root=Path('results/sikh562-groom')
def control(control_slug,n):
    ref=warp(REF,M,B);groom=frame('lowerfeather562',193,'front');bare=frame(control_slug,n,'front')
    r,c,b=[np.array(im,dtype=float) for im in (ref,groom,bare)]
    rows={};x=np.arange(342,422)
    # A difference includes both coverage and cast shadow. Do not treat it as a
    # segmentation mask, or infer a mouth form from a threshold.
    for y in range(435,469,3):
        xs=abs(c[y-1:y+2,x,:]-b[y-1:y+2,x,:]).mean((0,2))
        rows[y]=dict(median_rgb_change=float(np.median(xs)),positions_with_mean_change_above_12=x[xs>12].tolist())
    (root/'mouth-control.json').write_text(json.dumps(rows,indent=2)+'\n')
    board=Image.new('RGB',(900,390),'#202831');d=ImageDraw.Draw(board);font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',17)
    for i,(label,im) in enumerate([('Registered positive',ref),('Groomed · same light',groom),('Moustache hidden · same light',bare)]):
        d.text((i*300+5,8),label,font=font,fill='white')
        board.paste(im.crop((300,396,464,502)).resize((294,191),Image.Resampling.LANCZOS),(i*300+2,37))
        board.paste(im.crop((241,363,517,508)).resize((294,154),Image.Resampling.LANCZOS),(i*300+2,232))
    board.save(root/'mouth-control.jpg',quality=97)
if __name__=='__main__':control(sys.argv[1],int(sys.argv[2]))
