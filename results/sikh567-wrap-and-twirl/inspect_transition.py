"""Compare the native lip and chin simultaneously at the frontal and portrait sightlines."""
from pathlib import Path
import sys
sys.path.insert(0,'results/sikh565-crown')
from boards import board, refs, view
out=Path('results/sikh567-wrap-and-twirl')
slug=sys.argv[1]
cycle=int(sys.argv[2])
for ref,key,box in zip(refs(),('front','left'),((260,392,508,508),(325,379,568,505))):
    board(out/f'lip-{cycle}-{key}.jpg',[('Reference',ref),('Held C279',view(279,key,'twirlfree567')),(f'Current C{cycle}',view(cycle,key,slug))],box,465)
    box=(150,318,625,714)
    board(out/f'chin-{cycle}-{key}.jpg',[('Reference',ref),('Held C279',view(279,key,'twirlfree567')),(f'Current C{cycle}',view(cycle,key,slug))],box,390)
