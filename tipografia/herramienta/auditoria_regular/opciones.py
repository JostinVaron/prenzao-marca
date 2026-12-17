# Genera variantes de la entrega 2 de Regular cambiando SOLO las contraformas de gota.
# t = intensidad de la gota (1 = la del kit, 0 = óvalo). Opcional: arreglar A P R B con gota pequeña única.
import json, sys, math, copy
sys.path.insert(0,'/home/claude/reg2')
from gota import gota, MOL
from fontTools.svgLib.path import parse_path
from fontTools.pens.recordingPen import RecordingPen
from fontTools.ttLib import TTFont
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.pens.boundsPen import BoundsPen
K=json.load(open('/tmp/reg2/fuente_flotante_regular.json'))
MAY=set('ODQ');MAYP=set('APR');MIN=set('abdgopq')
def contornos(d):
    p=RecordingPen();parse_path(d,p);cs=[];cur=[]
    for op,a in p.value:
        cur.append((op,a))
        if op=='closePath':cs.append(cur);cur=[]
    return cs
def area(c):
    pts=[a[-1] for op,a in c if a];return 0.5*sum(pts[i-1][0]*pts[i][1]-pts[i][0]*pts[i-1][1] for i in range(len(pts)))
def bbox(c):
    pts=[p for op,a in c for p in a];xs=[x for x,y in pts];ys=[y for x,y in pts];return min(xs),max(xs),min(ys),max(ys)
def gota_rec(cx,cy,W,H,t,cual,sentido):
    segs,f=gota(W,H,t,cual)
    rec=[('moveTo',((cx+segs[0][0][0],cy+segs[0][0][1]),))]
    for s in segs: rec.append(('curveTo',tuple((cx+x,cy+y) for x,y in s[1:])))
    rec.append(('closePath',()))
    if (area(rec)>0)!=(sentido>0):  # invertir sentido
        pts=[segs[0][0]];ctrl=[]
        rev=[('moveTo',((cx+segs[0][0][0],cy+segs[0][0][1]),))]
        for s in reversed(segs): rev.append(('curveTo',tuple((cx+x,cy+y) for x,y in (s[2],s[1],s[0]))))
        rev.append(('closePath',()));rec=rev
    return rec
def variante(t,peq=None):
    """peq: (W,H) gota pequeña única para A P R (y B girada no se toca)"""
    G={}
    for g,v in K['glyphs'].items():
        cs=contornos(v['d'])
        if len(cs)>1 and (g in MAY or g in MIN or (g in MAYP and peq)):
            nuevos=[cs[0]]
            for c in cs[1:]:
                x0,x1,y0,y1=bbox(c);cx,cy=(x0+x1)/2,(y0+y1)/2;W,H=x1-x0,y1-y0
                if g in MAYP and peq: W,H=peq
                cual='min' if g in MIN else 'may'
                nuevos.append(gota_rec(cx,cy,W,H,t,cual,area(c)))
            G[g]=nuevos
        else: G[g]=cs
    return G
def dibujar(cs,pen):
    for c in cs:
        for op,a in c: getattr(pen,op)(*a)
NOMS={'Ntilde':'Ntilde','ntilde':'ntilde'}
def fuente(G,out):
    f=TTFont('/tmp/reg2/Prenzao-Regular_kit.otf');cff=f['CFF '].cff;top=cff.topDictIndex[0];chs=top.CharStrings
    for g,cs in G.items():
        adv=f['hmtx'][g][0];p=T2CharStringPen(adv,None);dibujar(cs,p)
        chs[g]=p.getCharString(private=top.Private,globalSubrs=cff.GlobalSubrs)
        b=BoundsPen(None);dibujar(cs,b);f['hmtx'][g]=(adv,round(b.bounds[0]))
    if 'GPOS' in f: del f['GPOS']
    f.save(out)
if __name__=='__main__':
    for t in (1.0,0.6,0.35,0.2,0.0):
        fuente(variante(t),f'/home/claude/reg2/R_t{int(round(t*100)):03d}.otf')
    for t in (0.35,0.2):
        fuente(variante(t,peq=(136,192.4)),f'/home/claude/reg2/R_t{int(round(t*100)):03d}_peq.otf')
    print('ok')
