import sys,numpy as np;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from banda import raster
from lib import parse
from scipy import ndimage
from skimage.morphology import skeletonize
def med(d):
    A=raster(parse(d)); dt=ndimage.distance_transform_edt(A); sk=skeletonize(A); th=2*dt[sk]; th=th[th>40]
    return int(np.median(th))
