"""Serial parent-package gates, independent of a pass-ending Director handoff."""
from . import output_review485 as eyes, pass_review, production_knowledge as pk, review_control as rc


def require(value, code):
    if not value:
        raise ValueError('ORDERED555_'+code)


def register(controller, task, definition, event_id, *, prepend_to=None):
    rc.binding(controller.root,definition)
    data=pk.read_json(controller.root,definition['path'])
    rc.binding(controller.root,data['authority'])
    units=data['units']
    require(data['task']==task and units and len({u['name'] for u in units})==len(units),'BAD_PACKAGE')
    recipes=[r for u in units for r in u['edit_recipes']]
    require(len(set(recipes))==len(recipes) and all(u['target'] and u['edit_recipes'] and u['references'] for u in units),'AMBIGUOUS_RECIPES')
    for u in units:
        for ref in u['references']:rc.binding(controller.root,ref)
    with controller.transaction() as con:
        existing=[e for e in eyes.events(con) if e['kind']=='ordered555_plan' and e['data']['task']==task]
        current = existing[-1]['data']['definition'] if existing else None
        if prepend_to is not None and current != definition:
            require(current == prepend_to and current is not None, 'STALE_PREDECESSOR')
            _, prior, clears = chain(controller.root, con, {'task': task})
            require(not clears and data['units'][1:] == prior['units'], 'PRESERVE_OPEN_PACKAGE')
            require(data.get('previous') == current and data['authority'] != prior['authority'], 'NEW_DIRECTION_REQUIRED')
        else:
            require(current is None or current == definition,'PACKAGE_ALREADY_REGISTERED')
        eyes.append(con,event_id,'ordered555_plan',dict(task=task,definition=definition))


def chain(root,con,state):
    events=eyes.events(con)
    plans=[e for e in events if e['kind']=='ordered555_plan' and e['data']['task']==state['task']]
    if not plans:return None
    bound=plans[-1]['data']['definition'];rc.binding(root,bound)
    plan=pk.read_json(root,bound['path'])
    clears=[]
    for event in events:
        row=event['data']
        if row.get('definition')!=bound:continue
        if event['kind']=='ordered555_reopen':
            pos=next((i for i,x in enumerate(clears) if x['unit']==row['unit']),None)
            require(pos is not None,'INVALID_REOPEN')
            clears=clears[:pos]
        elif event['kind']=='ordered555_clear':
            clears.append(row)
    require([x['unit'] for x in clears]==[u['name'] for u in plan['units'][:len(clears)]],'INVALID_ORDER')
    return bound,plan,clears


def reopen(controller,task,unit,finding,event_id):
    rc.binding(controller.root,finding)
    with controller.transaction() as con:
        state=controller._state(con,task)
        bound,plan,clears=chain(controller.root,con,state)
        require(any(row['unit']==unit for row in clears),'UNIT_IS_NOT_CLEARED')
        eyes.append(con,event_id,'ordered555_reopen',dict(task=task,definition=bound,unit=unit,evidence=finding))


def registered_package(root,con,state):
    active=chain(root,con,state)
    package=state.get('brief',{}).get('parent_package554',{})
    if len(package.get('outcomes',[]))>1:
        require(active is not None,'REGISTER_DEPENDENCIES_FIRST')
        require(package['outcomes']==[u['name'] for u in active[1]['units']],'CONFLICTING_ORDER')
    return active


def before_handoff(root,con,state,reason):
    if reason not in {'director_review','completed'}:return
    active=registered_package(root,con,state)
    if active:
        _,plan,clears=active
        require(len(plan['units'])==len(clears),'PARENT_HAS_OPEN_UNIT')
        for row in clears:
            eyes._receipt(root,con,row['receipt'],acceptance_required=False)


def register_method(controller, task, unit_name, recipe, window, event_id):
    """Bind a replacement recipe to the active unit and its finite method window."""
    from . import production_governance as gov, progress_checkpoints as checkpoints
    with controller.transaction() as con:
        state = controller._state(con, task)
        definition, plan, clears = chain(controller.root, con, state)
        require(len(clears) < len(plan['units']) and plan['units'][len(clears)]['name'] == unit_name,
                'METHOD_WRONG_UNIT')
        snapshot = gov.snapshot(con)
        entry = checkpoints.eligible(snapshot, task)
        require(entry and entry['window'] and entry['window']['id'] == window, 'METHOD_WINDOW_REQUIRED')
        method = entry['window']['method']
        pattern = entry['rule']['methods'][method]['recipe']
        require(recipe.get('operation') == 'nihang_patch' and recipe.get('edits') == pattern.get('edits'),
                'METHOD_RECIPE_MISMATCH')
        eyes.append(con, event_id, 'ordered555_alternative', dict(task=task, definition=definition,
                    unit=unit_name, recipe=pk.digest(recipe), window=window))


def before_edit(root,con,state,recipe,parent):
    if not recipe or recipe.get('operation') in {'nihang_render','nihang_frames','nihang_evidence517','nihang_save'}:return
    active=registered_package(root,con,state)
    if not active:return
    bound,plan,clears=active
    require(len(clears)<len(plan['units']),'CLOSED_PACKAGE')
    unit=plan['units'][len(clears)]
    digest = pk.digest(recipe)
    if digest not in unit['edit_recipes']:
        expected = dict(task=state['task'], definition=bound, unit=unit['name'], recipe=digest,
                        window=state['brief'].get('checkpoint569'))
        require(expected['window'] and any(event['kind'] == 'ordered555_alternative'
                and event['data'] == expected for event in eyes.events(con)), 'UPSTREAM_REVIEW_REQUIRED')
    require(state['brief'].get('micro_unit555')==dict(definition=bound,unit=unit['name']),'WRONG_OR_MISSING_UNIT')
    if clears:
        require(parent==clears[-1]['native'],'DEPENDENCY_NATIVE_MISMATCH')
        for previous in clears:
            eyes._receipt(root,con,previous['receipt'],acceptance_required=False)


