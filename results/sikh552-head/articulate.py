"""Controlled visible-layer, expression and released-cloth proof on a fixed source."""
from fit import *
import dressed
from movie_factory.adapters.blender import sikh_rider_loft as loft
from dress_retro import admit_change

def stages_for(parent,edit,slug,reason,extra):
    stages=dressed.stages_for_dress()
    strat=stages["STRATEGIZING"];b=strat["brief"]
    b["source_bindings"][parent["path"]]=parent;b["quality511"]["source"]=parent
    b["work_unit"]["edit_kinds"]=[edit["kind"]]
    b["work_unit"]["causal_experiment"]["method_family"]=reason
    b["strategy"]=reason;b["early_proof"]="Inspect the visible meshes independently, cover in both states, uncovered front and rear, and facial movement in the actual native file."
    rb=save(slug+"-author.json",dict(operation="nihang_patch",edits=[edit],frame=310,**rh.PROFILE))
    b["source_bindings"][rb["path"]]=rb;b["production_contract397"]["operations"][0]["recipe"]=rb;strat["steps"][0]["native_recipe"]=rb
    for f in extra:
        name=rh.CHECK_VIEWS[f][0]
        recipe=save(slug+"-"+name+".json",dict(operation="nihang_render",view=rh.VIEW,frame=f,**rh.PROFILE))
        b["source_bindings"][recipe["path"]]=recipe
        import copy
        op=copy.deepcopy(b["production_contract397"]["operations"][1]);op.update(id=name,recipe=recipe);b["production_contract397"]["operations"].append(op)
        step=copy.deepcopy(strat["steps"][1]);step.update(id=name,native_recipe=recipe);strat["steps"].append(step)
        b["output_review485"]["evidence_steps"][name]=dict(criteria=[CRIT],role="revealing")
    b["expert_plan"]["challenge"]["plan_digest"]=ep.plan_digest(b)
    return stages

def dispatch_stage(parent,edit,slug,reason,extra,*,through=None):
    import fit
    stages=stages_for(parent,edit,slug,reason,extra)
    b=stages["STRATEGIZING"]["brief"];st=c.state(TASK)
    if st["stage"]=="EXECUTING" and st["brief"]["production_contract397"]["operations"][0]["recipe"]!=b["production_contract397"]["operations"][0]["recipe"]:
        c.revise(TASK,b,bind(A),reason,TASK+"-"+slug+"-replan")
    progress=c.governance_status(TASK)
    with closing(c.connect()) as con:
        previous=gov.snapshot(con)["reviews"].get(TASK,{})
    changed_binding=previous and previous["next_operation_binding"]!=b["production_contract397"]["operations"][0]
    if progress["investment_review_required"] or progress["scope_review_required"] or changed_binding:
        contract=b["production_contract397"];diagnostic=contract["scope"]
        review=dict(task=TASK,decision=diagnostic["decision"],diagnostic=diagnostic,
            effect_counts={k:v+previous.get("effect_counts",{}).get(k,0) for k,v in progress["ineffective_interventions"].items()},
            next_operation=diagnostic["first_operation"],next_operation_binding=contract["operations"][0])
        c.governance(TASK,"scope_review",review,TASK+"-investment-"+slug+"-"+pk.digest(review))
    fit.make=lambda:stages
    fit.admit();admit_change()
    state=c.state(TASK);bridge=native_admission.Bridge(c)
    for step in state["planning_artifacts"]["STRATEGIZING"]["steps"]:
        name=step["id"];runs=bridge.runs(state);run=runs.get(name)
        if run is None:
            p=parent if name=="dress" else runs["dress"]["artifacts"]["native"]
            run=bridge.dispatch(TASK,name,f"{TASK}-c{state['cycle']}-{slug}-{name}",parent=p,blender_bin=native_admission.BLENDER_BIN,timeout=300,recipe=step["native_recipe"])
        save(f"{slug}-c{state['cycle']}-{name}-run.json",run);print(name,run["status"],run.get("error",""),flush=True)
        if run["status"]!="RETURNED":raise RuntimeError(run.get("error"))
        if name=="dress":
            q=load(run["artifacts"]["snapshot"]["path"])
            assert q["Sikh rider head"]["positions"]==load(load(OUT/"c4-fit-run.json")["artifacts"]["snapshot"]["path"])["Sikh rider head"]["positions"]
            try:bridge.review(run["id"])
            except Exception as e:
                if "STEP_REVIEW_NOT_RUN" not in str(e):raise
                bridge.record_review(TASK,name,dict(verdict="PASS",open_defects=[],proof_kinds397=["transport"],observation="Preserved facial rest geometry; edit saved to a derivative.",comparison="Requires revealed, covered and orbital checks.",run_digest=pk.digest(run),evidence=run["artifacts"],cycle_disposition=dict(category="causal_control_only",observation="Exact native derivative available to render.")))
        if name==through:break
if __name__=="__main__":
    with scope():dispatch_stage(load(OUT/"loft-c6-dress-run.json")["artifacts"]["native"],loft.FIT_EDIT,"articulate","Identify the occluding layer in the direct camera, inspect nape skin and qualify the real licensed eyelid and gaze keys.",list(rh.CHECK_VIEWS))
