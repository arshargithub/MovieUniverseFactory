"""Consume one preserved, exact Director acceptance as a static input only.

This does not register an agent artistic PASS, qualify a reviewer, reset feature
age, or approve the moving derivative. The original509 record excludes whole-arm
naturalness and moving contact, and those exclusions are enforced here.
"""
from . import production_knowledge as pk, review_control as rc

RECORD='results/review509-reference-audit/ACCEPTANCE.json'
RECORD_SHA='638c3738075e053cffa75809b6c7fbec69a034e0ea605127ae85e7a185d1fcaa'
SOURCE_SHA='0f3e7357de7681f33d290be69c6b0c53a5a0853874253e712ea2d11338f17924'
ID='director509-static-hand-wrist'
CONDITIONS=dict(proof_kind='target_form',frame=276,scope='exact_static_hand_wrist_only',
                excludes=['whole_arm','moving_contact','drop','hoist','reviewer_qualification'])
RECORD523='results/drop523-initial-side/ACCEPTANCE523.json'
RECORD523_SHA='d960e5b09e901aa3836f9788490bff1d4b09a6c21ea5cb067c9873d0b8eb5078'
ID523='director523-accepted-connection-form'
SOURCE523_SHA='1bab3d4982a909eaae4d88e9c290b133b69d2632c1c82d7d88f40cbbfa2c876c'
CONDITIONS523=dict(proof_kind='target_form',frame=276,scope='exact571_connection_input_form_only',
                  excludes=['new_drop','hoist','whole_leader','reviewer_qualification'])

def validate(root, proof):
    def need(ok,why):
        if not ok:raise ValueError('DIRECTOR519_'+why)
    if proof.get('id')==ID523:
        need(proof.get('kind')=='target_form' and proof.get('conditions')==CONDITIONS523,'523_INPUT_SCOPE')
        binding=proof.get('director_acceptance519')
        need(binding==dict(path=RECORD523,sha256=RECORD523_SHA),'523_EXACT_ACCEPTANCE')
        rc.binding(root,binding);data=pk.read_json(root,RECORD523)
        need(data.get('decision')=='DIRECTOR_ACCEPTED_EXACT_CONNECTION_PROOF' and data.get('frames')==[276,300],'523_ACCEPTANCE_SCOPE')
        for item in [data['human_source'],data['native'],data['clip'],data['prior_static'],*data['images']]:rc.binding(root,item)
        need(proof.get('artifact')==data['native'] and proof['artifact']['sha256']==SOURCE523_SHA,'523_EXACT_NATIVE')
        need(proof.get('consumer_steps') and len(set(proof['consumer_steps']))==len(proof['consumer_steps']),'523_CONSUMERS')
        return data
    need(proof.get('id')==ID and proof.get('kind')=='target_form','INPUT_SCOPE')
    need(proof.get('conditions')==CONDITIONS,'CONDITIONS')
    binding=proof.get('director_acceptance519')
    need(binding==dict(path=RECORD,sha256=RECORD_SHA),'EXACT_ACCEPTANCE_REQUIRED')
    rc.binding(root,binding);data=pk.read_json(root,RECORD)
    need(data.get('decision')=='DIRECTOR_ACCEPTED_EXACT_STATIC_GRIP_WRIST_WITH_DEFERRALS'
         and data.get('frame')==276,'ACCEPTANCE_SCOPE')
    for item in [data['source'],data['native_pose'],data['native_reopen'],*data['images']]:rc.binding(root,item)
    need(proof.get('artifact')==data['native_reopen'] and proof['artifact']['sha256']==SOURCE_SHA,'EXACT_NATIVE_REQUIRED')
    need(proof.get('consumer_steps') and len(set(proof['consumer_steps']))==len(proof['consumer_steps']),'CONSUMERS')
    return data
