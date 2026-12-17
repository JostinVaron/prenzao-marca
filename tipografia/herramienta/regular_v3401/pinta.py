import numpy as np
from PIL import Image,ImageDraw
def raster(cs,S=0.25,pad=40,y_top=950,y_bot=-300):
    xs=[p[0] for c in cs for s in c for p in s] or [0,1]
    x0=min(xs)-pad; x1=max(xs)+pad
    W=int((x1-x0)*S)+1; H=int((y_top-y_bot)*S)+1
    m=np.zeros((H,W),bool)
    for c in cs:
        P=[]
        for p0,p1,p2,p3 in c:
            for t in np.linspace(0,1,16,endpoint=False):
                u=1-t;P.append(tuple(u**3*p0[k]+3*u*u*t*p1[k]+3*u*t*t*p2[k]+t**3*p3[k] for k in (0,1)))
        z=Image.new('1',(W,H)); ImageDraw.Draw(z).polygon([((x-x0)*S,(y_top-y)*S) for x,y in P],fill=1); m^=np.array(z,bool)
    return m
def tira(glifos,S=0.2,gap=10):
    ims=[raster(cs,S) for cs in glifos]
    H=max(i.shape[0] for i in ims); W=sum(i.shape[1]+gap for i in ims)
    out=np.zeros((H,W),bool); x=0
    for i in ims: out[:i.shape[0],x:x+i.shape[1]]=i; x+=i.shape[1]+gap
    return out
def guardar(filas,ruta,bg=(247,240,226),fg=(56,47,45)):
    W=max(f.shape[1] for f in filas); H=sum(f.shape[0] for f in filas)
    im=np.zeros((H,W,3),np.uint8); im[:]=bg; y=0
    for f in filas: im[y:y+f.shape[0],:f.shape[1]][f]=fg; y+=f.shape[0]
    Image.fromarray(im).save(ruta)
