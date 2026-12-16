import sys,json,numpy as np
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from lib import *
from PIL import Image, ImageDraw
from scipy import ndimage
from skimage.morphology import skeletonize
def raster(cs):
    W=1300;H=1300; acc=np.zeros((H,W),bool)
    for P in flatten(cs,40):
        m=Image.new('1',(W,H),0); ImageDraw.Draw(m).polygon([(x+150,(1000-y)) for x,y in P],fill=1); acc^=np.array(m,bool)
    return acc
def banda(d,y0,y1):
    A=raster(parse(d)); dt=ndimage.distance_transform_edt(A); sk=skeletonize(A)
    ys,xs=np.nonzero(sk); yy=1000-ys; sel=(yy>=y0)&(yy<=y1)
    v=2*dt[ys[sel],xs[sel]]; return np.median(v) if len(v) else 0, (np.min(v) if len(v) else 0)
if __name__=='__main__':
    lc=json.load(open(sys.argv[1]))['glyphs']; uc=json.load(open('may.json'))['glyphs']
    for g in 'vyw xz':
        if g==' ':continue
        print(g, ['%d/%d'%banda(lc[g]['d'],a,b) for a,b in [(200,300),(250,350),(300,400)]])
    for g in 'VYXZ':
        print(g, ['%d/%d'%banda(uc[g]['d'],a*1.5,b*1.5) for a,b in [(200,300),(250,350),(300,400)]])
