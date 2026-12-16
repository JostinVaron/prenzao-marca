"""Mete las 27 minúsculas aprobadas (y los 6 acentuados provisionales del kit) en Prenzao Bold.
Uso: python3 -I integrar.py REPO_OTF REPO_TTF KIT_OTF OUT_OTF OUT_TTF"""
import sys
from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.cu2quPen import Cu2QuPen
repo_otf,repo_ttf,kit_otf,out_otf,out_ttf=sys.argv[1:6]
LC=list('abcdefghijklmnopqrstuvwxyz')+['ntilde']
ACC=['aacute','eacute','iacute','oacute','uacute','udieresis']
CAMBIAN=set(LC+ACC)
VER='2.200'

def limpiar_gpos(f):
    st=f['GPOS'].table.LookupList.Lookup[0].SubTable[0]; assert st.Format==1
    quit=0; cov=[];sets=[]
    for g1,ps in zip(st.Coverage.glyphs,st.PairSet):
        if g1 in CAMBIAN: quit+=len(ps.PairValueRecord); continue
        keep=[pv for pv in ps.PairValueRecord if pv.SecondGlyph not in CAMBIAN]
        quit+=len(ps.PairValueRecord)-len(keep)
        if keep:
            ps.PairValueRecord=keep; ps.PairValueCount=len(keep); cov.append(g1); sets.append(ps)
    st.Coverage.glyphs=cov; st.PairSet=sets; st.PairSetCount=len(sets)
    return quit

def nombres(f):
    n=f['name']
    for r in list(n.names):
        if r.nameID==3: n.setName(f'{VER};PRNZ;Prenzao-Bold',3,r.platformID,r.platEncID,r.langID)
        if r.nameID==5: n.setName(f'Version {VER}',5,r.platformID,r.platEncID,r.langID)
    f['head'].fontRevision=float(VER)

# OTF: el kit ya es la Bold del repo con las minúsculas nuevas (verificado glifo por glifo)
kit=TTFont(kit_otf)
q1=limpiar_gpos(kit); nombres(kit)
kit.save(out_otf)

# TTF: se toma el TTF del repo y se reemplazan solo los glifos que cambian
tt=TTFont(repo_ttf); gsk=TTFont(kit_otf).getGlyphSet(); kh=TTFont(kit_otf)['hmtx']
for g in CAMBIAN:
    pen=TTGlyphPen(None); gsk[g].draw(Cu2QuPen(pen,1.0,reverse_direction=True))
    tt['glyf'][g]=pen.glyph(); tt['hmtx'][g]=kh[g]
q2=limpiar_gpos(tt); nombres(tt)
tt.save(out_ttf)
print('pares de kerning quitados OTF/TTF',q1,q2)
