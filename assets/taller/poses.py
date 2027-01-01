"""Poses de Esther y de Coco. PO[nombre]=(ancho,alto,contenido,grupo)"""
from objetos import *
PO={}
def po(n_,W,H,*x,cat='esther'):PO[n_]=(W,H,''.join(x),cat)
def suave(pts,n_=10):
    out=[]
    for i in range(len(pts)-1):
        a,b_,c,e=pts[max(0,i-1)],pts[i],pts[i+1],pts[min(len(pts)-1,i+2)]
        for k in range(n_):
            t=k/n_;out.append(tuple(.5*((2*b_[j])+(c[j]-a[j])*t+(2*a[j]-5*b_[j]+4*c[j]-e[j])*t*t+(3*b_[j]-a[j]-3*c[j]+e[j])*t**3) for j in(0,1)))
    return out+[pts[-1]]
def brazo(t,w0=17,w1=11,mano_=True,esp=1,giro=0,cierra=False):
    """manga con pu\u00f1o a partir de la linea central 'x,y x,y ...' (hombro a mu\u00f1eca)"""
    p=suave([tuple(map(float,q.split(','))) for q in t.split()]);N=len(p);A=[];B=[]
    for i,(x,y) in enumerate(p):
        u,q=p[max(0,i-1)],p[min(N-1,i+1)];L=math.hypot(q[0]-u[0],q[1]-u[1]) or 1;nx,ny=-(q[1]-u[1])/L,(q[0]-u[0])/L;w=w0+(w1-w0)*i/(N-1)
        A.append((x+nx*w,y+ny*w));B.append((x-nx*w,y-ny*w))
    f=lambda P_:' '.join(f'{x:.1f},{y:.1f}' for x,y in P_)
    idx=list(range(0,N,4));idx=idx if idx[-1]==N-1 else idx+[N-1]
    a=math.degrees(math.atan2(p[-1][1]-p[-3][1],p[-1][0]-p[-3][0]));k=N-3
    cu=l(f'{A[k][0]:.1f},{A[k][1]:.1f} {B[k][0]:.1f},{B[k][1]:.1f}')
    m=f'<g transform="translate({p[-1][0]:.1f} {p[-1][1]:.1f}) rotate({a+giro:.0f}) scale(1 {esp})">{mano() if mano_ is True else mano_}</g>' if mano_ else ''
    if cierra:
        sh=f'{B[0][0]:.1f},{B[0][1]:.1f}';s=b(f([A[i] for i in idx][::-1])+f' {p[0][0]-(p[3][0]-p[0][0])*1.1:.1f},{p[0][1]-(p[3][1]-p[0][1])*1.1:.1f} '+f([B[i] for i in idx]))
    else:s=b(f([A[i] for i in idx])+' / '+f([B[i] for i in idx][::-1]))
    return m+s+cu
def piernas():return (at(-27,380,0,f'<g transform="scale(-1 1)">{zueco}</g>')+at(27,380,0,zueco)+b('-48,186 -46,286 -40,372 / -10,372 / -4,286 0,226 / 4,286 10,372 / 40,372 / 46,286 48,186'))
def frente(det,del_,ojo='feliz',boca='sonrie',giro=3,mira=0,x=150,y=112,entre='',gorro=''):
    return at(x,y,0,g('piernas',piernas())+g('brazo-atras',det)+g('cuerpo',cuerpofrente(192))+g('cabeza',at(0,0,giro,cabezafrente(ojo,boca,mira)+gorro))+entre+g('brazo-delante',del_))
CADERA='-44,38 -74,70 -80,104 -50,130'
po('saluda',300,510,frente(brazo(CADERA,cierra=True,mano_=None),brazo('44,38 74,52 92,20 96,-26',cierra=True,giro=-4),'feliz','rie'))
po('bandeja',300,510,frente('',brazo('-44,38 -70,84 -62,120 -40,134',cierra=True,giro=10)+brazo('44,38 70,84 62,120 40,134',cierra=True,esp=-1,giro=-10),'feliz','sonrie',
   entre=g('dulce',d('M-92 142H92L84 152H-84Z','b'),poner('roscon',0,88,.78))))
