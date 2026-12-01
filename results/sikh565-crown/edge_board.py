from boards import *
from trace import outline
def make_trace(folder,n,slug):
    a=refs()[1].copy();b=view(n,'left',slug)
    xs,ys=outline();source=np.load(d/'edges.npz')['top_source'];ys=source[xs]
    top=list(zip(xs.tolist(),ys.tolist()))
    low=[(156,276),(151,300),(147,320),(147,340),(155,360),(167,385),(174,405),(185,427),(204,445),(219,462),(231,470),(240,478)]
    for img in [a,b]:
        ink=ImageDraw.Draw(img);ink.line(top,fill='#ff993f',width=1);ink.line(low,fill='#ff993f',width=1)
    board(folder/'portrait-trace.jpg',[('Original · painted edge trace',a),('Same trace over native crown',b)],(106,65,584,498),478)
