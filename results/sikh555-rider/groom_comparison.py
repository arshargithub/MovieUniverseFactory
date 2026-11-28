"""Compare the actor's true profile to the side construction guide at face scale."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont


def compare(folder, frame, turnaround, covered=False):
    # Register the nose tip in the same left-facing profile. A uniform scale
    # preserves each source silhouette, including differences in chin depth.
    ref=Image.open(turnaround).convert('RGB')
    ref=ref.resize((980,round(ref.height*980/ref.width)),Image.Resampling.LANCZOS)
    study=ref.crop((245,0,489,327)).resize((488,654),Image.Resampling.LANCZOS)
    side=Image.open(frame('profile')).convert('RGB').crop((145,59,633,713))
    canvas=Image.new('RGB',(976,1090 if covered else 696),'#1c242e')
    canvas.paste(study,(0,0));canvas.paste(side,(488,0))
    font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',19)
    d=ImageDraw.Draw(canvas)
    d.text((8,661),'Original side construction guide',font=font,fill='white')
    d.text((496,661),'Current exposed beard | same nose-tip scale',font=font,fill='white')
    if covered:
        for i,(tag,label) in enumerate((('reveal','Released'),('face-frontal','Covered | front'),('covered','Covered | three-quarter'))):
            p=Image.open(frame(tag)).convert('RGB');p.thumbnail((325,325),Image.Resampling.LANCZOS)
            canvas.paste(p,(i*325,704));d.text((i*325+8,1040),label,font=font,fill='white')
    path=folder/'reference-and-native-profile.jpg';canvas.save(path,quality=95)
    return path
