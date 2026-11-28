from fit import *
with scope():
    checkpoint=OUT/"fitted-source.json"
    if not checkpoint.exists():
        run=load(OUT/"fit-run.json")
        assert run["status"]=="RETURNED"
        save(checkpoint.name,run["artifacts"]["native"])
    b=make()["STRATEGIZING"]["brief"]
    state=c.state(TASK)
    if state["stage"]=="EXECUTING" and not state["brief"].get("output_review485"):
        c.revise(TASK,b,bind(A),"Fit saved with 26 and 19 landmark readbacks. Reopen its immutable derivative and expose its actual face to image judgment in each angle.",TASK+"-clay-screen")
    admit()
    dispatch()
