import sys; sys.path.insert(0,'/tmp/r45')
from geo import Font
for fn in sys.argv[1:]:
    F=Font(fn); K=F.kern(); toc=0; low=[]; 
    for (a,b),v in K.items():
        if v>=0: continue
        try: g=F.gap(a,b,v)
        except Exception: continue
        if g<1: toc+=1
        if g<10: low.append((a,b,v,round(g)))
    print(fn.split('/')[-1],'pares',len(K),'se tocan',toc,'<10u',len(low), low[:8])
