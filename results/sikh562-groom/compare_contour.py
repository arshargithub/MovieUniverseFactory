"""Inspect actual hair and neck owners at the silhouette in native beauty and ID views."""
import json,sys
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from mouth import frame,warp,REF,M,B
D=Path(__file__).resolve().parent
def plate(coloured,number,beauty,bnum):
    side=Image.open('results/sikh555-rider/graduated560-180-review/reference-and-native-profile.jpg').crop((0,0,488,654))
    font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',17)
    box=Image.new('RGB',(900,522),'#202831');d=ImageDraw.Draw(box)
    for j,(name,crop,r) in enumerate([('front',(216,495,537,710),warp(REF,M,B)),('profile',(149,397,458,705),side)]):
        refbox=crop if j==0 else (4,338,313,646)
        for i,(label,pic,roi) in enumerate([('Reference '+name,r,refbox),('Native '+name,frame(beauty,bnum,name),crop),('Actual layer IDs',frame(coloured,number,name),crop)]):
            pic=pic.crop(roi);pic.thumbnail((294,225));xx=300*i;yy=261*j
            d.text((xx+6,yy+4),label,font=font,fill='white');box.paste(pic,(xx+(300-pic.width)//2,yy+30))
    box.save(D/f'terminal-owners-{number}.jpg',quality=96)
if __name__=='__main__':plate(sys.argv[1],int(sys.argv[2]),sys.argv[3],int(sys.argv[4]))
