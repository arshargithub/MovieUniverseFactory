"""Freeze the retained native and the exact four native-view panels for the critic."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path('results/sikh552-head').resolve()))
from fit import *
from contact import board, frame, D
from adjudicate import examine,write_once
def prepare():
    d=D/'retained-cheek'
    d.mkdir(exist_ok=True)
    p='c21-cheek'
    def make(name,labels,w=400,columns=2,crop=None):
        dest=d/(name+'.jpg')
        board(dest,[(frame(p,n),l) for n,l in labels],columns,w,crop)
        return bind(dest)
    front=make('uncovered',[('front','Front'),('left','Rider’s right cheek'),('right','Opposite cheek'),('profile','Profile')])
    rear=make('one-cloth',[('rear','Released · rear'),('released-tail','Released · rear three-quarter'),('covered-tail','Covered · same angle'),('covered','Covered · front three-quarter')])
    cheek=make('roots',[('left','Rider’s right cheek'),('right','Opposite cheek')],420,2,(178,300,606,607))
    hero=make('reveal',[('reveal','Warm reveal light'),('covered','Neutral fitting light')])
    native=load(OUT/'cheek-c21-dress-run.json')['artifacts']['native']
    proof=load(Path(native['path']).parent/'patch-evidence.json')
    old_snap=load(load(OUT/'jaw-c19-dress-run.json')['artifacts']['snapshot']['path'])
    new_snap=load(load(OUT/'cheek-c21-dress-run.json')['artifacts']['snapshot']['path'])
    assert new_snap['Sikh rider head']['positions']==old_snap['Sikh rider head']['positions']
    assert proof['central_hair_clearance']>.012 and len(proof['tail']['shared_root'])==11
    views=['front','left','right','profile','rear','rear-oblique','covered','reveal','released-tail','covered-tail']
    for name in views:
        run=load(OUT/f'cheek-c21-{name}-run.json')
        assert run['status']=='RETURNED' and run['parent']==native
    tech=dict(native=native,source=bind(OUT/'jaw-c19-dress-run.json'),source_geometry_identical=True,
              exact_render_count=len(views),central_hair_clearance=proof['central_hair_clearance'],cloth=proof['tail'],
              limitation='Endpoints only. No held-out dynamic or material-length proof is implied.')
    write_once(d/'technical.json',tech)
    candidate=dict(version='Retained C21 rooted cheeks; C23 lower-lock experiment withheld',artifacts=dict(native=native,uncovered=front,cheek_roots=cheek,cloth=rear,reveal=hero))
    ids=['uncovered','cheek_roots','cloth','reveal']
    q=dict(candidate=candidate,criteria=[CRIT],domain='Static fitting of the recurring Sikh rider. Evaluate the actual beard skin transition, jaw and ends against the approved portrait. Inspect whether an indigo cloth end can be seen emerging behind the ear when released, and how it reads across the face when covered. Report separately what the stills can establish. This is a floating head study.',
        views=[dict(id=n,role='intended' if n in ('uncovered','reveal') else 'revealing',cells=[CRIT+':source'],image=candidate['artifacts'][n]) for n in ids],
        references=load(OUT/'jaw-19/independent-input.json')['references'])
    # Use the genuine historical cloth plate; blink construction is outside this proof.
    q['references'][2]=dict(id='tied-wrap',image=bind(G/'falcon-paired-wrap-p129.png'),role='Historical wrapped rear construction; portrait controls the loose-tail design.',limits='Historical example cannot establish the shape of this rider’s individual free end.')
    write_once(d/'independent-input.json',q)
    s=c.state(TASK)
    write_once(d/'builder-review.json',dict(cycle=s['cycle'],native_cycle=21,native=native,
        observations=['Matched left oblique shows the old clump becoming a more gradual hairline. Beard and original facial vertices survive the covered and released checks.',
                      'The chin still ends in a dense almost continuous hem. C23 was internally rejected for forming a separate woven-looking band around the bottom.',
                      'Released-end geometry shares an edge with the turban. In the actual rear angles it reads as a skinny strip and does not supply the full drape of the portrait.'],scope='Uncovered and covered stills only. Quality is developmental.'))
    return d
if __name__=='__main__':
    with scope():
        d=prepare()
        if '--critic' in sys.argv:examine(d,'-retained-c21')
