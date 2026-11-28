"""Frame the unretouched native portrait and rear proof at a shared size."""
from pathlib import Path
import sys
from PIL import Image, ImageDraw, ImageFont
from fit import OUT, load


def pair(slug, cycle):
    panels = [('reveal', 'Uncovered rider'), ('rear', 'Direct rear')]
    board = Image.new('RGB',(1120,598),'#24282e')
    draw = ImageDraw.Draw(board)
    font = ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',19)
    for index,(name,label) in enumerate(panels):
        path = load(OUT/f'{slug}-c{cycle}-{name}-run.json')['artifacts']['frame']['path']
        with Image.open(path) as im:
            board.paste(im.convert('RGB').resize((560,560), Image.Resampling.LANCZOS),(index*560,0))
        draw.text((index*560+14,568),label,font=font,fill='white')
    board.save(OUT/f'{slug}-{cycle}'/'rider-front-and-back.jpg',quality=96)


if __name__ == '__main__':
    pair(sys.argv[1],int(sys.argv[2]))
