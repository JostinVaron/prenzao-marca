# Familia de gotas: t=1 es el molde del kit, t=0 una elipse del mismo ancho y alto.
import json, re
K=json.load(open('/tmp/reg2/fuente_flotante_regular.json'))
def fracs(d):
    n=[float(v) for v in re.findall(r'-?\d+\.?\d*(?:e-?\d+)?',d)]
    # M0 H2 C a1 H2 W2 y_up W2 y_s C W2 y_dn x_b -H2 0 -H2 ...
    H2=n[1];a1=n[2];W2=n[6];y_up=n[5];y_s=n[7];y_dn=n[9];xb=n[10]
    return dict(W2=W2,H2=H2,top=a1/W2,ys=y_s/H2,up=(y_up-y_s)/H2,dn=(y_s-y_dn)/H2,bot=xb/W2)
K_=0.5523
ELIP=dict(top=K_,ys=0.0,up=K_,dn=K_,bot=K_)
MOL={'may':fracs(K['moldes']['gota_mayuscula_regular']['d']),'min':fracs(K['moldes']['gota_minuscula_regular']['d'])}
def gota(W,H,t,cual):
    m=MOL[cual];f={k:t*m[k]+(1-t)*ELIP[k] for k in ELIP}
    W2,H2=W/2,H/2;ys=f['ys']*H2
    pts=[]
    # contorno en sentido antihorario visto con y arriba: arriba -> izquierda -> abajo -> derecha
    segs=[((0,H2),(-f['top']*W2,H2),(-W2,ys+f['up']*H2),(-W2,ys)),
          ((-W2,ys),(-W2,ys-f['dn']*H2),(-f['bot']*W2,-H2),(0,-H2)),
          ((0,-H2),(f['bot']*W2,-H2),(W2,ys-f['dn']*H2),(W2,ys)),
          ((W2,ys),(W2,ys+f['up']*H2),(f['top']*W2,H2),(0,H2))]
    return segs,f
if __name__=='__main__':
    print(MOL)
    for t in (1,0.6,0.35,0):
        s,f=gota(234,428,t,'may');print(t,{k:round(v,3) for k,v in f.items()})
