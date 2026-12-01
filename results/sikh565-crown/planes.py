"""Keep the fabric leading into the crest taut; register diagonal laps in its own view."""
import json
from sources import *
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import map_coordinates,gaussian_filter,distance_transform_edt
from PIL import ImageDraw
def smooth(x):
    t=np.clip(x,0,1)
    return t*t*(3-2*t)
grid=np.load('.runtime/art-direction/sikh552-head/guides/cloth-smooth.npy')
crown=grid+np.load(d/'crest.npy')+np.load(d/'brow-seat.npy')
z=crown[:,:,2];a=np.linspace(-np.pi,np.pi,321)[None,:]
# Predict the finished front edge at every height and distribute the correction
# across the forward-facing cloth, fading in before the crest.
front=crown[:,160];level=[.72,.83,1.,1.24,1.42,1.53,1.60,1.67,1.715]
profile=PchipInterpolator(level,[-1.10,-1.105,-1.12,-1.13,-1.14,-1.145,-1.14,-1.12,-.99])
goal=profile(z.clip(level[0],level[-1]))
current=np.interp(z,front[:,2],front[:,1])
delta=np.zeros_like(grid)
delta[:,:,1]=(goal-current)*np.maximum(np.cos(a),0)**2*smooth((z-z[0])/.16)*(1-smooth((z-1.675)/.04))
crown+=delta
np.save(d/'taut.npy',delta,allow_pickle=False)
atlas=np.asarray(Image.open(d/'worn-cotton.png'),float)
h,w=atlas.shape[:2];v,u=np.mgrid[:h,:w]
uv=[174*(1-v/(h-1)),320*u/(w-1)]
co=np.stack([map_coordinates(field,uv,order=1,mode='nearest') for field in crown.transpose(2,0,1)],-1)
cam=np.array(json.load(open('.runtime/factory-native/sikh552-rider-face-turban-c229-quarters564-left/frames.json'))['frames'][0]['camera_matrix'])
camera_space=(co-cam[:3,3])@cam[:3,:3]
s=768/(3.82*1.15);px=384+s*camera_space[:,:,0];py=384-s*camera_space[:,:,1]
ref=np.array(refs()[1],float)
# Stay well inside the original folds to exclude sky, forehead, eyebrow and ear.
poly=[(158,340),(166,259),(191,221),(218,188),(249,157),(300,132),(345,114),(388,103),(435,103),(457,100),(486,114),(507,141),(523,175),(535,207),(544,255),(535,294),(521,312),(505,275),(484,238),(466,215),(440,237),(410,273),(358,327),(314,368),(269,408),(228,444),(199,449),(176,414)]
mask=Image.new('L',(768,768));ImageDraw.Draw(mask).polygon(poly,fill=255)
dist=map_coordinates(distance_transform_edt(np.asarray(mask)>0),[py,px],order=1,mode='nearest')
angle=np.pi*(2*u/(w-1)-1)
f=smooth(dist/13)*smooth((np.cos(angle+np.deg2rad(32))-.18)/.48)
# Blend chroma and lap contrast into the atlas. Original antialiasing and fine native fibre ride on top.
project=np.stack([map_coordinates(ref[:,:,k],[py,px],order=1,mode='nearest') for k in range(3)],-1)
blue=smooth((atlas[:,:,2]-atlas[:,:,0]+1)/14)
f*=blue*.88
base=atlas[:,:,:3].copy();fibre=(base-gaussian_filter(base,(1.1,1.1,0)))*.36
ink=np.clip(project*np.array([1.08,1.02,.96])+2+fibre,3,155)
atlas[:,:,:3]=base*(1-f[:,:,None])+ink*f[:,:,None]
Image.fromarray(atlas.clip(0,255).round().astype('uint8')).save(d/'raked-cotton.png')
