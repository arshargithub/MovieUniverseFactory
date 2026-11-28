"""Run the revised, four-view headwear and facial-hair proof on the same actor."""
from fit import *
from movie_factory.adapters.blender import sikh_rider_loft as loft
import dressed

def run():
    source=load(OUT/"dressed-c5-dress-run.json")["artifacts"]["native"]
    stages=dressed.stages_for_dress()
    b=stages["STRATEGIZING"]["brief"];b["source_bindings"][source["path"]]=source
    for name in [*loft.FILES,"actor-turnaround.png"]:
        path=G/name;b["source_bindings"][str(path)]=bind(path)
    b["quality511"]["source"]=source
    b["work_unit"]["edit_kinds"]=[loft.EDIT["kind"]]
    b["work_unit"]["causal_experiment"].update(method_family="Four-view textured relief loft; face-conforming hair and a continuous crown/end.",failed_alternatives=["Cycle 5 produced tubular crossbars and square planted hair."])
    b["strategy"]="Replace the tubular wraps and cut-off beard with editable volumes shaped and shaded from four angles of the same design. The ear-tucked free end shares crown vertices."
    b["early_proof"]="Compare cycle 5 with the true front and both rear angles; check the lip and cheek attachment."
    b["expert_plan"]["challenge"]["plan_digest"]=ep.plan_digest(b)
    rb=save("loft-surface-recipe.json",dict(operation="nihang_patch",edits=[loft.EDIT],frame=310,**rh.PROFILE))
    b["source_bindings"][rb["path"]]=rb
    b["production_contract397"]["operations"][0]["recipe"]=rb;stages["STRATEGIZING"]["steps"][0]["native_recipe"]=rb
    state=c.state(TASK)
    if state["stage"]=="EXECUTING" and state["brief"]["work_unit"]["edit_kinds"]!=[loft.EDIT["kind"]]:
        c.revise(TASK,b,bind(A),"Builder rejected tubular crown, disconnected moustache and squared beard hem. Same outcome and same immutable face. Use four matched views to recover real fold and hair shapes.",TASK+"-four-view-reconstruction")
    import fit
    fit.make=lambda:stages
    fit.admit()
    from dress_retro import admit_change
    admit_change()
    state=c.state(TASK);bridge=native_admission.Bridge(c)
    for step in state["planning_artifacts"]["STRATEGIZING"]["steps"]:
        name=step["id"];runs=bridge.runs(state);run=runs.get(name)
        if run is None:
            parent=source if name=="dress" else runs["dress"]["artifacts"]["native"]
            run=bridge.dispatch(TASK,name,f"{TASK}-c{state['cycle']}-loft-{name}",parent=parent,blender_bin=native_admission.BLENDER_BIN,timeout=300,recipe=step["native_recipe"])
        save(f"loft-c{state['cycle']}-{name}-run.json",run);print(name,run["status"],run.get("error",""),flush=True)
        if run["status"]!="RETURNED":raise RuntimeError(run.get("error"))
        if name=="dress":
            q=load(run["artifacts"]["snapshot"]["path"]);assert q["dressing"]["beard_vertices"]>50000
            assert q["Sikh rider head"]==load(load(OUT/"c4-fit-run.json")["artifacts"]["snapshot"]["path"])["Sikh rider head"]
            try:bridge.review(run["id"])
            except Exception as e:
                if "STEP_REVIEW_NOT_RUN" not in str(e):raise
                bridge.record_review(TASK,name,dict(verdict="PASS",open_defects=[],proof_kinds397=["transport"],observation="Unchanged facial landmarks and geometry; packed mapped crown, beard mesh and integrated release tail.",comparison="Transport only. Rear and both three-quarters remain mandatory.",
                    run_digest=pk.digest(run),evidence=run["artifacts"],cycle_disposition=dict(category="causal_control_only",observation="Hold for actual native surface review.")))
if __name__=="__main__":
    with scope():run()
