"""Publish actual same-revision camera plates after the independent checks."""
from trace_front import *
from PIL import ImageOps
import shutil
if __name__=='__main__':
    n,slug=int(sys.argv[1]),sys.argv[2]
    f,portrait=refs();current=lambda k:view(n,k,slug)
    compare(n,slug)
    folder=D/f'{slug}-{n}-review'
    board(folder/'front-pair-full.jpg',[('Frontal reference',f),(f'Current render · C{n}',current('front'))],(93,9,660,720),555)
    board(folder/'front-comparison.jpg',[('Frontal reference',f),('Earlier · C248',view(248,'front','crease565')),(f'Current · C{n}',current('front'))],(98,14,655,714),455)
    board(folder/'moustache-comparison.jpg',[('Frontal reference',f),('Before',view(248,'front','crease565')),(f'Current · C{n}',current('front'))],(267,392,500,492),400)
    board(folder/'portrait-full.jpg',[('Original portrait',portrait),('Current portrait',current('left'))],(70,10,693,717),510)
    board(folder/'opposite-full.jpg',[('Inferred opposite · mirrored',ImageOps.mirror(portrait)),('Current opposite',current('right'))],(70,10,693,717),510)
    board(folder/'rear-full.jpg',[('Native rear',current('rear')),('Released',current('reveal')),('Covered',current('covered'))],(69,10,699,731),380)
