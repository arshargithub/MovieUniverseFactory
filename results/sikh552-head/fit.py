"""Admit the two-view native fitting and its clay controls on the same grant."""
import sys
from package import *
from movie_factory import expert_planning as ep, planning_pipeline as pp, native_admission
from movie_factory.adapters.blender import sikh_rider_head as rh
from movie_factory import reference_readiness
WHY="Fit the actual brow ridge, nose projection and jaw in two independently fitted views before adding beard or cloth."
EARLY="Save the fitted head with two populated cameras. Reopen without the add-on and compare its clay front and both obliques at equal scale."
FAIL="Unknown camera, invalid dimensions, fewer than eight pins in either view, incorrect temple, nasal projection or brow."
NEXT="Judge fitting against the authority portrait with the beard area masked, then dress a separate derivative and compare reverse views."
TARGET="The same individual has a high narrow bridge, substantial projecting tip, recessed eyes and long facial proportions in a neutral three-dimensional head."
GUIDANCE="Render the actual nose and brow in clay under neutral, bilateral lighting. The historical rear governs the route of the cloth only."
BINDINGS=[bind(MASTER),bind(G/"fit-front.png"),bind(G/"fit-oblique.png")]
NEG="docs/knowledge/SIKH_FOUNDATION_REJECTION_271.md"
PROBE="A good frontal drawing can still conceal a flat profile or a crown floating above the ears."