po('bate',300,510,frente('',brazo('-44,38 -74,80 -66,116 -38,140',cierra=True,giro=-10)+g('bol',poner('bol-varillas',4,118,.74))+brazo('44,38 78,64 78,92 50,92',cierra=True,esp=-1,giro=0),'abajo','sonrie',4,1))
po('abraza-coco',300,510,frente('',brazo('-44,38 -72,92 -58,136 -8,146',cierra=True,giro=-4)+brazo('44,38 74,86 62,120 18,124',cierra=True,esp=-1),'feliz','sonrie',-5,0,
   entre=g('coco',nube('-26,70 30,66 44,84 48,108 42,134 26,152 2,158 -22,152 -38,134 -42,108 -38,86',bulto=.56),g('coco-cabeza',at(8,66,6,cococara(-2),esc=.86)))))
po('telefono',300,510,frente(brazo(CADERA,cierra=True,mano_=None),g('telefono-movil',at(24,98,10,d('M-15-27H15C18-27 19-25 19-22V22C19 25 18 27 15 27H-15C-18 27-19 25-19 22V-22C-19-25-18-27-15-27Z','rl')+d('M-13-19H13V16H-13Z','b')+d('M0-2C-7-7-9-10-8-13C-7-16-2-16 0-13C2-16 7-16 8-13C9-10 7-7 0-2Z','r')+l('-7,6 7,6',stroke_width=1.5)+l('-7,11 3,11',stroke_width=1.5)))+brazo('44,38 80,86 72,128 42,118',cierra=True,esp=-1),'abajo','sonrie',5,2))
po('reyes',300,520,frente('',brazo('-44,38 -70,84 -62,120 -40,134',cierra=True,giro=10)+brazo('44,38 70,84 62,120 40,134',cierra=True,esp=-1,giro=-10),'feliz','rie',y=122,
   entre=g('dulce',d('M-92 142H92L84 152H-84Z','b'),poner('roscon',0,88,.78)),gorro=poner('corona-reyes',0,-100,.62)))
po('regalo',300,510,frente('',brazo('-44,38 -72,86 -64,122 -44,128',cierra=True,giro=6)+brazo('44,38 72,86 64,122 44,128',cierra=True,esp=-1,giro=-6),'feliz','rie',-3,entre=g('caja',poner('caja-tarta',0,106,.86))))
po('retrato',180,190,at(90,118,0,b('-10,2 -34,8 -56,24 -66,74 / 66,74 / 56,24 34,8 10,2'),l('-14,3 -8,15 2,19 10,15 14,3'),v('-27,44 27,44 / 29,74 / -29,74Z'),l('-27,44 -22,7'),l('27,44 22,7'),g('cabeza',at(0,0,3,cabezafrente('feliz','rie')))))
po('retrato-perfil',160,190,at(76,122,0,b('-9,0 -38,10 -50,34 -54,70 / 40,70 / 38,34 28,10 10,0'),v('-20,70 -16,36 24,36 28,70Z'),l('-16,36 -8,2'),l('24,36 12,2'),g('cabeza',at(0,0,0,cabeza('mira','sonrie')))))
po('perfil-entrega',380,520,
 g('pierna-atras',at(82,478,30,zueco),b('124,330 122,390 106,432 74,466 / 98,488 / 138,452 160,404 166,340')),
 g('brazo-atras',b('170,214 210,236 246,240 282,236 / 284,252 / 244,258 206,256 172,242'),at(282,244,-4,mano())),
 g('pierna-delante',at(206,488,0,zueco),b('132,334 158,374 176,420 186,480 / 220,478 / 218,414 206,362 184,324')),
 g('cuerpo',at(144,320,4,torso())),g('cabeza',at(156,204,4,cabeza('feliz','rie'))),
 g('caja',poner('caja-tarta',318,196,.78)),
 g('brazo-delante',b('130,216 138,250 162,276 210,280 274,268 / 270,250 / 212,262 178,256 166,240 162,214 150,202 134,204 130,216')+l('258,272 254,253'),at(272,259,-6,mano())))
po('perfil-manga',380,520,
 g('pierna-atras',at(82,478,30,zueco),b('124,330 122,390 106,432 74,466 / 98,488 / 138,452 160,404 166,340')),
 g('pierna-delante',at(206,488,0,zueco),b('132,334 158,374 176,420 186,480 / 220,478 / 218,414 206,362 184,324')),
 g('brazo-atras',b('170,214 208,222 240,212 268,196 / 276,212 / 246,232 206,244 172,240'),at(270,203,-10,mano())),
 g('cuerpo',at(144,320,4,torso())),g('cabeza',at(156,204,14,cabeza('abajo','sonrie'))),
 g('manga',poner('manga',294,262,.82,8)),
 g('dulce',poner('soporte-tarta',286,412,.9),poner('nata',286,361,.62)),
 g('brazo-delante',b('130,216 138,250 162,276 208,276 264,258 / 258,241 / 208,256 178,254 166,240 162,214 150,202 134,204 130,216')+l('248,263 243,246'),at(262,249,-16,mano())))
