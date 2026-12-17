"""Compone líneas de texto con una fuente (avances + kerning de la tabla GPOS si existe) y las pinta."""
import sys,json,numpy as np
sys.path.insert(0,'/tmp/r34w/h')
from ibo import _contornos
from fontTools.ttLib import TTFont
from PIL import Image,ImageDraw
def kerns(f):
    K={}
    if 'GPOS' not in f: return K
    for lk in f['GPOS'].table.LookupList.Lookup:
        for st in lk.SubTable:
            if st.LookupType==9: st=st.ExtSubTable
            if getattr(st,'Format',0)==1 and hasattr(st,'PairSet'):
                for a,ps in zip(st.Coverage.glyphs,st.PairSet):
                    for pv in ps.PairValueRecord: K.setdefault((a,pv.SecondGlyph),pv.Value1.XAdvance if pv.Value1 else 0)
            elif getattr(st,'Format',0)==2:
                cd1=st.ClassDef1.classDefs; cd2=st.ClassDef2.classDefs
                for a in st.Coverage.glyphs:
                    c1=cd1.get(a,0)
                    for b,c2 in list(cd2.items()):
                        v=st.Class1Record[c1].Class2Record[c2].Value1
                        if v and v.XAdvance: K.setdefault((a,b),v.XAdvance)
    return K
class Pintor:
    def __init__(s,ruta,kern=True):
        s.f=TTFont(ruta); s.gs=s.f.getGlyphSet(); s.cm=s.f.getBestCmap(); s.hm=s.f['hmtx']; s.K=kerns(s.f) if kern else {}; s.c={}
    def polys(s,g):
        if g not in s.c: s.c[g]=_contornos(s.gs,g)
        return s.c[g]
    def linea(s,txt,S=0.08,H=1250,y_top=950,fg=(56,47,45),bg=(247,240,226),pad=20):
        gl=[s.cm.get(ord(ch),'.notdef') for ch in txt]; x=0; pos=[]
        for i,g in enumerate(gl):
            pos.append(x); x+=s.hm[g][0]+(s.K.get((g,gl[i+1]),0) if i+1<len(gl) else 0)
        W=int(x*S)+2*pad; im=Image.new('L',(W,int(H*S)),0); d=ImageDraw.Draw(im)
        m=np.zeros((int(H*S),W),bool)
        for g,x0 in zip(gl,pos):
            for P in s.polys(g):
                z=Image.new('1',(W,int(H*S))); ImageDraw.Draw(z).polygon([((px+x0)*S+pad,(y_top-py)*S) for px,py in P],fill=1); m^=np.array(z,bool)
        out=np.zeros(m.shape+(3,),np.uint8); out[:]=bg; out[m]=fg; return out
def apilar(filas,ruta):
    W=max(f.shape[1] for f in filas); H=sum(f.shape[0] for f in filas)
    out=np.zeros((H,W,3),np.uint8); out[:]=(247,240,226); y=0
    for f in filas: out[y:y+f.shape[0],:f.shape[1]]=f; y+=f.shape[0]
    Image.fromarray(out).save(ruta)
if __name__=='__main__':
    sal=sys.argv[1]; fuentes=sys.argv[2].split(','); textos=sys.argv[3:]
    P=[Pintor(f) for f in fuentes]; filas=[]
    for t in textos:
        for p in P: filas.append(p.linea(t))
    apilar(filas,sal)
