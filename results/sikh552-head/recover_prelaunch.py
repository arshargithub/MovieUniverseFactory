from fit import *
from movie_factory import native_startup_recovery, storage545

with scope():
    state=c.state(TASK)
    if not state.get("technical_recoveries"):
        run=load(OUT/"fit-run.json")
        step=state["planning_artifacts"]["STRATEGIZING"]["steps"][0]
        evidence=native_startup_recovery.verify(ROOT,run,step,native_admission.engine_digest())
        save("verified-local-prelaunch.json",evidence)
        request=dict(state["routing"]["request"],continuation=True,rationale="Retry on the verified local production SSD with original inputs and preserved failure.")
        c.route_request(TASK+"-prelaunch",request,TASK)
        c.recover_native_control(TASK,TASK+"-prelaunch",state["direction"],"Mac sandbox denied diskutil before the worker existed. The actual SSD UUID and exact recipe have now been verified.",TASK+"-recover-prelaunch")
    state=c.state(TASK)
    if state["planning_engine"]!=pp.engine_digest():
        c.reconcile_recovery_planner(TASK,TASK+"-prelaunch","Reviewed the new diskutil guard-evidence reader. Original admission and recipes are unchanged.",TASK+"-reconcile-storage-guard")
    admit()
    dispatch()
