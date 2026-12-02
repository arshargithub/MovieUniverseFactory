import numpy as np
import pytest
from movie_factory import progress_checkpoints as cp, production_governance as gov, production_workflow as wf
from movie_factory.adapters.blender.sikh_rider_shamla573 import cut
from test_progress_checkpoints569 import setup,run,open_window,close,file
from test_governance397 import ledger,state

def test_end_broadens_below_anchored_seam():
    seam=np.stack([np.linspace(-.85,-.81,11),np.full(11,.05),np.full(11,-.5)],axis=1)
    panel=cut(seam,78)
    np.testing.assert_allclose(panel[0],seam)
    assert np.ptp(panel[-1,:,0])>1 and np.ptp(panel[-1,:,2])>.12
    assert panel[-1,:,2].min()< -4.0 and panel[-1,:,2].max()< -3.4

def test_reallocation_preserves_retirement_and_spend(ledger):
    root,con,a=setup(ledger,limit=1)
    for i,k in enumerate(('brush','brush','retarget','retarget'),1):
        ident=k+str(i)
        open_window(ledger,ident,k,limit=1,cycle=i-1,last='end'+k+str(i-1) if i%2==0 else None)
        run(ledger,i);close(ledger,i,ident)
    before=gov.task_progress(gov.snapshot(con),'t')
    assert before['checkpoint']['action']=='reallocate'
    stop=file(root,'stop.json',dict(task='t',reason='method_stop',cycle=4))
    d=dict(task='t',method='shoulder',target='frame317',baseline=a,director=a,disposition=stop,after='endretarget4',limit=1,total_limit=2)
    def attempt(recipe):
        registry=file(root,'docs/knowledge/checkpoints/reallocations.json',dict(exact=dict(d,recipe=recipe)))
        cp.record(root,con,state(cycle=4),'new','checkpoint_reallocate',dict(registry=registry,entry='exact'))
    with pytest.raises(wf.Blocked,match='REALLOCATION_SCOPE'):
        attempt({'operation':'brush'})
    attempt({'operation':'drape'})
    after=gov.task_progress(gov.snapshot(con),'t')
    assert before['spent']==after['spent'] and after['checkpoint']['available_methods']==['shoulder']
    with pytest.raises(wf.Blocked,match='REALLOCATION_TARGET'):
        open_window(ledger,'wrong','shoulder',1,'frame316',cycle=4)
    open_window(ledger,'right','shoulder',1,'frame317',cycle=4)


def test_gather_follows_the_join_and_lower_plies_overlap():
    seam=np.column_stack((np.linspace(-.77,-.73,11),
                          np.linspace(.159,.026,11),
                          np.linspace(-.485,-.537,11)))
    panel=cut(seam,78)
    across=panel[8,-1]-panel[8,0]
    assert across[0]>.25 and across[1]<-.25
    assert np.count_nonzero(np.diff(panel[-1,:,0])<0)>=2
    assert np.ptp(panel[-1,:,2])>.60
    assert panel[-1,2,2]-panel[-1,4,2]>.47


def test_role_sheet_requires_bound_complete_prompt_text_and_cannot_replace_photo(tmp_path):
    import hashlib
    from movie_factory.ordered_units555 import presented_reference
    def put(name,body):
        (tmp_path/name).write_bytes(body)
        return dict(path=name,sha256=hashlib.sha256(body).hexdigest())
    photo=put('ref.jpg',b'photograph')
    text=put('direction.md',b'Compare the loose edge to the shoulder in the image.')
    row=dict(image=photo,role='Compare the loose edge',role_sources=[text])
    assert presented_reference(tmp_path,photo,[row])
    assert not presented_reference(tmp_path,text,[row])
    row['role']=(tmp_path/'direction.md').read_text()
    assert presented_reference(tmp_path,text,[row])
    other=put('other.jpg',b'other view')
    row['role_sources'].append(other)
    assert not presented_reference(tmp_path,other,[row])
