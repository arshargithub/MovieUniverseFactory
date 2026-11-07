"""Resume only the existing infrastructure proof, preserving all attempts."""
import argparse,json
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,planning_pipeline as pp
from movie_factory.native_admission import Bridge,BLENDER_BIN

R=Path(__file__).resolve().parents[2];D=R/'results/workflow517/native';T='workflow517-native-evidence'
C=w.Controller(R,'.runtime/factory-entry.sqlite3')

def write(path,data):path.write_text(json.dumps(data,indent=2)+'\n')

def plan():
    s=C.state(T);folder=D/f"c{s['cycle']}";b=json.loads((folder/'brief.json').read_text())
    assert s['cycle'] in {2,3,4} and s['planning_step']=='GROUNDING'
    ground=json.loads((D/'grounding-final.json').read_text())['artifact']
    ground['knowledge_uses']={i:v['reason'] for i,v in b['knowledge_mapping'].items()}
    ground['reference_readiness']=b['reference_readiness']
    derived=json.loads((D/'deriving-final.json').read_text())['artifact']
    derived.update(requirements=b['requirements'],beats=b['expert_plan']['beats'],
        derivations={i:{key:v[key] for key in pp.DERIVATION_FIELDS} for i,v in b['expert_plan']['realizations'].items()},
        knowledge_mapping=b['knowledge_mapping'],reference_readiness=b['reference_readiness'],reference_mapping=b['reference_mapping'])
    strategy=json.loads((D/'strategizing-final.json').read_text())['artifact'];strategy['brief']=b
    for stage,artifact in [('GROUNDING',ground),('DERIVING',derived),('STRATEGIZING',strategy)]:
        packet=C.packet(T);result=dict(input_digest=packet['planning_input_digest'],outcome='complete',artifact=artifact)
        C.submit(T,packet['actor'],packet['ticket'],result,f"workflow517-c{s['cycle']}-"+stage);write(folder/(stage.lower()+'.json'),result)
    packet=C.packet(T);packet.pop('ticket',None);write(folder/'challenge-input.json',packet)
    print('Fresh challenge ready; no native work yet.')

def dispatch(step):
    s=C.state(T);assert s['cycle'] in {2,3,4} and s['stage']=='EXECUTING'
    B=Bridge(C);steps={x['id']:x for x in s['planning_artifacts']['STRATEGIZING']['steps']}
    parent=s['brief']['references'][0]['binding'] if step=='save' else B.runs(s)['save']['artifacts']['native']
    run=B.dispatch(T,step,f"workflow517-c{s['cycle']}-"+step,parent=parent,blender_bin=BLENDER_BIN,timeout=600,recipe=steps[step]['native_recipe'])
    write(D/f"c{s['cycle']}"/(step+'-run.json'),run)
    print(json.dumps(dict(status=run['status'],error=run.get('error'),artifacts=list(run.get('artifacts',{})))))
    if run['status']!='RETURNED':raise SystemExit(1)

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('operation',choices=['plan','save','probe']);a=parser.parse_args()
    plan() if a.operation=='plan' else dispatch(a.operation)
