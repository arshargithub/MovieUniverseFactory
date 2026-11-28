"""Bind visual observations to the precise current plan before another attempt."""
from fit import *
def close(prefix,cycle,text,success=False,extra=()):
    gate=c.retrospective_packet(TASK)["gates"].get("__requirements__",{})
    if gate.get("status")!="TESTING":return
    assert gate["admitted_event"]==TASK+f"-dressed-c{cycle}-retro-admit"
    refs={k:load(OUT/f"{prefix}-c{cycle}-{k}-run.json")["artifacts"]["frame"] for k in ("front","profile","rear",*extra)}
    witness=save(f"observed-c{cycle}.json",dict(dressed_identity=success,observation=text,**refs))
    baseline=bind(OUT/"first-dress-visible-rejection.json")
    evidence=dict(**refs,reference=bind(MASTER),after=witness,before=baseline)
    ident=TASK+f"-observed-identity-c{cycle}"
    c.retrospective(TASK,"outcome",dict(role="diagnostic",attempt=ident,evidence=evidence,observations=[dict(requirement="__requirements__",status="PASS" if success else "FAIL",observation=text)]),ident)
    c.retrospective(TASK,"evaluate",dict(key="__requirements__",evaluation=dict(admission_event=gate["admitted_event"],outcome_event=ident,result="effective" if success else "ineffective",observation=text,evidence=evidence,
       quality511=dict(signal="dressed_identity",actual=text,witness=witness),
       intervention517=dict(category="implementation",hypothesis="The construction and packed materials preserve the dressed identity in a turn.",prediction="Both a legible reveal and continuous crown at the back.",counterfactual="A better crown alone cannot establish the whole fitted head.",signal="dressed_identity",before=dict(evidence=baseline,selector=["dressed_identity"],observed=False),after=dict(evidence=witness,selector=["dressed_identity"],observed=success)))),ident+"-effect")
if __name__=="__main__":
    with scope():close("loft",6,"Rear crossed folds are legible. The purported uncovered state reads covered across the nose and mouth. Beard has large shelves and the reverse neck is black. Reject.")
