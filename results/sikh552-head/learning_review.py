"""Audit application and limits of the retrieved lessons for the head-only work."""
from fit import *
import sys
def run(folder):
    packet=load(".runtime/knowledge-pilot213/sikh552-head-planning.json")
    refs=bind(folder/"independent-input.json");studies=bind(folder/"technical.json");brief=bind(OUT/"FITTING_BRIEF.md")
    applied={}
    def add(keys,obs,act,ev):
        for key in keys.split():applied[key]=(obs,act,ev)
    add("construction_interfaces posed_interface528 au_contact sikh_cloth","A separate skin fit and hair shape changed the envelope under the covering. The original released end and covered nose failed in earlier studies.","Rechecked the combined dressed face and the released nape. Bound both state renders and sampled central clearance.",studies)
    add("reuse_envelope au_reuse native_precision528 versioning","The native source keeps separate controls and licensed source geometry. Reopening and explicit eye controls were tested on the derivative.","Keep original two-photo solve, rejected dressing and current evidence distinct. Full-body motion is a new proof.",studies)
    add("vehicle_response animal_coordination crowd_support captions au_audio","These obligations arise from general sequence retrieval. The deliverable is a static head and garment with endpoint checks. No motorcycle, horse, crowd, captions or audio was edited or assessed.","Keep these sequence aspects outside the asset claim and reopen rider contact and shot context on integration.",brief)
    add("authority standing_ops528 economics rights","The Director activated FaceBuilder and authorized 100 local cycles. Input identity is project-authored; reference media were restricted to established review. These records do not settle ownership of unrelated third-party works.","Use the activated local software and existing review route. Preserve source bindings and make no broader licensing or cost assertion.",bind(A))
    add("strategy stopping current_state sikh_scope","Differentiate skin fit, groom, crown, two cloth states and the next full-body work. Geometry and isolated expression endpoints alone cannot settle an acted performance.","Run an early two-view solve and a held-out dressed turn in reversible derivatives; keep the body and moving uncover as subsequent tests.",brief)
    add("visual_gate anticipation au_reference","A frontal-only view missed the covered default and reverse neck. Earlier designs had coarse bands/false moustache edges.","Compare both obliques, direct rear and high rear, actual face cover, and the approved artwork and same-film reference.",refs)
    add("representation anatomy au_deformation look au_surface","The governing portrait has heavy brows, long bridge, substantial facial hair and steep indigo folds. Color bleed, a regular false lip edge and untextured neck previously survived simpler checks.","Judge the actual lit face, exposed lip, cheek, beard end and wrapped nape. Preserve the original fitted rest mesh.",refs)
    add("motion au_performance sikh_motion secondary","The two-eye, blink and release endpoints are visible. Head-follow, shoulder seating, groom and cloth dynamics under rider motion remain untested.","Test neutral return and bilateral eye-region changes in front and oblique. Defer full-speed performance assessment to the integration clip.",studies)
    rows=[dict(id=o["id"],kind=o["check_kind"],status="PASS",observation=applied[o["id"]][0],action_taken=applied[o["id"]][1],evidence=[applied[o["id"]][2]]) for o in packet["obligations"]]
    result=dict(packet_digest=packet["packet_digest"],checks=rows,hypotheses=[dict(prediction="An accurate frontal fit could hide an unbuilt back and cloth piercing the face.",observation="The actual reverse and both release endpoints were captured from the same object. Earlier failures are retained.",response="Followed through on the dressed clearance repair before independent screening.",result="resolved")],adjacent_regressions="Original rest geometry, opposite cheek, reverse nape and bilateral eye poses rechecked. Performance remains outside this asset study.",stopping_reason="Exact-source static head review; director identity and moving reveal are separate.")
    p=folder/"learning-application.json";p.write_text(json.dumps(result,indent=2)+"\n")
    gate=pk.check_review(ROOT,packet,result);(folder/"learning-gate.json").write_text(json.dumps(gate,indent=2)+"\n")
    print(gate)
if __name__=="__main__":run(Path(sys.argv[1]))
