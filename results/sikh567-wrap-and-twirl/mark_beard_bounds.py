"""Anatomical bounds traced by hand where dark neck or collar merges with the hair."""
from pathlib import Path
import numpy as np
folder=Path('results/sikh567-wrap-and-twirl')
actual=np.load(folder/'dual-chin-contours.npz')
front=np.array([[515,241,507],[540,243,506],[565,246,502],[587,252,500],[608,263,496],[626,275,489],[644,289,479],[655,299,468],[667,314,453],[677,336,435],[684,351,418],[689,376,397],[692,383,389]],float)
side=np.array([[420,54,244],[450,41,237],[480,38,226],[500,35,221],[520,30,214],[540,31,203],[550,32,192],[560,35,179],[570,37,167],[580,42,158],[590,49,144],[600,53,125],[606,58,109],[611,69,102],[615,84,92],[617,87,89]],float)
native_side=np.array([[420,67,247],[450,43,237],[480,42,226],[500,40,219],[520,36,210],[540,30,200],[550,30,194],[560,31,184],[570,31,169],[580,31,160],[590,31,155],[600,34,148],[610,41,132],[620,46,113],[630,49,101],[638,52,82],[645,74,82],[648,77,79]],float)
np.savez_compressed(folder/'anatomical-chin-contours.npz',front_source=front,front_native=actual['front_native'],side_source=side,side_native=native_side)
