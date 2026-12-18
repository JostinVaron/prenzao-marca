import sys; sys.path.insert(0,'/tmp/r45')
from geo import Font
O=Font('/tmp/r44/v/Prenzao-Regular.ttf'); N=Font(sys.argv[1])
ch=['H','M','N','Ntilde','U','Ugrave','Uacute','Ucircumflex','Udieresis','K','X','Y','W']
ko=O.kern(); kn=N.kern()
gl=[g for g in set(N.cm.values()) if g not in('space','nbspace') and not N.shape(g).is_empty]
iso=lambda g: len(g)==1 and g.isalpha() or g in ch or g[0].isalpha() and len(g)>1 and g[0].isupper()
malos=[];cambio=[]
for a in ch:
    for b in gl:
        for p in ((a,b),(b,a)):
            go=O.gap(*p,ko.get(p,0)); gn=N.gap(*p,kn.get(p,0))
            letras=all(N.cm and (len(x)==1 and x.isalpha() or x in ch or x[0].isalpha()) for x in p)
            T=30 if letras else 12
            if gn<T and gn<go-1: malos.append((p,round(go),round(gn),kn.get(p,0)))
            if abs(gn-go)>3: cambio.append((p,round(go),round(gn)))
print('malos',len(malos)); [print(m) for m in sorted(malos,key=lambda m:m[2])[:40]]
print('cambios >3u',len(cambio)); [print(c) for c in sorted(cambio,key=lambda c:c[2]-c[1])[:15]]
