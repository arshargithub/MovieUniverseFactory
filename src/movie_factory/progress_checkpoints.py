"""Defect-specific, prepaid method tests. Governance evidence, never artistic acceptance."""
import json

from . import production_knowledge as pk, review_control as rc
from . import production_governance as gov

REGISTRY = 'docs/knowledge/checkpoints/methods.json'
PERIOD = 20


def outcome(*, judgeable, retained):
    if retained:
        return 'retained'
    return 'miss' if judgeable else 'technical'


def after_window(misses, result):
    if result == 'retained':
        return 0, 'advance'
    if result == 'technical':
        return misses, 'recover'
    return misses + 1, 'retired' if misses >= 1 else 'reassess'


def eligible(s, task):
    return s.get('checkpoint_tasks', {}).get(task)


def replay(s, kind, d):
    task = d['task']
    if kind == 'checkpoint_enroll':
        s.setdefault('checkpoint_tasks', {})[task] = dict(**d, window=None, methods={},
            used_proofs=[], retained=[], spent_since_review=0)
        return
    entry = s['checkpoint_tasks'][task]
    if kind == 'checkpoint_parent_extension':
        rule=entry['rule']
        for method in rule['methods'].values():
            method.setdefault('total_limit', rule['ceiling'])
        rule['ceiling']=d['ceiling']
    elif kind == 'checkpoint_advance_unit':
        previous=entry['methods'][d['from_method']]
        previous.update(state='unit_complete',last_close=d['id'])
        entry.setdefault('ordered_handoffs',{})[d['method']]={'plan':d['plan'],'receipt':d['receipt'],'next_unit':d['next_unit']}
        entry['window']=None
        entry['rule']['methods'][d['method']]=d['configuration']
    elif kind == 'checkpoint_reallocate':
        entry['rule']['methods'][d['method']] = d['configuration']
    elif kind == 'checkpoint_open':
        entry['window'] = d
        entry['methods'].setdefault(d['method'], dict(misses=0, state='active'))
    elif kind == 'checkpoint_close':
        method = entry['methods'][d['method']]
        method['misses'], method['state'] = after_window(method['misses'], d['result'])
        method['last_close']=d['id']
        if d['result'] == 'retained':
            entry['used_proofs'].append(d['proof'])
            entry['retained'].append(d['proof'])
        entry['window'] = None
    elif kind == 'checkpoint_investment':
        if d['periodic']:
            entry['spent_since_review'] = 0
        entry['retained']=[i for i in entry['retained'] if i not in d['invalid']]
        if d['decision']=='pivot':
            entry['methods'][d['method']]['state']='retired'
            entry['window']=None


def extend_parent(con, task, previous, additional, declaration, decision, event):
    """Carry a signed extension into the matching outer checkpoint ceiling."""
    entry=eligible(gov.snapshot(con),task)
    gov.need(entry and declaration==entry['rule']['ceiling']==previous
             and type(additional) is int and additional>0,'CHECKPOINT_EXTENSION_SCOPE')
    return gov.append(con,event,'checkpoint_parent_extension',dict(
        task=task,prior=previous,ceiling=previous+additional,authority=decision))


