"""Bind the integrated static appearance to native sample evidence before handoff."""
import argparse
from order import *
from movie_factory import quality_readiness511 as quality
import sys
sys.path.insert(0,str(Path('results/sikh553-rider-beard').resolve()))
from adjudicate import write_once

def submit(slug,cycle):
    state=c.state(TASK)
    with closing(c.connect()) as con:
        _,plan,clears=ordered_units555.chain(ROOT,con,state)
    assert len(clears)==len(plan['units']) and state['cycle']==cycle
    folder=D5/f'{slug}-{cycle}-review'
    last=clears[-1];critic=load(folder/'independent/receipt.json');candidate=load(last['report']['path'])['candidate']
    final=last['native'];source=state['brief']['quality511']['source']
    assert critic['visual_verdict']=='PASS' and source==clears[-2]['native']
    def put(key,obj):
        dest=folder/(key+'.json');write_once(dest,obj);return bind(dest)
    def readback(native):
        loc=Path(native['path']).parent
        a=load(loc/'patch-evidence.json');s=load(loc/'snapshot.json')
        return {'Sikh rider head':s['Sikh rider head']['positions'],'facial groom':pk.digest(dict(curves=s['dressing']['beard_curves'],surface=a['facial_surface'])),
                'crown skin':s['dressing']['crown'],'released turban end':pk.digest(a['cloth_controls']['Uncovered']),
                'covered turban end':pk.digest(a['cloth_controls']['Cover tucked above left ear'])}
    before=readback(source);after=readback(final)
    # Both measurements come from the native worker, immediately before and
    # after fitting the face covering on the reopened shoulder asset.
    groom=load(Path(final['path']).parent/'patch-evidence.json')['groom_readback']
    assert groom['parent']['visible_objects']>0 and groom['parent']==groom['covered']
    before['facial groom']=groom['parent']['sha256'];after['facial groom']=groom['covered']['sha256']
    witness=put('readback-owners',dict(source=source,native=final,before=put('source-readback',before),after=put('candidate-readback',after)))
    changes=put('actual-changes',dict(candidate_digest=pk.digest(candidate),source=source,native=final,
        entities=[dict(id=k,changed=before[k]!=after[k],witness=witness) for k in before]))
    samples=[];media={}
    q=state['brief']['quality511']
    for conditions in q['evidence_conditions'][CRIT]['source']:
        f=conditions['frame'];name=(rh.VIEWS.get(f) or rh.CHECK_VIEWS[f][0]);r=load(OUT/f'{slug}-c{cycle}-{name}-run.json')
        assert r['status']=='RETURNED' and r['parent']==final
        img=r['artifacts']['frame'];folder2=Path(img['path']).parent
        sample=dict(id=name,conditions=conditions,image=img,native=final,frame_manifest=bind(folder2/'frames.json'),job=bind(folder2/'job.json'))
        quality.verify_sample(ROOT,sample,conditions);samples.append(sample)
        media[name]=dict(binding=img,candidate_digest=pk.digest(candidate))
    ids=[s['id'] for s in samples];obs=load(last['report']['path'])['checks'][0]['observation']
    qual=dict(contract_digest=pk.digest(q),changes=changes,evidence_inventory=put('review-samples',dict(candidate_digest=pk.digest(candidate),samples=samples)),
        closures=[],outcome=dict(status='PASS',observation=obs,counterexample='A plausible front wrap could shorten the real material, expose the beard, or merely hover beside the opposite ear.',evidence=ids))
    data=dict(candidate=candidate,quality511=qual,open_visible_defects=[],contract_checks397=[dict(id=CRIT,status='PASS',cells=[dict(id='source',status='PASS',evidence=ids)])],evidence=media)
    with closing(c.connect()) as con:quality.guard(ROOT,con,state,candidate,data)
    finalqueue=put('director-static-queue',dict(status='AWAITING_DIRECTOR_STATIC_REVIEW',ordered_static555=True,task=TASK,cycle=cycle,
        candidate=candidate,quality511_review=put('quality-review',data),pass_internal_review=last['report'],independent_critic_request=critic['request'],
        open_visible_defects=[],director_approved=False,production_approved=False))
    progress=c.governance_status(TASK)
    disposition=put('parent-disposition',dict(task=TASK,cycle=cycle,remaining=progress['remaining'],authority=plan['authority'],
        outcomes={row['unit']:dict(action='integrated',evidence=row['report']) for row in clears}))
    from learning_review import record
    record(folder)
    hand=c.handoff438(TASK,'director_review',dict(parent_disposition554=disposition,queue=finalqueue),'sikh555-'+slug+'-director-review')
    put('handoff',hand)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('slug');p.add_argument('cycle',type=int);a=p.parse_args()
    with scope():submit(a.slug,a.cycle)
