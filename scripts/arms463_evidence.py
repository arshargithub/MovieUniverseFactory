"""Resolve one declared image once; never infer a verdict."""
def attach_cell(evidence, cell):
    p=cell['comparison463']
    if 'candidate_binding' in p:
        wanted=p['candidate_binding']
        matches=[k for k,e in evidence.items() if e['binding']==wanted]
        if not matches:raise ValueError('Declared candidate image missing from native outputs')
        p['candidate_image']=matches[0]
        del p['candidate_binding']
    cell['evidence']=[p['candidate_image'],'native463']
