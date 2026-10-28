"""Qualify one declared child from canonical, already reviewed native components.

No arbitrary proof-PASS input. This closes the multi-view aggregation gap:
individual runs remain immutable; the child consumes their actual output group.
"""
import copy
from . import production_knowledge as pk, production_contracts as pc, production_governance as gov
from .production_workflow import require
from .native_admission import Bridge


def collect(bridge,state):
    b=state['brief'];d=b['production_contract397'];scope=d['scope']
    require(scope['decision']=='split','GROUP_DECLARED_CHILD_REQUIRED')
    child=next(x for x in scope['children'] if x['id']==scope['current_child'])
    require(child['proof_kind'] in {'target_form','pose_form'},'GROUP_CANNOT_QUALIFY_AV')
    reqs={q['id']:q for q in b['requirements']}
    require(all(not reqs[k]['director_av'] for k in child['criteria']),'GROUP_CANNOT_QUALIFY_AV')
    runs=bridge.runs(state);require(set(child['operation_ids'])==set(runs),'GROUP_INCOMPLETE')
    artifacts={};natives=[];frames=[]
    for name in child['operation_ids']:
        run=runs[name];bridge.qualified(run)
        require(run['cycle']==state['cycle'] and run['fingerprint']==state['fingerprint'],'GROUP_WRONG_CANDIDATE')
        artifacts.update({name+':'+k:v for k,v in run['artifacts'].items()})
        if 'native' in run['artifacts']:natives.append(run['artifacts']['native'])
        if 'frame' in run['artifacts']:frames.append(run)
    require(len(natives)==1 and frames and all(x['parent']==natives[0] for x in frames),'GROUP_NATIVE_SOURCE_MISMATCH')
    last=bridge.review(runs[child['operation_ids'][-1]]['id'])
    require(all(last.get('requirement_outcomes',{}).get(k,{}).get('status')=='PASS' for k in child['criteria']),'GROUP_OUTCOME_NOT_PASSED')
    return child,dict(version='reviewed-group:'+state['task']+':'+str(state['cycle']),artifacts=artifacts),natives[0]


def qualify(controller,task,typed_review,event_id):
    state=controller.state(task);controller._fresh(state)
    require(state['stage']=='EXECUTING','GROUP_REVIEW_STAGE')
    bridge=Bridge(controller);child,candidate,native=collect(bridge,state)
    require(set(typed_review['criteria'])==set(child['criteria']),'GROUP_CRITERIA_CHANGED')
    require(all(e['binding'] in candidate['artifacts'].values() for e in typed_review['evidence'].values()),'GROUP_NONCANONICAL_EVIDENCE')
    bad,missing,features=pc.review(controller.root,state['brief'],candidate,typed_review,subset=child['criteria'])
    require(not bad and not missing and len(set(features))==1,'GROUP_TYPED_REVIEW_FAILED')
    d=state['brief']['production_contract397'];conditions=pc.child_proof(d,child['criteria'],child['proof_kind'],state['brief']['references'])
    proof=dict(id=event_id,task=task,cycle=state['cycle'],feature=features[0],validated_contract=pk.digest(d),
               conditions=dict(conditions,proof_kind=child['proof_kind'],candidate=pk.digest(candidate)),
               evidence={**candidate['artifacts'],'source_native':native})
    with controller.transaction() as con:
        current=controller._state(con,task)
        require(current['fingerprint']==state['fingerprint'] and current['cycle']==state['cycle'],'GROUP_STATE_CHANGED')
        gov.record_proof(controller.root,con,current,event_id,proof)
    return proof
