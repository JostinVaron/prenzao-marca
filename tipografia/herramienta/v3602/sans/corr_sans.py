"""Corrige puntos aplastados y guiones de Prenzao Sans v3.600 (trazo 95 aprobado por Jostin el 18-dic-2026).
- Puntos: cada punto ovalado pasa a círculo con diámetro = su ancho actual; se ancla en la guía que toca
  (base 0, altura x 500, tope de i/j) o en su centro.
- Guiones: cápsula con grosor de los trazos horizontales de la letra (E): Reg 85, Bold 117; menos = barra del + (84/113).
- Raya y guion bajo: márgenes 0 (como la v2.100).
- Cursivas: misma corrección inclinada 10° con pivote y=255 (así se hicieron las cursivas).
Uso: corr_sans.py CARPETA_ENTRADA CARPETA_SALIDA"""
import sys,math
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
src,dst=sys.argv[1:3]
K=0.5522847498
T=math.tan(math.radians(10))
GROSOR={'Regular':{'dash':85,'minus':84},'Bold':{'dash':117,'minus':113}}
CENTRO={'hyphen':235.5,'endash':235.5,'emdash':235.5,'minus':250.5,'underscore':-109.5}
PUNTOS={'i','j','period','colon','semicolon','exclam','exclamdown','question','questiondown','ellipsis','periodcentered','bullet','divide','dieresis','udieresis','Udieresis','Adieresis','Edieresis','Idieresis','Odieresis','adieresis','edieresis','idieresis','odieresis'}
def area(pts):
    return sum(pts[i][0]*pts[(i+1)%len(pts)][1]-pts[(i+1)%len(pts)][0]*pts[i][1] for i in range(len(pts)))/2
def contornos(rec):
    out=[];cur=[]
    for op,a in rec:
        cur.append((op,a))
        if op in('closePath','endPath'): out.append(cur);cur=[]
    return out
def circulo(cx,cy,r,ccw):
    P=[(cx+r,cy),(cx,cy+r),(cx-r,cy),(cx,cy-r)]
    if not ccw: P=[P[0],P[3],P[2],P[1]]
    ops=[('moveTo',(P[0],))]
    for i in range(4):
        a,b=P[i],P[(i+1)%4]
        # tangentes: perpendiculares al radio
        ta=(-(a[1]-cy),a[0]-cx) if ccw else (a[1]-cy,-(a[0]-cx))
        tb=(-(b[1]-cy),b[0]-cx) if ccw else (b[1]-cy,-(b[0]-cx))
        c1=(a[0]+K*ta[0],a[1]+K*ta[1]); c2=(b[0]-K*tb[0],b[1]-K*tb[1])
        ops.append(('curveTo',(c1,c2,b)))
    ops.append(('closePath',()))
    return ops
def capsula(x0,x1,cy,t,ccw):
    r=t/2; a=x0+r; b=x1-r; k=K*r
    # antihorario: abajo izq->der, arco der, arriba der->izq, arco izq
    ops=[('moveTo',((a,cy-r),)),('lineTo',((b,cy-r),)),
         ('curveTo',((b+k,cy-r),(x1,cy-k),(x1,cy))),('curveTo',((x1,cy+k),(b+k,cy+r),(b,cy+r))),
         ('lineTo',((a,cy+r),)),
         ('curveTo',((a-k,cy+r),(x0,cy+k),(x0,cy))),('curveTo',((x0,cy-k),(a-k,cy-r),(a,cy-r))),('closePath',())]
    if ccw: return ops
    rp=RecordingPen()
    from fontTools.pens.reverseContourPen import ReverseContourPen
    rv=ReverseContourPen(rp)
    for op,ar in ops: getattr(rv,op)(*ar)
    return rp.value
