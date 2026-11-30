"""Show the same registered mouth region at the same exposure for all native comparisons."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from views import frame
sys.path.insert(0,str(Path('results/sikh558-silhouette').resolve()))
from overlay import REF,M,B,warp

def build(slug,n):
    root=Path('results/sikh562-groom')
    ref=warp(REF,M,B)
    old=frame('jawrelief561',185,'front')
    new=frame(slug,n,'front')
    foc=(299,384,465,513)
    font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',18)
    board=Image.new('RGB',(924,520),'#202830')
    d=ImageDraw.Draw(board)
    for i,(label,pic) in enumerate([('Frontal reference',ref),('Before · C185',old),(f'Current · C{n}',new)]):
        x=308*i
        d.text((x+9,6),label,fill='white',font=font)
        board.paste(pic.crop(foc).resize((296,230),Image.Resampling.LANCZOS),(x+5,34))
        board.paste(pic.crop((210,295,553,592)).resize((280,242),Image.Resampling.LANCZOS),(x+14,273))
    board.save(root/f'mouth-local-{n}.jpg',quality=97)
    # The independent critic receives reference and candidate only. Keep the
    # earlier native for the Director's separate progress comparison.
    blind=Image.new('RGB',(616,520),'#202830')
    blind.paste(board.crop((0,0,308,520)),(0,0))
    blind.paste(board.crop((616,0,924,520)),(308,0))
    if n>=195:
        bare=frame('mouthcontrol562',194,'front')
        full=Image.new('RGB',(924,520),'#202830');full.paste(blind,(0,0))
        ImageDraw.Draw(full).text((622,6),'Same face · moustache hidden',fill='white',font=font)
        full.paste(bare.crop(foc).resize((296,230),Image.Resampling.LANCZOS),(621,34))
        full.paste(bare.crop((210,295,553,592)).resize((280,242),Image.Resampling.LANCZOS),(630,273))
        blind=full
    blind.save(root/f'mouth-critic-{n}.jpg',quality=97)
if __name__=='__main__':build(sys.argv[1],int(sys.argv[2]))
