import pytest
from movie_factory.adapters.blender import nihang_spear436 as h,nihang_patch
from movie_factory.production_contracts import native_operation

def seed():return [-.008,.004]+[1.1,.8,.5]*4+[.6]
@pytest.mark.parametrize('bad',[dict(code='x'),dict(target='horse'),dict(seed=[0]*14),dict(seed=[0]*15),dict(seed=[float('nan')]*15),dict(seed=[1]*15)])
def test_closed_optimizer(bad):
 e=dict(kind='mounted_spear436_skinfit',target='mounted leader',seed=seed());e.update(bad)
 with pytest.raises(ValueError):h.validate(e)
def test_all_parameters_have_finite_bounds_and_thumb_limit():
 x=seed();assert h.parameters(x)['angles']==[[1.1,.8,.5]]*4;assert h.parameters(x)['thumb_ip']==.6;assert h.BOUNDS[-1]==(.35,.95)
def test_registration_cannot_qualify_optimization(tmp_path):
 r=dict(operation='nihang_patch',frame=333,width=432,height=432,samples=8,edits=[dict(kind='mounted_spear436_skinfit',target='mounted leader',seed=seed())]);assert nihang_patch.validate(r)
 for produces,valid in [(['transport'],True),(['pose_form'],False)]:
  op=dict(id='fit',**{'class':'target'},requires=[],produces=produces,prerequisite_steps=[]);s=dict(brief=dict(production_contract397=dict(operations=[op],input_proofs=[])))
  if valid:assert native_operation(tmp_path,s,'fit',r,{}, {})==op
  else:
   with pytest.raises(ValueError):native_operation(tmp_path,s,'fit',r,{}, {})


def test_expected_fit_is_a_bounded_assertion_not_an_extra_search_knob():
 e=dict(kind='mounted_spear436_skinfit',target='mounted leader',seed=seed(),expected_fit=seed())
 assert h.validate(e)
 for value in [[0]*14,[float('nan')]*15,[10]*15]:
  with pytest.raises(ValueError):h.validate(dict(e,expected_fit=value))


def test_bake_uses_achieved_parent_without_retargeting():
 class Q:
  def normalize(self):pass
  def copy(self):return Q()
  def dot(self,other):return 1
  def negate(self):pass
 class M:
  def __init__(self,v):self.v=v
  def copy(self):return M(self.v)
  def __getitem__(self,i):return [self.v if i==0 else 0,0,0,1]
  def decompose(self):return self.v,Q(),None
 class Bone:
  def __init__(self,name,parent=None,bias=0):self.name=name;self.parent=parent;self.bias=bias;self.matrix_local=M(0)
  def convert_local_to_pose(self,m,local,invert=False,parent_matrix=None,**kwargs):
   p=0 if parent_matrix is None else parent_matrix.v
   return M(m.v-p if invert else p+m.v+self.bias)
 parent=Bone('parent',bias=.001);child=Bone('child',parent)
 desired={300:{'parent':M(10),'child':M(20)}}
 rows,report=h.bake_channels({'parent':parent,'child':child},desired,[300],['child','parent'],lambda loc,q,s:M(loc))
 assert report['order']==['parent','child']
 assert rows['child'][0][0]==pytest.approx(9.999)
 assert desired[300]['child'].v==20 and desired[300]['parent'].v==10
 assert child.convert_local_to_pose(M(rows['child'][0][0]),child.matrix_local,parent_matrix=M(10.001)).v==pytest.approx(20)
