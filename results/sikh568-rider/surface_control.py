import sys
from pathlib import Path
d=Path('results/sikh568-rider')
previous=Path('results/sikh567-wrap-and-twirl')
sys.path.insert(0,str(previous))
sys.argv=['inspect','273','seated567',str(previous/'seated-indigo.png'),str(previous/'seated-volume.npz')]
from inspect_winding import draw,refs,view,board
albedo,shape=draw('front')
board(d/'diagnostic-wrap.jpg',[('Source frontal',refs()[0]),('Colour only',albedo),('Surface normals',shape),('Native studio render',view(273,'front','seated567'))],(145,45,580,405),325)
