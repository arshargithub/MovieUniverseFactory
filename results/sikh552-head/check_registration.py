"""Inspect the final solve from both input cameras before interpreting the clay."""
from pathlib import Path
import json
from statistics import median
from PIL import Image, ImageDraw
from package import OUT, G, ROOT, load, save

def check(run):
    head=load(run["artifacts"]["snapshot"]["path"])["Sikh rider head"]
    summary=[]
    for view in head["views"]:
        guide=Image.open(ROOT/G/view["source"]).convert("RGB")
        draw=ImageDraw.Draw(guide)
        def displayed(p):
            return (float(p[0]),guide.height-1-float(p[1]))
        for pair in view["landmarks"]:
            a=displayed(pair["source_px"])
            b=displayed(pair["mesh_px"])
            draw.line([a,b],fill="yellow",width=2)
            draw.ellipse((a[0]-3,a[1]-3,a[0]+3,a[1]+3),outline="cyan",width=2)
            draw.line([(b[0]-3,b[1]),(b[0]+3,b[1])],fill="magenta",width=2)
        err=[p["residual_px"] for p in view["landmarks"]]
        dest=OUT/(Path(view["source"]).stem+"-registration.png")
        guide.save(dest)
        summary.append(dict(source=view["source"],median_pixels=median(err),max_pixels=max(err),overlay=str(dest),pins=len(err)))
    save("registration.json",summary)
    return summary

if __name__=="__main__":
    print(json.dumps(check(load(OUT/"fit-run.json")),indent=2))
