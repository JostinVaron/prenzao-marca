import sys
from fontTools.ttLib import TTFont
i,o,st=sys.argv[1:4]
f=TTFont(i); n=f['name']
ps='PrenzaoCondensed-'+st
vals={1:'Prenzao Condensed',3:'3.605;PRNZ;'+ps,4:'Prenzao Condensed '+st,6:ps,16:'Prenzao Condensed',17:st,
      10:'Prenzao Condensed '+st+' v3.605: hecha a partir de Prenzao '+st+' v3.605 (ancho 80 %, grosor compensado).'}
for k,v in vals.items(): n.setName(v,k,3,1,0x409)
n.names=[r for r in n.names if r.platformID==3]
f['OS/2'].usWidthClass=3; f['OS/2'].recalcAvgCharWidth(f)
t=f['CFF '].cff; t.fontNames=[ps]; td=t.topDictIndex[0]; td.FullName='Prenzao Condensed '+st; td.FamilyName='Prenzao Condensed'
f.save(o)