def enroll(root, con, state, ident, data):
    task = state['task']
    gov.need(not con.execute('SELECT 1 FROM heavy_job').fetchone(), 'ACTIVE_JOB')
    s = gov.snapshot(con)
    policy = data['policy']
    gov.need(policy['path'] == REGISTRY, 'CHECKPOINT_POLICY')
    rc.binding(root,policy)
    config = pk.read_json(root,REGISTRY)
    if 'adoption' in config:
        rc.binding(root,config['adoption'])
    rule = config['tasks'][task]
    t = s['tasks'][task]
    gov.need(not eligible(s,task) and rule['feature'] in t['features'], 'CHECKPOINT_ENROLLMENT')
    rc.binding(root, rule['baseline'])
    rc.binding(root, rule['authority'])
    if 'prior_review' in rule:
        rc.binding(root, rule['prior_review'])
    gov.need(rule['ceiling']<=state['max_corrections'] and t['node']==rule['node'], 'CHECKPOINT_BOUNDS')
    gov.need(not any(e['rule']['defect']==rule['defect'] and e['rule']['node']==rule['node']
                     for e in s.get('checkpoint_tasks',{}).values()),'CHECKPOINT_DEFECT_ALREADY_TRACKED')
    gov.need(rule['targets'] and rule['protected'] and
             all(isinstance(v,list) and v for v in rule['targets'].values()), 'CHECKPOINT_CRITERIA')
    signatures=[pk.digest(m['recipe']) for m in rule['methods'].values()]
    gov.need(bool(signatures) and not set(rule['methods']).intersection(rule['retired'])
             and all(type(m['limit']) is int and 0<m['limit']<=m.get('total_limit',rule['ceiling'])
                     for m in rule['methods'].values()), 'CHECKPOINT_METHOD_BUDGET')
    gov.need(len(set(signatures))==len(signatures) and all('operation' in v['recipe']
             for v in rule['methods'].values()),'CHECKPOINT_DISTINCT_METHODS')
    return gov.append(con,ident,'checkpoint_enroll',dict(task=task,rule=rule,
                      policy=policy,after_cycle=state['cycle']))


def charged(s, entry):
    w = entry['window']
    return [v for v in s['cycles'].values() if v.get('checkpoint_window')==w['id']
            and v['task']==entry['task']]


def status(s, task):
    e=eligible(s,task)
    invalid = [i for i in e['retained'] if not live_proof(s,task,i)]
    w=e['window']
    due=e['spent_since_review']>=PERIOD
    all_retained=all(any(set(claims)<=set(s['proofs'][i]['conditions'].get('criteria485',[]))
                         for i in e['retained'] if live_proof(s,task,i))
                     for claims in e['rule']['targets'].values())
    available = []
    for name, limits in e['rule']['methods'].items():
        used = sum(v.get('checkpoint_method') == name and v['task'] == task for v in s['cycles'].values())
        if e['methods'].get(name, {}).get('state') not in ('retired','unit_complete') and used < limits.get('total_limit',e['rule']['ceiling']):
            available.append(name)
    if all_retained and not invalid and not w:
        action='scoped_targets_met'
    elif due:
        action='investment_review'
    elif invalid:
        action='reassess_regression'
    elif not w:
        action='select_window' if available else 'reallocate'
    elif len(charged(s,e))>=w['limit']:
        action='judge_window'
    else:
        action='continue'
    return dict(defect=e['rule']['defect'],feature=e['rule']['feature'],action=action,
                method=w['method'] if w else None,window=w['id'] if w else None,
                spent_in_window=len(charged(s,e)) if w else 0,
                limit=w['limit'] if w else None,spent_since_investment=e['spent_since_review'],
                methods=e['methods'],available_methods=available,invalid_proofs=invalid)


def live_proof(s,task,ident):
    proof=s['proofs'].get(ident)
    if not proof or not proof['valid'] or proof['task']!=task:
        return False
    capability = next(n for n in gov.ancestors(s,s['tasks'][task]['node']) if s['nodes'][n]['kind']=='capability')
    cutoff = max(s.get('regression_sequence',{}).get(peer+':'+proof['feature'],-1)
                 for peer, t in s['tasks'].items() if capability in gov.ancestors(s,t['node']))
    return proof['qualified_sequence']>cutoff


