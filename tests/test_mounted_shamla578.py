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
