def kerns(f):
    out={}
    for lk in f['GPOS'].table.LookupList.Lookup:
        for st in lk.SubTable:
            if getattr(st,'Format',None)==1 and hasattr(st,'PairSet'):
                for g1,ps in zip(st.Coverage.glyphs,st.PairSet):
                    for pv in ps.PairValueRecord:
                        v=pv.Value1.XAdvance if pv.Value1 is not None and hasattr(pv.Value1,'XAdvance') else 0
                        out[(g1,pv.SecondGlyph)]=v or 0
            elif getattr(st,'Format',None)==2:
                c1=st.ClassDef1.classDefs; c2=st.ClassDef2.classDefs
                for g1 in st.Coverage.glyphs:
                    k1=c1.get(g1,0)
                    for g2,k2 in list(c2.items()):
                        v=st.Class1Record[k1].Class2Record[k2].Value1
                        x=getattr(v,'XAdvance',0) if v else 0
                        if x: out[(g1,g2)]=x
    return out
