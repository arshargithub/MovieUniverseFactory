"""Pair native surface, unlit pigment and ordinary lighting through the same solved camera."""
import argparse
from pathlib import Path
from PIL import Image
from actor_interfaces import BG,card,camera,read
from review import D5,OUT,load,bind,write_once,scope,c,TASK,definition,execute

def build(slug,cycle):
    original=D5/f'{slug}-{cycle}-review'
    folder=D5/f'{slug}-{cycle}-material-review';folder.mkdir(exist_ok=True)
    request=load(original/'independent-input.json')
    owner=request['candidate']['artifacts']['native']
    def frame(name):
        run=load(OUT/f'{slug}-c{cycle}-{name}-run.json')
        assert run['status']=='RETURNED' and run['parent']==owner
        return Path(run['artifacts']['frame']['path'])
    shot=frame('source-oblique-bare')
    layers=('nasal-clay','nasal-pigment','source-oblique-bare')
    assert all(camera(frame(key))==camera(shot) for key in layers)
    crop=(153,286,311,444)
    plate=Image.new('RGB',(1440,1359),BG)
    sources=[
        ('.runtime/art-direction/sikh552-head/guides/fit-oblique.png','Facial study | registered reference'),
        (frame('source-oblique-worn'),'Dressed rider | same camera'),
        (frame('low-frontal-worn'),'Lower angle | nostrils and sill')]
    for i,(path,label) in enumerate(sources):
        photo=read(path).resize((768,768),Image.Resampling.LANCZOS)
        card(plate,photo,480*i,0,417,label,(244,256,463,475) if i==2 else None)
    labels=('Neutral clay | surface and lighting','Unlit diffuse | skin pigment alone','Wearing material | ordinary lighting')
    before=Path('.runtime/factory-native')
    for i,(key,label) in enumerate(zip(layers,labels)):
        past=before/f'sikh552-rider-face-turban-c127-nosesection127-{key}/frame.png'
        if key=='source-oblique-bare':
            past=before/'sikh552-rider-face-turban-c126-alarwall126-source-oblique-bare/frame.png'
        assert camera(past)==camera(shot)
        card(plate,read(past),i*480,453,413,'Before | '+label,crop)
        card(plate,read(frame(key)),i*480,906,413,'Current | '+label,crop)
    output=folder/'registered-material-and-form.jpg';plate.save(output,quality=96)
    for v in request['views']:
        if v['id']=='junction':
            v['image']=request['candidate']['artifacts']['junction']=bind(output)
    request['candidate']['version']=f'Exposed rider C{cycle} with matched clay, diffuse-only and ordinary nasal views'
    write_once(folder/'independent-input.json',request)
    write_once(folder/'technical.json',load(original/'technical.json'))
    return folder

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('slug');parser.add_argument('cycle',type=int);parser.add_argument('--builder-observation')
    args=parser.parse_args()
    with scope():
        state=c.state(TASK);assert state['cycle']==args.cycle
        folder=build(args.slug,args.cycle)
        if args.builder_observation:
            unit=next(row for row in load(definition)['units'] if row['name']=='beard')
            execute(folder,state,unit,args.builder_observation)