def builder(controller,task,report,event_id):
    rc.binding(controller.root,report);r=pk.read_json(controller.root,report['path'])
    with controller.transaction() as con:
        st=controller._state(con,task);bound,plan,clears=chain(controller.root,con,st)
        unit=plan['units'][len(clears)]
        require(st['brief']['micro_unit555']==dict(definition=bound,unit=unit['name']) and r['unit']==unit['name'] and (r['task'],r['cycle'])==(task,st['cycle']),'BUILDER_SCOPE')
        require(r['candidate']['artifacts']['native'] and all(c['status']=='PASS' and c['observation'] and not pass_review.blocking(c) for c in r['checks']) and r['checks'],'BUILDER_OPEN')
        for b in r['candidate']['artifacts'].values():rc.binding(controller.root,b)
        eyes.append(con,event_id,'ordered555_builder',dict(task=task,cycle=st['cycle'],definition=bound,report=report))


def presented_reference(root, expected, records):
    if any(expected == row['image'] for row in records):
        return True
    # A reference role sheet can accompany a photograph. Only its complete,
    # checksum-verified text in the actual critic prompt counts as presented.
    # Visual files still require the exact image binding.
    path = rc.path(root, expected['path'])
    if path.suffix.lower() != '.md' or path.stat().st_size > 8192:
        return False
    rc.binding(root, expected)
    content = path.read_text().strip()
    return bool(content) and any(
        expected in row.get('role_sources', []) and content in row['role']
        for row in records
    )


def clear(controller,task,report,receipt,event_id):
    rc.binding(controller.root,report)
    r=pk.read_json(controller.root,report['path'])
    with controller.transaction() as con:
        st=controller._state(con,task);bound,plan,clears=chain(controller.root,con,st)
        unit=plan['units'][len(clears)];events=eyes.events(con)
        require(st['brief']['micro_unit555']==dict(definition=bound,unit=unit['name']),'CURRENT_SCOPE')
        real=eyes._receipt(controller.root,con,receipt,acceptance_required=False)
        req=next(e for e in events if e['kind']=='request' and e['data']['request']==real['request'])
        pkt=req['data']['packet']
        require(real['visual_verdict']=='PASS' and not real['stale_by_new_evidence'] and pkt['purpose']=='production'
            and real['candidate_digest']==pk.digest(r['candidate']) and real['domain']==unit['target'],'CRITIC_NOT_CLEAR')
        require(all(presented_reference(controller.root, ref, pkt['references']) for ref in unit['references']),'REFERENCES_MISSING')
        require(any(e['kind']=='ordered555_builder' and e['seq']<req['seq'] and e['data']==dict(task=task,cycle=st['cycle'],definition=bound,report=report) for e in events),'BUILDER_NOT_FIRST')
        queue=dict(candidate=r['candidate'],independent_critic_request=real['request'],pass_internal_review=report)
        checked=pass_review.validate(controller.root,con,st,queue)
        require(checked and checked['independent'],'FRESH_CRITIC_REQUIRED')
        eyes.append(con,event_id,'ordered555_clear',dict(task=task,cycle=st['cycle'],definition=bound,unit=unit['name'],
            report=report,receipt=receipt,native=r['candidate']['artifacts']['native'],director_approved=False))

def validate_static_queue(root,con,state,queue):
    """Offer a complete reviewed static package to its Director for first acceptance."""
    from . import quality_readiness511 as quality
    require(queue.get('status')=='AWAITING_DIRECTOR_STATIC_REVIEW' and queue.get('ordered_static555') is True,
            'STATIC_QUEUE_SCOPE')
    require(queue.get('director_approved') is False and queue.get('production_approved') is False
            and queue.get('open_visible_defects')==[], 'STATIC_PENDING_ONLY')
    require(not state['brief'].get('quality511',{}).get('motion_timing')
            and not any(c.get('human_av') for c in state['brief']['production_contract397']['criteria']), 'STATIC_ONLY')
    active=registered_package(root,con,state)
    require(active and len(active[1]['units'])==len(active[2]) and active[2],'PARENT_HAS_OPEN_UNIT')
    last=active[2][-1]
    require(queue.get('task')==state['task'] and queue.get('cycle')==state['cycle']==last['cycle']
            and last['native']==queue['candidate']['artifacts'].get('native')
            and queue.get('pass_internal_review')==last['report'], 'STATIC_FINAL_NATIVE')
    for row in active[2]:
        r=eyes._receipt(root,con,row['receipt'],acceptance_required=False)
        require(r['visual_verdict']=='PASS' and not r['stale_by_new_evidence'],'STATIC_REVIEW_OPEN')
    require(r['candidate_digest']==pk.digest(queue['candidate']) and queue.get('independent_critic_request')==r['request'],
            'STATIC_FINAL_CANDIDATE')
    if quality.policy(root,con):
        actual=quality.read(root,queue.get('quality511_review'))
        require(actual.get('candidate')==queue['candidate'],'STATIC_QUALITY_CANDIDATE')
        quality.guard(root,con,state,actual['candidate'],actual)
    require(pass_review.validate(root,con,state,queue),'STATIC_CRITIC_REQUIRED')
