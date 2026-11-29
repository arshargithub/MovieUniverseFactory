"""Native views through both solved photo cameras, alongside their original fit studies."""
from pathlib import Path
from PIL import Image,ImageDraw
from actor_interfaces import BG,card,read,camera
from order import load, OUT,G

def paired(folder,front,before_oblique,frame,show_layers=True,prior_oblique=None):
    plate=Image.new('RGB',(1380,1790 if show_layers else 875),BG)
    refs=[('fit-front.png',(314,324,458,418)),('fit-oblique.png',(174,318,307,409))]
    for i,(source,region) in enumerate(refs):
        actual=front if i==0 else before_oblique
        ref=read(G/source).resize((768,768),Image.Resampling.LANCZOS)
        current=read(actual)
        edge=(region[2]-region[0]-(region[3]-region[1]))//2
        region=(region[0],region[1]-edge,region[2],region[3]+edge)
        third=(Image.blend(ref,current,.5),'50% overlay in solved camera')
        if prior_oblique and i==1:
            assert camera(prior_oblique)==camera(actual)
            third=(read(prior_oblique),'Cleared rider before fitting')
        for j,(image,label) in enumerate(((ref,'Original facial fitting study'),(current,'Native rider | solved camera'),third)):
            card(plate,image,460*j,438*i,398,label,region)
        if show_layers:
            keys=('front-clay','front-pigment','source-front-bare') if i==0 else ('nasal-clay','nasal-pigment','source-oblique-bare')
            for j,(key,label) in enumerate(zip(keys,('Neutral material | surface','Unlit colour | pigment alone','Ordinary wearing material'))):
                assert camera(frame(key))==camera(actual)
                card(plate,read(frame(key)),460*j,890+438*i,398,label,region)
    dest=folder/'two-solved-nasal-studies.jpg'
    plate.save(dest,quality=96)
    return dest
