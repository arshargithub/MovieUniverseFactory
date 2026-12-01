"""Review real ends at facial scale; gold lines are the registered artwork only."""
from trace_front import *
from PIL import ImageOps
if __name__=='__main__':
    n,slug=int(sys.argv[1]),sys.argv[2];f,p=refs();paths=np.load(D/'reference-curls.npz')
    orig=f.copy();im=view(n,'front',slug)
    overlay=Image.blend(f,im,.34)
    for path in paths.values():
        ImageDraw.Draw(overlay).line([tuple(x) for x in path],fill='#edb34c',width=1)
    board(D/f'curl-{n}-registration.jpg',[('Reference',orig),('Reference trace over blend',overlay),('Native',im)],(263,392,498,499),365)
    for key,source,crop in [('left',p,(327,391,584,509)),('right',ImageOps.mirror(p),(179,391,443,509))]:
        board(D/f'curl-{n}-{key}.jpg',[('Original portrait' if key=='left' else 'Inferred opposite',source),(f'Native · C{n}',view(n,key,slug))],crop,420)