def record(root,con,state,ident,action,data):
    if action=='checkpoint_enroll':
        return enroll(root,con,state,ident,data)
    task=state['task'];s=gov.snapshot(con);e=eligible(s,task)
    gov.need(e is not None,'CHECKPOINT_NOT_ENROLLED')
    rule=e['rule'];w=e['window'];st=status(s,task)
    gov.need(not con.execute('SELECT 1 FROM heavy_job').fetchone(),'ACTIVE_JOB')
    if action=='checkpoint_advance_unit':
        from . import ordered_units555 as ordered, output_review485 as eyes
        gov.need(w and w['id']==data['window'] and st['action'] in ('continue','judge_window'),
                 'CHECKPOINT_CURRENT_WINDOW_REQUIRED')
        package=ordered.registered_package(root,con,state)
        gov.need(package and 0<len(package[2])<len(package[1]['units']), 'CHECKPOINT_ORDERED_SUCCESSOR')
        definition,plan,clears=package
        cleared=clears[-1]
        next_unit=plan['units'][len(clears)]
        gov.need(cleared['cycle']==state['cycle'] and cleared['receipt']==data['receipt']
                 and cleared['definition']==definition and cleared['unit']==state['brief']['micro_unit555']['unit']
                 and next_unit['name']==data['next_unit'], 'CHECKPOINT_CURRENT_UNIT_CLEARANCE')
        receipt=eyes._receipt(root,con,cleared['receipt'],acceptance_required=False)
        gov.need(receipt['visual_verdict']=='PASS' and not receipt['stale_by_new_evidence'],
                 'CHECKPOINT_STALE_UNIT_CLEARANCE')
        rc.binding(root,cleared['native'])
        cycles=charged(s,e)
        gov.need(any(v['cycle']==state['cycle'] for v in cycles)
                 and all(v['completed'] for v in cycles if v['cycle']!=state['cycle']),
                 'CHECKPOINT_UNRESOLVED_CYCLES')
        rc.binding(root,data['plan'])
        transfer=pk.read_json(root,data['plan']['path'])
        gov.need(transfer['definition']==definition and transfer['parent']==cleared['native']
                 and transfer['next_unit']==next_unit['name'] and transfer['target']==next_unit['target'],
                 'CHECKPOINT_UNIT_HANDOFF_SCOPE')
        method=transfer['method']
        recipe=transfer['recipe']
        original=transfer['base_recipe']
        gov.need(pk.digest(original) in next_unit['edit_recipes'] and len(original.get('edits',[]))==1
                 and len(recipe.get('edits',[]))==1 and isinstance(recipe['edits'][0],dict)
                 and all(recipe.get(k)==v for k,v in original.items() if k!='edits')
                 and set(recipe)==set(original)
                 and {k:v for k,v in original['edits'][0].items() if k!='phase'}==
                     {k:v for k,v in recipe['edits'][0].items() if k!='phase'},
                 'CHECKPOINT_SUCCESSOR_RECIPE')
        gov.need(recipe.get('operation')=='nihang_patch' and isinstance(recipe.get('edits'),list)
                 and len(recipe['edits'])==1 and method not in rule['methods'] and method not in rule['retired']
                 and not any(v['recipe'].get('edits')==recipe['edits'] for v in rule['methods'].values())
                 and 0<transfer['limit']<=transfer['total_limit']<=gov.task_progress(s,task)['remaining'],
                 'CHECKPOINT_UNIT_HANDOFF_BOUNDS')
        gov.finish_cycle(con,state,'PASS',ident+':scoped-cycle')
        payload=dict(task=task,id=ident,from_method=w['method'],window=w['id'],method=method,
                     unit=cleared['unit'],next_unit=next_unit['name'],receipt=cleared['receipt'],
                     plan=data['plan'],configuration=dict(recipe=recipe,limit=transfer['limit'],
                     total_limit=transfer['total_limit'],target=w['target']))
    elif action=='checkpoint_reallocate':
        registry=data['registry']
        gov.need(registry['path']=='docs/knowledge/checkpoints/reallocations.json','CHECKPOINT_REALLOCATION_REGISTRY')
        rc.binding(root,registry)
        directive=pk.read_json(root,registry['path'])[data['entry']]
        for key in ('director','disposition','baseline'):
            rc.binding(root,directive[key])
        stopped=pk.read_json(root,directive['disposition']['path'])
        gov.need(st['action']=='reallocate' and directive['task']==task
                 and directive['baseline']==rule['baseline'] and stopped['reason']=='method_stop'
                 and stopped['task']==task and stopped['cycle']==state['cycle']
                 and directive['after'] in {m.get('last_close') for m in st['methods'].values()},
                 'CHECKPOINT_STALE_REALLOCATION')
        method=directive['method']
        gov.need(method not in rule['methods'] and method not in rule['retired']
                 and directive['recipe'] not in [r['recipe'] for r in rule['methods'].values()]
                 and directive['target'] in rule['targets']
                 and 0<directive['limit']<=directive['total_limit']<=gov.task_progress(s,task)['remaining'],
                 'CHECKPOINT_REALLOCATION_SCOPE')
        payload=dict(task=task,method=method,registry=registry,director=directive['director'],
                     configuration={k:directive[k] for k in ('recipe','limit','total_limit','target')})
    elif action=='checkpoint_open':
        method=data['method']
        gov.need(not w and st['action']=='select_window','CHECKPOINT_ALREADY_OPEN_OR_REVIEW_DUE')
        gov.need(method in rule['methods'] and method not in rule['retired'],'CHECKPOINT_UNKNOWN_OR_RETIRED_METHOD')
        last=e['methods'].get(method,{})
        gov.need(last.get('state') not in ('retired','unit_complete'),'CHECKPOINT_RETIRED_METHOD')
        charged_method=sum(v.get('checkpoint_method')==method and v['task']==task for v in s['cycles'].values())
        method_rule=rule['methods'][method]
        method_remaining=method_rule.get('total_limit',rule['ceiling'])-charged_method
        limit=data['limit']
        gov.need(type(limit) is int and 0<limit<=min(method_remaining,method_rule['limit'],
                 gov.task_progress(s,task)['remaining'],rule['ceiling']-state['cycle']), 'CHECKPOINT_RUNWAY')
        prospect=data['plan'];rc.binding(root,prospect)
        plan=pk.read_json(root,prospect['path'])
        for field in ('hypothesis','coverage','falsifier','target','protected'):
            gov.need(bool(plan.get(field)), 'CHECKPOINT_PLAN_'+field.upper())
        gov.need(plan['target'] in rule['targets'] and plan['protected']==rule['protected'],
                 'CHECKPOINT_TARGET_OR_GUARDS')
        if last.get('state') in ('reassess','recover'):
            gov.need(bool(plan.get('discriminating_test')) and plan.get('responds_to')==last['last_close'],
                     'CHECKPOINT_RETRO_REQUIRED')
        gov.need(method_rule.get('target',plan['target'])==plan['target'],'CHECKPOINT_REALLOCATION_TARGET')
        proof_conditions=rule['targets'][plan['target']]
        gov.need(not any(s['proofs'][i]['conditions'].get('criteria485') and
                    set(proof_conditions)<=set(s['proofs'][i]['conditions']['criteria485'])
                    for i in e['retained'] if live_proof(s,task,i)), 'CHECKPOINT_TARGET_ALREADY_RETAINED')
        payload=dict(task=task,id=ident,method=method,limit=limit,plan=prospect,target=plan['target'])
    elif action=='checkpoint_close':
        gov.need(w and data.get('window')==w['id'],'CHECKPOINT_WRONG_WINDOW')
        cycles=charged(s,e)
        gov.need(cycles and all(v['completed'] for v in cycles),'CHECKPOINT_UNRESOLVED_CYCLES')
        evidence=data['review'];rc.binding(root,evidence)
        proof=data.get('proof')
        if proof is not None:
            gov.need(live_proof(s,task,proof) and proof not in e['used_proofs'],'CHECKPOINT_UNQUALIFIED_PROOF')
            p=s['proofs'][proof]
            gov.need(p['feature']==rule['feature'] and any(v['cycle']==p['cycle'] for v in cycles),
                     'CHECKPOINT_WRONG_PROOF_SCOPE')
            if state.get('mode')=='local_native':
                native = p['evidence'].get('native') or p['evidence'].get('source_native')
                rows = con.execute('SELECT record FROM native_runs WHERE task=? AND cycle BETWEEN ? AND ?',
                                   (task,min(v['cycle'] for v in cycles),p['cycle']))
                gov.need(native and any(r['status']=='RETURNED' and r['artifacts'].get('native')==native
                                        for r in (json.loads(row[0]) for row in rows)), 'CHECKPOINT_NATIVE_PROOF')
                rc.binding(root,native)
            claims=set(p['conditions'].get('criteria485',[]))
            gov.need(set(rule['targets'][w['target']]+rule['protected'])<=claims,'CHECKPOINT_MISSING_GUARD_PROOFS')
        result=outcome(judgeable=any(v['result'] in ('PASS','FAIL') for v in cycles),retained=proof is not None)
        # UNKNOWN includes incomplete evidence. Only a verified technical failure
        # can use the recovery lane; an unjudged artistic test cannot renew itself.
        if result=='technical' and any(v['result']!='TECHNICAL_FAILURE' for v in cycles):
            result='miss'
        payload=dict(task=task,method=w['method'],id=ident,window=w['id'],result=result,proof=proof,review=evidence)
    else:
        gov.need(action=='checkpoint_investment' and st['action'] in ('investment_review','reassess_regression'),
                 'CHECKPOINT_INVESTMENT_NOT_DUE')
        evidence=data['review'];rc.binding(root,evidence)
        report=pk.read_json(root,evidence['path'])
        gov.need(all(report.get(k) for k in ('remaining_work','observed_rate','alternative','opportunity_cost')),
                 'CHECKPOINT_INVESTMENT_EVIDENCE')
        method=data['method'];decision=data['decision']
        gov.need(method in e['methods'] and (not w or w['method']==method) and decision in ('keep','pivot'),
                 'CHECKPOINT_INVESTMENT_DECISION')
        gov.need(not w or all(v['completed'] for v in charged(s,e)), 'CHECKPOINT_UNRESOLVED_CYCLES')
        gov.need(not w or decision=='keep' or len(charged(s,e))<w['limit'],'CHECKPOINT_CLOSE_DUE_WINDOW')
        payload=dict(task=task,method=method,decision=decision,review=evidence,invalid=st['invalid_proofs'],periodic=e['spent_since_review']>=PERIOD)
    return gov.append(con,ident,action,payload)


