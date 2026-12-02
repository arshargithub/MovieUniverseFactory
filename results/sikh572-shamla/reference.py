"""Compare apparent fall and breadth from visible landmarks, in crown-width units."""
from pathlib import Path
import json
from PIL import Image, ImageDraw, ImageFont, ImageOps

folder = Path(__file__).parent
photo = Image.open(folder/'director-photo.jpg').convert('RGB')
front = Image.open('.runtime/factory-native/sikh552-rider-face-turban-c307-meridians568-front/frame.png').convert('RGB')
# Image-space landmarks of the visible cloth only. The photo hides the tie.
specs = [
    dict(label='Photo reference, mirrored', image=photo, mirror=True, crown=(623,742), top=105,
         cloth=[(220,715,728),(240,707,743),(270,700,757),(303,699,764),(340,697,769),(370,696,770),(399,693,773)],lowest=419),
    dict(label='C307, current front', image=front, mirror=False, crown=(156,557), top=57,
         cloth=[(510,241,252),(543,221,248),(575,208,243),(607,188,236),(637,174,227),(672,165,216),(697,156,205)],lowest=744)]
width,height=320,627
sheet=Image.new('RGB',(2*width,height),'#30363e')
draw=ImageDraw.Draw(sheet)
font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',17)
metrics={}
for i,s in enumerate(specs):
    left,right=s['crown']
    w=right-left
    scale=197/w
    # Align the crown top and width, with the full length of each original crop preserved.
    img=ImageOps.mirror(s['image']) if s['mirror'] else s['image']
    center=(left+right)/2
    if s['mirror']:center=img.width-1-center
    left_crop=center-width/scale/2
    top_crop=s['top']-12/scale
    bounds=(max(0,left_crop),max(0,top_crop),min(img.width,left_crop+width/scale),min(img.height,top_crop+(height-36)/scale))
    crop=img.crop(tuple(round(v) for v in bounds))
    crop=crop.resize((round(crop.width*scale),round(crop.height*scale)),Image.Resampling.LANCZOS)
    sheet.paste(crop,(i*width+round((bounds[0]-left_crop)*scale),36+round((bounds[1]-top_crop)*scale)))
    draw.text((i*width+7,8),s['label'],font=font,fill='white')
    metrics[s['label']]=dict(visible_samples_y_left_right=s['cloth'],crown_left_right=s['crown'],
         visible_fall_in_crown_widths=round((s['lowest']-s['cloth'][0][0])/w,2),
         lower_body_breadth_in_crown_widths=round((s['cloth'][-2][2]-s['cloth'][-2][1])/w,2),
         limits='Approximate visible edges. The beard hides some of the rider cloth. No claim about unfolded width, true length or exact root.')
sheet.save(folder/'shamla-reference-and-C307.jpg',quality=95)
(folder/'visible-landmarks.json').write_text(json.dumps(metrics,indent=2)+'\n')
