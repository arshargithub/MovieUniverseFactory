"""Keep film framing and magnified support evidence separately legible."""
from PIL import Image
from proof import D,rows,sheet

def main():
    frames={}
    for name in ('load','plant','matched'):
        frames.update(rows(D/(name+'-run.json')))
    def tiles(numbers,box=None):
        out=[]
        for n in numbers:
            img=Image.open(frames[n-27][0]).convert('RGB')
            out.append((f'Sikh {n}',img.crop(box) if box else img))
        return out
    sheet('opening-film.jpg',tiles([384,389,394,399,403]),5,252,448)
    sheet('boot-and-hip.jpg',tiles(range(384,404,2),(139,375,348,678)),5,199,287)

if __name__=='__main__':main()
