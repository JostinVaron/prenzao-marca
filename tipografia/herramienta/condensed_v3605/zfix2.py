"""Engrosa solo la diagonal (z) con un campo suave: cada punto (nodo o manija) se corre en x
dx = E*w(y)*tanh((x-xc(y))/20), xc = centro de la diagonal a esa altura, w = campana entre y0 e y1.
Uso: zfix2.py IN OUT GLIFO E y0 y1"""
import sys,math
sys.path.insert(0,'/tmp/r45')
from geo import Font
from shapely.geometry import LineString
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.t2CharStringPen import T2CharStringPen
i,o,gn,E,y0,y1=sys.argv[1],sys.argv[2],sys.argv[3],float(sys.argv[4]),float(sys.argv[5]),float(sys.argv[6])
F=Font(i); S=F.shape(gn)
tab=[]
for y in range(int(y0)-20,int(y1)+21,5):
    it=S.intersection(LineString([(-500,y),(3000,y)]))
    segs=[q.bounds for q in getattr(it,'geoms',[it]) if q.length>0.5]
    s=min(segs,key=lambda b:b[2]-b[0]); tab.append((y,(s[0]+s[2])/2))
def xc(y):
    if y<=tab[0][0]: return tab[0][1]
    for (ya,xa),(yb,xb) in zip(tab,tab[1:]):
        if ya<=y<=yb: return xa+(xb-xa)*(y-ya)/(yb-ya)
    return tab[-1][1]
def w(y):
    if y<=y0 or y>=y1: return 0.0
    return math.sin(math.pi*(y-y0)/(y1-y0))**2
def T(p): return (p[0]+E*w(p[1])*math.tanh((p[0]-xc(p[1]))/20),p[1])
src=open('/tmp/r46/condensar.py').read(); a=src.index('def redondear'); b=src.index('\nFACS=') if src.index('\nFACS=')>a else src.index('# convención de giro')
exec(src[a:src.index('# convención de giro',a)] if False else src[a:b])
f=F.f; gs=f.getGlyphSet(); top=f['CFF '].cff.topDictIndex[0]
r=RecordingPen(); gs[gn].draw(r); pen=T2CharStringPen(f['hmtx'][gn][0],None)
cs=[];cur=None
for op,a in r.value:
    if op=='moveTo': cur={'start':T(a[0]),'segs':[]}; cs.append(cur)
    elif op in ('curveTo','lineTo'): cur['segs'].append((op,[T(p) for p in a]))
for c in cs:
    rst,rs=redondear(c); pen.moveTo(rst)
    for op,pts in rs:
        if op=='curveTo': pen.curveTo(*pts)
        else: pen.lineTo(*pts)
    pen.closePath()
top.CharStrings[gn]=pen.getCharString(private=top.Private,globalSubrs=f['CFF '].cff.GlobalSubrs)
f.save(o)
