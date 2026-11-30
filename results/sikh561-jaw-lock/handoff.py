from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from plates import frame, folder, font
guide=Image.open('results/sikh555-rider/graduated560-180-review/reference-and-native-profile.jpg').convert('RGB')
box=(78,319,254,516)
can=Image.new('RGB',(810,500),'#202831')
draw=ImageDraw.Draw(can)
for i,(label,im) in enumerate([('Profile study',guide.crop(box)),('Starting beard · C180',frame('graduated560',180,'profile').crop((223,378,399,575))),('Single guide · C181',frame('jawlock561',181,'profile').crop((223,378,399,575))),('Study directions · C182',frame('jawflow561',182,'profile').crop((223,378,399,575))),('Support removed · C183',frame('jawinset561',183,'profile').crop((223,378,399,575))),('C183 · three-quarter',frame('jawinset561',183,'right').crop((388,395,564,592)))]):
    x=270*(i%3);y=250*(i//3)
    draw.text((x+7,y+7),label,font=font,fill='white')
    w,h=im.size
    pic=im.resize((round(w*213/h),213),Image.Resampling.LANCZOS)
    can.paste(pic,(x+5,y+32))
can.save(folder/'lock-trials.jpg',quality=96)
