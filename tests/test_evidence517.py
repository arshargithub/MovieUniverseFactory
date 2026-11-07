"""Numerical restoration controls. These do not qualify anatomical form."""
import copy
import numpy as np
import pytest
from movie_factory.adapters.blender import evidence517 as e

def sample():
    points=np.array([[1.,2.,3.],[1.1,2.2,3.3]])
    row=dict(owner='visible donor',type='MESH',vertices=2,source_geometry_sha256='unchanged-source',
        geometry_sha256='evaluated',world=np.eye(4).tolist(),points=points.tolist(),
        first_ray_hit_owners=['visible donor','visible donor'],projection=[[.4,.4,3.],[.6,.6,3.3]])
    return {'hand':row,'_camera':{'width':512,'height':512,'type':'ORTHO'}},{'hand':points}

def test_tiny_evaluation_noise_is_separate_from_exact_source_preservation():
    a,da=sample();b,db=copy.deepcopy(a),copy.deepcopy(da);db['hand'][0,0]+=4.8e-7
    b['hand']['points']=db['hand'].tolist();b['hand']['geometry_sha256']='changed-evaluation-bits'
    r=e.restoration(a,b,da,db)
    assert r['status']=='PASS' and r['maxima']['hand:dense_world_metres']<1e-5

@pytest.mark.parametrize('fault',['source','dense','hidden_vertex','wrong_owner','ray_hit','screen','sparse','unknown_field'])
def test_numeric_tolerance_cannot_hide_structural_or_unsampled_changes(fault):
    a,da=sample();b,db=copy.deepcopy(a),copy.deepcopy(da)
    if fault=='source':b['hand']['source_geometry_sha256']='mutated'
    if fault=='dense':db['hand'][0,0]+=.001
    if fault=='hidden_vertex':db['hand'][1,0]+=.001  # Displayed sample deliberately unchanged.
    if fault=='wrong_owner':b['hand']['owner']='underlying old body'
    if fault=='ray_hit':b['hand']['first_ray_hit_owners'][0]='occluder'
    if fault=='screen':b['hand']['projection'][0][0]+=.001
    if fault=='sparse':da['hand']=da['hand'][:1];db['hand']=db['hand'][:1]
    if fault=='unknown_field':b['hand']['new_unreviewed_field']=True
    assert e.restoration(a,b,da,db)['status']=='FAIL'
