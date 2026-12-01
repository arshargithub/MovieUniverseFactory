"""Register each curl from root to free end at the same face scale as the turban."""
from trace_front import *
left=np.array([[378,419],[366,424],[350,430],[334,441],[319,454],[307,460],[297,459],[291,454],[291,449],[292,446]],float)
right=np.array([[388,418],[402,424],[418,431],[434,443],[448,455],[459,461],[469,459],[473,454],[473,449],[471,446]],float)
f,p=refs();marked=f.copy();d=ImageDraw.Draw(marked)
for path in [left,right]:
 d.line([tuple(a) for a in path],fill='#f2c057',width=1)
board(D/'curl-trace.jpg',[('Frontal artwork',f),('Root, trough and turned end',marked)],(270,397,495,493),385)
np.savez(D/'reference-curls.npz',left=left,right=right)
