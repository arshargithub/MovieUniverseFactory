from pathlib import Path
import sys
sys.path.insert(0,'results/sikh565-crown')
from boards import board,refs,view
from PIL import Image
d=Path('results/sikh568-rider');r=refs()[0]
im=view(297,'front','twirlreliefbasegatherfringelocksgrainarcbend567')
for k,box,size in [('wrap',(155,40,612,399),475),('crest',(357,45,555,180),450),('cuts',(183,169,340,366),285)]:
    board(d/(k+'-control.jpg'),[('Frontal reference',r),('Existing native C297',im)],box,size)
