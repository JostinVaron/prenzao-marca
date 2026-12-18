"""Pone solo la versión. Uso: version.py ENTRADA SALIDA VERSION"""
import sys
from fontTools.ttLib import TTFont
src,dst,ver=sys.argv[1:4]; f=TTFont(src); n=f['name']; est=n.getDebugName(2)
for rec in list(n.names):
    if rec.nameID==5: n.setName('Version '+ver,5,rec.platformID,rec.platEncID,rec.langID)
    if rec.nameID==3: n.setName(ver+';PRNZ;Prenzao-'+est,3,rec.platformID,rec.platEncID,rec.langID)
f['head'].fontRevision=float(ver)
if 'CFF ' in f: f['CFF '].cff.topDictIndex[0].version=ver
f.save(dst); print(dst,n.getDebugName(5))
