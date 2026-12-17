from fontTools.ttLib import TTFont
from fontTools.pens.basePen import BasePen
class Seg(BasePen):
    def __init__(s,gs):super().__init__(gs);s.segs=[];s.p=None;s.s=None
    def _moveTo(s,p):s.p=s.s=p
    def _lineTo(s,p):s.segs.append((s.p,p));s.p=p
    def _curveToOne(s,a,b,c):
        p0=s.p
        for i in range(1,61):
            t=i/60;q=tuple((1-t)**3*p0[k]+3*(1-t)**2*t*a[k]+3*(1-t)*t*t*b[k]+t**3*c[k] for k in (0,1));s.segs.append((s.p,q));s.p=q
    def _qCurveToOne(s,a,b):
        p0=s.p
        for i in range(1,31):
            t=i/30;q=tuple((1-t)**2*p0[k]+2*(1-t)*t*a[k]+t*t*b[k] for k in (0,1));s.segs.append((s.p,q));s.p=q
    def _closePath(s):
        if s.p!=s.s:s.segs.append((s.p,s.s));s.p=s.s
def cortes(f,g,v,horiz=True):
    gs=f.getGlyphSet();p=Seg(gs);gs[g].draw(p);xs=[]
    for a,b in p.segs:
        i=1 if horiz else 0;j=1-i
        if (a[i]-v)*(b[i]-v)<0: xs.append(a[j]+(v-a[i])*(b[j]-a[j])/(b[i]-a[i]))
    xs.sort();return [(round(xs[k]),round(xs[k+1]-xs[k])) for k in range(0,len(xs)-1,2)]