po('paseo',470,520,
 g('pierna-atras',at(82,478,30,zueco),b('124,330 122,390 106,432 74,466 / 98,488 / 138,452 160,404 166,340')),
 g('pierna-delante',at(206,488,0,zueco),b('132,334 158,374 176,420 186,480 / 220,478 / 218,414 206,362 184,324')),
 g('cuerpo',at(144,320,4,torso())),g('cabeza',at(156,204,2,cabeza('feliz','sonrie','viento'))),
 g('correa',l('246,272 300,330 352,372 388,402',stroke='#B5202E',stroke_width=3)),
 g('bolsa',poner('bolsa',96,350,.62,4)),
 g('brazo-delante',b('130,216 138,250 164,274 236,280 / 238,262 / 180,254 166,240 162,214 150,202 134,204 130,216')+l('222,281 224,262'),at(238,271,4,manita())),
 g('brazo-atras',b('120,222 102,250 92,278 90,296 / 106,298 / 110,280 122,258 136,240'),at(98,297,88,manita())),
 g('coco',at(356,492,0,cocoperfil('paseo','lengua')),l('392,412 404,418 414,412',stroke='#B5202E',stroke_width=5)))
po('perfil-horno',420,520,
 g('pierna-atras',at(82,478,30,zueco),b('124,330 122,390 106,432 74,466 / 98,488 / 138,452 160,404 166,340')),
 g('pierna-delante',at(206,488,0,zueco),b('132,334 158,374 176,420 186,480 / 220,478 / 218,414 206,362 184,324')),
 g('brazo-atras',b('170,214 210,232 246,234 276,228 / 280,246 / 244,254 206,254 172,240')),
 g('cuerpo',at(144,320,4,torso())),g('cabeza',at(156,204,8,cabeza('feliz','sonrie'))),
 g('dulce',poner('bandeja',332,262,.9),poner('corona-almudena',332,206,.74)),
 g('brazo-delante',b('130,216 138,250 162,276 210,278 262,266 / 258,248 / 212,258 178,254 166,240 162,214 150,202 134,204 130,216'),at(262,256,-6,d('M-8-13C4-16 20-16 30-10C38-5 38 9 28 12C16 15 4 14-8 12Z','v')+d('M-12-15H-2V14H-12Z','b'))),
 g('humo',l('300,140 308,128 300,116 308,104'),l('332,134 340,122 332,110 340,98'),l('364,140 372,128 364,116 372,104')))
# --- Coco
K=dict(cat='coco')
po('sentado',170,160,at(82,152,0,cocosentado('normal','punto',-6)),**K)
po('sentado-lengua',170,160,at(82,152,0,cocosentado('lengua','arriba',-18)),**K)
po('corre',260,180,at(110,170,0,cocoperfil('corre','lengua')),**K)
po('salta',260,210,at(112,186,-16,cocoperfil('salta','abierta','feliz')),d('M70 200H170',stroke_width=1.6),**K)
po('paseo-coco',240,180,at(104,170,0,cocoperfil('paseo','normal','feliz')),**K)
po('husmea',260,160,at(110,150,0,cocoperfil('pie','normal','feliz',cab=(66,-52,26))),l('136,110 146,104 156,108',stroke_width=1.6),**K)
po('con-fresa',260,180,at(110,170,0,cocoperfil('corre','nada','feliz',extra=f'<g transform="translate(44 18) rotate(14) scale(.38) translate(-50 -38)" stroke-width="5">{FR}{HJ}</g>')),**K)
po('con-globo',240,330,l('128,222 142,190 132,156 146,128 147,108'),at(150,64,6,f'<g transform="translate(-43 -56)">{d("M43 6C66 6 78 26 78 46C78 70 58 86 43 90C28 86 8 70 8 46C8 26 20 6 43 6Z","rl")+d("M43 90L36 100H50Z","rl")+bl("22,46 24,32 33,22")}</g>'),at(82,322,0,cocosentado('nada','arriba',-20)),**K)
po('con-gorro',170,210,at(82,202,0,cocosentado('lengua','feliz',-8,extra=poner('gorro-fiesta',-4,-58,.5,-6))),**K)
po('con-corona',170,200,at(82,192,0,cocosentado('normal','feliz',-8,extra=poner('corona-reyes',-2,-48,.44,-4))),**K)
po('duerme',246,136,nube('54,70 74,50 100,40 128,38 156,44 180,58 194,80 190,104 170,118 140,122 108,122 78,120 52,112 42,92',bulto=.56),l('96,66 101,71 107,68'),l('136,62 141,67 147,64'),l('150,92 168,80 182,92'),g('coco-cola',nube('182,98 196,88 214,90 224,102 218,116 202,122 186,118',bulto=.58)),g('coco-cabeza',at(66,96,10,cabezacoco('normal','dormido'))) ,g('zeta',l('118,26 130,26 118,40 130,40'),l('142,10 150,10 142,20 150,20')),**K)
def cara(oj,bo,extra=''):
    s=cococara(0,bo=='lengua')
    pu='<circle cx="-11" cy="-4" r="2.500" fill="currentColor"/><circle cx="11" cy="-4" r="2.500" fill="currentColor"/>'
    nu={'punto':pu,'feliz':l('-15,-3 -11,-7 -7,-3')+l('7,-3 11,-7 15,-3'),'dormido':l('-15,-5 -11,-2 -7,-5')+l('7,-5 11,-2 15,-5'),'guino':'<circle cx="-11" cy="-4" r="2.500" fill="currentColor"/>'+l('7,-4 15,-4'),'amor':''.join(f'<path d="M{x} 1C{x-7} -4 {x-6} -10 {x-3} -9.500C{x-1} -9.500 {x} -7.500 {x} -7C{x} -7.500 {x+1} -9.500 {x+3} -9.500C{x+6} -10 {x+7} -4 {x} 1Z" fill="#B5202E" stroke="none"/>' for x in(-11,11))}[oj]
    return s.replace(pu,nu)+extra
