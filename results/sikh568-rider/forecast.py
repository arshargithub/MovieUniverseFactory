from pathlib import Path
import sys, numpy as np
sys.path.insert(0,'results/sikh567-wrap-and-twirl')
d=Path('results/sikh568-rider');s=Path('results/sikh567-wrap-and-twirl')
grid=np.load(s/'seated-volume.npz')['grid']+np.load(d/'sewn-turns.npz')['delta']
np.savez_compressed(d/'forecast.npz',grid=grid)
sys.argv=['inspect','303','napeslope568',str(d/'sewn-indigo.png'),str(d/'forecast.npz')]
from inspect_winding import draw,board,refs
tiles=[]
for k in ['front','left','rear']:
 a,g=draw(k);tiles.extend([(k+' pigment',a),(k+' relief',g)])
board(d/'forecast.jpg',tiles,(110,38,611,504),210)
