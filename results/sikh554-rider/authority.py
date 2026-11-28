import sys
from pathlib import Path
sys.path.insert(0,str(Path('results/sikh552-head').resolve()))
from package import *
from movie_factory.adapters.blender import sikh_rider_head as rh
D=Path('results/sikh554-rider')
PHASES=('continuous_follicles','tapered_wave_groups','cotton_material_path','dressed_endpoint_review','groom_surface_flow','garment_drape_finish')
def edit(phase):return dict(kind='sikh_rider_surface_loft',target='Sikh rider head',phase=phase)
def write(path, v):
    path.write_text(json.dumps(v,indent=2)+'\n')
    return bind(path)
if __name__=='__main__':
    with scope():
        recipes=[pk.digest(dict(operation='nihang_patch',frame=310,**rh.PROFILE,edits=[edit(p)])) for p in PHASES]
        recipes += [pk.digest(dict(operation='nihang_render',view=rh.VIEW,frame=f,**rh.PROFILE)) for f in range(310,344)]
        s=c.governance_status(TASK)
        n=s['remaining']
        a=dict(node=FAMILY,limit=n,acknowledges_retirement=True,operations=['construction','native_transport','review'],recipes=recipes,new_variants=False,renew_automatically=False)
        b=write(D/'package-assignment.json',dict(decision='approve_governance_exception',task=TASK,human_source=bind(D/'director.txt'),assignment=a,scope='Only the named strand-groom and one-panel cloth interventions, their corrections and exact views. No automatic renewal of older hair card or stretch-morph methods.'))
        c.governance(TASK,'exception',dict(assignment=a,authority=b),'sikh554-grant-successors')
        print(n)