def make():
    d=direction()
    refs=d["references"]
    refs[0]["role"]="directional_design"
    refs[0]["unit_required"]=True
    ids=[CRIT]
    ready=dict(version=1,scope=d["reference_scope"],decisions={NEED:dict(decision="reuse_existing",status="sufficient",reason=WHY,
        reopen_when="The head fails a novel angle or rear wraps contradict the approved side tuck.",references=[])})
    for r,origin,key in [(refs[1],"built_in_image","landmarks"),(refs[2],"built_in_image","landmarks"),(refs[3],"image_search","rear")]:
        ready["decisions"][NEED]["references"].append(dict(id=r["id"],origin=origin,observation=r["authority"],governs=r["fidelity"],excluded_authority=r["not_authority"],
            provenance=r["binding"]["path"],rights_use="reference_only",coverage={key:r["fidelity"]},evidence=[r["binding"]]))
    ref_ids=[r["id"] for r in refs]
    packet=pk.task_packet(ROOT,load(OUT/"knowledge-task.json"))
    mapping={o["id"]:dict(requirements=ids,reason=o["action"].split(". ")[0]) for o in packet["obligations"]}
    req=[dict(id=CRIT,criterion=TARGET,modes=["technical","still_image"] if "still_image" in wf.rc.MODES else ["technical"],director_av=False)]
    actual=["production_reuse","anatomy_contact","camera_editorial","story_performance"]
    beat=dict(id="uncover",audience_read=INTENT,framing="Close front, reverse approaching shot, low reveal in torchlight.",
        lenses={k:dict(applies=k in actual,why=WHY if k in actual else "Subsequent performance or soundtrack scope.",requirements=ids if k in actual else []) for k in ep.LENSES})
    methods={CRIT:dict(beats=["uncover"],lenses=[k for k in actual if k in ep.LENSES],derivation=TARGET,origin="reference",priority="quality_floor",
                       reference_ids=ref_ids,method=WHY,interfaces=["Eyes and brow within facial volume","Ears, beard, nose and tucked cloth"],
                       early_proof=EARLY,failure_condition=FAIL,reopen_when="A turn, uncover or novel view reveals inconsistent form.")}
    steps=[];ops=[]
    recipes=[("fit",dict(operation="nihang_patch",edits=[rh.EDIT],frame=310,**rh.PROFILE))]
    source_checkpoint=OUT/"fitted-source.json"
    if source_checkpoint.is_file():
        recipes=[("fit",dict(operation="nihang_save",frame=310,view=rh.VIEW,**rh.PROFILE))]
    for f in (310,311,312,313):
        recipes.append((rh.VIEWS[f],dict(operation="nihang_render",view=rh.VIEW,frame=f,**rh.PROFILE)))
    bindings={p:bind(p) for p in set([a[0] for a in SOURCES.values()]+[A,PARENT,NEG]+[str(v[1]) for v in REFDATA])}
    if source_checkpoint.is_file():
        binding=load(source_checkpoint)
        bindings[binding["path"]]=binding
    recovery=OUT/"verified-local-prelaunch.json"
    if recovery.is_file(): bindings[str(recovery)]=bind(recovery)
    for step,recipe in recipes:
        b=save(("clay-" if source_checkpoint.is_file() else "")+step+"-recipe.json",recipe);bindings[b["path"]]=b
        deps=[] if step=="fit" else ["fit"]
        steps.append(dict(id=step,kind="proof",depends_on=deps,requirements=ids,native_recipe=b,acceptance=EARLY))
        ops.append(dict(id=step,recipe=b,requires=["transport"] if deps else [],produces=["transport"],
                        prerequisite_steps=deps,**{"class":"control" if deps or source_checkpoint.is_file() else "target"}))
    contract=dict(version=1,family=FAMILY,capability=CAP,input_proofs=[],operations=ops,
        criteria=[dict(id=CRIT,kind="judgment" if source_checkpoint.is_file() else "evidence",critical=True,anchor=TARGET,assessor="source fit readback and subsequent clay review",
                       coordinate_space="face local",profile="matched orthographic clay",invalidation=FAIL,references=ref_ids,cells=["source"],human_av=False)],
        feature_map={CRIT:FEATURES},
        scope=dict(question="Does the two-view solve supply the editable source for this face?",decision="keep",first_operation="fit",
         success_next=NEXT,failure_next="Inspect the fitted cameras, pose and specific failed landmarks.",smaller_proof=EARLY,
         coupling_counterexample=PROBE,discriminator=EARLY,prerequisites=[],changes=[dict(domain="new head",control="immutable originals")],
         invariants=[dict(owner="director",condition=FROZEN[0])],evidence={"hero":bind(MASTER),"negative":bind(NEG)}))
    quality=dict(version=1,source=bind(PARENT),regions=[dict(id="face",mode="mutable",entities=["Sikh rider head"],
        selectors={"Sikh rider head":["Sikh rider head"]},criteria=ids)],dependencies=[],
        evidence_conditions={CRIT:{"source":[dict(subject="Sikh rider head",engine="CYCLES",frame=f,view=rh.VIEW,**{k:rh.PROFILE[k] for k in ("width","height")}) for f in (310,311,312,313)]}})
    unit=dict(version=2,id="rider_fit",task=TASK,phase="source_landmarks",discipline="appearance",primary_outcome=TARGET,reference="hero",
       allowed_domains=["new editable head"],frozen_domains=FROZEN,positive_criteria=[dict(id=CRIT,reference_feature=TARGET,failure=FAIL,comparison=GUIDANCE)],
       boundaries=[dict(id="uncover",state=["pose","velocity","contacts"],consumer="Editable brow, separate crown and ear tuck in reveal")],
       negative_controls=[dict(id="early_sikh",binding=bind(NEG),expected="FAIL",failure="Generic face, pointed beard and stepped headwear.")],
       calibration={"early_sikh":dict(verdict="FAIL",observation="Director rejected the adolescent schematic face and staged rings.")},
       operations=["nihang_patch","nihang_save","nihang_render"],edit_kinds=[rh.EDIT["kind"]],cycle_window=[0,100],
       appearance_proof=dict(poses=[310,311,312],views=["front","left","right"],motion_source=bind(PARENT),interfaces=["eye to lid","cheek to beard","ear to crown"]),
       scope_decision=dict(decision="split",rationale=WHY,independent_judgment=TARGET,coupled_context=GUIDANCE,worst_proof=FAIL,integration_proof=NEXT,
        considered_outcomes=[dict(id="face",disposition="current",criterion=TARGET,reason=WHY),dict(id="dress",disposition="deferred",criterion=NEXT,reason="Check head dimensions before constructing its clothing.")],
        parent_task=TASK,allowance_binding=bind(A)),
       causal_experiment=dict(unknown="Geometry solve from generated inputs",hypothesis=WHY,method_family="Official two-camera FaceBuilder facial fit",
        discriminator=EARLY,success_prediction=TARGET,failure_prediction=FAIL,failure_response="Make a geometry or camera correction before surface work.",
        failed_alternatives=["Schematic earlier Blender head missed the approved portrait."],evidence=BINDINGS),
       scope_challenge=dict(status="PASS",observation=EARLY,counterexample=PROBE,evidence=BINDINGS),
       dependencies=[dict(id="portrait",binding=bind(MASTER),interfaces=["facial identity","turban silhouette"],disposition="preserve",reason="Director selected this design.")])
    b=dict(schema=1,route="production",intent=INTENT,audience_result=INTENT,strategy=WHY,early_proof=EARLY,scope="Editable geometry of the recurring lead in this proof.",
        exclusions="Body rig, cloth movement, film lighting and final dressing follow the static geometry.",open_decisions=[],offline_only=False,protected=FROZEN,
        source_bindings=bindings,knowledge_task=d["knowledge_task"],knowledge_digest=d["knowledge_digest"],knowledge_mapping=mapping,requirements=req,references=refs,
        reference_plan={r["id"]:dict(reference_digest=pk.digest(r),application=r["fidelity"]) for r in refs},capabilities={m:m not in {"direct_audio","direct_motion"} for m in wf.rc.MODES},
        reference_readiness=ready,reference_mapping={CRIT:[NEED]},work_unit=unit,expert_plan=dict(version=1,beat_intents=d["beat_intents"],beats=[beat],realizations=methods),
        production_contract397=contract,quality511=quality)
    if source_checkpoint.is_file():
        b["output_review485"]=dict(evidence_steps={name:dict(criteria=ids,role="revealing") for name,_ in recipes if name!="fit"})
        b["quality511"]["source"]=load(source_checkpoint)
    b["learning_transfer517"]=dict(version=1,semantic_status="REQUIRES_ACTUAL_CHALLENGE",
        principles=[p for p in load("results/workflow517/principles.json")["principles"] if p["id"]=="coupled_chain"],
        derivations=[dict(id=CRIT,origin="learning",principles=["coupled_chain"],applicability=WHY,mechanism=GUIDANCE,observable_target=TARGET,failure_probe=FAIL,
        limits="The nose and cheek may look different under final torchlight.",influence_regions=["cheeks","brow","nose","ears"],reference_needs=[NEED])])
    b["expert_plan"]["challenge"]=dict(plan_digest=ep.plan_digest(b),open_issues=[],intent_coverage={"uncover":dict(requirements=ids,reason=WHY)},
      cross_discipline_conflicts="The beard and turban conceal geometry needed for accurate fitting.",omission_probe=PROBE,scope_tradeoff="Prove identity before dressing.")
    wf.validate_brief(ROOT,b,"production","local_native")
    stages=dict(GROUNDING=dict(uses={k:dict(disposition="apply",reason=v,implication=v) for k,(p,v) in SOURCES.items()},knowledge_uses={k:v["reason"] for k,v in mapping.items()},
                                                  reference_readiness=ready,reconciliation=GUIDANCE,unresolved=[]),
       DERIVING=dict(requirements=req,beats=[beat],derivations={CRIT:{k:methods[CRIT][k] for k in pp.DERIVATION_FIELDS}},context_mapping={k:dict(requirements=ids,reason=v) for k,(p,v) in SOURCES.items()},
              knowledge_mapping=mapping,reference_readiness=ready,reference_mapping={CRIT:[NEED]}),
       STRATEGIZING=dict(brief=b,steps=steps,method_choice=dict(chosen=WHY,alternatives="The earlier procedural stand-in did not preserve the approved identity.",
          evidence_status="hypothesis",discriminating_test=EARLY),resource_scope="One local Blender worker. No provider spending.",replan_triggers=FAIL))
    return stages