def admission(root,s,state,recipe_binding,recipe_digest,features=None):
    """Only a declared, independently scoped operation may use the checkpoint lane."""
    task=state['task'];e=eligible(s,task)
    if not e or state['cycle']<=e['after_cycle']:
        return None
    if e['rule']['feature'] not in (features if features is not None else s['tasks'][task]['features']):
        return None  # Other mechanically scoped work keeps its existing gates.
    gov.need(s['tasks'][task]['node']==e['rule']['node'],'CHECKPOINT_LINEAGE_DRIFT')
    gov.need(root is not None,'CHECKPOINT_REQUIRES_ROOT')
    rule=e['rule'];w=e['window']
    gov.need(w and state['cycle']<=rule['ceiling'],'CHECKPOINT_WINDOW_REQUIRED')
    key=task+':'+str(state['cycle']);existing=s['cycles'].get(key)
    if existing:
        gov.need(existing.get('checkpoint_window')==w['id'],'CHECKPOINT_WINDOW_DRIFT')
    else:
        gov.need(status(s,task)['action']=='continue','CHECKPOINT_REVIEW_DUE')
    rc.binding(root,w['plan'])
    brief=state.get('brief',{})
    if brief or recipe_digest is not None or state.get('mode')=='local_native' and state.get('stage')=='EXECUTING':
        gov.need(brief.get('checkpoint569')==w['id'],'CHECKPOINT_UNBOUND_BRIEF')
    if recipe_digest is not None or recipe_binding:
        gov.need(recipe_binding is not None,'CHECKPOINT_MISSING_RECIPE')
        rc.binding(root,recipe_binding)
        recipe=pk.read_json(root,recipe_binding['path'])
        ok=any(all(recipe.get(k)==v for k,v in pattern.items()) for pattern in
               [rule['methods'][w['method']]['recipe'],*rule['observations']])
        gov.need(ok,'CHECKPOINT_WRONG_RECIPE')
    return rule['feature']

