"""Record actual connection result without claiming artistic qualification."""
import json
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,retrospective as rt
R=Path.cwd();C=w.Controller(R,'.runtime/factory-entry.sqlite3');T='sikh335-supporting-appearance';s=C.state(T);assert s['cycle']==569;D=R/'results/grip521-connection-interface/c569';bind=lambda x:dict(path=x,sha256=p.file_hash(R/x))
with C.connect() as con:v=rt.snapshot(con,T)
trials={i:x for i,x in v['interventions'].items() if i.startswith('grip519-569-') and 'result' not in x}
source='.runtime/factory-native/grip521-c569-carryConnection/runner-status.json';actual=p.read_json(R,source);assert not actual['ok']

for label,value,origin in [('before',False,'results/workflow517/native/PRODUCER_CURRENT_RECEIPT.json'),('after',False,source)]:
 (D/(label+'-signal.json')).write_text(json.dumps(dict(moving_connection=value,definition='Actual rigid hand/shaft carry with unchanged local source data and closed wrist rim in the bounded test; not anatomical/artistic/performance acceptance.',source=bind(origin)),indent=2)+'\n')
ev=dict(before=bind(str((D/'before-signal.json').relative_to(R))),after=bind(str((D/'after-signal.json').relative_to(R))),readback=bind(source),images=bind('results/grip521-connection-interface/c569/MAPPING_FAILURE.md'))
C.retrospective(T,'outcome',dict(attempt='grip521-569-mapping',role='diagnostic',origin='actual_failed_native_guard_and_retained_prefix_images',observations=[dict(requirement=x['key'],status='FAIL' if x['key']=='leader' else 'UNKNOWN',observation='569aborted before tag/weld creation: armature-only body mapping found0vertices while bridge found29. Actual visible forearm is modified upstream of504join. No candidate saved. Ground next mapping in actual prejoin geometry and prove ID/tag propagation before repair.') for x in trials.values()],evidence=ev),'grip521-569-post-mapping')
for ident,x in trials.items():
 result=dict(result='inconclusive',admission_event=ident,outcome_event='grip521-569-post-mapping',observation='Reject568despite zero boundary edges: final form preservation is a veto. Apply scope reassessment to the isolated forearm/bridge rim, leave source broad join/fist untouched and repeat full guard set.',evidence=ev,quality511=dict(signal='moving_connection',actual='All boundary counts0but final-fist surface error2.718e-5m fails; outside-wrist error0and source arrays exact. Broad-mask scalar trial is rejected.',witness=ev['after']),intervention517=dict(category='representation',hypothesis='Rigid accepted hand/shaft carry with articulated support can replace world-static donors.',prediction='Attachment becomes moving while accepted local hand coordinates stay unchanged.',counterfactual='A world-static fist or an opened wrist seam would not establish connected motion.',signal='moving_connection',before=dict(evidence=ev['before'],selector=['moving_connection'],observed=False),after=dict(evidence=ev['after'],selector=['moving_connection'],observed=False)))
 C.retrospective(T,'evaluate',dict(key=x['key'],evaluation=result),ident+'-effect')
print('566failed guard recorded; retained prefix is progress only, complete connection not passed.')