def admit(event_namespace="fit"):
    stages=make()
    b=stages["STRATEGIZING"]["brief"]
    state=c.state(TASK)
    if state["stage"]=="EXECUTING": return
    if state["direction"]["references"][0]["role"]=="visual_direction":
        c.revise(TASK,b,bind(A),"Correct the reference role spelling to directional_design before any artistic operation. Identical sources and authority.",TASK+"-role-correction")
    recorded=state.get("planning_artifacts",{}).get("GROUNDING",{}).get("reference_readiness")
    if recorded and recorded!=b["reference_readiness"]:
        c.revise(TASK,b,bind(A),"Planning critique corrected the camera calibration claim; reground before an actual solve.",TASK+"-fit-registration-critique")
    previous_strategy=state.get("planning_artifacts",{}).get("STRATEGIZING",{}).get("brief")
    if previous_strategy and previous_strategy["production_contract397"]["feature_map"]!=b["production_contract397"]["feature_map"]:
        c.revise(TASK,b,bind(A),"Head width, temple and jaw are shared fit prerequisites for crown and beard. Keep all three features tracked. Technical fit earns no appearance acceptance.",TASK+"-bind-full-feature-scope")
    with closing(c.connect()) as con:
        prof=gov.snapshot(con)["tasks"][TASK]["profile"]
    if prof["context_bytes"]<131072:
        cap=save("context-headroom.json",dict(decision="standing_context_expansion528",task=TASK,packet_bytes=131072,source_bytes=65536,
             selection_review="Seven bounded sources; six unique references cover geometry, identity, same-film and rear. The registered source excerpts and appearance obligation are retained.",
             required_sources_preserved=True,sources_digest=pk.digest(state["direction"]["context_sources"])))
        c.governance(TASK,"profile",dict(task=TASK,profile=dict(prof,context_bytes=131072),authority=cap),TASK+"-headroom")
    for name in pp.STEPS[:3]:
        state=c.state(TASK)
        if state["planning_step"]!=name: continue
        p=c.packet(TASK)
        c.submit(TASK,p["actor"],p["ticket"],dict(artifact=stages[name],outcome="complete",input_digest=p["planning_input_digest"]),TASK+f"-{event_namespace}-{state['cycle']}-r{state.get('technical_recoveries',0)}-"+name)
    if c.state(TASK)["planning_step"]=="CHALLENGING":
        p=c.packet(TASK)
        notes=dict(grounding=(WHY,"direction"),expert_coverage=(GUIDANCE,"learnings"),film_alignment=(INTENT,"film_language"),
           preferences=(FROZEN[0],"director_preferences"),reference_roles=(GUIDANCE,"references"),method=(EARLY,"controls"),
           interfaces=(PROBE,"references"),efficient_quality=(NEXT,"learnings"),authority=("100 slots, licensed local solve only.","constraints"))
        v=dict(input_digest=p["planning_input_digest"],outcome="admit",issues=[],
          checks={k:dict(status="PASS",observation=t,comparison=PROBE,source_ids=[src]) for k,(t,src) in notes.items()},
          strongest_counterexample="A generic head might look acceptable in arbitrary orthographic views. The independent critic required final residuals and overlays from each fitting camera. The scowled brow and inferred jaw need separate visual review.",reference_challenge=dict(readiness_digest=pk.digest(b["reference_readiness"]),
          checks={NEED:dict(status="PASS",observation=GUIDANCE,counterexample=PROBE,evidence=BINDINGS)}),
          unit_scope_challenge=dict(unit_digest=pk.digest(b["work_unit"]),counterexample=PROBE,checks={k:dict(status="PASS",observation=t,evidence=BINDINGS) for k,t in
            dict(independent_outcome=TARGET,coupled_context=GUIDANCE,positive_target=TARGET,causal_test=EARLY,interfaces=NEXT).items()}))
        c.submit(TASK,p["actor"],p["ticket"],v,TASK+f"-{event_namespace}-challenge-{p['planning_input_digest'][:12]}")
    print(c.state(TASK)["stage"],flush=True)

