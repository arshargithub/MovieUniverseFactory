"""Bind the exact next operation and its cumulative effect counts on reassessment."""


def bind_if_due(work):
    p=work.p
    c=p.c
    task=p.TASK
    progress=c.governance_status(task)
    with c.connect() as con:
        previous=p.articulate.gov.snapshot(con)['reviews'].get(task,{})
    contract=work.stages(*work.args)['STRATEGIZING']['brief']['production_contract397']
    op=contract['operations'][0]
    if not (progress['investment_review_required'] or progress['scope_review_required']
            or previous and previous['next_operation_binding']!=op):
        return
    diag=contract['scope']
    record=dict(task=task,decision=diag['decision'],diagnostic=diag,
        effect_counts={k:v+previous.get('effect_counts',{}).get(k,0)
                       for k,v in progress['ineffective_interventions'].items()},
        next_operation=diag['first_operation'],next_operation_binding=op)
    c.governance(task,'scope_review',record,'sewn577-scope-'+p.pk.digest(record))


if __name__=='__main__':
    import sys
    sys.argv[1:]=['definitions']
    import work
    with work.p.scope():
        bind_if_due(work)