def native_parent(root,con,state,parent,recipe):
    s=gov.snapshot(con);task=state['task'];e=eligible(s,task)
    if not e or state['cycle']<=e['after_cycle']:
        return
    w=e['window']
    gov.need(w and recipe is not None,'CHECKPOINT_NATIVE_OPERATION_REQUIRED')
    admission(root,s,state,None,None)
    allowed=[e['rule']['baseline']]
    handoff=e.get('ordered_handoffs',{}).get(w['method'])
    if not handoff and parent not in allowed and e.get('ordered_handoffs'):
        # A new method on the same ordered unit may still need its exact
        # cleared predecessor. The method must already be admitted for this
        # window, and the predecessor's live receipt is rechecked below.
        from . import ordered_units555 as units
        package=units.registered_package(root,con,state)
        if package and package[2] and len(package[2])<len(package[1]['units']):
            active=package[1]['units'][len(package[2])]['name']
            previous=package[2][-1]
            from . import output_review485 as eyes
            method_bound=any(event['kind']=='ordered555_alternative'
                        and all(event['data'].get(k)==v for k,v in {
                            'task':task,'definition':package[0],'unit':active,'window':w['id']}.items())
                        for event in eyes.events(con))
            records=[v for v in e['ordered_handoffs'].values()
                     if v['next_unit']==active and v['receipt']==previous['receipt']]
            if method_bound and len(records)==1:
                handoff=records[0]
    if handoff:
        from . import ordered_units555 as units, output_review485 as eyes
        package=units.registered_package(root,con,state)
        gov.need(package and package[2] and len(package[2])<len(package[1]['units'])
                 and package[1]['units'][len(package[2])]['name']==handoff['next_unit']
                 and package[2][-1]['receipt']==handoff['receipt'], 'CHECKPOINT_UNIT_PARENT_REOPENED')
        rc.binding(root,handoff['plan'])
        transfer=pk.read_json(root,handoff['plan']['path'])
        gov.need(package[2][-1]['native']==transfer['parent'], 'CHECKPOINT_UNIT_PARENT_MISMATCH')
        current=eyes._receipt(root,con,handoff['receipt'],acceptance_required=False)
        gov.need(current['visual_verdict']=='PASS' and not current['stale_by_new_evidence'],
                 'CHECKPOINT_STALE_UNIT_CLEARANCE')
        allowed.append(transfer['parent'])
    for ident in e['retained']:
        if live_proof(s,task,ident):
            evidence=s['proofs'][ident]['evidence']
            native=evidence.get('native') or evidence.get('source_native')
            if native:allowed.append(native)
    rows=con.execute('SELECT record FROM native_runs WHERE task=? AND cycle>=? ORDER BY rowid',(task,e['after_cycle']+1))
    for row in rows:
        r=json.loads(row[0])
        cycle=s['cycles'].get(task+':'+str(r['cycle']),{})
        if cycle.get('checkpoint_window')==w['id'] and r['status']=='RETURNED' and r['parent'] in allowed:
            native=r['artifacts'].get('native')
            if native:allowed.append(native)
    gov.need(parent in allowed,'CHECKPOINT_UNREVIEWED_PARENT')


def before_handoff(progress, reason):
    checkpoint = progress.get('checkpoint')
    if reason=='method_stop' and checkpoint and not progress['retirement']:
        gov.need(checkpoint['action']=='reallocate', 'CHECKPOINT_WORK_REMAINS')
