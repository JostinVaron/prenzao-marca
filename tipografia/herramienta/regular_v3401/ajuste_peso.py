"""Pareja el gris en texto de Z, z, s, Y: se rehacen desde la Bold oficial con el método de la v3.400
cambiando solo cuánto se adelgaza, hasta que su gris relativo a la Bold quede en la mediana de su caja."""
import sys,json,numpy as np
sys.path.insert(0,'/tmp/r34w/h')
import rederivar as RD
RD.SYM.update({'Z':'180','s':'180','Y':'X'})
B=RD.B201; P=json.load(open('/tmp/r34w/peso3401.json')); G=json.load(open('/tmp/r34w/reg_glifos.json'))
def dens(g): return (P['R'][g]['area']/P['R'][g]['adv'])/(P['B'][g]['area']/P['B'][g]['adv'])
UCs=[g for g in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ']; LCs=list('abcdefghiklmnopqrstuvwxyz')
medU=np.median([dens(g) for g in UCs]); medL=np.median([dens(g) for g in LCs])
print('mediana mayúsculas %.3f minúsculas %.3f'%(medU,medL))
PAR={'Z':(40.5,20.0),'Y':(40.5,20.0),'s':(37.5,15.5),'z':(35.0,15.5)}
out={}
for g,(ix0,iy0) in PAR.items():
    med=medU if g.isupper() else medL; r0=dens(g); A0=RD.poly(G[g]['cs']).area; obj=A0*med/r0
    adv=B['hmtx'][g][0]-(46 if g.isupper() else 44)
    area=lambda ix:RD.poly(RD.derive(B,g,ix,iy0*ix/ix0,adv)).area
    # comprobación: con los parámetros de antes sale la misma área
    a_chk=area(ix0)
    lo,hi=(ix0*0.6,ix0*1.6)
    for _ in range(18):
        m=(lo+hi)/2
        if area(m)>obj*a_chk/A0: lo=m
        else: hi=m
    ix=round((lo+hi)/2*2)/2; iy=round(iy0*ix/ix0,1)
    out[g]=(ix,iy); print(g,'gris %.3f → objetivo %.3f'%(r0,med),'ix %.1f→%.1f iy %.1f→%.1f'%(ix0,ix,iy0,iy),'área de control %.0f vs %.0f'%(a_chk,A0))
json.dump(out,open('/tmp/r34w/ajuste_peso.json','w'))
