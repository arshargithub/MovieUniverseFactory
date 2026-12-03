"""Tile a small, cloth-only patch from the production's own painted rider reference."""
from pathlib import Path
from PIL import Image,ImageOps
src=Path('.runtime/art-direction/series01-sikh257/sikh-uncovered-concept-v03.png')
tile=Image.open(src).convert('RGB').crop((806,1058,982,1234))
out=Image.new('RGB',(352,352))
out.paste(tile,(0,0));out.paste(ImageOps.mirror(tile),(176,0))
lower=ImageOps.flip(out.crop((0,0,352,176)));out.paste(lower,(0,176))
out.save('results/sikh576-jacket/canvas.png')
