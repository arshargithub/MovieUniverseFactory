"""Reinspect the disputed wearing angle with the unchanged native file and its cutaway together."""
import argparse
from PIL import Image,ImageDraw,ImageFont
from review import *
from pinna_probe import extent

def pair_review():
    original=D5/'worncontrol-67-review'
    folder=D5/'worncontrol-67-paired-review';folder.mkdir(exist_ok=True)
    q=load(original/'independent-input.json');native=q['candidate']['artifacts']['native']
    def frame(view):
        rec=load(OUT/f'worncontrol-c67-{view}-run.json')
        assert rec['status']=='RETURNED' and rec['parent']==native
        return Path(rec['artifacts']['frame']['path'])
    from inspection_plate import matched_profiles
    wide,detail,rear=matched_profiles(folder,frame,bind)
    for row in q['views']:
        value={'portrait':wide,'ear':detail,'rear':rear}.get(row['id'],row['image'])
        q['candidate']['artifacts'][row['id']]=row['image']=value
    q['candidate']['version']='shoulder native 67 with registered same-camera ordinary/revealed pairs'
    write_once(folder/'independent-input.json',q)
    write_once(folder/'technical.json',load(original/'technical.json'))
    return folder

if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--builder-observation');ns=a.parse_args()
    with scope():
        folder=pair_review()
        if ns.builder_observation:
            state=c.state(TASK);assert state['cycle']==67
            unit=next(u for u in load(definition)['units'] if u['name']=='shoulder')
            execute(folder,state,unit,ns.builder_observation)
