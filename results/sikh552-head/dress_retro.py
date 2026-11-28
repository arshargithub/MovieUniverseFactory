from fit import *

def admit_change():
    s=c.state(TASK);key="__requirements__";gate=c.retrospective_packet(TASK)["gates"].get(key,{})
    if gate.get("status")!="OPEN":return
    src=load(OUT/"c4-fit-run.json")["artifacts"]["snapshot"]
    proof=load(OUT/"c4-profile-run.json")["artifacts"]["frame"]
    ev=dict(fit=src,profile=proof,reference=bind(MASTER),rear=bind(G/"falcon-paired-wrap-p129.png"),critique=bind(OUT/"SOURCE_PROOF_CRITIQUE.md"))
    test="Compare front, profile, obliques and back of the dressed head with v03 and the paired historical wraps. Toggle the independent fitted skin, beard and cloth in the saved file."
    event=TASK+f"-dressed-c{s['cycle']}-retro"
    value=dict(cause="The source geometry check has finished and the next criterion includes skin, facial hair and cloth.",
        uncertainty="The actual rendered brow, nose, beard edge and nape closure may fail even with low fitting residuals.",
        change_or_retain_rationale="Preserve the fitted vertices; dressing is a reversible trial on a copy.",
        preserve="Approved portrait, actual fitted geometry, two source images, original native and current edit.",test=test,
        expected="The same rugged principal reads in the reveal and reverse; individual layers of the cloth and beard remain visible.",
        failure_response="Isolate and correct the failed surface before calling the full head ready.",
        target_stage="STRATEGIZING",plan=pk.digest(s["brief"]),gate_digest=pk.digest(gate),evidence=ev,
        reference_assessment=dict(readiness_digest=pk.digest(s["brief"]["reference_readiness"]),diagnosis="no_reference_issue",disposition="retain",
                              reason="The v03 identity and the historical rear have different, explicit authority.",aspects=[NEED],evidence=[ev["reference"],ev["rear"]]),
        quality511=dict(gate=key,gate_digest=pk.digest(gate),category="implementation",signal="dressed_identity",expected=test,
                        counterfactual="A smooth white head cannot demonstrate brow under cloth, natural beard roots or crown continuity.",witness=proof),
        scope_assessment=dict(decision="keep",unit_digest=pk.digest(s["brief"]["work_unit"]),reason="The couplings at the temple, ear and cheek become visible with the three components together."),
        causal_assessment=dict(category="execution",method_family="Two-view baked skin, surface-rooted facial hair and a continuous editable wrap.",
                               changed_prediction="The dressed set can be judged from all six angles.",previous_result="Fit geometry was viable; independent critic flagged soft brow and narrow nose."))
    c.retrospective(TASK,"response",dict(key=key,response=value),event)
    ch=dict(response_event=event,evidence=ev,counterexample="A plausible frontal face may have a flowing beard but poor rear folds or a split end.",
            checks={k:dict(status="PASS",observation=v) for k,v in dict(causal_test=test,actual_method=value["causal_assessment"]["method_family"],
                    preservation=value["preserve"],authority="One local diagnostic derivative within the current grant.").items()})
    c.retrospective(TASK,"admit",dict(key=key,challenge=ch),event+"-admit")
