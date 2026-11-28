"""Serial local qualification of the recurring Sikh rider's editable head."""
import json
from contextlib import closing
from pathlib import Path

from movie_factory import production_workflow as wf, production_knowledge as pk
from movie_factory import production_allowance, production_governance as gov
from movie_factory.hash_validation479 import scope

ROOT = Path.cwd()
OUT = Path("results/sikh552-head")
G = Path(".runtime/art-direction/sikh552-head/guides")
TASK = "sikh552-rider-face-turban"
CAP = "sikh-rider-identity"
FAMILY = "sikh-rider-facebuilder-fit"
FEATURES = ["face_identity", "crown_construction", "groom_and_reveal"]
A = ".runtime/requests/sikh552-grant100.txt"
PARENT = ".runtime/art-direction/series01-sikh257/hero-05/hero-control.blend"
MASTER = ".runtime/art-direction/series01-sikh257/sikh-uncovered-concept-v03.png"
PASHTUN = ".runtime/art-direction/series01-facebuilder-trial-01/natural152-preview-16/front.png"
INTENT = "Recognize the same rugged Sikh protagonist from the approach, over the shoulder and through the uncover."
FROZEN = ["Approved v03 portrait identity", "Accepted Pashtun performance and look", "Existing edit, motorcycle and other characters"]
c = wf.Controller(ROOT, ".runtime/factory-entry.sqlite3")

def bind(p):
    return dict(path=str(p),sha256=pk.file_hash(ROOT / p))

def save(name, value):
    path = OUT / name
    path.write_text(json.dumps(value, indent=2) + "\n")
    return bind(path)

def load(p):
    return json.loads((ROOT / p).read_text())

SOURCES = {
    "direction": (".runtime/requests/sikh-hero-facebuilder552.txt", "Build a usable face and turban, preferring separate objects."),
    "learnings": (str(OUT / "FITTING_BRIEF.md"), "A healthy oblique and clean texture do not follow from one successful frontal fit."),
    "film_language": ("docs/planning/SERIES_01_SIKH_BASELINE_V01.md", "Use the approved rugged portrait in the same illustrated film as the Pashtun."),
    "director_preferences": (".runtime/requests/sikh552-rear-reference.txt", "Keep tied construction credible from behind."),
    "references": ("docs/knowledge/SIKH_FOUNDATION_REJECTION_271.md", "Crown shape, beard silhouette and deep-set eyes determine character recognition."),
    "controls": (str(OUT/"knowledge-task.json"), "Bind the source images, tested facial cleanup and recurring actor qualification."),
    "constraints": (A, "One hundred local production corrections total. No new spending.")
}
REFDATA = [
    ("hero", MASTER,"visual_direction","Rugged Sikh rider portrait governs facial identity and tied cloth.", "Framing and lighting may be varied to inspect form.", "The hidden jaw and rear wrap are inferred."),
    ("front",G/"fit-front.png","source_evidence","Use the unobscured frontal facial landmarks.", "Expression and lighting can be neutralized.","Generated skin, ears and scalp are construction hypotheses."),
    ("oblique",G/"fit-oblique.png","source_evidence","Use the complementary oblique to fit actual depth.","Focal and orientation are estimated.","Painted brow contraction need not persist in neutral."),
    ("rear",G/"falcon-paired-wrap-p129.png","source_evidence","Observe the descending layers and nape closure in a historical tie.","Exact fabric path follows the approved hero.","This plate has a different tie and does not establish the loose end."),
    ("rear_design",G/"crown-rear-pair.png","source_evidence","Trace crossings in the back and rear three-quarter proposal.","Reduce height and retain a single end at the ear.","The broad forked loose ends differ from the hero."),
    ("film",PASHTUN,"source_evidence","Match film detail and skin response at face-reveal scale.","Individual facial proportions belong to the Sikh actor.","Do not transfer the Pashtun identity.")
]
NEED="head_inputs"
CRIT="two_view_fit"
def direction():
    rows=[dict(id=k, category=k,binding=bind(p),status="adopted",required=True,statement=v,scope="Recurring rider head.",lines=[1,min(16,len(Path(p).read_text().splitlines()))]) for k,(p,v) in SOURCES.items()]
    refs=[dict(id=i,role=r,binding=bind(p),authority=a,scope="Head, turban and future uncover.",fidelity=a,
         allowed_variation=v,not_authority=n,aspects=[dict(id="observed_"+i,instruction=a,requirements=[CRIT])]) for i,p,r,a,v,n in REFDATA]
    packet=pk.task_packet(ROOT,load(OUT/"knowledge-task.json"))
    assert packet["dispatch_ready"], packet["blockers"]
    needs=[dict(id=NEED,purpose="technical_validation",critical=True,coverage=["landmarks","rear"],question="Can a clean two-view head be fitted while retaining a separate evidence source for the invisible rear of the cloth?")]
    return dict(intent=INTENT,deliverable_id=TASK,protected=FROZEN,references=refs,beat_intents={"uncover":INTENT},
                knowledge_task=str(OUT/"knowledge-task.json"),knowledge_digest=packet["packet_digest"],context_sources=rows,
                reference_scope=dict(version=1,id=TASK,kind="production",needs=needs))

def enroll():
    auth=bind(A)
    d=direction()
    c.create(TASK,"production",auth,TASK+"-create",max_corrections=20,direction=d,mode="local_native",admission="sikh552-grant100")
    amendment=save("grant-remainder.json",dict(task=TASK,decision="approve_additional_corrections",additional_corrections=80,prior_cycle=0,
      prior_max_corrections=20,human_source=auth,director_reply="100 cycles approved",question="Apply the remaining 80 of the same 100 approved slots."))
    route=TASK+"-record-remainder"
    c.route_request(route,dict(text="100 cycles approved",operations=["code"],amendment_task=TASK,authority=amendment,rationale="Complete the single allocation."))
    production_allowance.extend(c,TASK,route,amendment,TASK+"-record100")
    for name in ("release01","trailer01"):
        with closing(c.connect()) as con:
            nodes=gov.snapshot(con)["nodes"]
        if nodes[name]["limit"] == 1100:
            approval=save("grant-"+name+".json",dict(decision="approve_governance_allocation",node=name,old_limit=1100,new_limit=1200,human_source=auth))
            c.governance(TASK,"allocation",dict(node=name,limit=1200,authority=approval),TASK+"-allocate-"+name)
        elif nodes[name]["limit"] != 1200:
            raise RuntimeError("Unexpected allocation "+name)
    parent="trailer01"
    for kind,name in (("capability",CAP),("family",FAMILY)):
        c.governance(TASK,"node",dict(id=name,kind=kind,parent=parent,limit=100,authority=auth,purpose="Fit and verify the recurring rider head and tied cloth."),TASK+"-"+kind)
        parent=name
    state=c.state(TASK)
    c.governance(TASK,"migrate",dict(task=TASK,state_digest=pk.digest(state),baseline_slots=0,original_limit=100,features=FEATURES,
        historical_age={f:0 for f in FEATURES},history_evidence={"authority":auth},unknowns=["A suited 3D principal still needs fresh visual evidence."],
        profile=gov.DEFAULTS,node=FAMILY,remaining_allocation=100,authority=auth,lane="production"),TASK+"-migrate")
    save("grant-receipt.json",dict(approved=100,authority=auth,status=c.governance_status(TASK)))

if __name__ == "__main__":
    with scope():
        enroll()
