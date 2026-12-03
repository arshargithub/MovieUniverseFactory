import sys
sys.argv[1:]=['definitions']
import work
p=work.p
with p.scope():
    c=p.c;task=p.TASK;progress=c.governance_status(task)
    with c.connect() as con:previous=p.articulate.gov.snapshot(con)['reviews'].get(task,{})
    contract=work.stages(*work.args)['STRATEGIZING']['brief']['production_contract397'];diag=contract['scope']
    c.governance(task,'scope_review',dict(task=task,decision=diag['decision'],diagnostic=diag,
        effect_counts={k:v+previous.get('effect_counts',{}).get(k,0) for k,v in progress['ineffective_interventions'].items()},
        next_operation=diag['first_operation'],next_operation_binding=contract['operations'][0]),'sewn577-investment-binding')
