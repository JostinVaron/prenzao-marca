import sys,math
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import RecordingPen
def angs(fn):
    f=TTFont(fn); gs=f.getGlyphSet(); out={}
    for g in f.getGlyphOrder():
        rp=RecordingPen(); gs[g].draw(rp); v=rp.value; L=[]
        for i,(op,a) in enumerate(v):
            if op=='curveTo' and i+1<len(v) and v[i+1][0]=='curveTo':
                p=a[2];h1=a[1];h2=v[i+1][1][0]
                u=(p[0]-h1[0],p[1]-h1[1]);w=(h2[0]-p[0],h2[1]-p[1])
                lu,lw=math.hypot(*u),math.hypot(*w)
                L.append(None if lu<2 or lw<2 else math.degrees(math.acos(max(-1,min(1,(u[0]*w[0]+u[1]*w[1])/(lu*lw))))))
        out[g]=L
    return out
a=angs(sys.argv[1]); b=angs(sys.argv[2])
nuevos=[];peor=0
for g in a:
    if g not in b or len(a[g])!=len(b[g]): continue
    for x,y in zip(a[g],b[g]):
        if x is None or y is None: continue
        if x<2 and y>=2: nuevos.append((g,round(x,1),round(y,1)))
        peor=max(peor,y-x if x<2 else 0)
print('nodos lisos que quedaron con quiebre >=2°:',len(nuevos),'máx',round(peor,1))
print(sorted(nuevos,key=lambda t:-t[2])[:15])
