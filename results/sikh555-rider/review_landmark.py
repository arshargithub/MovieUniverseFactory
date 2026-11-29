"""Transfer the measured ear landmark only when the registered native ear still matches."""
import argparse
import numpy as np
from PIL import Image
from order import D5, OUT, bind, load, write

def transfer(slug, cycle):
    control = D5/'visibleboundary-c116-helix.json'
    measured = load(control)
    stem = f'{slug}-c{cycle}'
    new = load(OUT/f'{stem}-ear-bare-run.json')['artifacts']['frame']
    def ear(frame):
        with Image.open(frame['path']) as image:
            return np.asarray(image.convert('RGB').crop((335,264,451,349)), dtype=float)
    difference = float(np.abs(ear(measured['frame'])-ear(new)).mean())
    if difference >= .25:
        raise ValueError('Remeasure the top of the native ear in the new camera')
    native = load(OUT/f'{stem}-dress-run.json')['artifacts']['native']
    write(D5/f'{stem}-helix.json',dict(native=native,frame=new,
        upper_rim_y=measured['upper_rim_y'],registration=bind(control),
        matched_ear_change_mean_channels=difference))

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('slug');parser.add_argument('cycle',type=int)
    args=parser.parse_args()
    transfer(args.slug,args.cycle)
