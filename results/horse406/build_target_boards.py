"""Existing-media planning boards only: crops/labels; no invented target rendering."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageOps
r=Path(__file__).resolve().parents[2];o=r/'results/horse406'
font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',17);small=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',14)
def cell(board,index,path,box,heading,footer):
 im=Image.open(r/path).convert('RGB')
 if box:im=im.crop(box)
 im.thumbnail((302,326),Image.Resampling.LANCZOS)
 x=index*320;board.paste(im,(x+(320-im.width)//2,48+(326-im.height)//2));d=ImageDraw.Draw(board);d.text((x+9,13),heading,font=font,fill='#f4f1e9');d.text((x+9,382),footer,font=small,fill='#f4f1e9')
def board(name,items):
 im=Image.new('RGB',(960,412),'#252a30')
 for i,args in enumerate(items):cell(im,i,*args)
 im.save(o/name,quality=94)
board('task1-current-and-reference.jpg',[
 ('results/horse405/existing-shot-02.png',None,'1  Current shot: descent','Existing accepted-motion clip'),
 ('.runtime/factory-native/sikh374-appearance-c124-side/frame-0339.png',(185,150,370,390),'2  Current: projecting edge','Same early flat-chest lineage'),
 ('.runtime/art-direction/sikh379-references/cavalo-rear.jpg',(1450,1350,2950,3300),'3  Target: attached contour','Anatomy reference; different pose')])
board('task2-current-and-reference.jpg',[
 ('.runtime/factory-native/sikh363-appearance-c113-chest_front/frame-0327.png',(160,150,470,500),'1  Current: smooth flat chest','Original early repair; frame327'),
 ('.runtime/art-direction/sikh381-references/stud-rear.jpg',(1210,650,1940,1410),'2  Target: modest chest volume','Real horse; frontal attachment'),
 ('.runtime/art-direction/sikh379-references/cavalo-rear.jpg',(1450,1350,2950,3300),'3  Target: connected shoulder','Real horse; side attachment')])
