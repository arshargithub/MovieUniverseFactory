from pathlib import Path
import importlib.util,sys
mode=sys.argv[1];sys.argv[1:]=['definitions']
prior=Path('results/sikh576-jacket');D=Path('results/sikh577-drape')
spec=importlib.util.spec_from_file_location('jacket576_work',prior/'run.py')
f=importlib.util.module_from_spec(spec);spec.loader.exec_module(f)
p=f.p;c=p.c;task=p.TASK;A=D/'director.txt'
why='Fit an independent fixed-width leather strip and sewn collar to the evaluated cloth across nine poses; test torso, shoulder, neck and strap in two film views and reverse controls.'
target=f.target;loft=f.loft;names=['dress','front','left','right','rear','high-rear','covered']
selected=loft.SEWN_EDIT if (D/'sewn-window.json').exists() else loft.POSED_EDIT
if selected==loft.SEWN_EDIT:why='Build a patterned riding coat with shared sleeve and torso seams against the donor joints, fitted neck and motorcycle. Test its crossed front and shoulder support in both poses.'
if (D/'outer-window.json').exists():
    selected=loft.LAYER_EDIT
    why='Support two distinct garments on the seated body. A sleeveless outer wrap follows the shoulder and chest over a continuous long-sleeved tunic; refit the bandolier to the outermost cloth. Inspect both endpoints and the halfway pose.'
args=(f.args[0],selected,'drape577',why,[324,319])
def stages(*aa):
    p.crown_plan.views[:]=names
    spec=f.stages(*aa);b=spec['STRATEGIZING']['brief']
    for path in [A,D/'strategy.md',D/'task.json',D/'window.json',prior/'c339/independent/receipt.json']:
        ref=p.bind(path);b['source_bindings'][ref['path']]=ref
    b['checkpoint569']=c.governance_status(task)['checkpoint']['window']
    b['work_unit']['causal_experiment']['method_family']=why
    b.update(strategy=why,early_proof='A 62 mm leather strap against the raised shoulder without distorting the jacket or leaving the collar open. Inspect the intermediate arm position.')
    b['learning_transfer517']['derivations'][0].update(mechanism=why)
    b['expert_plan']['challenge']['plan_digest']=p.ep.plan_digest(b)
    return spec
with p.scope():
    if mode=='prepare':
        reg=Path('docs/knowledge/checkpoints/reallocations.json')
        case=D/'prior-stop.json'
        p.write(case,dict(task=task,cycle=c.state(task)['cycle'],reason='method_stop',source=p.bind(prior/'method-stop.json'),reconciliation='Grounding refresh only; no intervening native construction since C339.'))
        registry=p.load(reg);old=registry['jacket576'];entry=dict(old,after='jacket576-judge-339',director=p.bind(A),disposition=p.bind(case),
            method='pose-fitted-collar-and-cut-leather',recipe=dict(edits=[loft.POSED_EDIT]),limit=5,total_limit=12)
        registry['drape577']=entry;p.write(reg,registry)
        c.governance(task,'checkpoint_reallocate',dict(registry=p.bind(reg),entry='drape577'),'drape577-pivot')
        w=p.load(prior/'window.json');w.update(hypothesis=why,responds_to=entry['after'],discriminating_test='The same cut width should meet the posed garment on both sides at the bars, intermediate reach and ear.',falsifier='Any open rear neck, shoulder shell, folded or interpenetrating leather, or lost film reach blocks clearance.')
        p.write(D/'window.json',w)
        c.governance(task,'checkpoint_open',dict(method=entry['method'],limit=5,plan=p.bind(D/'window.json')),'drape577-first')
        f.units.register_method(c,task,'seated_jacket',dict(operation='nihang_patch',edits=[loft.POSED_EDIT],frame=310,**p.rh.PROFILE),'drape577-first','drape577-bind-method')
        b=stages(*args)['STRATEGIZING']['brief']
        c.revise(task,b,p.bind(A),why,'drape577-brief')
    if mode=='render':
        p.articulate.stages_for=stages;p.articulate.A=A
        from pathlib import Path
        def admit_retro():
            sys.path.insert(0,str(prior))
            import jacket_retro as r
            r.auth=p.bind(A);r.target=why;r.admit()
        p.articulate.admit_change=admit_retro
        orig=f.fit.admit
        f.fit.admit=lambda:orig('drape577-stage-'+str(c.state(task)['cycle']))
        from bind_new_operation import bind_if_due
        bind_if_due(sys.modules[__name__])
        p.articulate.dispatch_stage(*args)
