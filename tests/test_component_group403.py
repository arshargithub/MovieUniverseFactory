import copy
import pytest
from movie_factory.qualified_component_group403 import collect
from movie_factory.production_workflow import Blocked

class B:
 def __init__(self,fail=None):self.fail=fail
 def runs(self,s):
  native={'path':'native.blend','sha256':'n'}
  return {'source':{'id':'source','cycle':1,'fingerprint':'f','artifacts':{'native':native}},'view':{'id':'view','cycle':1,'fingerprint':'f','parent':native if self.fail!='parent' else {'path':'wrong'},'artifacts':{'frame':{'path':'frame.png','sha256':'i'}}}}
 def qualified(self,r):
  if self.fail=='unreviewed':raise Blocked('DEPENDENCY_REVIEW_FAILED')
 def review(self,ident):return {'requirement_outcomes':{'form':{'status':'FAIL' if self.fail=='failed' else 'PASS'}}}

def state():return {'task':'t','cycle':1,'fingerprint':'f','brief':{'requirements':[{'id':'form','director_av':False}],'production_contract397':{'scope':{'decision':'split','current_child':'source','children':[{'id':'source','proof_kind':'target_form','criteria':['form'],'operation_ids':['source','view']}]}}}}

def test_canonical_same_source_group():
 child,candidate,native=collect(B(),state());assert len(candidate['artifacts'])==2 and native['path']=='native.blend'

@pytest.mark.parametrize('fault',['parent','unreviewed','failed','av'])
def test_wrong_or_unpassed_group_fails(fault):
 s=state()
 if fault=='av':s['brief']['requirements'][0]['director_av']=True
 with pytest.raises(Blocked):collect(B(fault),s)
