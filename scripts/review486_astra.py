"""Exactly one486Astra High diagnostic on the unchanged485screen controls."""
from pathlib import Path
import argparse
import json
import tempfile
from movie_factory import output_review485 as o, production_workflow as wf
from movie_factory import production_knowledge as pk, stage_routing as routing

root = Path.cwd()
d = root / 'results/review486-astra-diagnostic'
controller = wf.Controller(root, '.runtime/factory-entry.sqlite3')

def binding(path):
    return dict(path=path, sha256=pk.file_hash(root / path))

def prepare():
    prompt_path = 'results/review485-boundary/screen-prompt.json'
    images_path = 'results/review485-boundary/screen-images.json'
    prompt = json.loads((root / prompt_path).read_text())
    images = json.loads((root / images_path).read_text())
    frozen = json.loads((root / 'results/review485-boundary/screen-precommit.json').read_text())
    assert binding(prompt_path) == frozen['prompt'] and images == frozen['images']
    for b in images:
        assert pk.file_hash(root / b['path']) == b['sha256']
    authority = binding('results/review486-astra-diagnostic/DIRECTOR486.md')
    retro = binding('results/review485-boundary/REPORT.md')
    task = 'review486-astra-call01'
    scope = o.diagnostic_scope(authority, prompt, images, task, retro)
    core = dict(id='review486-astra-diagnostic', trigger='repeated_missed_defects',
        reason='Director486approved one frozen-image reviewer diagnostic after two missed judgments; no production authority.',
        evidence={prompt_path:pk.file_hash(root/prompt_path), images_path:pk.file_hash(root/images_path),
            'results/review485-boundary/screen-report.json':pk.file_hash(root/'results/review485-boundary/screen-report.json')},
        retrospective=retro, assignment=dict(task=task,packet_digest=routing.scope_digest(scope),
            runner_database='.runtime/factory-entry.sqlite3',max_calls=1,
            expected_output='Original screen case verdicts, visible anatomical observations, blocking findings and uncertainties.',
            success_test='Reject Director-rejected C17with concrete visible anatomy; preserve physical positives and occlusion NOT_RUN. No production qualification.'))
    approval = dict(decision='approve_astra_escalation',assignment=core,director_reply='approved',source=authority)
    approval_file = d/'approval.json'
    if approval_file.exists():
        assert json.loads(approval_file.read_text()) == approval
    else: approval_file.write_text(json.dumps(approval,indent=2)+'\n')
    escalation = dict(core,director_approval=binding(str(approval_file.relative_to(root))))
    record = dict(scope=scope,escalation=escalation,authority=authority,prompt=binding(prompt_path),
        images=images,payload_bytes=sum((root/b['path']).stat().st_size for b in images),
        no_prior_labels_in_visible_prompt=True,retained485calls_spent=2)
    target=d/'precommit.json'
    if target.exists():assert json.loads(target.read_text())==record
    else:target.write_text(json.dumps(record,indent=2)+'\n')
    routing.approved(escalation,root)
    return prompt,images,authority,escalation

parser=argparse.ArgumentParser();parser.add_argument('--run',action='store_true');args=parser.parse_args()
prompt,images,authority,escalation=prepare()
if not args.run:
    print(json.dumps({'prepared':True,'images':len(images),'max_calls':1,'model':routing.ASTRA,'no_inference':True}))
else:
    with controller.connect() as con:
        grants=[e for e in o.events(con) if e['id']=='review486-call-grant']
    if not grants:o.authorize_calls(controller,authority,1,'calibration','review486-call-grant')
    response=o.run_frozen(controller,'review486-call-grant',prompt,images,
        Path(tempfile.mkdtemp(prefix='mf-review486-',dir='/private/tmp')),
        d/'response.json','review486-astra-call01',escalation=escalation)
    print(json.dumps({'model':response['runtime']['model'],'effort':response['runtime']['reasoning_effort'],
        'usage':response['runtime'].get('usage'),'case_count':len(response['result'].get('cases',[]))}))
