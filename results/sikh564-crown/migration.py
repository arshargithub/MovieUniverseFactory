"""Review the crown operation boundary and ask the controller to reground its same task."""
import copy
from run import c,scope,TASK,here,write,bind,load
from movie_factory import production_contracts as contracts
from movie_factory import planning_pipeline as pp
from movie_factory.production_workflow import Blocked
with scope():
    state=c.state(TASK);b=state['brief']
    assert b['micro_unit555']['unit']=='crown'
    ops=b['production_contract397']['operations']
    recipe=load(ops[0]['recipe']['path'])
    assert contracts.native_operation(c.root,state,'dress',recipe,{},{})['produces']==['transport']
    for field in ('phase','unit','task','artistic-claim'):
        test=copy.deepcopy(state);r=copy.deepcopy(recipe)
        if field=='phase':r['edits'][0]['phase']='groom_surface_flow'
        if field=='unit':test['brief']['micro_unit555']['unit']='beard'
        if field=='task':test['task']='other'
        if field=='artistic-claim':test['brief']['production_contract397']['operations'][0]['produces']=['target_form']
        try:contracts.native_operation(c.root,test,'dress',r,{},{})
        except Blocked:continue
        raise AssertionError(field)
    rec=here/'planning-contract-review.json'
    if not rec.exists():write(rec,dict(unit='crown',prior=state['planning_engine'],engine=pp.engine_digest(),allowed='one existing crown dressing recipe; transport only',rejections=['other phase','other ordered unit','other task','artistic claim']))
    if state['planning_engine']!=pp.engine_digest():
        d=state['direction']
        c.reground(TASK,d['context_sources'],d['knowledge_task'],d['knowledge_digest'],'Reviewed exact crown contract, including rejection of other recipes, unit, task and artistic qualification. Replay full planning on same cycle and preserve direction and authority.','sikh564-confirm-crown-engine')
