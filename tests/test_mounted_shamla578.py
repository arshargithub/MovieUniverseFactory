import numpy as np

from movie_factory.adapters.blender.rider_mounted_shamla578 import fit_drape


def test_cloth_preserves_attachment_and_both_yarn_directions_over_a_ridge():
    u,v=np.meshgrid(np.linspace(0.,1.,78),np.linspace(-1,1,11),indexing='ij')
    sheet=np.stack((-1.25+1.025*v,np.zeros_like(v),-4.17*u),axis=-1)
    supported=fit_drape(sheet,lambda x,z: -.25 if -3.25<z<-2.1 else None)
    np.testing.assert_array_equal(supported[0],sheet[0])
    for axis in (0,1):
        stretch=np.linalg.norm(np.diff(supported,axis=axis),axis=2)/np.linalg.norm(np.diff(sheet,axis=axis),axis=2)
        assert np.percentile(np.abs(stretch-1),99)<.08
    y=supported[:,:,1];z=supported[:,:,2]
    assert np.max(y[(z<-2.2)&(z>-3.1)])<-.245


def test_refitted_end_is_inside_current_turban_and_preserves_sewn_edge():
    from movie_factory.adapters.blender.rider_pocket578 import retuck
    yy=np.linspace(-1.15,.62,143);zz=np.linspace(-.55,.95,122)
    skull=np.full((len(zz),len(yy)),.74)
    outer=np.where(zz[:,None]>=0,np.full(skull.shape,.92),np.nan)
    source=np.zeros((78,31,3));source[:,:,0]=1.04+.066*np.sin(np.linspace(0,5*np.pi,31))
    source[:,:,1]=np.linspace(-1.,.07,78)[:,None];source[:,:,2]=.17+.20*np.linspace(0,1,31)
    fit,measure=retuck(source,dict(y=yy,z=zz,skin=skull,crown=outer,hem=np.zeros(len(yy))))
    np.testing.assert_allclose(fit[:49],source[:49])
    assert len(measure)==31 and min(min(row[1:]) for row in measure)>.009
    assert np.max(fit[-1,:,0])<.92 and np.min(fit[-1,:,0])>.74
