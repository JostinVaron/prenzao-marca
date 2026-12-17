# Mide grosor de trazo (eje medio) y densidad de cada letra en Bold v2.201 y Regular kit
import sys, json, numpy as np
from fontTools.ttLib import TTFont
from fontTools.pens.basePen import BasePen
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
from skimage.morphology import skeletonize
S=0.5  # px por unidad
class Poly(BasePen):
    def __init__(s,gs):super().__init__(gs);s.polys=[];s.cur=[]
    def _moveTo(s,p):s.cur=[p]
    def _lineTo(s,p):s.cur.append(p)
    def _curveToOne(s,a,b,c):
        p0=s.cur[-1]
        for i in range(1,25):
            t=i/24;s.cur.append(tuple((1-t)**3*p0[k]+3*(1-t)**2*t*a[k]+3*(1-t)*t*t*b[k]+t**3*c[k] for k in (0,1)))
    def _qCurveToOne(s,a,b):
        p0=s.cur[-1]
        for i in range(1,13):
            t=i/12;s.cur.append(tuple((1-t)**2*p0[k]+2*(1-t)*t*a[k]+t*t*b[k] for k in (0,1)))
    def _closePath(s):s.polys.append(s.cur);s.cur=[]
    _endPath=_closePath
def mask(f,g,pad=60):
    gs=f.getGlyphSet();p=Poly(gs);gs[g].draw(p)
    adv=f['hmtx'][g][0]
    W=int((adv+2*pad)*S);H=int((1000+2*pad)*S)
    # even-odd fill via XOR of each polygon
    m=np.zeros((H,W),bool)
    for poly in p.polys:
        im=Image.new('1',(W,H),0);d=ImageDraw.Draw(im)
        d.polygon([((x+pad)*S,(760-y+pad)*S) for x,y in poly],fill=1)
        m^=np.array(im,bool)
    return m
def grosor(m):
    dt=ndi.distance_transform_edt(m)
    sk=skeletonize(m)
    w=2*dt[sk]/S
    med=np.median(w)
    w=w[w>0.45*med]   # quita puntas del esqueleto en remates
    return w
def medir(fn,glyphs):
    f=TTFont(fn);out={}
    for g in glyphs:
        m=mask(f,g);w=grosor(m)
        area=m.sum()/S/S
        out[g]=dict(med=float(np.median(w)),p10=float(np.percentile(w,10)),p90=float(np.percentile(w,90)),area=float(area),adv=f['hmtx'][g][0])
    return out
if __name__=='__main__':
    G=list('ABCDEFGHIJKLMNOPQRSTUVWXYZ')+['Ntilde']+list('abcdefghijklmnopqrstuvwxyz')+['ntilde']
    B=medir('/home/claude/prenzao-marca/tipografia/fuentes/Prenzao-Bold.otf',G)
    R=medir('/tmp/reg2/Prenzao-Regular_kit.otf',G)
    json.dump({'B':B,'R':R},open('peso.json','w'),indent=1)
    def tabla(lst,ref):
        print(f"{'g':7}{'B med':>7}{'R med':>7}{'R/B':>6}{'Rp10':>6}{'Rp90':>6}{'Rspr':>6}{'Bspr':>6}{'Rdens':>7}{'Bdens':>7}{'dR/dB':>7}")
        for g in lst:
            b=B[g];r=R[g]
            hb=700 if g[0].isupper() else 465.33
            db=b['area']/(b['adv']*hb);dr=r['area']/(r['adv']*hb)
            print(f"{g:7}{b['med']:7.0f}{r['med']:7.0f}{r['med']/b['med']:6.3f}{r['p10']:6.0f}{r['p90']:6.0f}{r['p90']/r['p10']:6.2f}{b['p90']/b['p10']:6.2f}{dr:7.3f}{db:7.3f}{dr/db:7.3f}")
    tabla(G[:27],'H');print();tabla(G[27:],'n')
