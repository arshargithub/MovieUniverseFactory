import copy
from movie_factory.native_admission import timeout_limit

def recipe():return dict(operation='nihang_frames',view='leader_left_chain434_reverse',width=432,height=432,samples=4,frame=303,frames=list(range(300,312)))

def test_local_long_controls_remain_bounded_with_no_ambient_expansion():
    r=recipe();assert timeout_limit(r,task='sikh335-supporting-appearance',unit='transfer463')==1200
    assert timeout_limit(r)==600
    assert timeout_limit(r,task='other',unit='transfer463')==600
    assert timeout_limit(r,task='sikh335-supporting-appearance',unit='unrelated')==600


def test_unknown_or_larger_profiles_do_not_get_the_extension():
    for key,val in [('samples',32),('width',1920),('height',1080),('view','unknown'),('frames',list(range(32))),('operation','nihang_patch')]:
        r=recipe();r[key]=val
        assert timeout_limit(r,task='sikh335-supporting-appearance',unit='transfer463')==600
