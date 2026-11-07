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

def validate(root, proof):
    def need(ok,why):
        if not ok:raise ValueError('DIRECTOR519_'+why)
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
