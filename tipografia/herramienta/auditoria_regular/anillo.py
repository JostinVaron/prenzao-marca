import sys,math,json
sys.path.insert(0,'/home/claude/reg2')
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
import numpy as np
from matplotlib.path import Path
def poly(f,g,step=24):
    gs=f.getGlyphSet();p=DecomposingRecordingPen(gs);gs[g].draw(p);V=[];C=[];cur=None
    for op,a in p.value:
        if op=='moveTo':cur=a[0];V.append(cur);C.append(Path.MOVETO)
        elif op=='lineTo':cur=a[0];V.append(cur);C.append(Path.LINETO)
        elif op=='curveTo':
            p0=cur;p1,p2,p3=a
            for i in range(1,step+1):
                t=i/step;mt=1-t
                V.append((mt**3*p0[0]+3*mt*mt*t*p1[0]+3*mt*t*t*p2[0]+t**3*p3[0],mt**3*p0[1]+3*mt*mt*t*p1[1]+3*mt*t*t*p2[1]+t**3*p3[1]));C.append(Path.LINETO)
            cur=p3
        elif op=='closePath':V.append(V[-1]);C.append(Path.CLOSEPOLY)
    return Path(V,C)
def tinta(path,pts):
    # even-odd: contar contornos que contienen
    subs=path.to_polygons(closed_only=True)
    cnt=np.zeros(len(pts),int)
    for s in subs: cnt+=Path(s).contains_points(pts)
    return cnt%2==1
def anillo(f,g,cx,cy,angs=(90,45,0,-45,-90)):
    P=poly(f,g);out={}
    for a in angs:
        r=np.arange(0,600,0.5);x=cx+r*math.cos(math.radians(a));y=cy+r*math.sin(math.radians(a))
        k=tinta(P,np.c_[x,y]);idx=np.where(k)[0]
        if len(idx)==0: out[a]=None;continue
        # primer tramo de tinta
        i0=idx[0];i1=i0
        while i1+1<len(k) and k[i1+1]: i1+=1
        out[a]=round((i1-i0+1)*0.5,1)
    return out
if __name__=='__main__':
    B=TTFont('/home/claude/prenzao-marca/tipografia/fuentes/Prenzao-Bold.otf')
    from fontTools.pens.boundsPen import BoundsPen
    def centro(f,g):
        # centro del contraforma: punto medio del bbox del 2º contorno
        from fontTools.pens.recordingPen import RecordingPen
        p=RecordingPen();f.getGlyphSet()[g].draw(p);cs=[];cur=[]
        for op,a in p.value:
            cur+= [q for q in a]
            if op=='closePath':cs.append(cur);cur=[]
        c=cs[1];xs=[q[0] for q in c];ys=[q[1] for q in c];return (min(xs)+max(xs))/2,(min(ys)+max(ys))/2
    res={}
    fs={'Bold':B,'kit t1':TTFont('R_t100.otf'),'t0.6':TTFont('R_t060.otf'),'t0.35':TTFont('R_t035.otf'),'t0':TTFont('R_t000.otf')}
    for n,f in fs.items():
        for g in 'Oo':
            cx,cy=centro(f,g);res[(n,g)]=anillo(f,g,cx,cy)
            print(n,g,res[(n,g)])