for q in('punto','feliz','dormido','guino','amor'):po('cara-'+q,110,100,g('coco-cabeza',at(55,54,0,cara(q,'lengua' if q in('punto','feliz','amor') else ''))),**K)
po('asoma',200,182,PO['cara-punto'][2] if 0 else g('patas',at(52,142,8,nube('-14,0 14,0 16,18 12,32 0,36 -12,32 -16,18',bulto=.56)+l('-5,22 -5,33')+l('5,22 5,33')),at(148,142,-8,nube('-14,0 14,0 16,18 12,32 0,36 -12,32 -16,18',bulto=.56)+l('-5,22 -5,33')+l('5,22 5,33'))),g('coco-cabeza',at(100,86,4,cara('feliz','lengua'),esc=1.4)),**K) 
po('huella',80,80,d('M40 40C52 40 62 54 58 64C54 72 46 66 40 66C34 66 26 72 22 64C18 54 28 40 40 40Z','n'),o(16,38,7,'n',9),o(31,22,7,'n',10),o(49,22,7,'n',10),o(64,38,7,'n',9),**K)
po('hueso',110,60,at(55,30,-12,nube('-28,-7 -28,-7 28,-7 30,-20 44,-16 42,0 44,16 30,20 28,7 -28,7 -30,20 -44,16 -42,0 -44,-16 -30,-20','b',bulto=.9) if 0 else d('M-26-7H26C24-18 40-22 44-12C52-8 52 8 44 12C40 22 24 18 26 7H-26C-24 18-40 22-44 12C-52 8-52-8-44-12C-40-22-24-18-26-7Z','b')),**K)
# --- los dos
po('los-dos',430,510,frente(brazo(CADERA,cierra=True,mano_=None),brazo('44,38 74,52 92,20 96,-26',cierra=True,giro=-4),'feliz','rie'),g('coco',espejo(660,at(320,498,0,cocosentado('lengua','arriba',-10)))),cat='juntos')
po('premio',470,510,frente(brazo(CADERA,cierra=True,mano_=None),brazo('44,38 66,90 90,128 120,152',cierra=True,giro=-10),'abajo','rie',6,3),g('fresa',poner('fresa',302,290,.34,40)),g('coco',espejo(760,at(368,498,0,cocosentado('lengua','arriba',-24)))),cat='juntos')
if __name__=='__main__':
    x=''
    for n_,(W,H,s,c) in PO.items():
        k=.62 if c!='coco' else .8
        x+=f'<div>{svg(W,H,n_,s).replace("<svg ",f"<svg width={W*k:.0f} ",1)}<br><small>{n_}</small></div>'
    open('/tmp/w/p.html','w').write(f'<body style="margin:10px;background:#F6C3C4;display:flex;flex-wrap:wrap;align-items:end;gap:10px;text-align:center;font:12px sans-serif">{x}')
