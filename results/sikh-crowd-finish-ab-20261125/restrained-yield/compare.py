"""Replay the exact opening three times at film speed, with static matched crops."""
from pathlib import Path
from movie_factory import review_metadata456
from proof import D,P,write
from assemble import run
def make():
    old=P/'receiving-step/crowd-clearance-clean.mp4';new=D/'crowd-clearance-clean.mp4'
    prefix='trim=start_frame=24:end_frame=44,setpts=PTS-STARTPTS,crop=218:356:153:309,scale=390:636'
    font='/System/Library/Fonts/Supplemental/Arial.ttf'
    # Both panels have identical film coordinates. The tick stays above the original eye line.
    marker_x=round((.4673*540-153)*390/218)
    def panel(i,label):
        return f"[{i}:v]{prefix},drawbox=x={marker_x-1}:y=10:w=2:h=32:color=yellow@0.9:t=fill,pad=390:670:0:34:black,drawtext=fontfile={font}:text='{label}':fontsize=19:fontcolor=white:x=10:y=5[p{i}]"
    filters=panel(0,'Previous')+';'+panel(1,'Quieter step')+';[p0][p1]hstack,loop=loop=2:size=20:start=0,setpts=N/(24*TB)[v]'
    clean=D/'weight-comparison-clean.mp4'
    run(['-i',old,'-i',new,'-filter_complex',filters,'-map','[v]','-frames:v',60,'-an','-c:v','libx264','-crf',16,'-pix_fmt','yuv420p','-movflags','+faststart',clean])
    fm='comparison-map.json';write(fm,dict(fps=24,frames=[dict(index=i,frame=384+i%20,source_id='Sikh sequence') for i in range(60)]))
    out=D/'weight-comparison-numbered.mp4'
    if not out.exists():review_metadata456.annotate(Path.cwd(),str(clean),str(D/fm),str(out),clip_id='Edge guard',revision='C112 / C114',status='3 repeats at 24 fps')
if __name__=='__main__':make()
