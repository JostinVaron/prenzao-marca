"""Compila la Regular v3.401 (propuesta) sobre una copia de la Bold v2.201 (mismo juego y orden de glifos).
Uso: python3 -I compilar_reg.py GLIFOS_JSON MARGENES_JSON|- KERN_FEA|- OTF_OUT TTF_OUT
MARGENES_JSON: {glifo: [margen_izq, margen_der]} absolutos (unidades enteras)."""
import sys,json
from fontTools.ttLib import TTFont
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
R='/home/claude/prenzao-marca/tipografia/fuentes/'
gj,mj,kf,otf_out,ttf_out=sys.argv[1:6]
G=json.load(open(gj)); M=json.load(open(mj)) if mj!='-' else {}
VER='3.401'
def dibujar(cs,pen,dx):
    for c in cs:
        pen.moveTo((c[0][0][0]+dx,c[0][0][1]))
        for s in c: pen.curveTo(*[(q[0]+dx,q[1]) for q in s[1:]])
        pen.closePath()
from shapely.geometry import Polygon, Point
def _pts(c,n=12):
    P=[]
    for s in c:
        p0,p1,p2,p3=s[0],s[1],s[2],s[3]
        for i in range(n):
            t=i/n; a=(1-t)**3; b=3*(1-t)**2*t; cc=3*(1-t)*t*t; d=t**3
            P.append((a*p0[0]+b*p1[0]+cc*p2[0]+d*p3[0], a*p0[1]+b*p1[1]+cc*p2[1]+d*p3[1]))
    return P
def _area(P): return 0.5*sum(P[k-1][0]*P[k][1]-P[k][0]*P[k-1][1] for k in range(len(P)))
def _rev(c): return [[s[3],s[2],s[1],s[0]] for s in reversed(c)]
def orientar(cs):
    # exterior (profundidad par) en sentido antihorario (área > 0) y hueco (impar) en horario, como pide CFF; el TTF se invierte al dibujar
    if not cs: return cs
    P=[_pts(c) for c in cs]; polys=[Polygon(p).buffer(0) for p in P]; out=[]
    for i,c in enumerate(cs):
        q=Point(P[i][0]); depth=sum(1 for j,pg in enumerate(polys) if j!=i and pg.area>polys[i].area and pg.contains(q))
        a=_area(P[i]); want_ccw=(depth%2==0)
        out.append(c if (a>0)==want_ccw else _rev(c))
    return out
def nombres(f):
    n=f['name']
    for r in list(n.names): n.removeNames(nameID=r.nameID)
    T={0:'(c) 2026 Prenzao. Todos los derechos reservados.',1:'Prenzao',2:'Regular',3:VER+';PRNZ;Prenzao-Regular',
       4:'Prenzao Regular',5:'Version %s propuesta'%VER,6:'Prenzao-Regular',8:'Prenzao',9:'Jostin',
       10:'Prenzao Regular v3.401: propuesta sobre la v3.400 aprobada. Pendiente de auditoría.',16:'Prenzao',17:'Regular'}
    for i,s in T.items(): n.setName(s,i,3,1,0x409)
    o=f['OS/2']; o.usWeightClass=400; o.fsSelection=(o.fsSelection & ~0b1100001) | 0b1000000  # REGULAR, sin BOLD/ITALIC
    f['head'].macStyle=0; f['head'].fontRevision=float(VER)
for path_in,path_out,tt in ((R+'Prenzao-Bold.otf',otf_out,False),(R+'Prenzao-Bold.ttf',ttf_out,True)):
    f=TTFont(path_in)
    if 'GPOS' in f: del f['GPOS']
    hm=f['hmtx']
    if not tt:
        cff=f['CFF '].cff; top=cff.topDictIndex[0]; chs=top.CharStrings
        cff.fontNames=['Prenzao-Regular']; top.FullName='Prenzao Regular'; top.Weight='Regular'; top.version=VER
    for g in f.getGlyphOrder():
        if g not in G: continue
        cs=orientar(G[g]['cs'])
        if cs:
            bp=BoundsPen(None); dibujar(cs,bp,0); x0=bp.bounds[0]; x1=bp.bounds[2]
            l,r=M.get(g,[round(x0),round(G[g]['adv']-x1)])
            dx=l-x0; adv=int(round(l+(x1-x0)+r)); lsb=l
        else:
            dx=0; adv=int(M.get(g,[0,G[g]['adv']])[1]) if g in M else int(round(G[g]['adv'])); lsb=0
        if tt:
            tp=TTGlyphPen(None); dibujar(cs,Cu2QuPen(tp,0.5,reverse_direction=True),dx); gl=tp.glyph(); f['glyf'][g]=gl
            gl.recalcBounds(f['glyf']); hm[g]=(adv,gl.xMin if cs else 0)
        else:
            p=T2CharStringPen(adv,None); dibujar(cs,p,dx); chs[g]=p.getCharString(private=top.Private,globalSubrs=cff.GlobalSubrs)
            hm[g]=(adv,int(round(lsb)) if cs else 0)
    nombres(f)
    if kf!='-': addOpenTypeFeaturesFromString(f,open(kf).read())
    f['OS/2'].recalcAvgCharWidth(f)
    f.save(path_out)
    print('ok',path_out)
