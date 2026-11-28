"""Request a fresh, frozen production critique on the exact native candidate."""
from pathlib import Path
from contextlib import closing
import tempfile,sys,json
from fit import *
from movie_factory import output_review485 as eyes
def write_once(p,value):
    if p.exists():
        if json.loads(p.read_text())!=value:raise ValueError("FROZEN_ARTIFACT_CHANGED:"+str(p))
    else:p.write_text(json.dumps(value,indent=2,sort_keys=True)+"\n")
def examine(folder,suffix=""):
    q=load(folder/"independent-input.json");builder=load(folder/"builder-review.json")
    state=c.state(TASK);cycle=state["cycle"]
    assert builder["native"]==q["candidate"]["artifacts"]["native"] and builder["cycle"]==cycle
    prefix=TASK+f"-production-portrait-{cycle}"+suffix;folder=folder/"independent";folder.mkdir(exist_ok=True)
    grant=folder/"assignment.json"
    write_once(grant,dict(task=TASK,cycle=cycle,director_request=bind(".runtime/requests/sikh-hero-facebuilder552.txt"),authority=bind(A),native=builder["native"],
        scope=q["domain"],calls=1,purpose="production",provider="Established tool-free ChatGPT-authenticated Sol 6.1 High. No API key or paid-service fallback."))
    with closing(c.connect()) as con:events=eyes.events(con)
    if not any(e["id"]==prefix for e in events):eyes.authorize_calls(c,bind(grant),1,"production",prefix)
    packet=eyes.packet_from_state(state,q["candidate"],q["domain"],"01a0878c-e7a2-75e0-873c-c31d97f879a1",q["views"],q["references"],set(q["criteria"]))
    record=folder/"request.json"
    if not record.exists():write_once(record,dict(request=eyes.prepare(c,packet,prefix+"-packet")))
    req=load(record)["request"];prompt,images=eyes.model_input(packet)
    write_once(folder/"input.json",dict(prompt=prompt,images=images))
    raw=folder/"raw.json"
    if not raw.exists():
        eyes.run_frozen(c,prefix,prompt,images,Path(tempfile.mkdtemp(dir="/private/tmp",prefix="mf-rider-critic-")),ROOT/raw,prefix+"-call",request=req)
    result=load(raw)["result"]
    print({k:v["status"] for k,v in eyes.cell_rows(result).items()},flush=True)
    eyes.observe(c,req,result,prefix+"-call",prefix+"-observation")
    with closing(c.connect()) as con:events=eyes.events(con)
    if not any(e["kind"]=="technical" and e["data"].get("request")==req for e in events):
        eyes.technical(c,req,[dict(status="PASS",evidence=bind(folder.parent/"technical.json"),observation="Fresh local workers loaded the same native source. The documented neutral return and separate eye rotations were checked against both projected eye regions.")],prefix+"-technical")
    receipt=folder/"receipt.json"
    if not receipt.exists():write_once(receipt,eyes.seal(c,req,prefix+"-seal"))
    print(load(receipt)["qualification"],flush=True)
if __name__=="__main__":
    with scope():examine(Path(sys.argv[1]))
