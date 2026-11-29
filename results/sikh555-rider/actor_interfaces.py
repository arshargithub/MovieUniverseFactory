"""Registered camera evidence for the ordinary and concealed right-shoulder interfaces."""
from pathlib import Path
import json
from PIL import Image, ImageDraw
import numpy as np
from covered_proof import BG,text

def read(p):return Image.open(p).convert('RGB')

def card(sheet, image, x, y, size, title, crop=None):
    if crop:image=image.crop(crop)
    image=image.resize((size,size),Image.Resampling.LANCZOS)
    sheet.paste(image,(x,y))
    text(ImageDraw.Draw(sheet),(x+3,y+size+3),title,17)

def camera(path):
    return json.loads((Path(path).parent/'frames.json').read_text())['frames'][0]['camera_matrix']

def shoulder(folder, frame, source, previous):
    root=frame('root-cutaway');under=frame('sideburn-under-wrap')
    assert camera(root)==camera(under)
    seam=read(root);ear=read(under)
    crop=(108,137,597,626)
    canvas=Image.new('RGB',(1330,957),BG)
    cards=[('shoulder-released','Right shoulder | full fall'),('shoulder-rear','Rear of the same shoulder'),
           ('reveal','Open face and crown'),('full-ear-drape','Right profile | worn')]
    for i,(key,label) in enumerate(cards[:3]):
        card(canvas,read(frame(key)),i*445,0,429,label)
    card(canvas,read(frame('full-ear-drape')),0,483,429,'Right side in costume')
    card(canvas,seam,445,483,429,'Right ear + shared edge in gold',crop)
    card(canvas,ear,890,483,429,'Identical camera | cotton removed',crop)
    one=folder/'whole-drape-and-actual-right-ear.jpg';canvas.save(one,quality=96)
    rev=Image.new('RGB',(1330,957),BG)
    for i,(key,label) in enumerate([('rear','Rear crown'),('shoulder-released','Whole released length'),('released-weave','Cotton on shoulder')]):
        card(rev,read(frame(key)),i*445,0,429,label)
    card(rev,seam,0,483,429,'Selvage | magnified',(162,241,535,614))
    card(rev,ear,445,483,429,'Same pixels | ear and sideburn',(162,241,535,614))
    card(rev,read(frame('full-ear-inspection')),890,483,429,'Exit and shoulder in one view')
    two=folder/'reverse-with-origin.jpg';rev.save(two,quality=96)
    # The original actor study and solved camera are registered before these
    # crops. The adjacent upstream render controls for a wardrobe-induced
    # facial change, distinct from shading differences against the study.
    current=frame('source-oblique-worn')
    assert camera(current)==camera(previous)==camera(frame('source-oblique-bare'))
    source_im=read(source).resize((768,768),Image.Resampling.LANCZOS)
    current_im=read(current);before=read(previous);bare=read(frame('source-oblique-bare'))
    face=None
    nose=(155,253,325,423)
    src=Image.new('RGB',(1296,1217),BG)
    for i,(im,lb) in enumerate(((source_im,'Original oblique facial study'),(bare,'Fitted head | cotton removed'),(current_im,'Head in the fitted turban'))):
        card(src,im,i*432,0,400,lb,face)
        comparison=before if i==1 else im
        label='Before wardrobe fitting | detail' if i==1 else lb+' | detail'
        card(src,comparison,i*432,441,400,label,nose)
    for i,(im,label) in enumerate(((bare,'Cotton and groom removed'),(current_im,'Same camera | worn'),(Image.blend(source_im,current_im,.5),'Study / worn | registered overlay'))):
        card(src,im,i*432,881,298,label,nose)
    extend=Image.new('RGB',(1296,1570),BG);extend.paste(src,(0,0))
    for i,(key,lb) in enumerate((('source-oblique-sideburn','Underlying ear and sideburn'),('source-oblique-worn','Same ear as worn'),('low-frontal-worn','Lower wearing angle'))):
        crop=(445,198,677,430) if i<2 else (271,280,449,458)
        card(extend,read(frame(key)),i*432,1220,303,lb,crop)
    three=folder/'registered-nose-and-facial-fit.jpg';extend.save(three,quality=96)
    return one,two,three

def lip_and_tip(folder, frame, source):
    original=read(source).resize((768,768),Image.Resampling.LANCZOS)
    bare=read(frame('source-oblique-bare'))
    worn=read(frame('source-oblique-worn'))
    plate=Image.new('RGB',(1230,1218),BG)
    for i,(im,label) in enumerate(((original,'Original facial study'),(bare,'Fitted face'),(worn,'Wearing the turban'))):
        card(plate,im,410*i,0,384,label)
        card(plate,im,410*i,427,384,label+' | tip and nostril',(151,242,344,435))
    for i,(key,label) in enumerate((('low-frontal-worn','Lower angle | nasal sill and lip'),('reveal','Exposed moustache and jaw'),('profile','True side | nose, lip and jaw'))):
        card(plate,read(frame(key)),i*410,854,321,label,(271,280,449,458) if key=='low-frontal-worn' else None)
    path=folder/'nose-lip-and-camera.jpg';plate.save(path,quality=96)
    return path

def exposed_actor(folder,frame,reference):
    """Keep the facial registration and concealed ear with the dressed portrait."""
    plate=Image.new('RGB',(1455,1350),BG)
    for i,(key,lb) in enumerate((('front','Front portrait'),('profile','True profile'),('reveal','Reveal lighting'))):
        card(plate,read(frame(key)),485*i,0,418,lb)
    study=read(reference).resize((768,768),Image.Resampling.LANCZOS)
    for i,(im,lb) in enumerate(((study,'Fitting study | oblique camera'),(read(frame('source-oblique-sideburn')),'Same camera | crown removed'),
                                (read(frame('source-oblique-worn')),'Turban worn'))):
        card(plate,im,485*i,456,418,lb)
    for i,(key,lb,region) in enumerate((('low-frontal-worn','Low angle | nostrils, sill and upper lip',(275,275,448,448)),
                                      ('source-oblique-worn','Oblique angle | far alar wall',(158,283,339,464)),
                                      ('sideburn-under-wrap','Right ear | hair roots under cloth',(240,153,527,440)))):
        card(plate,read(frame(key)),485*i,911,401,lb,region)
    path=folder/'exposed-actor-and-interfaces.jpg';plate.save(path,quality=95);return path
