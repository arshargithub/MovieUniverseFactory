from resume import *
from movie_factory.adapters.blender import sikh_rider_head as rh
auth=bind(D/'director.txt')
with scope():
    auth50=emit('additional-50.json',dict(decision='approve_additional_corrections',task=TASK,additional_corrections=50,prior_cycle=21,prior_max_corrections=100,human_source=auth,director_reply='approving another 50 cycles',question='Increase the existing local rider allocation by 50.'))
    route='sikh553-additional-50'
    c.route_request(route,dict(text='approving another 50 cycles',operations=['code'],amendment_task=TASK,authority=auth50,rationale='Record the Director top-up for the existing actor.'))
    production_allowance.extend(c,TASK,route,auth50,route+'-applied')
    for name,old_n in [('release01',1200),('trailer01',1200),(CAP,100),(FAMILY,100)]:
        a=emit('allocation-'+name+'.json',dict(decision='approve_governance_allocation',node=name,old_limit=old_n,new_limit=old_n+50,human_source=auth))
        c.governance(TASK,'allocation',dict(node=name,limit=old_n+50,authority=a),route+'-'+name)
    proposed=load(OUT/'next-groom-proof/PROPOSED.json')['authoring_recipes']
    recipes=[pk.digest(load(b['path'])) for b in proposed]+[b['sha256'] for b in proposed]
    recipes += [pk.digest(dict(operation='nihang_render',frame=f,view=rh.VIEW,**rh.PROFILE)) for f in list(rh.VIEWS)+list(range(319,336))]
    a=dict(node=FAMILY,limit=3,acknowledges_retirement=True,operations=['construction','native_transport','review'],recipes=recipes,new_variants=False,renew_automatically=False)
    bound=emit('three-method-exception.json',dict(decision='approve_governance_exception',task=TASK,human_source=auth,assignment=a))
    c.governance(TASK,'exception',dict(assignment=a,authority=bound),'sikh553-specific-three')
    print('150 authorized. Three recipe-scoped trials.')
