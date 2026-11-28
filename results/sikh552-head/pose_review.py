from articulate import *
def record_failure(slug,cycle,reason):
    gate=c.retrospective_packet(TASK)["gates"].get("__requirements__",{})
    if gate.get("admitted_event")!=TASK+f"-dressed-c{cycle}-retro-admit" or gate.get("status")!="TESTING":return
    run=load(OUT/f"{slug}-c{cycle}-dress-run.json");assert run["status"]=="FAILED"
    worker=bind(Path(".runtime/factory-native")/run["id"]/"runner-status.json")
    before=bind(OUT/"observed-c8.json")
    after=save(f"no-candidate-c{cycle}.json",dict(dressed_identity=False,observation=reason,worker=worker))
    ident=TASK+f"-c{cycle}-no-candidate";ev=dict(source=before,evidence=worker,actual=after)
    c.retrospective(TASK,"outcome",dict(role="diagnostic",attempt=ident,evidence=ev,observations=[dict(requirement="__requirements__",status="FAIL",observation=reason)]),ident)
    c.retrospective(TASK,"evaluate",dict(key="__requirements__",evaluation=dict(admission_event=gate["admitted_event"],outcome_event=ident,result="ineffective",observation=reason,evidence=ev,quality511=dict(signal="dressed_identity",actual=reason,witness=after),intervention517=dict(category="implementation",hypothesis="Native groom and ocular integration will reopen.",prediction="Complete derivative and visible result.",counterfactual="Technical failure before save leaves the appearance unmeasured.",signal="dressed_identity",before=dict(evidence=before,selector=["dressed_identity"],observed=False),after=dict(evidence=after,selector=["dressed_identity"],observed=False)))),ident+"-evaluate")
if __name__=="__main__":
    with scope():
        record_failure("portrait-tip",10,"Blender reported SIGBUS after loading the character, before its output. Replace live mesh RNA references with immutable vertex/UV copies during ocular fitting.")
        dispatch_stage(load(OUT/"finish-c8-dress-run.json")["artifacts"]["native"],loft.PORTRAIT_EDIT,"eye-fit","Use the fixed source topology and independent UV buffers across mesh edits. Preserve the fitted lip groom and original head shape. Verify both eyes, lids and rear crown.",list(range(319,328)))
