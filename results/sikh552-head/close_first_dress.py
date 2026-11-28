from fit import *
import dressed
from movie_factory import retrospective as retro

def close():
    key="__requirements__";g=c.retrospective_packet(TASK)["gates"].get(key,{})
    if g.get("admitted_event")!=TASK+"-dressed-c5-retro-admit":return
    old=dressed.stages_for_dress()["STRATEGIZING"]["brief"]
    assert pk.digest(old)==g["plan"]
    b=bind(OUT/"first-dress-original-brief.json")
    frame=load(OUT/"dressed-c5-front-run.json")["artifacts"]["frame"]
    witness=save("first-dress-visible-rejection.json",dict(dressed_identity=False,
                 observation="Cylindrical crossed bars and hard flat beard hem; visible in the actual native front.",frame=frame))
    prior=save("bare-fit-dress-limits.json",dict(dressed_identity=False,frame=load(OUT/"c4-front-run.json")["artifacts"]["frame"]))
    ev=dict(front=frame,witness=witness,before=prior)
    ident=TASK+"-c5-historical-meta"
    with closing(c.connect()) as con:
        observed=next(e for e in retro.events(con,TASK) if e["id"]==ident+":observation")
    assert pk.digest(load(b["path"]))==observed["data"]["plan"]
    ev["reconciliation"]=save("historical-json-reserialization.json",dict(original=observed["data"]["evidence"]["exact_historical_brief"],reserialized=b,
        identical_parsed_brief_digest=pk.digest(old),scope="Builder rewrote a diagnostic JSON with different key insertion order. Original byte hash is historical; this copy independently matches the canonical plan content. No image/source files changed. No artistic acceptance."))
    ev["reconstructed_brief"]=b
    c.retrospective(TASK,"evaluate",dict(key=key,evaluation=dict(admission_event=g["admitted_event"],outcome_event=ident+":observation",result="inconclusive",
        observation="No same-plan meta rating at the time of capture. Builder later rejected the rendered crown bands and beard silhouette.",evidence=ev,
        quality511=dict(signal="dressed_identity",actual="Rendered but visibly inadequate; no acceptance.",witness=witness),
        intervention517=dict(category="implementation",hypothesis="A continuous cloth strip and rooted strand groom will read like the approved identity.",
           prediction="Broad cloth folds and a natural beard hem at reveal scale.",counterfactual="Geometry can be continuous while folds look like rods.",
           signal="dressed_identity",before=dict(evidence=prior,selector=["dressed_identity"],observed=False),
           after=dict(evidence=witness,selector=["dressed_identity"],observed=False)))),ident+"-evaluate")
if __name__=="__main__":
    with scope():close()
