"""Extend the exact candidate proof with matched ear cutaway and closure controls."""
from plates import *
def make(slug,cycle):
    d=plates(slug,cycle);q=load(d/"independent-input.json")
    def im(n):return Image.open(load(OUT/f"{slug}-c{cycle}-{n}-run.json")["artifacts"]["frame"]["path"]).convert("RGB")
    def compose(name,pics,columns,side,ratio=1):
        width=round(side*ratio);im=Image.new("RGB",(columns*width,((len(pics)+columns-1)//columns)*(side+40)),"#20252d")
        draw=ImageDraw.Draw(im);font=ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc",max(14,side//22))
        for i,(pic,label) in enumerate(pics):
            x=i%columns*width;y=i//columns*(side+40);pic=pic.copy();pic.thumbnail((width,side),Image.Resampling.LANCZOS);im.paste(pic,(x+(width-pic.width)//2,y+(side-pic.height)//2));draw.text((x+8,y+side+8),label,font=font,fill="white")
        p=d/(name+".jpg");im.save(p,quality=95);return bind(p)
    covered=compose("ear-and-cover",[(im("covered"),"Normal · covered"),(im("reveal"),"Normal · released"),(im("ear-covered"),"Wearer’s left · covered"),(im("ear-cutaway"),"Same view · crown hidden"),(im("ear-bare"),"Same view · bare ear"),(im("rear-oblique"),"Released · nape")],3,356)
    rotation=compose("construction-and-section",[(im("left"),"Opposite cheek and temple"),(im("rear"),"Direct rear"),(im("high-rear"),"Elevated rear"),(im("profile"),"Profile"),(im("ear-bare"),"Ear with cloth removed"),(im("ear-cutaway"),"Cloth terminal · crown hidden")],3,356)
    # Source image and the actual native poses remain visibly distinguished.
    guide=Image.open(G/"closed-lid-guide.png").convert("RGB").crop((327,337,922,561))
    ref=compose("lid-and-cloth-references",[(Image.open(G/"falcon-paired-wrap-p129.png").convert("RGB"),"Historical drawing · wrap construction"),(guide,"Same actor · closed-lid guide")],2,300,1.7)
    ex=compose("blink-and-gaze",[(im("returned").crop((225,273,433,374)),"Open · oblique"),(im("half-blink").crop((225,273,433,374)),"Half-closed · oblique"),(im("blink").crop((225,273,433,374)),"Closed · oblique"),(im("return-front").crop((285,273,477,374)),"Neutral · front"),(im("gaze-front").crop((285,273,477,374)),"Gaze · front"),(im("blink-front").crop((285,273,477,374)),"Closed · front")],3,150,1.9)
    q["candidate"]["artifacts"].update(ear_and_cover=covered,orbital_poses=ex,construction_and_section=rotation)
    for v in q["views"]:
        if v["id"]=="covered_reveal":v["image"]=covered
        if v["id"]=="eyes":v["image"]=ex
        if v["id"]=="reverse":v["image"]=rotation
    for v in q["references"]:
        if v["id"]=="period-wrap":v.update(id="construction-and-blink",image=ref,role="Historical plate informs wrapped volume. Companion closeup of this actor with both eyes gently shut sets the lash seam, upper-lid crease and surrounding anatomical form.",limits="Different reference subjects and purposes; neither is a candidate frame or a full-speed blink.")
    (d/"independent-input.json").write_text(json.dumps(q,indent=2)+"\n");return d
if __name__=="__main__":
    import sys
    make(sys.argv[1],int(sys.argv[2]))
