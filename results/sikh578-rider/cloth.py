from pathlib import Path
import sys
sys.path.insert(0,'results/sikh565-crown')
import produce as p
import fit
from movie_factory.adapters.blender import sikh_rider_loft as loft
D=Path('results/sikh578-rider')
O=Path('results/sikh576-jacket/order.json');unit=p.load(O)['units'][1];target=unit['target']
pocket_mode=(D/'pocket-window.json').exists()
why='Refit the face covering to the actual receiving space between the fitted turban and current temple, preserving seated shoulder bearing.' if pocket_mode else 'Fit the measured cloth panel in crown coordinates to the outermost registered surface of the actual seated shoulder, collar and bandolier. Check a face wrap and the released fall against the mirrored reference.'
A=Path('results/sikh577-drape/director.txt')
parent=p.load(D/'mounted-handoff.json')['parent'];fall_mode=(D/"fall-window.json").exists()
neck_mode=(D/"neck-window.json").exists()
selected_edit=loft.NECK_EDIT if neck_mode else loft.FALL_EDIT if fall_mode else loft.RETHREAD_EDIT
if neck_mode:why="Dress the under-chin fold on the registered neck and shoulder surfaces. Verify the true common breadth in both wearing states."
args=(parent,selected_edit if pocket_mode else loft.MOUNTED_SHAMLA_EDIT,'mounted578',why,[319,324,328,329,344,345])
views=['dress','front','left','right','rear','covered','high-rear','ear-covered','ear-cutaway','root-detail','root-cutaway']
def stages(*aa):
    p.crown_plan.views[:]=views
    spec=p.stages(*aa);b=spec['STRATEGIZING']['brief']
    for src in [O,A,D/'mounted-handoff.json',D/('neck-window.json' if neck_mode else 'fall-window.json' if fall_mode else 'pocket-window.json' if pocket_mode else 'mounted-window.json'),*map(lambda ref:Path(ref['path']),unit['references']),Path('results/sikh577-drape/c365-matched/independent/receipt.json')]:
        ref=p.bind(src);b['source_bindings'][ref['path']]=ref
    b.update(scope='Connected cloth from the lower crown around the face to its ear tuck, and down over the dressed shoulder in release.',intent=target,audience_result=target,strategy=why,early_proof='Compare the complete hem and shoulder turn in frontal, both three-quarters and reverse, then inspect the covered bar and tuck endpoint.')
    b['requirements'][0]['criterion']=target
    b['work_unit'].update(id='fixed_width_shamla_fit',primary_outcome=target,allowed_domains=['joined cloth panel','gathered crown attachment only','released cloth on the cleared jacket'])
    b['work_unit']['causal_experiment']['method_family']=why
    b['work_unit']['positive_criteria'][0].update(reference_feature=target,failure='A string at the ear, a flat apron, a floating fall, material stretching through the face, or missing shoulder contact.')
    b['production_contract397']['criteria'][0].update(anchor=target,invalidation='Wrong side, missing shoulder, visible gap, lost actor, disjoint cloth or unsupported width.')
    b['quality511']['evidence_conditions'][p.CRIT]={k:[dict(subject=subject,frame=f,engine='CYCLES',view=p.rh.VIEW,width=768,height=768,samples=16)] for k,(subject,f) in dict(source=('complete released shoulder and hem',310),portrait_form=('near shoulder and ear exit',312),opposite_form=('reverse fabric and collar',315),brow=('covered face and crown',319)).items()}
    b['learning_transfer517']['derivations'][0].update(observable_target=target,mechanism=why,influence_regions=['gathered ear exit','shoulder and bandolier','whole hem','face and turban','opposite tuck'])
    b['parent_package554']=dict(authority=p.bind('results/sikh576-jacket/director.txt'),outcomes=[u['name'] for u in p.load(O)['units']])
    b['micro_unit555']=dict(unit=unit['name'],definition=p.bind(O))
    b['checkpoint569']=p.c.governance_status(p.TASK)['checkpoint']['window']
    b['expert_plan']['challenge']['plan_digest']=p.ep.plan_digest(b)
    return spec
if __name__=='__main__':
    with p.scope():
        sys.path.insert(0,'results/sikh577-drape')
        from bind_new_operation import bind_if_due
        p.articulate.stages_for=stages;p.articulate.A=A
        sys.path.insert(0,'results/sikh574-cloth')
        import fit_retro
        fit_retro.auth=p.bind(A);fit_retro.target=target
        p.articulate.admit_change=fit_retro.admit
        saved=fit.admit;fit.admit=lambda:saved('shamla578-admit-'+str(p.c.state(p.TASK)['cycle']))
        bind_if_due(sys.modules[__name__])
        p.articulate.dispatch_stage(*args,through="front" if "--front" in sys.argv else None)
