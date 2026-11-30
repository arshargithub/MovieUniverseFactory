from PIL import Image,ImageDraw
from plates import frame,folder,font
can=Image.new('RGB',(806,525),'#202831');d=ImageDraw.Draw(can)
guide=Image.open('results/sikh555-rider/graduated560-180-review/reference-and-native-profile.jpg').convert('RGB')
# Both columns of native comparisons use the identical crop in each camera.
for i,(slug,n) in enumerate([('graduated560',180),('jawrelief561',185)]):
    for j,(view,box) in enumerate([('profile',(218,375,423,576)),('right',(322,392,527,593))]):
        x,y=268*(i+1),257*j
        label=('Profile' if j==0 else 'Three-quarter')+f' · C{n}'
        d.text((x+5,y+7),label,font=font,fill='white')
        can.paste(frame(slug,n,view).crop(box).resize((223,218)),(x+5,y+33))
d.text((6,7),'Profile reference',font=font,fill='white')
can.paste(guide.crop((73,316,278,517)).resize((223,218)),(5,33))
d.text((6,264),'Painted appearance reference',font=font,fill='white')
p=Image.open('results/sikh555-rider/graduated560-180-review/approved-portrait-crop.png').convert('RGB')
w,h=p.size
# Preserve the whole head in the oblique direction painting.
p.thumbnail((254,218))
can.paste(p,(6,290))
can.save(folder/'final-comparison.jpg',quality=96)
