"""Pone kerning nuevo, versión, STAT y rangos Unicode a una Prenzao Sans.
Uso: final_sans.py ENTRADA SALIDA KERN_JSON VERSION"""
import sys,json
from fontTools.ttLib import TTFont
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.otlLib.builder import buildStatTable
src,dst,kj,ver=sys.argv[1:5]
f=TTFont(src)
if 'GPOS' in f: del f['GPOS']
go=set(f.getGlyphOrder())
P=[p for p in json.load(open(kj))['pares'] if p[0] in go and p[1] in go]
fea='languagesystem DFLT dflt;\nlanguagesystem latn dflt;\nfeature kern {\n'+''.join(f'  pos {a} {b} {v};\n' for a,b,v in P)+'} kern;\n'
addOpenTypeFeaturesFromString(f,fea)
n=f['name']; ps=n.getDebugName(6)
for rec in list(n.names):
    if rec.nameID==5: n.setName('Version '+ver,5,rec.platformID,rec.platEncID,rec.langID)
    if rec.nameID==3: n.setName(ver+';PRNZ;'+ps,3,rec.platformID,rec.platEncID,rec.langID)
f['head'].fontRevision=float(ver)
if 'CFF ' in f: f['CFF '].cff.topDictIndex[0].version=ver
bold=ps.split('-')[1].startswith('Bold'); ital='Italic' in ps
if 'STAT' in f: del f['STAT']
wv=dict(value=700,name='Bold') if bold else dict(value=400,name='Regular',flags=0x2,linkedValue=700)
iv=dict(value=1,name='Italic') if ital else dict(value=0,name='Roman',flags=0x2,linkedValue=1)
axes=[dict(tag='wght',name='Weight',ordering=0,values=[wv]),
      dict(tag='ital',name='Italic',ordering=1,values=[iv])]
buildStatTable(f,axes,elidedFallbackName=2,macNames=False)
o=f['OS/2']; o.recalcUnicodeRanges(f)
try: o.recalcCodePageRanges(f)
except Exception as e: print('codepage',e)
f.save(dst); print(dst,len(P),'pares',ps,'bold' if bold else '','ital' if ital else '')
