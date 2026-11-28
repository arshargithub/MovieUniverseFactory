from articulate import *
def retry_failed():
    state=c.state(TASK)
    gate=c.retrospective_packet(TASK)["gates"].get("__requirements__",{})
    if state["cycle"]==9 and gate.get("status")=="TESTING":
        tech=bind(".runtime/factory-native/sikh552-rider-face-turban-c9-portrait-dress/worker-status.json")
        before=bind(OUT/"observed-c8.json");msg="No cycle 9 render. Outer moustache fibre tips extended beyond the skin surface. Their roots are on the lip, while unsupported tips need to continue freely."
        after=save("observed-c9.json",dict(dressed_identity=False,observation=msg,worker=tech))
        ident=TASK+"-c9-groom-no-output";ev=dict(source=before,worker=tech,actual=after)
        c.retrospective(TASK,"outcome",dict(role="diagnostic",attempt=ident,evidence=ev,observations=[dict(requirement="__requirements__",status="FAIL",observation=msg)]),ident)
        c.retrospective(TASK,"evaluate",dict(key="__requirements__",evaluation=dict(admission_event=gate["admitted_event"],outcome_event=ident,result="ineffective",observation=msg,evidence=ev,quality511=dict(signal="dressed_identity",actual=msg,witness=after),
               intervention517=dict(category="implementation",hypothesis="Project each fibre on the actual lip.",prediction="The upper lip is correctly visible.",counterfactual="Free tips can extend past the fitted cheek.",signal="dressed_identity",before=dict(evidence=before,selector=["dressed_identity"],observed=False),after=dict(evidence=after,selector=["dressed_identity"],observed=False)))),ident+"-evaluate")
    dispatch_stage(load(OUT/"finish-c8-dress-run.json")["artifacts"]["native"],loft.PORTRAIT_EDIT,"portrait-tip","Keep the moustache roots fitted; free tips continue past the jaw. Integrate sober eye acting and a front, reverse and moonlit reveal test.",list(range(319,328)))
if __name__=="__main__":
    with scope():retry_failed()
