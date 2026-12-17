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
        cs=G[g]['cs']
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
