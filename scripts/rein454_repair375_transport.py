"""Technical/component transport only; never infer artistic acceptance."""
import json,sys
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk
from movie_factory.native_admission import Bridge
R=Path.cwd();D=R/'results/nihang454-native-resume/repair375';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);B=Bridge(C);step=sys.argv[1];run=B.runs(s)[step];assert run['status']=='RETURNED';assert not pk.read_json(R,run['artifacts']['scripts']['path']).get('known_source_defects')
note='Native derivative returned through admitted bridge; technical transport only. Actual complete right grasp/contact remains unqualified until all revealing views are inspected.'
if step=='repair375':
 p=Path(run['artifacts']['native']['path']).parent/'rein441.json';g=pk.read_json(R,str(p));assert all(x['value']<=x['threshold'] for x in g['guard'].values());assert len(g['frames'])==140
 p=Path(run['artifacts']['native']['path']).parent
 support=pk.read_json(R,str(p/'support454.json'));assert all(x['value']<=x['threshold'] for x in support['guard'].values())
 query=pk.read_json(R,str(p/'repair454.json'))['query'];assert len(query['rows'])==52
 for row in query['rows']:assert row['closed_manifold'] and not row['ambiguous_vertices'] and not row['consistent_inside_over_3mm'],row
 assert all(q['actual_inside']==q['expected_inside'] for q in query['calibration'])
 note+=' Actual original441/support guards pass across140frames;52actual hand/horse frames301..352are closed-manifold/unambiguous with no vertices inside deeper than3mm. Geometry calibration passes. This does not prove anatomical/contact art or fullspeedAV.'

if step!='repair375':
 source=pk.read_json(R,'.runtime/factory-native/leader454-c375-repair-repair375/snapshot.json');actual=pk.read_json(R,run['artifacts']['snapshot']['path']);assert actual==source
 note+=' Selected333source snapshot matches current375parent exactly; control camera does not qualify motion.'

v=dict(verdict='PASS',observation=note,comparison='Actual returned technical outputs versus admitted frozen guards; no shape/contact/AV pass.',open_defects=[],evidence=run['artifacts'],run_digest=pk.digest(run),proof_kinds397=['transport'],cycle_disposition=dict(category='causal_control_only',observation='Transport and preserved context only; actual art review separate.'),requirement_outcomes={q['id']:dict(status='PASS' if q['id']=='preservation' else 'NOT_TESTED',observation=note) for q in s['brief']['requirements']})
B.record_review(T,step,v);(D/f'c{s["cycle"]}-{step}-review.json').write_text(json.dumps(v,indent=2)+'\n');print(step,'transport recorded')
