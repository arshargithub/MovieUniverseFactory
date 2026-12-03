"""Trusted Director-authorized allowance amendment, never a planner capability.

Original authority, failures, cycles and task identity are retained. A fresh
router-classified administrative amendment and explicit decision are mandatory. Full
regrounding follows; an amendment is not approval of an old plan or candidate.
"""
from . import production_knowledge as pk, review_control as rc, planning_pipeline as pp
from .production_workflow import require, nonempty, rows
from copy import deepcopy
from . import retrospective as retro


def extend(controller, task, admission, decision, event_id, *, grounding=None):
    rc.binding(controller.root, decision)
    approved=pk.read_json(controller.root,decision['path'])
    require(approved.get('task')==task and approved.get('decision')=='approve_additional_corrections', 'ALLOWANCE_EXPLICIT_DECISION')
    count=approved.get('additional_corrections')
    require(type(count) is int and 1<=count<=50 and nonempty(approved.get('director_reply'))
            and nonempty(approved.get('question')), 'ALLOWANCE_DECISION_FIELDS')
    routed=controller.routing(admission)
    require(routed['route']=='engineering' and routed['request'].get('amendment_task')==task
            and routed.get('continuation_task') is None and routed['request']['authority']==decision,
            'ALLOWANCE_ROUTED_AUTHORITY')
    def apply(con):
        state=controller._state(con,task)
        retro.fresh(con,state)
        # An explicit Director top-up may also arrive while the next correction
        # is still untouched. Preserve that cycle; never burn it to unlock an
        # administrative extension. Running/admitted/reviewed plans stay barred.
        untouched = (state['stage']=='BRIEFING' and state.get('planning_step')=='GROUNDING'
                     and not state.get('planning_artifacts') and not state.get('candidate'))
        exhausted = state['stage']=='REPLAN_REQUIRED'
        require(state['route']=='production' and (exhausted or untouched),'ALLOWANCE_BLOCKED_TASK_ONLY')
        require(not con.execute('SELECT 1 FROM heavy_job').fetchone(),'JOB_STILL_ACTIVE')
        require(state['cycle']==approved.get('prior_cycle') and state['max_corrections']==approved.get('prior_max_corrections'),
                'ALLOWANCE_STALE_COUNTERS')
        require(state['cycle']<=state['max_corrections'] and
                (untouched or state['cycle']==state['max_corrections']), 'ALLOWANCE_NOT_EXHAUSTED')
        require(not any(h['decision']==decision for h in state.get('allowance_history',[])), 'ALLOWANCE_ALREADY_USED')
        rc.binding(controller.root,state['authority'])
        if state.get('revision_authority'):rc.binding(controller.root,state['revision_authority'])
        # Exhausted tasks cannot call reground. Reconcile explicitly reviewed
        # sources atomically with the already-authorized first new correction;
        # never waive freshness or change the creative direction to escape it.
        prior_direction = deepcopy(state['direction'])
        if grounding is not None:
            require(nonempty(grounding.get('reason')) and grounding.get('evidence'), 'ALLOWANCE_GROUNDING_RECORD')
            for item in grounding['evidence'].values(): rc.binding(controller.root, item)
            updated = rows(grounding['context_sources'])
            for old in state['direction']['context_sources']:
                require(not old['required'] or old['id'] in updated, 'REQUIRED_SOURCE_DROPPED')
                if old['id'] in updated:
                    require(all(updated[old['id']].get(k) == old[k] for k in
                                ('category','status','required','statement','scope')), 'REGROUND_AUTHORITY_CHANGED')
            state['direction'].update(context_sources=grounding['context_sources'],
                knowledge_task=grounding['knowledge_task'], knowledge_digest=grounding['knowledge_digest'])
        pp.sources(controller.root,state['direction']);pp.source_context(controller.root,state['direction'])
        for ref in state['direction']['references']:rc.binding(controller.root,ref['binding'])
        state.setdefault('allowance_history',[]).append({'decision':decision,'admission':admission,
            'prior_cycle':state['cycle'],'prior_max_corrections':state['max_corrections'],
            'additional_corrections':count,'prior_engine':state['planning_engine'],
            'prior_fingerprint':state.get('fingerprint'),'prior_stage':state['stage'],
            'prior_direction':prior_direction, 'grounding_reconciliation':grounding})
        if 'checkpoint_prior_ceiling' in approved:
            from . import progress_checkpoints
            progress_checkpoints.extend_parent(con, task, state['max_corrections'], count,
                approved['checkpoint_prior_ceiling'], decision, event_id+'-checkpoint')
        state['max_corrections']+=count
        if exhausted:
            state['cycle']+=1  # untouched planning keeps its already reserved cycle
        state['allowance_authority']=decision
        state['planning_engine']=pp.engine_digest()
        pp.invalidate(state,'GROUNDING')
        state['planning_feedback']=['Explicit Director allowance amendment. Preserve all original constraints and failures; reground before another native attempt.']
        return controller._stage(state,'BRIEFING')
    result = controller._change(task,event_id,'extend_allowance',[admission,decision,grounding],apply)
    from . import standing_authority528 as standing
    if standing.policy(controller.root):
        standing.grant(controller, task, event_id + ':standing528')
    return result


