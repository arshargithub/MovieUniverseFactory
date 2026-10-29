"""A pose proof can combine actual bound views of one candidate, no others."""
from copy import deepcopy
import pytest
from movie_factory.native_admission import subproof_artifacts
from movie_factory.production_workflow import Blocked
B={'path':'same.blend','sha256':'a'*64}
def sample():
 state={'planning_artifacts':{'STRATEGIZING':{'steps':[{'id':'last','depends_on':['save','side']}]}}};run=dict(task='t',cycle=1,fingerprint='f',parent=B,artifacts={'frame':{'path':'last.png','sha256':'b'*64}},status='RETURNED');save=dict(run,artifacts={'native':B});side=dict(run,artifacts={'frame':{'path':'side.png','sha256':'c'*64}});return state,run,{'save':save,'side':side}
def test_explicit_same_candidate_views_only():
 s,r,p=sample();p['unrelated']=dict(p['side'],artifacts={'secret':{'path':'irrelevant','sha256':'d'*64}});e=subproof_artifacts(s,'last',r,p);assert set(e)=={'frame','save:native','side:frame'}
@pytest.mark.parametrize('change',[{'task':'other'},{'cycle':2},{'fingerprint':'old'},{'status':'FAILED'},{'parent':{'path':'other.blend','sha256':'e'*64}}])
def test_wrong_or_failed_view_never_qualifies(change):
 s,r,p=sample();p['side'].update(change)
 with pytest.raises(Blocked):subproof_artifacts(s,'last',r,p)
def test_other_saved_mesh_never_qualifies():
 s,r,p=sample();p['save']['artifacts']['native']={'path':'wrong.blend','sha256':'f'*64}
 with pytest.raises(Blocked):subproof_artifacts(s,'last',r,p)


def test_single_output_candidate_digest_stays_legacy_until_other_view_is_cited():
 from movie_factory.native_admission import subproof_uses_dependencies
 s,r,p=sample()
 assert not subproof_uses_dependencies(r,[{'evidence':{'front':{'binding':r['artifacts']['frame']}}}])
 assert subproof_uses_dependencies(r,[{'evidence':{'side':{'binding':p['side']['artifacts']['frame']}}}])
 assert not subproof_uses_dependencies(r,[])
