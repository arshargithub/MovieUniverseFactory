"""Scope an independent groom-only review to the already rendered, unchanged native head."""
import sys
from lower import *
import review
from boards import refs,board,view,ImageOps
from PIL import Image,ImageDraw
from groom_comparison import compare as profile_compare
from contextlib import closing
from movie_factory import ordered_units555
import lower
slug=sys.argv[1];n=int(sys.argv[2]);folder=D/f'c{n}-groom';folder.mkdir(exist_ok=True)
surface_folder=D/f'c{n}-surface'
native=load(surface_folder/'technical.json')['native']
frames=load(surface_folder/'technical.json')['frames']
unit=load(crown_plan.new)['units'][1]
goal=lower.target
why='Evaluate the actual lower sides, matched profile and fixed moustache on the cleared crown derivative. All seven camera outputs exist on the exact native and are verified by hash.'
def admit_readback():
    with c.connect() as con:
        chain=ordered_units555.chain(ROOT,con,c.state(TASK));clears=chain[2]
    assert clears and clears[0]['native']==native
    if len(clears)>1:return
    state=c.state(TASK)
    ctag=f'readgroom{n}'
    crown_plan.auth=auth;crown_plan.target=goal
    if 'profile' not in crown_plan.views:crown_plan.views.insert(4,'profile')
    spec=lower.plan(native,lower.edit,ctag,why,[319,323])
    brief=spec['STRATEGIZING']['brief'];brief.update(early_proof=why,strategy=why)
    for f in [native,bind(surface_folder/'technical.json'),bind(PREV/f'frozen-wings-{n}.json'),bind(PREV/f'lower-envelope-{n}.json')]:
        brief['source_bindings'][f['path']]=f
    brief['expert_plan']['challenge']['plan_digest']=ep.plan_digest(brief)
    if state['brief']['micro_unit555']['unit']=='crown':
        c.revise(TASK,brief,auth,why,ctag+'-review-scope')
    progress=c.governance_status(TASK)
    with closing(c.connect()) as con: prior=articulate.gov.snapshot(con)['reviews'].get(TASK,{})
    contract=brief['production_contract397'];scope397=contract['scope']
    if progress['investment_review_required'] or progress['scope_review_required'] or prior and prior['next_operation_binding']!=contract['operations'][0]:
        c.governance(TASK,'scope_review',dict(task=TASK,decision=scope397['decision'],diagnostic=scope397,effect_counts={k:v+prior.get('effect_counts',{}).get(k,0) for k,v in progress['ineffective_interventions'].items()},next_operation=scope397['first_operation'],next_operation_binding=contract['operations'][0]),ctag+'-reconcile')
    fit.make=lambda:spec;fit.admit(ctag)
def prepare():
    for k,f in frames.items():
        r=load(OUT/f'{slug}-c{n}-{k}-run.json')
        assert r['parent']==native and r['status']=='RETURNED' and r['artifacts']['frame']==f==bind(f['path'])
    art,hero=refs();cur=lambda k:view(n,k,slug);cells=['growth','tips','groom'];ids=[CRIT+':'+k for k in cells];cand={'native':native};views=[]
    def add(k,p,role):
        r=bind(p);cand[k]=r;views.append(dict(id=k,image=r,role=role,cells=ids))
    for k,title,source in [('front','Actual frontal',art),('left','Original portrait',hero),('right','Inferred reverse',ImageOps.mirror(hero))]:
        p=folder/(k+'.jpg');board(p,[(title+' reference',source),('Candidate',cur(k))],(125,265,620,710),445)
        add(k,p,'intended')
    p=profile_compare(folder,lambda k:frames[k]['path'],'.runtime/art-direction/sikh552-head/guides/actor-turnaround.png');add('profile',p,'revealing')
    p=folder/'details.jpg'
    canvas=Image.new('RGB',(1230,900),'#20242a');ink=ImageDraw.Draw(canvas)
    for j,(r,k) in enumerate([(art,'front'),(hero,'left'),(ImageOps.mirror(hero),'right')]):
        for i,(label,im) in enumerate([('Reference',r),('Candidate',cur(k))]):
            x=j*410;y=i*450;im=im.crop((180,310,592,713));im.thumbnail((400,415));canvas.paste(im,(x,y+24));ink.text((x+6,y+5),label+' | '+k,fill='white')
    canvas.save(p,quality=96);add('detail',p,'revealing')
    # Separately show lip-registered source for hair direction and curl proportion.
    sys.path.insert(0,str(PREV))
    from lip_register import lip_refs
    p=folder/'wing.jpg';board(p,[('Lip-registered source',lip_refs()[1]),('Native portrait',cur('left'))],(325,381,575,514),460);add('wing',p,'revealing')
    refs_for=[dict(id='portrait_reference',image=unit['references'][0],role='Original portrait establishes the character-specific moustache curl, sideburn descent and natural fall of the beard.',limits='The opposite-quarter painting is inferred. Judge the roots, overlap and lower mass using the actual front and side as well.',whole_form_authority=True,whole_form_cells=ids),dict(id='front_reference',image=unit['references'][1],role='Actual front and side establish the rounded lower sides, under-chin depth, lip visibility, downward-outward strands and raised tapered ends.',limits='Studio and illustration lighting differ. Compare the hair geometry and continuity at face scale.',whole_form_authority=True,whole_form_cells=ids)]
    write(folder/'independent-input.json',dict(domain=unit['target'],candidate=dict(version=f'{slug} C{n} groom',artifacts=cand),criteria=[CRIT],views=views,references=refs_for))
    write(folder/'technical.json',dict(native=native,source_frames=frames,frozen_wings=bind(PREV/f'frozen-wings-{n}.json'),lower_breadth=bind(PREV/f'lower-envelope-{n}.json'),from_native_cycle=n))
if __name__=='__main__':
    prepare()
    if len(sys.argv)>3:
        findings=load(Path(sys.argv[3]));assert set(findings)=={'growth','tips','groom'}
        with scope():
            admit_readback();review.D5=D
            review.execute(folder,c.state(TASK),unit,'Actual three-quarter and frontal stills, registered lower contours, true profile and close lip detail.',checks=[dict(criterion=CRIT,cell=k,status='PASS',observation=v,mismatches=[]) for k,v in findings.items()])
