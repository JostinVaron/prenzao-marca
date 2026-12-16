"""Mete las minúsculas pulidas (pulido.json) en una COPIA de Prenzao Bold, con espaciado opcional.
Uso: python3 -I compilar.py OTF_IN TTF_IN PULIDO_JSON ESPACIADO_JSON|- OTF_OUT TTF_OUT
ESPACIADO_JSON: {glifo: [dIzq, dDer]} en unidades enteras (se suma al margen izq / der)."""
import sys,json
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from lib import parse
from fontTools.ttLib import TTFont
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.boundsPen import BoundsPen
otf_in,ttf_in,pj,ej,otf_out,ttf_out=sys.argv[1:7]
P=json.load(open(pj))['glyphs']; E=json.load(open(ej)) if ej!='-' else {}
NOM={c:c for c in 'abcdefghijklmnopqrstuvwxyz'}; NOM['ñ']='ntilde'
def dibujar(d,pen,dx):
    for c in parse(d):
        x,y=c['start']; pen.moveTo((x+dx,y))
        for s in c['segs']:
            if s[0]=='L': pen.lineTo((s[2][0]+dx,s[2][1]))
            else: pen.curveTo(*[(q[0]+dx,q[1]) for q in s[2:5]])
        pen.closePath()
f=TTFont(otf_in); t=TTFont(ttf_in)
cff=f['CFF '].cff; top=cff.topDictIndex[0]; chs=top.CharStrings
for k,g in NOM.items():
    d=P[k]['d']; adv=int(round(float(P[k]['adv'])))
    di,dd=E.get(k,[0,0]); adv2=adv+di+dd
    p=T2CharStringPen(adv2,None); dibujar(d,p,di); chs[g]=p.getCharString(private=top.Private,globalSubrs=cff.GlobalSubrs)
    bp=BoundsPen(None); dibujar(d,bp,di); f['hmtx'][g]=(adv2,round(bp.bounds[0]))
    tp=TTGlyphPen(None); dibujar(d,Cu2QuPen(tp,1.0,reverse_direction=True),di); t['glyf'][g]=tp.glyph()
    t['hmtx'][g]=f['hmtx'][g]
f.save(otf_out); t.save(ttf_out)
