"""Retain the exact reviewed native and assemble a compact Director comparison from its own cameras."""
from pathlib import Path
import argparse, os, shutil, sys, tempfile
from order import D5, OUT, bind, load, write
sys.path.insert(0,str(Path('results/sikh553-rider-beard').resolve()))
from contact import board

def retain(slug,cycle):
    folder=D5/f'{slug}-{cycle}-review'
    queue=load(folder/'director-static-queue.json')
    assert queue['status']=='AWAITING_DIRECTOR_STATIC_REVIEW' and (folder/'handoff.json').is_file()
    native=queue['candidate']['artifacts']['native']
    src=Path(native['path'])
    dependency_manifest=src.parent/'dependencies.json'
    if load(dependency_manifest)['bindings']:
        raise ValueError('Review external file references before moving this native asset')
    dest=Path('asset-library/characters/sikh-rider/head')/f'rider-head-and-pagg-c{cycle}.blend'
    if not dest.exists():
        dest.parent.mkdir(parents=True,exist_ok=True)
        with tempfile.NamedTemporaryFile(dir=dest.parent,delete=False,suffix='.part') as temp:
            with src.open('rb') as stream:shutil.copyfileobj(stream,temp)
        tmp=Path(temp.name)
        if bind(tmp)['sha256']!=native['sha256']:raise ValueError('Copy differed from the reviewed file')
        os.link(tmp,dest)
        tmp.unlink()
    if bind(dest)['sha256']!=native['sha256']:raise ValueError('Retained file differs from the reviewed native')
    def frame(tag):
        run=load(OUT/f'{slug}-c{cycle}-{tag}-run.json')
        if run['parent']!=native:raise ValueError('Review camera belongs to a different file')
        return Path(run['artifacts']['frame']['path'])
    board(folder/'director-portrait.jpg',[(frame('reveal'),'Released'),(frame('face-frontal'),'Covered')],2,600)
    board(folder/'director-drape.jpg',[(frame('shoulder-released'),'Released at the right shoulder'),(frame('shoulder-covered'),'Same cloth drawn across the face'),(frame('rear'),'Back of the turban'),(frame('ear-covered'),'Left temple and tuck')],2,440)
    comparisons=[]
    for camera in ('reveal','profile'):
        old=load(OUT/f'cheek-c21-{camera}-run.json')['artifacts']['frame']
        before=Path(old['path'])
        after=frame(camera)
        if bind(before)!=old or load(before.parent/'job.json')['recipe']!=load(after.parent/'job.json')['recipe']:
            raise ValueError('Groom comparison requires verified images and matching shot recipes')
        if (before.parent/'frames.json').exists():
            old_view=load(before.parent/'frames.json')['frames'][0]['camera_matrix']
            if old_view!=load(after.parent/'frames.json')['frames'][0]['camera_matrix']:
                raise ValueError('Groom comparison cameras have diverged')
        comparisons.extend(((before,'Earlier groom | '+camera),(after,'Current groom | '+camera)))
    board(folder/'director-beard.jpg',comparisons,2,450)
    write(folder/'retained.json',dict(reviewed_native=native,asset=bind(dest),checked_dependencies=bind(dependency_manifest),portrait=bind(folder/'director-portrait.jpg'),wardrobe=bind(folder/'director-drape.jpg'),groom_comparison=bind(folder/'director-beard.jpg')))
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('slug');ap.add_argument('cycle',type=int);args=ap.parse_args();retain(args.slug,args.cycle)
