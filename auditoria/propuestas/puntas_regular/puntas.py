"""Busca terminales en pico (arriba/abajo): ancho a 20 u del final < UMBRAL. Uso: puntas.py FUENTE_TTF [UMBRAL]"""
import sys; sys.path.insert(0,'/tmp/r45')
from geo import Font
from shapely.geometry import LineString
F=Font(sys.argv[1]); U=float(sys.argv[2]) if len(sys.argv)>2 else 45
def segs(s,y):
    i=s.intersection(LineString([(-500,y),(3000,y)]))
    if i.is_empty: return []
    return [(g.bounds[0],g.bounds[2]) for g in getattr(i,'geoms',[i]) if g.length>0.5]
def ov(a,b): return a[0]<=b[1] and b[0]<=a[1]
res={}
for u,g in sorted(F.cm.items()):
    c=chr(u)
    if not (c.isalnum()): continue
    s=F.shape(g)
    if s.is_empty: continue
    y0,y1=int(s.bounds[1])-2,int(s.bounds[3])+2
    ys=list(range(y0,y1+1,2)); S=[segs(s,y) for y in ys]
    out=[]
    for k in range(1,len(ys)):
        for sg in S[k]:
            if not any(ov(sg,p) for p in S[k-1]):  # nace (abajo)
                j=min(k+10,len(ys)-1); w=[q[1]-q[0] for q in S[j] if ov(q,sg) or (q[0]<=sg[1]+40 and sg[0]-40<=q[1])]
                w=min(w) if w else 0
                if w<U: out.append(('abajo',round((sg[0]+sg[1])/2),ys[k],round(w)))
        for sg in S[k-1]:
            if not any(ov(sg,p) for p in S[k]):  # muere (arriba)
                j=max(k-1-10,0); w=[q[1]-q[0] for q in S[j] if ov(q,sg) or (q[0]<=sg[1]+40 and sg[0]-40<=q[1])]
                w=min(w) if w else 0
                if w<U: out.append(('arriba',round((sg[0]+sg[1])/2),ys[k-1],round(w)))
    if out: res[c]=out
for c,o in res.items(): print(c,o)
