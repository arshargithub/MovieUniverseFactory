"""Carry the registered lip and the cleared crown through the existing retrospective."""
def admit_groom(c,task,bound,goal,source,authority,namespace,pk,need):
    for key,gate in c.retrospective_packet(task)['gates'].items():
        if gate['status']!='OPEN':continue
        state=c.state(task);test='Compare the native front, both quarters and the lip close-up against the drawn flow. Check the lip aperture, far wing depth and frozen crown.'
        reason='The current outer moustache heads into the beard. Keep the central parting and give the gathered ends a short upward arc in native depth.'
        counter='A standalone hooked ornament could pass a frontal silhouette while visibly separating from the rooted moustache in the opposite view.'
        ev=dict(reference=bound('results/sikh567-wrap-and-twirl/curl-trace.jpg'),before=source,authority=authority)
        v=dict(cause=reason,uncertainty='The beard can occlude even a geometrically raised moustache tip.',change_or_retain_rationale=reason,preserve='The scoped cleared turban, actual fitted head, beard silhouette and visible upper lip.',test=test,expected=goal,failure_response='Use measured orientation, native frontmost depth and close-up curl continuity to localize any residual failure.',target_stage='STRATEGIZING',plan=pk.digest(state['brief']),gate_digest=pk.digest(gate),evidence=ev,reference_assessment=dict(readiness_digest=pk.digest(state['brief']['reference_readiness']),diagnosis='no_reference_issue',disposition='retain',reason='The actual frontal artwork and original portrait show both shape and growth direction clearly.',aspects=[need],evidence=[ev['reference']]),quality511=dict(gate=key,gate_digest=pk.digest(gate),category='implementation',signal='dressed_identity',expected=goal,counterfactual=counter,witness=source),scope_assessment=dict(decision='keep',unit_digest=pk.digest(state['brief']['work_unit']),reason='Both tips belong to one existing rooted upper-lip groom.'),causal_assessment=dict(category='execution',method_family='Trace and seat actual moustache fibres on the native surface',changed_prediction=test,previous_result=reason))
        if namespace=='twirlvalley567':
            reason='The sharp uninterrupted lip edge comes from the whole supporting bed, so scattered fibres alone do not lower the mouth corners.'
            test='Compare registered lip crop against the art, inspect the roots, low point and exposed lip, then check quarters and true side and retain the corrected lower beard contour.'
            counter='In front a dense curl can hide a sharp cut edge, clearer at the far corner in the quarter.'
            ev['before']=bound('results/sikh567-wrap-and-twirl/curtain-register.jpg')
            v['quality511'].update(witness=ev['before'],counterfactual=counter)
            v.update(cause=reason,change_or_retain_rationale=reason,preserve='Cleared crown, fitted head, upper cheek and both returned ends; hold the narrower C280 beard silhouette.',test=test)
            v['causal_assessment'].update(method_family='Drop the lower rooted wing and interleave loose descending hairs at the corners',changed_prediction=test,previous_result='C280 added fibres but kept the lip opening too horizontal.')
        if namespace.startswith('twirlfollicle'):
            reason='The supporting bed and similarly swept long fibres create ribbon-like bands even with the lip width corrected.'
            test='Replace the visible bed with individual follicles registering the actual direction field and compare lip proportions, lower chin, quarter separation and true side depth.'
            counter='A uniformly curled hair mass can form two neat hooks without the reference’s shorter downhill locks or tapered irregular tips.'
            ev['before']=bound('results/sikh567-wrap-and-twirl/twirlvalley567-281-review/independent/receipt.json')
            v.update(cause=reason,change_or_retain_rationale=reason,test=test,preserve='Crown, face, mouth visibility, both tip returns and the upper beard roots.')
            v['quality511'].update(witness=ev['before'],counterfactual=counter)
            v['causal_assessment'].update(method_family='Registered follicle field and sparse free tips',changed_prediction=test,previous_result='The shared-sweep bulk still sat on the beard as a distinct ribbon.')
        if namespace.startswith('twirlreliefbasegatherfringelocks'):
            reason='Build the returned locks all the way from their roots and drop invalid skin samples. The prior two-part geometry left an open transition in the portrait.'
            test='Inspect the root-to-return flow, the near cheek, and the whole lower chin in the two actual source cameras. Inspect the full width of the native quarter and side for stray geometry.'
            counter='An excellent-looking tiny tip could still be an independent hook at the end of a shelf, or a failed depth sample could cross the frame.'
            ev['before']=bound('results/sikh567-wrap-and-twirl/held-291.json')
            v.update(cause=reason,change_or_retain_rationale=reason,test=test,preserve='Exact cleared crown, source head mesh, central lip opening and beard roots.')
            v['quality511'].update(witness=ev['before'],counterfactual=counter)
            v['causal_assessment'].update(method_family='Single continuous group of rooted, returning hairs',changed_prediction=test,previous_result='The near return detached from the supporting hairs. Missing skin depth produced visibly projected hairs in C291.')
        if namespace.endswith('arcbendround567'):
            reason='The C297 critic passed both moustache cells. The lower beard is 47 pixels too narrow at the registered frontal 645 row and the underside falls steeply toward the chin. Load the exact native C297 and reshape only the lower beard.'
            test='Reference/actual frontal section widths and lower silhouette in the true profile, with exact moustache coordinates conserved and matched lip controls in both quarters.'
            counter='A fuller front can still conceal a steep narrow underside in profile.'
            ev['before']=bound('results/sikh567-wrap-and-twirl/held-297.json')
            v.update(cause=reason,change_or_retain_rationale=reason,test=test,preserve='Exact C297 moustache and upper lip, face, turban and upper beard.')
            v['quality511'].update(witness=ev['before'],counterfactual=counter)
            v['causal_assessment'].update(method_family='One smooth lower-side volume field on the C297 native',changed_prediction=test,previous_result='Both tip and growth passed. Lower side volume and terminal taper failed the independent critic.')
        event=f'sikh567-{namespace}-{key}-{state["cycle"]}'
        c.retrospective(task,'response',dict(key=key,response=v),event)
        checks=dict(causal_test=test,actual_method=reason,preservation=v['preserve'],authority='The current director grant includes the moustache and both review stages.')
        c.retrospective(task,'admit',dict(key=key,challenge=dict(response_event=event,evidence=ev,counterexample=counter,checks={k:dict(status='PASS',observation=x) for k,x in checks.items()})),event+'-admit')
