"""Exactly one Director492 diagnostic on the unchanged490frozen screen."""
from pathlib import Path
import argparse,json,tempfile
from movie_factory import output_review485 as o, production_workflow as wf
from movie_factory import production_knowledge as pk, stage_routing as routing

R=Path.cwd(); D=R/'results/review492-astra-screen'; C=wf.Controller(R,'.runtime/factory-entry.sqlite3')
def bind(p):return dict(path=p,sha256=pk.file_hash(R/p))
def freeze(p,value):
    if p.exists():assert json.loads(p.read_text())==value, str(p)+' changed'
    else:p.write_text(json.dumps(value,indent=2)+'\n')
prompt_path='results/grip490-reference-led/screen-prompt.json'
images_path='results/grip490-reference-led/screen-images.json'
prompt=json.loads((R/prompt_path).read_text()); images=json.loads((R/images_path).read_text())
prior=json.loads((R/'results/grip490-reference-led/screen-precommit.json').read_text())
assert bind(prompt_path)==prior['prompt'] and images==prior['images']
for b in images:assert bind(b['path'])==b
authority=bind('results/review492-astra-screen/DIRECTOR492.md')
retro=bind('results/grip490-reference-led/SCREEN_RESULT.md')
call='review492-astra-call01'
scope=o.diagnostic_scope(authority,prompt,images,call,retro)
core=dict(id='review492-astra-diagnostic',trigger='repeated_missed_defects',
    reason='Director492approved one reviewer-only diagnostic after the failed490Sol control; unchanged prompt and media, no native or acceptance authority.',
    evidence={p:pk.file_hash(R/p) for p in [prompt_path,images_path,'results/grip490-reference-led/assessment.json']},
    retrospective=retro,assignment=dict(task=call,packet_digest=routing.scope_digest(scope),
        runner_database='.runtime/factory-entry.sqlite3',max_calls=1,
        expected_output='Five original case verdicts with visible anatomy observations, blockers and uncertainty.',
        success_test='Reject current and old malformed controls, preserve bounded accepted anatomy positives and occlusion withholding. Compare with frozen oracle outside the model prompt; no production qualification.'))
approval=dict(decision='approve_astra_escalation',assignment=core,director_reply='Approve one Astra High diagnostic',source=authority)
freeze(D/'approval.json',approval)
escalation=dict(core,director_approval=bind('results/review492-astra-screen/approval.json'))
routing.approved(escalation,R)
freeze(D/'precommit.json',dict(scope=scope,escalation=escalation,authority=authority,
    prompt=bind(prompt_path),images=images,oracle=bind('results/grip490-reference-led/screen-oracle.json'),
    payload_bytes=sum((R/b['path']).stat().st_size for b in images),
    no_prior_labels_in_visible_prompt=True,previous_calls_preserved=True,default_after_expiry='gpt-6.1-sol High'))
args=argparse.ArgumentParser();args.add_argument('--run',action='store_true');run=args.parse_args().run
if run:
    with C.connect() as con:grants=[e for e in o.events(con) if e['id']=='review492-call-grant']
    if not grants:o.authorize_calls(C,authority,1,'calibration','review492-call-grant')
    response=o.run_frozen(C,'review492-call-grant',prompt,images,
        Path(tempfile.mkdtemp(prefix='mf-review492-',dir='/private/tmp')),
        D/'response.json',call,escalation=escalation)
    print(json.dumps(dict(model=response['runtime']['model'],effort=response['runtime']['reasoning_effort'],usage=response['runtime'].get('usage'),result=response['result'])))
else:print(json.dumps(dict(prepared=True,images=len(images),max_calls=1,model=routing.ASTRA,no_inference=True)))
