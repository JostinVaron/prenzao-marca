"""Cierra muescas de mayúsculas con un campo de desplazamiento horizontal suave.
Cada zona [x0,x1] se comprime d unidades (smoothstep en x); opcional ventana en y.
Las astas fuera de las zonas no cambian; los acentos (contornos sobre y>=690) se mueven rígidos.
Se conservan lsb y rsb de tinta; el avance baja.
Uso: cerrar.py CONFIG_JSON IN_OTF IN_TTF OUT_DIR"""
import sys,json,os
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.boundsPen import BoundsPen
cfg,io,it,out=sys.argv[1:5]; C=json.load(open(cfg))
def ss(t): t=min(1,max(0,t)); return t*t*(3-2*t)
def win(z,y):
    if 'y' not in z: return 1.0
    a,b,modo=z['y']; s=ss((y-a)/(b-a))
    return 1-s if modo=='bajo' else s
def campo(zs,x,y):
    return sum(win(z,y)*(z['d']/2 - z['d']*ss((x-z['x'][0])/(z['x'][1]-z['x'][0]))) for z in zs)
O=TTFont(io); T=TTFont(it); gs=O.getGlyphSet(); top=O['CFF '].cff.topDictIndex[0]
nuevos={}
for g,base in C['glifos'].items():
    zs=C['letras'][base]
    rp=RecordingPen(); gs[g].draw(rp)
    # separar contornos
    conts=[]; cur=[]
    for op,a in rp.value:
        cur.append((op,a))
        if op in('closePath','endPath'): conts.append(cur); cur=[]
    res=[]
    acc=[p for c in conts for op,a in c for p in a if min(q[1] for o2,a2 in c for q in a2)>=690]
    dxa=campo(zs,(min(p[0] for p in acc)+max(p[0] for p in acc))/2,500) if acc else 0
    for c in conts:
        pts=[p for op,a in c for p in a]
        ymin=min(p[1] for p in pts)
        if ymin>=690:  # acento: rígido, todo el acento junto
            f=lambda p,dx=dxa:(p[0]+dx,p[1])
        else:
            f=lambda p:(p[0]+campo(zs,p[0],p[1]),p[1])
        res.append([(op,[f(p) for p in a]) for op,a in c])
    # bounds antes/después
    bp=BoundsPen(gs); gs[g].draw(bp); x0,_,x1,_=bp.bounds
    adv=gs[g].width; rsb=adv-x1
    allp=[p for c in res for op,a in c for p in a]
    rp2=RecordingPen()
    for c in res:
        for op,a in c: getattr(rp2,op)(*a)
    # bounds reales con curvas
    from fontTools.pens.boundsPen import BoundsPen as BP
    b2=BP(None); rp2.replay(b2); nx0,_,nx1,_=b2.bounds
    sh=x0-nx0; nadv=round(x1-x0 - (x1-x0-(nx1-nx0)) + x0 + rsb) # = lsb+anchoNuevo+rsb
    nadv=round(x0+(nx1-nx0)+rsb)
    fin=RecordingPen()
    for op,a in rp2.value: getattr(fin,op)(*[(round(p[0]+sh),round(p[1])) for p in a])
    pen=T2CharStringPen(nadv,None); fin.replay(pen)
    top.CharStrings[g]=pen.getCharString(private=top.Private,globalSubrs=O['CFF '].cff.GlobalSubrs)
    O['hmtx'][g]=(nadv,round(x0))
    tp=TTGlyphPen(None); fin.replay(Cu2QuPen(tp,0.5,reverse_direction=True))
    gl=tp.glyph(); T['glyf'][g]=gl; gl.recalcBounds(T['glyf']); T['hmtx'][g]=(nadv,gl.xMin)
    print(g,'avance',adv,'->',nadv,' lsb',round(x0))
os.makedirs(out,exist_ok=True)
O.save(os.path.join(out,os.path.basename(io))); T.save(os.path.join(out,os.path.basename(it)))
