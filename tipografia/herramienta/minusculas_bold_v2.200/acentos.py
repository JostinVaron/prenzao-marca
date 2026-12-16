"""Rehace los acentuados de Bold sobre las bases aprobadas (copia exacta) y una marca.
Uso: python3 -I acentos.py OTF_IN TTF_IN MARCA(kit|mayus) OTF_OUT TTF_OUT"""
import sys
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen, replayRecording
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.transformPen import TransformPen
otf_in,ttf_in,marca,otf_out,ttf_out=sys.argv[1:6]
f=TTFont(otf_in); gs=f.getGlyphSet()
def conts(g):
    p=DecomposingRecordingPen(gs); gs[g].draw(p); cs=[];c=[]
    for op,a in p.value:
        c.append((op,a))
        if op in('closePath','endPath'): cs.append(c); c=[]
    return cs
def bb(cs):
    bp=BoundsPen(gs)
    for c in cs: replayRecording(c,bp)
    return bp.bounds
ACC_Y=536  # pie de la marca, igual que en el kit
def marcas(tipo):
    if marca=='kit':
        src={'acute':'aacute','dieresis':'udieresis'}[tipo]
        cs=[c for c in conts(src) if bb([c])[1]>=500]
    else:
        src={'acute':'Aacute','dieresis':'Udieresis'}[tipo]
        cs=[c for c in conts(src) if bb([c])[1]>=720]
    return cs
# dotlessi = asta de la i aprobada, sin punto
i_cs=conts('i'); asta=[c for c in i_cs if bb([c])[3]<=480]
DEF={'dotlessi':('i',None),'aacute':('a','acute'),'eacute':('e','acute'),'iacute':('dotlessi','acute'),
     'oacute':('o','acute'),'uacute':('u','acute'),'udieresis':('u','dieresis')}
nuevos={}
for g,(base,tipo) in DEF.items():
    B=asta if base in('dotlessi',) or g=='dotlessi' else conts(base)
    adv=f['hmtx']['i' if base=='dotlessi' or g=='dotlessi' else base][0]
    cs=list(B)
    if tipo:
        M=marcas(tipo); bx=bb(B); mx=bb(M)
        dx=(bx[0]+bx[2])/2-(mx[0]+mx[2])/2; dy=ACC_Y-mx[1]
        dx=round(dx); dy=round(dy)
        cs+=[('T',(dx,dy,c)) for c in M]
    nuevos[g]=(cs,adv)
def dibujar(cs,pen):
    for c in cs:
        if c[0]=='T':
            dx,dy,cc=c[1]; replayRecording(cc,TransformPen(pen,(1,0,0,1,dx,dy)))
        else: replayRecording(c,pen)
cff=f['CFF '].cff; top=cff.topDictIndex[0]; chs=top.CharStrings
for g,(cs,adv) in nuevos.items():
    p=T2CharStringPen(adv,None); dibujar(cs,p)
    c=p.getCharString(private=top.Private,globalSubrs=cff.GlobalSubrs); chs[g]=c
    bp=BoundsPen(None); dibujar(cs,bp); f['hmtx'][g]=(adv,round(bp.bounds[0]))
f.save(otf_out)
t=TTFont(ttf_in)
for g,(cs,adv) in nuevos.items():
    p=TTGlyphPen(None); dibujar(cs,Cu2QuPen(p,1.0,reverse_direction=True)); t['glyf'][g]=p.glyph()
    t['hmtx'][g]=f['hmtx'][g]
t.save(ttf_out)
for g in nuevos: print(g,f['hmtx'][g])