def reconcile_unused_extension(controller, task, decision, grounding, reason, event_id):
    """One source/engine repair before a newly granted correction is admitted.

    No cycle/allowance change, no worker retry, no post-admission rebase. A
    narrower technical counterpart of extend's existing atomic regrounding.
    """
    rc.binding(controller.root,decision)
    require(nonempty(reason) and grounding.get('evidence'),'ALLOWANCE_REPAIR_RECORD')
    for b in grounding['evidence'].values():rc.binding(controller.root,b)
    def apply(con):
        state=controller._state(con,task);retro.fresh(con,state)
        require(state['stage']=='BRIEFING' and state.get('planning_step')=='GROUNDING' and
                not state.get('planning_artifacts') and not state.get('candidate'),'ALLOWANCE_REPAIR_ALREADY_ADMITTED')
        require(not con.execute('SELECT 1 FROM heavy_job').fetchone(),'JOB_STILL_ACTIVE')
        history=state.get('allowance_history',[])
        require(history and history[-1]['decision']==decision and state.get('allowance_authority')==decision,'ALLOWANCE_REPAIR_AUTHORITY')
        last=history[-1]
        require(state['cycle']==last['prior_cycle']+1 and state['max_corrections']==last['prior_max_corrections']+last['additional_corrections'],'ALLOWANCE_REPAIR_COUNTERS')
        has_native=con.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='native_runs'").fetchone()
        require(has_native or state.get('mode')!='local_native','ALLOWANCE_REPAIR_NATIVE_LEDGER_MISSING')
        if has_native:require(not con.execute('SELECT 1 FROM native_runs WHERE task=? AND cycle=?',(task,state['cycle'])).fetchone(),'ALLOWANCE_REPAIR_NATIVE_EXISTS')
        repairs=state.get('unused_extension_repairs',[])
        require(not any(x['decision']==decision for x in repairs),'ALLOWANCE_REPAIR_EXHAUSTED')
        updated=rows(grounding['context_sources'])
        for old in state['direction']['context_sources']:
            require(not old['required'] or old['id'] in updated,'REQUIRED_SOURCE_DROPPED')
            if old['id'] in updated:require(all(updated[old['id']].get(k)==old[k] for k in ('category','status','required','statement','scope')),'REGROUND_AUTHORITY_CHANGED')
        state['direction'].update(context_sources=grounding['context_sources'],knowledge_task=grounding['knowledge_task'],knowledge_digest=grounding['knowledge_digest'])
        if grounding.get('context_expansion528'):
            state['direction']['context_expansion528'] = grounding['context_expansion528']
        pp.sources(controller.root,state['direction']);pp.source_context(controller.root,state['direction'])
        state.setdefault('unused_extension_repairs',[]).append(dict(decision=decision,reason=reason,evidence=grounding['evidence'],prior_engine=state['planning_engine']))
        state['planning_engine']=pp.engine_digest()
        return controller._stage(state,'BRIEFING')
    return controller._change(task,event_id,'reconcile_unused_extension',[decision,grounding,reason],apply)
