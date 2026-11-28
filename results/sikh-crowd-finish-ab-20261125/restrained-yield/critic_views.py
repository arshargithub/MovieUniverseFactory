"""Keep film framing and magnified support evidence separately legible."""
from PIL import Image,ImageDraw
from proof import D,rows,sheet

def main():
    frames={}
    for name in ('load','plant','matched'):
        frames.update(rows(D/(name+'-run.json')))
    def tiles(numbers,box=None):
        out=[]
        for n in numbers:
            pic,record=frames[n-27]
            img=Image.open(pic).convert('RGB')
            if not box and n==384:
                eye=record['guard_facing']['0']['camera_eye']
                x,y=round(img.width*eye[0]),round(img.height*eye[1])-51
                draw=ImageDraw.Draw(img)
                draw.polygon([(x-8,y-12),(x+8,y-12),(x,y)],fill=(255,218,114))
            out.append((f'Sikh {n}',img.crop(box) if box else img))
        return out
    sheet('opening-film.jpg',tiles([384,389,394,399,403]),5,252,448)
    control=rows(D/'whole_step-run.json')
    sheet('isolated-transfer.jpg',[(f'Sikh {n+27}',Image.open(control[n][0]).convert('RGB').crop((82,134,534,843))) for n in sorted(control)],5,225,353)
    sheet('boot-and-hip.jpg',tiles(range(384,404,2),(139,375,348,678)),5,199,287)

if __name__=='__main__':main()