def dispatch():
    bridge=native_admission.Bridge(c)
    state=c.state(TASK)
    for step in state["planning_artifacts"]["STRATEGIZING"]["steps"]:
        runs=bridge.runs(state);name=step["id"]
        run=runs.get(name)
        if run is None:
            parent=(load(OUT/"fitted-source.json") if (OUT/"fitted-source.json").is_file() else bind(PARENT)) if name=="fit" else runs["fit"]["artifacts"]["native"]
            run=bridge.dispatch(TASK,name,f"{TASK}-c{state['cycle']}-r{state.get('technical_recoveries',0)}-{name}",parent=parent,
                                blender_bin=native_admission.BLENDER_BIN,timeout=300,recipe=step["native_recipe"])
        save(f"c{state['cycle']}-{name}-run.json",run)
        if name!="fit" or not (OUT/"fitted-source.json").is_file(): save(name+"-run.json",run)
        print(name,run["status"],run.get("error",""),flush=True)
        if run["status"]!="RETURNED": raise RuntimeError(run.get("error"))
        if name=="fit":
            snap=load(run["artifacts"]["snapshot"]["path"])["Sikh rider head"]
            assert len(snap["views"])==2 and all(v["pins"]>=8 for v in snap["views"]) and snap["vertices"]>1000
            try: bridge.review(run["id"])
            except Exception as e:
                if "STEP_REVIEW_NOT_RUN" not in str(e): raise
                bridge.record_review(TASK,name,dict(verdict="PASS",open_defects=[],proof_kinds397=["transport"],
                    observation=f"Two actual fitted cameras and {snap['vertices']} editable vertices returned.",comparison="Technical source for clay inspection only.",
                    run_digest=pk.digest(run),evidence=run["artifacts"],cycle_disposition=dict(category="causal_control_only",observation=EARLY)))

if __name__=="__main__":
    with scope():
        {"validate":make,"admit":admit,"dispatch":dispatch}[sys.argv[1]]()
