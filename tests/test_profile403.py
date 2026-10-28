"""Exact context-only approval; no live/native/model calls."""
import copy,json
import pytest
from movie_factory import production_governance as g,production_workflow as wf
from test_production_workflow import setup,start,bind
from governance_fixtures397 import attach


def approval(root,c):
 with c.connect() as con:old=copy.deepcopy(g.snapshot(con)['tasks']['t']['profile'])
 new={**old,'context_bytes':65536}
 a=dict(decision='approve_governance_profile',task='t',prior_profile=old,profile=new,human_source=bind(root,'authority.md'))
 (root/'profile.json').write_text(json.dumps(a));return a,dict(task='t',profile=new,authority=bind(root,'profile.json'))


def test_amend_preserves_all_other_state(setup):
 root,c,b,_=setup;start(setup);attach(root,c,b);before=c.state('t');progress=c.governance_status('t')
 a,data=approval(root,c);c.governance('t','profile',data,'profile01')
 assert c.state('t')==before and c.governance_status('t')==progress
 with c.connect() as con:
  cached=g.snapshot(con);full=g.snapshot(con,full=True)
 assert cached==full and cached['tasks']['t']['profile']==a['profile']
 assert cached['tasks']['t']['profile']['review_after']==10
 assert c.governance('t','profile',data,'profile01')==progress
 with pytest.raises(wf.Blocked,match='EXACT_APPROVAL'):c.governance('t','profile',data,'stale-again')


@pytest.mark.parametrize('fault',['review','stop','other_task','missing_source','stale','bool'])
def test_rejects_expansion_or_unbound_approval(setup,fault):
 root,c,b,_=setup;start(setup);attach(root,c,b);a,data=approval(root,c)
 if fault=='review':a['profile']['review_after']=11;data['profile']=a['profile']
 if fault=='stop':a['profile']['stop_after']=21;data['profile']=a['profile']
 if fault=='other_task':a['task']='other'
 if fault=='missing_source':a['human_source']['path']='missing.md'
 if fault=='stale':a['prior_profile']['context_bytes']=1
 if fault=='bool':a['profile']['context_bytes']=True;data['profile']=a['profile']
 (root/'profile.json').write_text(json.dumps(a));data['authority']=bind(root,'profile.json')
 with pytest.raises((ValueError,OSError)):c.governance('t','profile',data,'bad')


def test_recipe_file_alias_requires_identical_bound_payload(setup):
 from movie_factory import production_knowledge as pk
 root,c,b,_=setup;start(setup);attach(root,c,b)
 (root/'recipe.json').write_text(json.dumps({'operation':'synthetic','frame':283},indent=2))
 rb=bind(root,'recipe.json');state=c.state('t')
 # Validation occurs even without an exception, so an arbitrary alias fails closed.
 with c.connect() as con:
  with pytest.raises(wf.Blocked,match='DIFFERENT_PAYLOAD'):
   g.guard(con,state,recipe_digest='0'*64,recipe_binding=rb,root=root)
  g.guard(con,state,recipe_digest=pk.digest({'operation':'synthetic','frame':283}),recipe_binding=rb,root=root)
