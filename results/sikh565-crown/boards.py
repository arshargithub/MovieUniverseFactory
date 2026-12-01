from sources import *
from PIL import ImageOps, ImageFont
def board(path,tiles,crop,width=430):
    tileh=round(width*(crop[3]-crop[1])/(crop[2]-crop[0]))
    plate=Image.new('RGB',(width*len(tiles),tileh+37),'#20242a')
    ink=ImageDraw.Draw(plate);font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',18)
    for i,(name,img) in enumerate(tiles):
        plate.paste(img.crop(crop).resize((width,tileh),Image.Resampling.LANCZOS),(width*i,37))
        ink.text((width*i+8,8),name,font=font,fill='white')
    plate.save(path,quality=96)
def make(n,slug):
    folder=d/f'{slug}-{n}-review';folder.mkdir(exist_ok=True)
    f,p=refs();old=lambda k:view(229,k);cur=lambda k:view(n,k,slug)
    for k,name,ref in [('left','Governing portrait',p),('front','Frontal construction study',f),('right','Mirrored design · inferred side',ImageOps.mirror(p))]:
        board(folder/f'{k}.jpg',[(name,ref),('Earlier crown · C229',old(k)),(f'New crown · C{n}',cur(k))],(83,17,689,535))
        board(folder/f'pair-{k}.jpg',[(name,ref),('Current native view',cur(k))],(72,8,696,665),470)
    board(folder/'three-views.jpg',[('Portrait',cur('left')),('Straight frontal',cur('front')),('Opposite three-quarter',cur('right'))],(84,14,684,731),450)
    board(folder/'controls.jpg',[(k,cur(k)) for k in ('rear','reveal','covered')],(10,6,755,754),350)
    return folder
if __name__=='__main__':make(int(sys.argv[1]),sys.argv[2])