def corregir(gs,g,peso,log):
    rec=RecordingPen(); gs[g].draw(rec); w=gs[g].width
    cs=contornos(rec.value); nuevo=[]; cambio=False
    if g in CENTRO:
        pts=[p for c in cs for op,a in c for p in a]
        x0=min(p[0] for p in pts); x1=max(p[0] for p in pts)
        ccw=area([c[-1][1][-1] if False else p for c2 in cs for op,a in c2 for p in a[-1:]])>0
        t=GROSOR[peso]['minus' if g=='minus' else 'dash']
        if g in('emdash','underscore'): x1-=x0; x0=0; w=x1
        nuevo=capsula(x0,x1,CENTRO[g],t,ccw); log.append((g,'cápsula',t,round(x0),round(x1),w)); return nuevo,w
    for c in cs:
        pts=[p for op,a in c for p in a]
        ends=[a[-1] for op,a in c if a]
        if g in PUNTOS and pts:
            xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
            bw=max(xs)-min(xs); bh=max(ys)-min(ys)
            alto_ok=(min(ys)>400) if (g.endswith('dieresis') or g in('i','j')) else True
            if alto_ok and bw<240 and bh<240 and 0.85<bw/bh<1.65 and abs(bw-bh)>3:
                r=bw/2; cx=(max(xs)+min(xs))/2; bot,top=min(ys),max(ys)
                if abs(bot)<2: cy=bot+r; anc='base'
                elif abs(top-500)<3 or g in('i','j'): cy=top-r; anc='tope'
                else: cy=(bot+top)/2; anc='centro'
                nuevo+=circulo(cx,cy,r,area(ends)>0); log.append((g,'punto',round(bw),round(bh),'→',round(bw),anc)); cambio=True; continue
        nuevo+=c
    return (nuevo if cambio else None),w
def poner(f,g,ops,w,es_ttf,inclinar):
    gs=f.getGlyphSet()
    rec=RecordingPen()
    tgt=TransformPen(rec,(1,0,T,1,-T*255,0)) if inclinar else rec
    for op,a in ops: getattr(tgt,op)(*a)
    if es_ttf:
        tp=TTGlyphPen(gs); cp=Cu2QuPen(tp,0.5,reverse_direction=True)
        for op,a in rec.value: getattr(cp,op)(*a)
        gl=tp.glyph(); gl.recalcBounds(f['glyf']); f['glyf'][g]=gl
        f['hmtx'][g]=(int(round(w)),gl.xMin if hasattr(gl,'xMin') else 0)
    else:
        top=f['CFF '].cff.topDictIndex[0]; cs=top.CharStrings; pr=cs[g].private
        nom=getattr(pr,'nominalWidthX',0)
        pen=T2CharStringPen(w-nom,gs)
        rnd=[(op,[tuple(round(v) for v in p) for p in a]) for op,a in rec.value]
        for op,a in rnd: getattr(pen,op)(*a)
        c=pen.getCharString(private=pr,globalSubrs=top.GlobalSubrs)
        cs[g]=c
        bp=BoundsPen(gs); 
        for op,a in rnd: getattr(bp,op)(*a)
        f['hmtx'][g]=(int(round(w)),round(bp.bounds[0]) if bp.bounds else 0)
for peso,ital in [('Regular','Italic'),('Bold','BoldItalic')]:
    U=TTFont(f'{src}/PrenzaoSans-{peso}.otf'); gs=U.getGlyphSet(); log=[]; cambios={}
    for g in U.getGlyphOrder():
        ops,w=corregir(gs,g,peso,log)
        if ops is not None: cambios[g]=(ops,w)
    print(peso,len(cambios),'glifos'); [print('  ',l) for l in log]
    for est,inc in [(peso,False),(ital,True)]:
        for e in ('otf','ttf'):
            f=TTFont(f'{src}/PrenzaoSans-{est}.{e}')
            for g,(ops,w) in cambios.items(): poner(f,g,ops,w,e=='ttf',inc)
            f.save(f'{dst}/PrenzaoSans-{est}.{e}')
