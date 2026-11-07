"""Source-bound parent adjudication, explicitly not independent gold."""
import json
from pathlib import Path
from movie_factory import production_knowledge as p

R=Path(__file__).resolve().parents[2];D=R/'results/workflow517'
INDEX={**{f'M{n:02}':0 for n in range(1,26)},**{f'V{n:02}':0 for n in range(26,51)},
    'M02':2,'M03':1,'M04':1,'M05':2,'M06':1,'M07':1,'M08':1,'M09':2,'M11':1,'M12':1,'M14':1,
    'M17':1,'M20':1,'M25':1,'V27':2,'V29':2,'V32':1,'V33':1,'V34':0,'V37':0,'V40':0,
    'V42':1,'V43':1,'V44':1,'V46':1,'V49':0,'V50':0}

def bind(path):return dict(path=str(path.relative_to(R)),sha256=p.file_hash(path))

def main():
    catalog=json.loads((D/'catalog.json').read_text());responses={};where={}
    for path in sorted(D.glob('workflow517-planner-*-response.json')):
        for row in json.loads(path.read_text())['result']['cases']:responses[row['id']]=row;where[row['id']]=bind(path)
    assert set(responses)=={c['id'] for c in catalog['scenarios']}
    rows=[]
    for case in catalog['scenarios']:
        ident=case['id'];returned=responses[ident];req=returned['requirements'][INDEX[ident]]
        rows.append(dict(id=ident,family=case['family'],initial_split=case['split'],expected_mechanisms=case['expected_mechanisms'],
            response=where[ident],requirement_index=INDEX[ident],observed_target=req['observable_target'],failure_probe=req['failure_probe'],
            reference_question=req['reference_question'],influence_regions=req['influence_regions'],
            assessment='NEEDS_SPECIFICITY' if ident=='M23' else 'PRIMARY_MECHANISM_OBSERVED',
            limitation=('Ground contact is covered, but explicitly test planted-knee tangential drift during settling; permitted pivot/slide needs a reference, not a universal zero-motion rule.' if ident=='M23' else
                'Parent comparison to an authored expected mechanism only. Not completeness, execution quality or independent perceptual gold.')))
    calls=json.loads((D/'campaign-results.json').read_text())['calls']
    result=dict(status='BOUNDED_DIAGNOSTICS_COMPLETE',label_authority='Source-bound parent/curator adjudication; not an independent evaluator.',
        catalog=bind(D/'catalog.json'),cases=rows,counts=dict(returned=50,motion=25,appearance=25,initial_reserved=20,
            primary_mechanism_observed=49,needs_specificity=1),
        image_screen=dict(actual_images=7,actual_cells=14,matching_statuses=14,
            positive_local_cells=6,positive_outcome_cells=2,defective_outcome_cells=3,appropriately_unknown_cells=3,
            actual_mechanisms=['Visible boot/tread separation','Visible boot/tread penetration','Disconnected sign supports','Critical contact/attachment occlusion'],
            limits='Constructed2D geometry only. No realistic limb/face/cloth/horse or full-speed movie qualification.'),
        resources=dict(calls=len(calls),returned=len(calls),maximum=8,reservations_remaining=0,
            measured_separate_runtime_tokens=sum(c['usage']['total']['totalTokens'] for c in calls),root_chat_tokens='UNKNOWN',
            paid_api_fallback=False,new_paid_provider_spend=False),
        future_testing='All50are now exposed regression cases. Reserved status describes the frozen initial split only; new claims need new held-out families. No tuning and rerunning these as independent validation.',
        qualification=dict(anticipation='Useful action-specific mechanism/reference derivation demonstrated in a stage-level probe; no full native planner qualification.',
            perception='Narrow schematic support/attachment screen only.',enforcement='Software controls tested separately; not perceptual detection.',
            realistic_anatomy='NOT_QUALIFIED',full_speed_motion='PENDING_DIRECTOR313',production_acceptance=False))
    (D/'CAMPAIGN_ASSESSMENT.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(dict(cases=50,calls=len(calls),tokens=result['resources']['measured_separate_runtime_tokens'],artistic_qualification=False)))

if __name__=='__main__':main()
