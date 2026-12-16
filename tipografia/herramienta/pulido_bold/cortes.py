import json,sys,numpy as np;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from banda import raster; from lib import parse
def corte_v(d,x):
    A=raster(parse(d)); col=A[:,int(x)+150]; ys=1000-np.arange(len(col))
    runs=[];inr=False
    for i,v in enumerate(col):
        if v and not inr: s=ys[i];inr=True
        if not v and inr: runs.append((s,ys[i-1]));inr=False
    return [(int(a),int(b),int(a-b)) for a,b in runs]
def corte_h(d,y):
    A=raster(parse(d)); row=A[1000-int(y)]; runs=[];inr=False
    for i,v in enumerate(row):
        if v and not inr: s=i-150;inr=True
        if not v and inr: runs.append((s,i-150-1,i-1-150-s));inr=False
    return runs
if __name__=='__main__':
    K=json.load(open(sys.argv[1]))['glyphs']
    for g in sys.argv[2]:
        adv=K[g]['adv']; print(g,'V centro',corte_v(K[g]['d'],adv/2),' H a 230',corte_h(K[g]['d'],230.67))
