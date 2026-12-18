"""Pone el kerning nuevo, la versión y los rangos Unicode. Uso: final.py ENTRADA SALIDA KERN_JSON VERSION"""
import sys,json
from fontTools.ttLib import TTFont
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
src,dst,kj,ver=sys.argv[1:5]
f=TTFont(src)
if 'GPOS' in f: del f['GPOS']
P=json.load(open(kj))['pares']
fea='languagesystem DFLT dflt;\nlanguagesystem latn dflt;\nfeature kern {\n'+''.join(f'  pos {a} {b} {v};\n' for a,b,v in P)+'} kern;\n'
addOpenTypeFeaturesFromString(f,fea)
n=f['name']; est=n.getDebugName(2)
for rec in list(n.names):
    if rec.nameID==5: n.setName('Version '+ver,5,rec.platformID,rec.platEncID,rec.langID)
    if rec.nameID==3: n.setName(ver+';PRNZ;Prenzao-'+est,3,rec.platformID,rec.platEncID,rec.langID)
f['head'].fontRevision=float(ver)
if 'CFF ' in f: f['CFF '].cff.topDictIndex[0].version=ver
o=f['OS/2']; o.recalcUnicodeRanges(f)
try: o.recalcCodePageRanges(f)
except Exception as e: print('codepage',e)
f.save(dst); print('ok',dst,len(P),'pares',[r.toUnicode() for r in n.names if r.nameID in(3,5)][:2],'ur',hex(o.ulUnicodeRange1),hex(o.ulUnicodeRange2),'cp',o.ulCodePageRange1)
