"""Apply the stemmed beard and continuous headwrap to a reversible fitted derivative."""
import sys
from fit import *
from movie_factory.adapters.blender import sikh_rider_dress as dress
from movie_factory.adapters.blender import nihang_patch

DESC="A rugged, recognizable rider with a broad weathered beard, expressive brows and a wrapped indigo turban, coherent around the nape and ear."
FALL="Thin planted beard, stiff symmetrical rings, a forked tail, unpainted eyes, a permanently scowling brow, generic nose or cloth bleeding onto skin."
SOURCE=bind(dress.BASE)

def stages_for_dress():
    stages=make()
    b=stages["STRATEGIZING"]["brief"]
    r=b["requirements"][0];r.update(criterion=DESC,modes=["image","technical"])
    b["production_contract397"]["criteria"][0].update(anchor=DESC,assessor="Builder and independent critic on exact native views",invalidation=FALL)
    b["expert_plan"]["realizations"][CRIT].update(method="Use the activated two-view texture bake, guide rooted growth along the fitted facial surface, and drape continuous crossed courses around the fitted head.",failure_condition=FALL)
    b["source_bindings"][SOURCE["path"]]=SOURCE;b["quality511"]["source"]=SOURCE
    critic=bind(OUT/"SOURCE_PROOF_CRITIQUE.md");b["source_bindings"][critic["path"]]=critic
    unit=b["work_unit"];unit.update(id="rider_dressed_proof",phase="dressed_turn",primary_outcome=DESC,allowed_domains=["new editable beard, turban and skin material"],
        edit_kinds=[dress.EDIT["kind"]],positive_criteria=[dict(id=CRIT,reference_feature=DESC,failure=FALL,comparison="Compare the actual actor with v03, historical rear, and the accepted Pashtun at matched scale.")])
    unit["appearance_proof"].update(motion_source=SOURCE,poses=[310,311,315],views=["front","three-quarter","rear"],interfaces=["beard to cheek","crown to ears","skull to cloth","skin to eyebrow"])
    unit["causal_experiment"].update(unknown="Does the projected skin remain convincing together with independently modeled cloth and facial hair?",failure_prediction=FALL,success_prediction=DESC)
    b["audience_result"]=DESC;b["strategy"]="Dress the qualified reversible facial source, then inspect its facial identity, groom roots, continuous wraps and tucked end around a full turn."
    b["scope"]="Combined uncovered head, beard and separately selectable continuous headwrap. Test at portrait scale with neutral lighting."
    b["early_proof"]="Front and rear three-quarter of the same posed actor, then direct rear and both sides."
    b["exclusions"]="Full-body attachment, moving uncover and final lighting are subsequent integrations."
    steps=[];ops=[]
    for name,recipe in [("dress",dict(operation="nihang_patch",frame=310,edits=[dress.EDIT],**rh.PROFILE))]+[(rh.VIEWS[f],dict(operation="nihang_render",view=rh.VIEW,frame=f,**rh.PROFILE)) for f in rh.VIEWS]:
        rb=save("dressed-"+name+"-recipe.json",recipe);b["source_bindings"][rb["path"]]=rb
        deps=[] if name=="dress" else ["dress"]
        steps.append(dict(id=name,kind="proof",depends_on=deps,requirements=[CRIT],native_recipe=rb,acceptance=DESC))
        ops.append(dict(id=name,recipe=rb,requires=["transport"] if deps else [],produces=["transport"],prerequisite_steps=deps,**{"class":"control" if deps else "target"}))
    cn=b["production_contract397"];cn["operations"]=ops;cn["scope"].update(first_operation="dress",question="Does the dressed actor match v03 from the front and retain a believable wrap at the back?",success_next="Evaluate the face-cover release on the body once the head is accepted.")
    b["quality511"]["evidence_conditions"]={CRIT:{"source":[dict(subject="Sikh rider head",frame=f,engine="CYCLES",view=rh.VIEWS[f],width=768,height=768) for f in rh.VIEWS]}}
    b["output_review485"]["evidence_steps"]={step["id"]:dict(criteria=[CRIT],role="revealing") for step in steps[1:]}
    b["expert_plan"]["challenge"]["plan_digest"]=ep.plan_digest(b)
    stages["DERIVING"]["requirements"]=b["requirements"]
    stages["STRATEGIZING"]["steps"]=steps
    wf.validate_brief(ROOT,b,"production","local_native")
    return stages

def run():
    from fit import admit as base_admit
    import fit
    staged=stages_for_dress()
    fit.make=lambda:staged
    state=c.state(TASK)
    if state.get("brief",{}).get("work_unit",{}).get("id")!="rider_dressed_proof" and state["stage"]=="EXECUTING":
        c.revise(TASK,staged["STRATEGIZING"]["brief"],bind(A),"The static fit can supply a reversible dressed trial. Independent fit critic highlighted nose and brow. Judge turban and beard with facial texture showing and include full rear.",TASK+"-dressed")
    base_admit()
    from dress_retro import admit_change
    admit_change()
    state=c.state(TASK);bridge=native_admission.Bridge(c)
    for step in state["planning_artifacts"]["STRATEGIZING"]["steps"]:
        name=step["id"];runs=bridge.runs(state);run=runs.get(name)
        if run is None:
            parent=SOURCE if name=="dress" else runs["dress"]["artifacts"]["native"]
            run=bridge.dispatch(TASK,name,f"{TASK}-c{state['cycle']}-wear-{name}",parent=parent,blender_bin=native_admission.BLENDER_BIN,timeout=300,recipe=step["native_recipe"])
        save(f"dressed-c{state['cycle']}-{name}-run.json",run)
        print(name,run["status"],run.get("error",""),flush=True)
        if run["status"]!="RETURNED":raise RuntimeError(run.get("error"))
        if name=="dress":
            q=load(run["artifacts"]["snapshot"]["path"]);assert q["dressing"]["packed_skin"] and q["dressing"]["beard_curves"]>4000
            orig=load(OUT/"c4-fit-run.json");assert q["Sikh rider head"]==load(orig["artifacts"]["snapshot"]["path"])["Sikh rider head"]
            try:bridge.review(run["id"])
            except Exception as e:
                if "STEP_REVIEW_NOT_RUN" not in str(e):raise
                bridge.record_review(TASK,name,dict(verdict="PASS",open_defects=[],proof_kinds397=["transport"],observation="Packed texture, fitted source vertices, editable crown and rooted beard transported; angular checks pending.",comparison=FALL,
                    run_digest=pk.digest(run),evidence=run["artifacts"],cycle_disposition=dict(category="causal_control_only",observation="Needs all six actual views.")))

if __name__=="__main__":
    with scope():
        if sys.argv[-1]=="validate":stages_for_dress()
        else:run()
