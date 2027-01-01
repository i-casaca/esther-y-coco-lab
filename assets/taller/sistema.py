"""Formas, patrones, marcos, separadores, sellos, pictogramas y tramas"""
from objetos import *
from poses import PO
from letra import texto,curva
import random
FO={};PA={};MA={};SE={};SL={};PI={};TR={}
pol=lambda cx,cy,r,a:(cx+r*math.cos(math.radians(a)),cy+r*math.sin(math.radians(a)))
def onda(cx,cy,r,k,bulto=.56):
    p=[pol(cx,cy,r,i*360/k-90) for i in range(k)];s='M%.1f %.1f'%p[0]
    for a,e in zip(p,p[1:]+p[:1]):R=math.dist(a,e)*bulto;s+='A%.1f %.1f 0 0 1 %.1f %.1f'%(R,R,*e)
    return s+'Z'
def puntas(cx,cy,r1,r2,k,red=0):
    return 'M'+'L'.join('%.1f %.1f'%pol(cx,cy,r1 if i%2==0 else r2,i*180/k-90) for i in range(2*k))+'Z'
def blob(pts):return P('O'+' '.join('%.0f,%.0f'%q for q in pts),k=.5*3/ (3) )
def blobr(seed,n_=8,r=260,am=.16):
    R=random.Random(seed);return P('O'+' '.join('%.0f,%.0f'%pol(300,300,r*(1-am*R.random()*1.6),i*360/n_+R.uniform(-9,9)) for i in range(n_)),k=.56)
# ---- FORMAS 600x600. Silueta + tres acabados: plana, desfase (relleno y linea movida) y vichy
SIL={
 'nube':onda(300,300,258,16),'nube-grande':onda(300,300,240,9,.58),'galleta':onda(300,300,266,28,.54),
 'sol':puntas(300,300,290,236,20),'estallido':puntas(300,300,294,190,14),'estrella-suave':P('O'+' '.join('%.0f,%.0f'%pol(300,300,288 if i%2==0 else 214,i*18-90) for i in range(20)),k=.62),
 'flor':onda(300,300,206,6,.51),'margarita':onda(300,300,234,12,.505),'trebol':onda(300,300,196,4,.505),
 'disco':'M300 20A280 280 0 0 1 300 580A280 280 0 0 1 300 20Z','ovalo':'M300 90A285 210 0 0 1 300 510A285 210 0 0 1 300 90Z',
 'corazon':'M300 560C130 440 20 330 34 190C48 60 230 30 300 160C370 30 552 60 566 190C580 330 470 440 300 560Z',
 'mancha-1':blobr(3),'mancha-2':blobr(11,7),'mancha-3':blobr(29,9,264,.2),
 'puerta':'M70 580V260C70 120 170 24 300 24C430 24 530 120 530 260V580Z','mantel':'M40 60H560V500'+''.join('A32.5 34 0 0 1 %d 500'%(560-65*(i+1)) for i in range(8))+'Z',
 'rombo':P('300,14 586,300 300,586 14,300Z',k=.1) if 0 else 'M279 32Q300 11 321 32L568 279Q589 300 568 321L321 568Q300 589 279 568L32 321Q11 300 32 279Z',
 'gota':'M300 16C420 180 540 280 540 390C540 510 430 584 300 584C170 584 60 510 60 390C60 280 180 180 300 16Z','media-luna':'M20 420A280 280 0 0 1 580 420Z',
 'roscon':'M300 70C470 70 580 160 580 300C580 440 470 530 300 530C130 530 20 440 20 300C20 160 130 70 300 70ZM300 220C240 220 190 250 190 300C190 350 240 380 300 380C360 380 410 350 410 300C410 250 360 220 300 220Z'}
VC=lambda id_,t,a=0:f'<pattern id="{id_}" width="{t}" height="{t}" patternUnits="userSpaceOnUse" patternTransform="rotate({a})"><path d="M0 0h{t/2:g}v{t}H0zM0 0h{t}v{t/2:g}H0z" fill="currentColor" fill-opacity=".45"/><path d="M0 0h{t/2:g}v{t/2:g}H0z" fill="currentColor"/></pattern>'
def doc(W,H,c,x,defs='',sw=3,extra=''):
    return limpia(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" fill="none" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" color="{c}"{extra}>{"<defs>"+defs+"</defs>" if defs else ""}{x}</svg>')
er=' fill-rule="evenodd"'
for k,q in SIL.items():
    FO[k+'-plana']=doc(600,600,'#E7A1A3',f'<path d="{q}" fill="currentColor"{er}/>')
    FO[k+'-desfase']=doc(600,600,'#E7A1A3',f'<path d="{q}" fill="currentColor"{er}/><path d="{q}" transform="translate(300 300) rotate(3) scale(1.01) translate(-288 -290)" stroke="#3A0F16"/>',extra=' overflow="visible"')
    FO[k+'-vichy']=doc(600,600,'#E7A1A3',f'<path d="{q}" fill="#fff"{er}/><path d="{q}" fill="url(#f-{k})" stroke="#3A0F16"{er}/>',VC('f-'+k,60,12))
arc=lambda r,w,o_=1:f'<path d="M{300-r} 460V300A{r} {r} 0 0 1 {300+r} 300V460" stroke="currentColor" stroke-width="{w}" stroke-opacity="{o_}" stroke-linecap="butt"/>'
FO['arcos']=doc(600,600,'#E7A1A3',arc(262,34)+arc(206,34,.7)+arc(150,34,.45)+arc(94,34,.28))
FO['rayos']=doc(600,600,'#E7A1A3',''.join('<path d="M300 300L%.1f %.1fL%.1f %.1fZ" fill="currentColor"/>'%(*pol(300,300,298,i*20-4.5),*pol(300,300,298,i*20+4.5)) for i in range(18)))
FO['rayos-sueltos']=doc(600,600,'#E7A1A3',''.join('<path d="M%.1f %.1fL%.1f %.1f" stroke="currentColor" stroke-width="12"/>'%(*pol(300,300,232 if i%2 else 220,i*12),*pol(300,300,268 if i%2 else 290,i*12)) for i in range(30)))
FO['puntos']=doc(600,600,'#E7A1A3',''.join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{11*(1.12-math.dist((x,y),(300,300))/330):.1f}" fill="currentColor"/>' for j in range(20) for i in range(20) for x,y in[(15+i*30+(15 if j%2 else 0),15+j*30)] if math.dist((x,y),(300,300))<285))
FO['anillos']=doc(600,600,'#E7A1A3',''.join(f'<circle cx="300" cy="300" r="{r}" stroke="currentColor" stroke-width="16"/>' for r in(286,238,190)))
FO['disco-rayado']=doc(600,600,'#E7A1A3','<g clip-path="url(#drc)">'+''.join(f'<path d="M0 {y}H600" stroke="currentColor" stroke-width="17"/>' for y in range(24,600,34))+'</g>','<clipPath id="drc"><circle cx="300" cy="300" r="282"/></clipPath>')
FO['confeti']=doc(600,600,'#E7A1A3',''.join((lambda x,y,a,t:f'<g transform="translate({x:.0f} {y:.0f}) rotate({a})">'+['<path d="M-16-6H16V6H-16Z" fill="currentColor"/>','<circle r="9" fill="currentColor"/>','<path d="M-22 0q11-16 22 0t22 0" stroke="currentColor" stroke-width="5"/>','<path d="M-11 9L0-11 11 9Z" fill="currentColor"/>'][t]+'</g>')(*pol(300,300,[236,276,200][i%3],i*13.3),(i*47)%180,i%4) for i in range(27)))
FO['vapor']=doc(600,600,'#E7A1A3',''.join(f'<path d="M{x} 560C{x-60} 440 {x+60} 380 {x} 260S{x+40} 120 {x} 40" stroke="currentColor" stroke-width="26"/>' for x in(150,300,450)))
FO['piping']=doc(600,600,'#E7A1A3','<path d="'+onda(300,300,240,18,.62)+'" stroke="currentColor" stroke-width="30"/>')
FO['pincelada']=doc(600,600,'#E7A1A3','<path d="M40 190C200 120 420 110 560 160C470 190 230 210 60 290C260 220 480 220 570 260C430 300 220 330 90 400C270 350 440 350 540 390C430 420 320 440 210 480" stroke="currentColor" stroke-width="62"/>')
FO['peana']=doc(600,600,'#E7A1A3','<ellipse cx="300" cy="470" rx="280" ry="74" fill="currentColor"/><path d="M20 470V512C20 553 145 586 300 586S580 553 580 512V470C580 511 455 544 300 544S20 511 20 470Z" fill="currentColor"/><path d="M20 470V512C20 553 145 586 300 586S580 553 580 512V470C580 511 455 544 300 544S20 511 20 470Z" fill="#3A0F16" fill-opacity=".14"/>')
FO['sombra']=doc(600,140,'#76363B','<ellipse cx="300" cy="70" rx="290" ry="62" fill="url(#smb)"/>','<radialGradient id="smb"><stop offset="0" stop-color="currentColor" stop-opacity=".42"/><stop offset=".55" stop-color="currentColor" stop-opacity=".2"/><stop offset="1" stop-color="currentColor" stop-opacity="0"/></radialGradient>')
# ---- PATRONES: baldosa que se repite sin corte
def chispa(src,T,items,fondo='none',c='#3A0F16'):pass
def pat(n_,W,H,x,c='#B5202E',f=None,defs='',sw=2.1):PA[n_]=doc(W,H,c,(f'<path d="M0 0H{W}V{H}H0Z" fill="{f}"/>' if f else '')+x,defs,sw,f' width="{W}" height="{H}"')
vi=lambda t:f'<path d="M0 0h{t/2:g}v{t}H0zM0 0h{t}v{t/2:g}H0z" fill="currentColor" fill-opacity=".42"/><path d="M0 0h{t/2:g}v{t/2:g}H0z" fill="currentColor"/>'
pat('vichy-s',16,16,vi(16),f='#fff');pat('vichy-m',40,40,vi(40),f='#fff');pat('vichy-l',96,96,vi(96),f='#fff')
pat('vichy-suave',40,40,vi(40),c='#F6C3C4',f='#fff');pat('vichy-crema',40,40,vi(40),c='#E8BE5B',f='#fff');pat('vichy-lima',40,40,vi(40),c='#B0C888',f='#fff');pat('vichy-cacao',40,40,vi(40),c='#4A2418',f='#FFF1EC')
pat('mantel-hilo',48,48,'<path d="M0 12H48M0 18H48M12 0V48M18 0V48" stroke="currentColor" stroke-width="1.6"/><path d="M12 12h6v6h-6z" fill="currentColor"/>',f='#fff')
pat('rayas',40,40,'<path d="M0 0H20V40H0Z" fill="currentColor"/>',f='#fff');pat('rayas-finas',16,16,'<path d="M8 0V16" stroke="currentColor" stroke-width="1.6"/>',f='#fff');pat('toldo',60,60,'<path d="M0 0H30V60H0Z" fill="currentColor"/><path d="M30 0H60V60H30Z" fill="#FFF8F4"/>')
pat('lunares',40,40,'<circle cx="10" cy="10" r="5" fill="currentColor"/><circle cx="30" cy="30" r="5" fill="currentColor"/>',f='#fff');pat('lunares-finos',20,20,'<circle cx="5" cy="5" r="1.7" fill="currentColor"/><circle cx="15" cy="15" r="1.7" fill="currentColor"/>',f='#fff')
pat('ondas',60,60,''.join(f'<path d="M{x} {y}A15 15 0 0 0 {x+30} {y}" fill="{fl}" stroke="currentColor"/>' for y in(60,45,30,15,0,-15) for x in((0,30) if (y//15)%2==0 else (-15,15,45)) for fl in['#fff']),c='#CF4B50',f='#fff')
pat('rejilla-hojaldre',64,64,'<path d="M-4 60L60-4M4 68L68 4M-4 4L60 68M4-4L68 60" stroke="#3A0F16" stroke-width="2"/><path d="M0 64L64 0M0 0L64 64" stroke="#F9DC9C" stroke-width="9" stroke-linecap="butt"/><path d="M28 36L36 28" stroke="#3A0F16" stroke-width="0"/>',f='#E8BE5B')
pat('espiga',40,40,'<path d="M-4 31L20 7 44 31M-4 51L20 27 44 51M-4 11L20 -13 44 11" stroke="currentColor" stroke-width="3" stroke-linecap="butt" stroke-linejoin="miter"/>',f='#fff')
def sem(n_,T,lis,f,c='#3A0F16'):
    """lis: (objeto,x,y,escala,giro). Lo que toca el borde se repite al otro lado"""
    x='';df=''
    for q,px,py,e,r_ in lis:
        W,H,s=(OB[q][:3] if q in OB else PO[q][:3]);R=math.hypot(W,H)*e/2
        for dx in(-T,0,T):
            for dy in(-T,0,T):
                X,Y=px+dx,py+dy
                if -R<X<T+R and -R<Y<T+R:x+=f'<g transform="translate({X} {Y}) rotate({r_}) scale({e}) translate({-W/2} {-H/2})" stroke="currentColor" stroke-width="{1.9/e:.2f}">{s}</g>'
    if '#VICHY' in x:
        x=x.replace('#VICHY','#vp-'+n_);df=f'<pattern id="vp-{n_}" width="13" height="13" patternUnits="userSpaceOnUse" patternTransform="rotate(12)"><path fill="#fff" d="M0 0h13v13H0z"/><path d="M0 0h6.5v13H0zM0 0h13v6.5H0z" fill="#B5202E" fill-opacity=".42"/><path d="M0 0h6.5v6.5H0z" fill="#B5202E"/></pattern>'
    pat(n_,T,T,x,c=c,f=f,defs=df)
sem('fresas',160,[('fresa',40,44,.5,-14),('fresa-cortada',120,38,.5,18),('fresa-cortada',40,122,.5,-20),('fresa',120,120,.5,16)],'#F6C3C4')
sem('fresas-sueltas',120,[('fresa',30,32,.4,-12),('fresa',90,92,.4,14)],'#fff')
sem('citricos',180,[('lima-rodaja',45,48,.62,0),('limon-rodaja',135,44,.62,14),('limon',45,136,.56,10),('lima-rodaja',135,138,.62,20)],'#E8F1DB')
sem('almendras',140,[('almendra',34,36,.46,24),('almendra-laminada',104,32,.56,-10),('almendra-laminada',36,106,.56,40),('almendra',106,104,.46,-30)],'#FEF2D9')
sem('frambuesas',140,[('frambuesa',36,38,.46,-10),('arandano',104,36,.5,0),('arandano',36,106,.5,20),('frambuesa',106,106,.46,14)],'#EADEEB')
sem('huellas',120,[('huella',32,34,.5,-16),('huella',92,90,.5,18)],'#FBE0DA',c='#E98D88')
sem('cocos',190,[('cara-feliz',48,50,.68,-8),('cara-punto',142,46,.68,8),('cara-guino',48,144,.68,6),('cara-amor',142,142,.68,-6)],'#F6C3C4')
sem('utensilios',260,[('varillas',44,60,.62,-20),('rodillo',150,40,.5,0),('bol-vichy',210,116,.5,0),('cuchara-madera',110,130,.56,24),('guante',44,186,.56,-10),('batidora',146,210,.46,0),('espatula',226,206,.56,16)],'#FBE0DA')
sem('despensa',260,[('harina',46,54,.56,-6),('huevo',116,44,.54,12),('leche',186,58,.56,6),('mantequilla',66,146,.52,0),('chocolate',150,140,.52,10),('canela',222,140,.5,-20),('nata',60,222,.54,0),('vainilla',140,224,.5,0),('avellana',214,216,.5,0)],'#FEF2D9')
sem('dulces',300,[('roscon',70,56,.5,-6),('tarta-fresas',210,62,.5,0),('tartaleta',148,146,.48,6),('tarta-lima',52,186,.44,0),('porcion',244,176,.52,0),('corona-almudena',112,246,.5,0),('tarta-bombones',232,258,.46,0)],'#F9DFDF')
sem('reyes',240,[('roscon',66,56,.48,-8),('corona-reyes',176,48,.48,10),('figurita-rey',48,156,.52,0),('haba',118,132,.52,0),('regalo',186,148,.46,0),('fruta-escarchada',114,210,.6,0),('estrella',214,216,.34,0),('estrella',16,222,.28,12)],'#FDC89B')
sem('cumple',240,[('globo',40,70,.52,-8),('vela',112,46,.58,8),('porcion',188,56,.48,0),('gorro-fiesta',60,182,.5,-10),('regalo',138,150,.48,0),('confeti',206,160,.44,0),('estrella',200,220,.28,0),('corazon',112,222,.26,0)],'#BAE7D2')
sem('corazones',80,[('corazon',20,22,.24,-10),('corazon',60,62,.24,10)],'#FDEEEB')
sem('bombones',130,[('bombon',34,34,.5,0),('avellana',98,32,.48,14),('avellana',32,98,.48,-12),('bombon',98,98,.5,0)],'#EBDCC9')
sem('confeti',160,[('confeti',80,60,1,0),('confeti',0,140,1,0)],'#fff')
R=random.Random(5)
pat('grajeas',120,120,''.join(f'<path transform="translate({x} {y}) rotate({R.randint(0,180)})" d="M-6 0H6" stroke="{["#B5202E","#E8BE5B","#B0C888","#C6A7CA","#F1A661","#8ED0B3"][i%6]}" stroke-width="6"/>' for i,(x,y) in enumerate([(14,16),(44,26),(76,12),(104,30),(26,56),(60,58),(94,64),(12,92),(44,92),(76,100),(106,98)])),f='#fff')
pat('nubes',120,80,''.join(f'<path transform="translate({x} {y})" d="M-20 10A9 9 0 0 1-22-4A11 11 0 0 1-6-12A12 12 0 0 1 14-9A10 10 0 0 1 21 8A9 9 0 0 1 10 12A12 12 0 0 1-8 13A9 9 0 0 1-20 10Z" fill="#fff"/>' for x,y in((32,24),(92,62))),f='#F6C3C4')
# ---- MARCOS 480x360
def ondarect(x,y,W,H,r,fuera=True):
    nx,ny=round(W/(2*r)),round(H/(2*r));a,b_=W/nx,H/ny;s=f'M{x} {y}';f=1 if fuera else 0;k=.54
    for i in range(nx):s+=f'a{a*k:.1f} {a*k:.1f} 0 0 {f} {a:.2f} 0'
    for i in range(ny):s+=f'a{b_*k:.1f} {b_*k:.1f} 0 0 {f} 0 {b_:.2f}'
    for i in range(nx):s+=f'a{a*k:.1f} {a*k:.1f} 0 0 {f} {-a:.2f} 0'
    for i in range(ny):s+=f'a{b_*k:.1f} {b_*k:.1f} 0 0 {f} 0 {-b_:.2f}'
    return s+'Z'
T_='stroke="#3A0F16"';mar=lambda n_,x,defs='',c='#B5202E',W=480,H=360:MA.__setitem__(n_,doc(W,H,c,x,defs,2.2))
mar('ondas',f'<path d="{ondarect(24,24,432,312,18)}" fill="#fff" {T_}/>')
mar('ondas-doble',f'<path d="{ondarect(24,24,432,312,18)}" fill="currentColor"/><path d="M44 44H436V316H44Z" fill="#fff" {T_}/>')
mar('vichy',f'<path d="{ondarect(24,24,432,312,18)}" fill="#fff"/><path d="{ondarect(24,24,432,312,18)}" fill="url(#mv)" {T_}/><path d="M56 56H424V304H56Z" fill="#fff" {T_}/>',VC('mv',24))
mar('mantel','<path d="M12 12H468V348H12Z" fill="#fff"/><path d="M12 12H468V348H12Z" fill="url(#mm)"/>'+f'<path d="{ondarect(60,60,360,240,15)}" fill="#fff" {T_}/>',VC('mm',40))
mar('linea-doble',f'<path d="M14 14H466V346H14Z" {T_}/><path d="M24 24H456V336H24Z" stroke="currentColor"/>')
mar('esquinas-rizo',f'<path d="M80 20H400M80 340H400M20 80V280M460 80V280" {T_}/>'+''.join(f'<g transform="translate({x} {y}) scale({a} {b_})"><path d="M0 60C0 20 20 0 60 0C34 0 22 12 26 26C30 38 46 34 42 22C40 16 32 18 34 24" stroke="currentColor" stroke-width="3"/></g>' for x,y,a,b_ in((20,20,1,1),(460,20,-1,1),(20,340,1,-1),(460,340,-1,-1))))
mar('esquinas-dentro',f'<path d="M56 16H424C424 38 442 56 464 56V304C442 304 424 322 424 344H56C56 322 38 304 16 304V56C38 56 56 38 56 16Z" fill="#fff" {T_}/><path d="M66 27H414C418 46 434 62 453 66V294C434 298 418 314 414 333H66C62 314 46 298 27 294V66C46 62 62 46 66 27Z" stroke="currentColor" stroke-width="1.6"/>')
mar('circulo-ondas',f'<path d="{onda(180,180,164,26)}" fill="#fff" {T_}/><circle cx="180" cy="180" r="142" stroke="currentColor"/>',W=360)
mar('blonda',f'<path d="{onda(180,180,166,24)}" fill="#fff" {T_}/>'+''.join('<circle cx="%.1f" cy="%.1f" r="5.500" fill="currentColor"/>'%pol(180,180,160,i*15-82.5) for i in range(24))+''.join('<path transform="translate(%.1f %.1f) rotate(%.1f)" d="M0-9C7-5 7 5 0 9C-7 5-7-5 0-9Z" stroke="currentColor" stroke-width="1.6"/>'%(*pol(180,180,138,i*15-90),i*15) for i in range(24))+'<circle cx="180" cy="180" r="120" stroke="currentColor" stroke-dasharray="1 7"/>',W=360)
mar('bocadillo',f'<path d="M50 20H430C452 20 466 34 466 56V236C466 258 452 272 430 272H190L120 336L132 272H50C28 272 14 258 14 236V56C14 34 28 20 50 20Z" fill="#fff" {T_}/>')
bn=nube('120,64 168,44 224,36 284,38 340,48 392,70 430,110 440,160 424,208 380,242 320,258 256,264 192,262 130,250 76,224 44,182 40,134 66,92','b',bulto=.56)
mar('bocadillo-nube',bn.replace('<path',f'<path {T_}')+f'<circle cx="112" cy="288" r="16" fill="#fff" {T_}/><circle cx="82" cy="322" r="9" fill="#fff" {T_}/>')
mar('cinta',f'<path d="M6 62L60 50V118L6 130L26 94Z" fill="#7A111D" {T_}/><path d="M474 62L420 50V118L474 130L454 94Z" fill="#7A111D" {T_}/><path d="M42 26C170 6 310 6 438 26V98C310 78 170 78 42 98Z" fill="currentColor" {T_}/><path d="M42 98L60 118V96M438 98L420 118V96" fill="#3A0F16" {T_}/><path d="M52 35C176 16 304 16 428 35M52 88C176 69 304 69 428 88" stroke="#fff" stroke-width="1.6" stroke-dasharray="5 6"/>',H=140)
mar('cinta-recta',f'<path d="M8 20H70V92H8L28 56Z" fill="#7A111D" {T_}/><path d="M472 20H410V92H472L452 56Z" fill="#7A111D" {T_}/><path d="M46 8H434V80H46Z" fill="currentColor" {T_}/><path d="M46 80L70 92V80M434 80L410 92V80" fill="#3A0F16" {T_}/>',H=104)
mar('cartela',f'<path d="M60 20H420C420 48 436 60 464 62V298C436 300 420 312 420 340H60C60 312 44 300 16 298V62C44 60 60 48 60 20Z" fill="currentColor" {T_}/><path d="M74 36H406C410 56 426 70 446 74V286C426 290 410 304 406 324H74C70 304 54 290 34 286V74C54 70 70 56 74 36Z" stroke="#fff" stroke-width="1.8"/>')
mar('foto',f'<path transform="rotate(-2 240 180)" d="M70 16H410V346H70Z" fill="#fff" {T_}/><path transform="rotate(-2 240 180)" d="M88 34H392V286H88Z" fill="#F6C3C4" {T_}/><path transform="translate(240 20) rotate(-6)" d="M-44-13H44V13H-44Z" fill="url(#mf)" {T_} stroke-width="1.4"/>','<pattern id="mf" width="10" height="10" patternUnits="userSpaceOnUse"><path fill="#fff" d="M0 0h10v10H0z"/><path d="M0 0h5v10H0zM0 0h10v5H0z" fill="currentColor" fill-opacity=".45"/></pattern>')
mar('sello-postal',f'<path d="{ondarect(24,24,432,312,12,False)}" fill="#fff" {T_}/><path d="M52 52H428V308H52Z" stroke="currentColor"/>')
mar('receta',f'<path d="M20 16H460V344H20Z" fill="#fff" {T_}/><path d="M20 76H460" stroke="currentColor" stroke-width="2.6"/><path d="M40 118H440M40 160H440M40 202H440M40 244H440M40 286H440" stroke="#F8CEC8"/><circle cx="240" cy="36" r="6" fill="#F6C3C4" {T_}/>')
# ---- SEPARADORES 600x40 y bordes 1200x60 (se repiten en horizontal)
sep=lambda n_,x,c='#B5202E',W=600,H=40,defs='',sw=2.2:SE.__setitem__(n_,doc(W,H,c,x,defs,sw))
sep('onda','<path d="M0 20'+'q12.500-18 25 0t25 0'*12+'" stroke="currentColor"/>')
sep('onda-doble','<path d="M0 14'+'q12.500-16 25 0t25 0'*12+'M0 26'+'q12.500-16 25 0t25 0'*12+'" stroke="currentColor"/>')
sep('piping','<path d="M4 28'+'c4-22 26-24 26-8c0 12-16 12-14 0c2-10 10-12 18-10'.replace('18-10','19 10')*0+''.join(f'M{x} 27C{x-4} 6 {x+26} 2 {x+25} 18C{x+24} 31 {x+8} 28 {x+13} 17' for x in range(14,590,24))+'" stroke="currentColor" stroke-width="2.600"/>')
sep('feston','<path d="M0 12H600M0 12'+'a12.500 13 0 0 0 25 0'*24+'" stroke="currentColor"/>'+''.join(f'<circle cx="{12.5+i*25}" cy="17" r="2" fill="currentColor"/>' for i in range(24)))
sep('vichy','<path d="M0 8H600V32H0Z" fill="#fff"/><path d="M0 8H600V32H0Z" fill="url(#sv)"/>',defs='<pattern id="sv" width="12" height="12" y="8" patternUnits="userSpaceOnUse"><path d="M0 0h6v12H0zM0 0h12v6H0z" fill="currentColor" fill-opacity=".45"/><path d="M0 0h6v6H0z" fill="currentColor"/></pattern>')
sep('puntos',''.join(f'<circle cx="{10+i*20}" cy="20" r="{3.4 if i%2 else 2}" fill="currentColor"/>' for i in range(30)))
sep('hilo','<path d="M0 20H600" stroke="#fff" stroke-width="6" stroke-linecap="butt"/><path d="'+''.join(f'M{x} 23L{x+8} 17' for x in range(0,600,12))+'" stroke="currentColor" stroke-width="3"/><path d="M0 17H600M0 23H600" stroke="#3A0F16" stroke-width="1"/>')
sep('puntada','<path d="M4 20H600" stroke="currentColor" stroke-width="2.600" stroke-dasharray="12 9"/>')
def centro(n_,q,e,rot=0):
    W,H,s=(OB[q][:3] if q in OB else PO[q][:3]);sep(n_,f'<path d="M0 20H252M348 20H600" stroke="#3A0F16" stroke-width="1.600"/><circle cx="258" cy="20" r="2.600" fill="currentColor"/><circle cx="342" cy="20" r="2.600" fill="currentColor"/><g stroke="#3A0F16" stroke-width="{1.7/e:.2f}" transform="translate(300 20) rotate({rot}) scale({e}) translate({-W/2} {-H/2})">{s.replace("currentColor","#3A0F16")}</g>')
centro('fresa','fresa',.34);centro('corazon','corazon',.34);centro('rodillo','rodillo',.36,8);centro('huella','huella',.44);centro('coco','cara-feliz',.38);centro('roscon','roscon',.25);centro('lazo','lazo',.42)
fila=lambda q,e,pa,rot=(0,):''.join((lambda W,H,s,i,x:f'<g stroke="#3A0F16" stroke-width="{1.6/e:.2f}" transform="translate({x} 20) rotate({rot[i%len(rot)]}) scale({e}) translate({-W/2} {-H/2})">{s.replace("currentColor","#3A0F16")}</g>')(*(OB[q[i%len(q)]][:3] if q[i%len(q)] in OB else PO[q[i%len(q)]][:3]),i,x) for i,x in enumerate(range(pa//2,600,pa)))
sep('fila-fresas',fila(['fresa'],.3,50,(-10,10)));sep('fila-almendras',fila(['almendra-laminada'],.4,50,(0,40,-30)));sep('fila-huellas',fila(['huella'],.34,40,(80,100)));sep('fila-fruta',fila(['fresa','lima-rodaja','frambuesa','kiwi-rodaja','limon-rodaja','guinda'],.33,50))
def borde(n_,x,c='#fff',H=60,defs=''):SE['borde-'+n_]=doc(1200,H,c,x,defs,2.2,' preserveAspectRatio="none"')
borde('ondas','<path d="M0 0H1200V30'+'a30 28 0 0 1-60 0'*20+'Z" fill="currentColor"/>')
borde('ondas-linea','<path d="M0 0H1200V30'+'a30 28 0 0 1-60 0'*20+'Z" fill="currentColor"/><path d="M1200 30'+'a30 28 0 0 1-60 0'*20+'" stroke="#3A0F16"/>',H=62)
dr='M0 0H1200V14';X=1200;dd=[44,26,60,34,70,22,52,38,64,28,48,20,58,36,66,30,42,24,56,32]
for i,hh in enumerate(dd):
    w1=[34,26,30][i%3];dr+=f'V{hh}a{w1/2:g} {w1/2:g} 0 0 1-{w1} 0V20a{(60-w1)/2:g} {(60-w1)/2*.55:.1f} 0 0 0-{60-w1} 0'
borde('glaseado',f'<path d="{dr}V0Z" fill="currentColor"/>',H=90)
borde('nata',f'<path d="M0 0H1200V22'+''.join(f'a{r_*.56:.1f} {r_*.56:.1f} 0 0 1-{r_} 0' for r_ in[60,80,50,70,90,50,60,80,70,50,90,60,70,80,50,60,70,60])+'L0 0Z" fill="currentColor" stroke="#3A0F16"/>',H=62)
borde('mantel','<path d="M0 0H1200V40'+'a20 18 0 0 1-40 0'*30+'Z" fill="#fff"/><path d="M0 0H1200V40'+'a20 18 0 0 1-40 0'*30+'Z" fill="url(#bm)"/>',c='#B5202E',defs=VC('bm',40))
borde('toldo',''.join(f'<path d="M{x} 0H{x+60}V34A30 26 0 0 1 {x} 34Z" fill="{"#B5202E" if (x//60)%2==0 else "#FFF8F4"}"/>' for x in range(0,1200,60)),H=62)
borde('rasgado','<path d="M0 0H1200V26'+''.join('L%d %d'%(1200-i*16-R.randint(0,8),22+R.randint(0,18)) for i in range(1,75))+'L0 24Z" fill="currentColor"/>',H=44)
# ---- SELLOS 240x240. currentColor = tinta principal; --papel = blanco
def sello(n_,forma,x,W=240,H=240):
    for v,(c,pa) in {'rojo':('#B5202E','#fff'),'tinta':('#3A0F16','#fff'),'blanco':('#fff','#B5202E')}.items():
        SL[f'{n_}-{v}']=doc(W,H,c,f'<path d="{forma}" fill="currentColor"/>'+x(pa),sw=2)
def enpapel(q,x,y,e,pa,rot=0,f=2.1):
    """dibujo a una tinta sobre el sello"""
    W,H,s=(OB[q][:3] if q in OB else PO[q][:3])
    s=s.replace('currentColor',pa);s=_re.sub(r'stroke="(?!none)[^"]*"',f'stroke="{pa}"',s);s=_re.sub(r'fill="(?!none)[^"]*"','fill="none"',s)
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({e}) translate({-W/2} {-H/2})" stroke="{pa}" stroke-width="{f/e:.2f}">{s}</g>'
import re as _re
an=lambda pa,r,w=1.6:f'<circle cx="120" cy="120" r="{r}" stroke="{pa}" stroke-width="{w}"/>'
est=lambda pa,*q:''.join(f'<circle cx="{x}" cy="{y}" r="3" fill="{pa}"/>' for x,y in q)
sello('hecho-en-casa',onda(120,120,110,22),lambda p:an(p,100)+curva('Hecho en casa',120,120,78,25,fill=p)+curva('con las manos',120,120,91,17,90,esp=1.5,dentro=True,fill=p)+enpapel('rodillo',120,122,.56,p)+est(p,(33,128),(207,128)))
sello('recien-hecho',puntas(120,120,118,104,26),lambda p:an(p,96)+curva('Recién hecho',120,120,72,25,fill=p)+curva('del horno a ti',120,120,86,17,90,esp=1.5,dentro=True,fill=p)+enpapel('bollo',120,130,.58,p)+f'<path d="M104 98q5-7 0-13M120 96q5-7 0-13M136 98q5-7 0-13" stroke="{p}"/>')
sello('por-encargo',onda(120,120,110,16),lambda p:an(p,98)+curva('Por encargo',120,120,73,26,fill=p)+curva('uno a uno',120,120,88,18,90,esp=1.5,dentro=True,fill=p)+enpapel('sobre',120,120,.62,p))
sello('aprobado-por-coco','M120 6A114 114 0 0 1 120 234A114 114 0 0 1 120 6Z',lambda p:an(p,104)+an(p,62)+curva('Aprobado por Coco',120,120,76,21.5,fill=p)+curva('guau',120,120,91,20,90,dentro=True,esp=2,fill=p)+f'<g transform="translate(120 120)">{enpapel("huella",0,0,1,p).replace(chr(34)+"none"+chr(34),chr(34)+p+chr(34))}</g>'+est(p,(37,140),(203,140)))
sello('feliz-cumple',puntas(120,120,118,92,16),lambda p:texto('Feliz',120,104,40,fill=p)+texto('cumple',120,142,40,fill=p)+enpapel('vela',120,56,.4,p)+f'<path d="M84 160q9-9 18 0t18 0 18 0 18 0" stroke="{p}" stroke-width="2.4"/>')
sello('gracias',SIL['corazon'].replace('300','300') and 'M120 226C52 178 8 134 14 76C20 24 92 12 120 64C148 12 220 24 226 76C232 134 188 178 120 226Z',lambda p:texto('Gracias',120,122,43,fill=p)+texto('de corazón',120,148,17,'kiwi',fill=p))
sello('de-temporada',onda(120,120,98,8,.54),lambda p:an(p,92)+curva('De temporada',120,120,69,24,fill=p)+enpapel('fresa',120,128,.7,p)+curva('según la fruta',120,120,84,15.5,90,esp=1.4,dentro=True,fill=p))
sello('roscon-de-reyes',onda(120,120,110,22),lambda p:an(p,100)+curva('Roscón de Reyes',120,120,79,22.5,fill=p)+enpapel('roscon',120,128,.48,p)+enpapel('corona-reyes',120,82,.26,p)+curva('hecho en casa',120,120,92,14.5,90,esp=1.2,dentro=True,fill=p))
sello('esther-y-coco','M30 20H210C210 30 218 38 228 38V122C218 122 210 130 210 140H30C30 130 22 122 12 122V38C22 38 30 30 30 20Z',lambda p:f'<path d="M37 28H203C205 37 211 43 220 45V115C211 117 205 123 203 132H37C35 123 29 117 20 115V45C29 43 35 37 37 28Z" stroke="{p}" stroke-width="1.5"/>'+texto('Esther',120,72,36,fill=p)+texto('& Coco',120,106,36,fill=p)+texto('repostería de casa',120,123,11.5,'kiwi',fill=p),H=160)
sello('con-amor-etiqueta','M44 20H226V100H44L12 60Z',lambda p:f'<circle cx="40" cy="60" r="6" fill="{p}"/><path d="M52 28H218V92H52" stroke="{p}" stroke-width="1.5" stroke-dasharray="5 5"/>'+texto('Hecho para ti',136,67,21,fill=p),H=120)
sello('monograma',onda(120,120,108,14),lambda p:texto('E&C',120,146,74,fill=p))
sello('muy-rico',onda(120,120,100,10,.53),lambda p:texto('¡Qué',120,106,46,fill=p)+texto('rico!',120,152,54,fill=p))
sello('nuevo',puntas(120,120,118,98,12),lambda p:texto('Nuevo',120,135,46,fill=p))
sello('favorito',puntas(120,120,118,104,30),lambda p:texto('El favorito',120,112,31,fill=p)+texto('de Coco',120,146,31,fill=p)+enpapel('hueso',120,176,.44,p)+enpapel('corazon',120,64,.3,p))
# ---- PICTOGRAMAS 48x48, linea 2, para datos del dulce y pasos del encargo (los de interfaz estan en Main Library)
def pic(n_,x):PI[n_]=doc(48,48,'#3A0F16',x.replace('<p ','<path stroke="currentColor" '),sw=2)
def q_(*ds):return ''.join(f'<path d="{z}" stroke="currentColor"/>' for z in ds)
pic('raciones',q_('M24 7A17 17 0 1 0 41 24H24Z','M29 4A15 15 0 0 1 44 19H29Z','M24 24L12 36'))
pic('tamano',q_('M5 30C5 18 43 18 43 30S5 42 5 30Z','M18 30C18 27 30 27 30 30S18 33 18 30Z','M5 10H43M5 10l5-4M5 10l5 4M43 10l-5-4M43 10l-5 4'))
pic('peso',q_('M8 14C10 22 38 22 40 14Z','M12 24H36L41 43H7Z','M24 18.500V24','M17 38A8 8 0 0 1 31 38','M24 38L28 32'))
pic('relleno',q_('M6 20C6 8 42 8 42 20V23H6Z','M6 23C6 31 13 31 13 26C13 32 21 32 21 26C21 33 29 33 29 26C29 32 36 32 36 26C36 31 42 30 42 23','M6 33H42C42 41 38 42 34 42H14C10 42 6 41 6 33Z'))
pic('horno',q_('M7 6H41V42H7Z','M7 16H41','M13 22H35V36H13Z','M13 11H13.1M19 11H19.1M29 11H35','M18 31C18 26 30 26 30 31Z'))
pic('reposo',q_('M10 20H38C38 34 33 42 24 42S10 34 10 20Z','M8 20H40','M12 20C12 10 36 10 36 20','M21 4q3 3 0 6M27 4q3 3 0 6'))
pic('a-mano',q_('M14 24V10a3 3 0 0 1 6 0V21M20 20V7a3 3 0 0 1 6 0V20M26 20V9a3 3 0 0 1 6 0V22M32 22V14a3 3 0 0 1 6 0V29C38 38 32 43 25 43C17 43 14 38 7 29C5 25 9 22 12 25L16 29'))
pic('encargar',q_('M8 6H32L40 14V42H8Z','M32 6V14H40','M24 34C17 29 15 26 16 22C17 19 22 19 24 23C26 19 31 19 32 22C33 26 31 29 24 34Z'))
pic('hablar',q_('M8 8H40C42 8 43 9 43 11V31C43 33 42 34 40 34H22L12 42V34H8C6 34 5 33 5 31V11C5 9 6 8 8 8Z','M24 28C18 24 17 21 18 18C19 16 23 16 24 19C25 16 29 16 30 18C31 21 30 24 24 28Z'))
pic('fecha',q_('M7 10H41V42H7Z','M7 18H41','M15 5V13M33 5V13','M24 37C18 33 17 30 18 27C19 25 23 25 24 28C25 25 29 25 30 27C31 30 30 33 24 37Z'))
pic('recoger',q_('M10 17H38L41 43H7Z','M17 22V13C17 4 31 4 31 13V22','M17 32l5 5 10-10'))
pic('caja',q_('M6 19L13 7H35L42 19V42H6Z','M6 19H42','M24 7V19','M24 37C18 33 17 30 18 27C19 25 23 25 24 28C25 25 29 25 30 27C31 30 30 33 24 37Z'))
pic('en-casa',q_('M6 22L24 7L42 22','M10 19V42H38V19','M24 36C18 32 17 29 18 26C19 24 23 24 24 27C25 24 29 24 30 26C31 29 30 32 24 36Z'))
pic('recien-hecho',q_('M7 36C7 24 15 20 24 20S41 24 41 36C41 41 7 41 7 36Z','M16 14q4-4 0-9M24 14q4-4 0-9M32 14q4-4 0-9','M17 27L20 31M24 25V30M31 27L28 31'))
pic('fruta',q_('M24 43C13 36 7 27 9 19C11 13 19 13 24 17C29 13 37 13 39 19C41 27 35 36 24 43Z','M24 17C20 17 16 14 15 10C20 9 23 11 24 14C25 11 28 9 33 10C32 14 28 17 24 17ZM24 14V5','M17 25v1M24 24v1M31 25v1M20 32v1M28 32v1'))
pic('chocolate',q_('M10 5H38V43H10Z','M10 17.700H38M10 30.300H38M24 5V43'))
pic('fruto-seco',q_('M24 5C33 15 39 24 37 33C35 41 29 43 24 43S13 41 11 33C9 24 15 15 24 5Z','M24 14V36M17 24C15 30 17 34 19 37M31 24C33 30 31 34 29 37'))
pic('nata',q_('M9 36C3 34 4 27 10 26C10 20 17 19 18 21C17 14 24 13 24 5C32 9 33 15 30 20C37 18 40 23 38 26C44 27 45 34 39 36C36 43 12 43 9 36Z','M14 30C20 33 28 32 34 28'))
pic('roscon',q_('M4 24C4 14 13 8 24 8S44 14 44 24S35 40 24 40S4 34 4 24Z','M16 24C16 20 20 19 24 19S32 20 32 24S28 29 24 29S16 28 16 24Z','M10 18L14 20M22 12H27M36 17L33 20M35 32L32 29M20 35H25M10 30L13 28'))
pic('tarta',q_('M6 24H42V42H6Z','M6 31C6 36 13 36 13 31C13 36 20 36 20 31C20 36 28 36 28 31C28 36 35 36 35 31C35 36 42 36 42 31','M24 24V15','M24 12C20 9 22 6 24 4C26 6 28 9 24 12Z'))
pic('tartaleta',q_('M4 22C4 17 9 18 9 15C12 11 17 13 19 10C23 8 26 8 29 10C31 13 36 11 39 15C39 18 44 17 44 22Z','M6 22L12 39H36L42 22','M17 26L19 36M24 26V36M31 26L29 36'))
pic('corona',q_('M4 26C4 15 13 9 24 9S44 15 44 26','M4 26C4 31 10 31 11 28C12 33 19 33 20 29C21 34 28 34 29 29C30 33 37 33 37 28C38 31 44 31 44 26','M6 31C8 39 16 41 24 41S40 39 42 31','M14 18L18 20M24 15V19M34 18L30 20'))
pic('hojaldre',q_('M6 8H42V40H6Z','M11 13H37V35H11Z','M16 13V20M21 13V20M26 13V20M31 13V20M11 20H37M11 28H37','M16 31.500H16.1M21 31.500H21.1M26 31.500H26.1M31 31.500H31.1','M15 24a2 2 0 1 0 .1 0M24 24a2 2 0 1 0 .1 0M32 24a2 2 0 1 0 .1 0'))
pic('velas',q_('M10 22H16V43H10ZM21 18H27V43H21ZM32 22H38V43H32Z','M13 17C10 14 12 11 13 9C14 11 16 14 13 17ZM24 13C21 10 23 7 24 5C25 7 27 10 24 13ZM35 17C32 14 34 11 35 9C36 11 38 14 35 17Z'))
pic('reyes',q_('M8 38L5 14L16 24L24 9L32 24L43 14L40 38Z','M8 32H40','M24 9V8.900M5 14V13.900M43 14V13.900'))
pic('haba',q_('M10 16C15 5 34 4 41 15C47 26 41 42 29 42C23 42 25 35 19 33C10 33 5 26 10 16Z','M19 15C23 12 29 12 33 15'))
pic('coco',q_('M12 20C10 14 13 9 18 9C20 5 28 5 30 9C35 9 38 14 36 20','M12 16C5 16 3 34 9 35C13 35 14 27 14 22M36 16C43 16 45 34 39 35C35 35 34 27 34 22','M14 26C13 36 18 42 24 42S35 36 34 26','M19 23H19.100M29 23H29.100','M21 29H27L24 32ZM24 32V34C24 37 20 37 19 35M24 34C24 37 28 37 29 35'))
pic('huella',q_('M24 24C31 24 37 32 34 38C32 43 28 39 24 39S16 43 14 38C11 32 17 24 24 24Z','M10 18C13 18 14 26 11 27C7 27 6 18 10 18ZM38 18C35 18 34 26 37 27C41 27 42 18 38 18ZM18 8C22 8 22 18 19 18C14 18 14 8 18 8ZM30 8C26 8 26 18 29 18C34 18 34 8 30 8Z'))
pic('delantal',q_('M17 10H31L32 22C37 22 39 25 39 29L40 42C30 45 18 45 8 42L9 29C9 25 11 22 16 22Z','M17 10C16 2 32 2 31 10','M18 29H30V35C30 38 18 38 18 35Z'))
pic('varillas',q_('M24 30C12 22 14 5 24 5S36 22 24 30Z','M24 30C19 22 20 10 24 5C28 10 29 22 24 30Z','M22 30H26V43H22Z'))
pic('rodillo',q_('M13 27L27 13L35 21L21 35Z','M15.5 29.5L8.5 36.5a2.1 2.1 0 0 0 3 3L18.5 32.5M29.5 15.5L36.5 8.5a2.1 2.1 0 0 1 3 3L32.5 18.5'))
pic('frio',q_('M24 5V43M8 14L40 34M40 14L8 34','M19 8l5 5 5-5M19 40l5-5 5 5M8 20l7-2-1-7M40 28l-7 2 1 7M40 20l-7-2 1-7M8 28l7 2-1 7'))
pic('regalo',q_('M8 22H40V43H8Z','M5 14H43V22H5Z','M24 14V43M24 14C15 14 10 10 13 6C16 3 23 7 24 14C25 7 32 3 35 6C38 10 33 14 24 14Z'))
pic('compartir-mesa',q_('M5 20H43','M9 20L12 43M39 20L36 43','M5 20V26C5 30 11 30 11 26C11 30 17 30 17 26C17 30 24 30 24 26C24 30 31 30 31 26C31 30 37 30 37 26C37 30 43 30 43 26V20','M15 20C15 11 33 11 33 20M24 13V9'))
# ---- TRAMAS vectoriales
R=random.Random(21)
TR['migas']=doc(600,400,'#C98A45',''.join('<path transform="translate(%d %d) rotate(%d) scale(%.2f)" d="M-6-3C-3-8 5-7 7-2C8 4 1 7-4 5C-8 3-8 0-6-3Z" fill="%s"/>'%(R.gauss(300,120),R.gauss(200,70),R.randint(0,360),R.choice([.35,.5,.7,1,1.5]),R.choice(['currentColor','#E2C69F','#8A4B2F'])) for _ in range(150)))
TR['azucar-glas']=doc(600,400,'#fff',''.join('<circle cx="%d" cy="%d" r="%.1f" fill="currentColor" fill-opacity="%.2f"/>'%(R.gauss(300,125),R.gauss(200,75),R.choice([1,1,1.5,2,3,4.5]),R.uniform(.5,1)) for _ in range(420)))
TR['almendra-caida']=doc(600,400,'#F9DC9C',''.join('<path transform="translate(%d %d) rotate(%d) scale(%.2f)" d="M-15 2C-12-8 0-11 10-7C16-3 16 3 12 6C5 11-10 10-15 2Z" fill="currentColor" stroke="#3A0F16" stroke-width="1.500"/>'%(x,y,R.randint(0,360),R.choice([.7,1,1.3])) for x,y in[(50,60),(130,140),(190,50),(260,220),(330,90),(400,300),(470,150),(540,70),(90,300),(210,340),(340,350),(520,330),(560,210),(40,200),(430,40)]))
TR['medio-tono']=doc(600,400,'#B5202E',''.join(f'<circle cx="{8+i*16+(8 if j%2 else 0)}" cy="{8+j*14}" r="{max(0,7.4*(1-j/27)):.1f}" fill="currentColor"/>' for j in range(27) for i in range(38)))
TR['lineas-mano']=doc(600,400,'#E98D88',''.join(f'<path d="M0 {y}C150 {y+R.randint(-4,4)} 300 {y+R.randint(-4,4)} 600 {y}" stroke="currentColor" stroke-width="1.600"/>' for y in range(8,400,14)))
TR['salpicadura']=doc(600,400,'#B5202E','<path d="'+P('O300,110 360,130 420,110 440,160 500,190 440,220 450,280 380,270 330,320 290,270 220,300 210,240 140,220 200,180 180,120 250,140',k=.9)+'" fill="currentColor"/>'+''.join('<circle cx="%d" cy="%d" r="%d" fill="currentColor"/>'%z for z in((520,120,12),(548,160,6),(110,160,9),(90,260,14),(170,330,8),(480,330,11),(330,360,7),(300,60,8),(560,260,7))))
FAM={'forma':FO,'patron':PA,'marco':MA,'separador':SE,'sello':SL,'pictograma':PI,'trama':TR}
if __name__=='__main__':
    for f,d_ in FAM.items():
        w={'forma':120,'patron':200,'marco':220,'separador':440,'sello':150,'pictograma':90,'trama':260}[f];x=''
        for k,s in d_.items():
            if f=='patron':
                open(f'/tmp/w/_{k}.svg','w').write(s);x+=f'<div><div style="width:{w}px;height:{w}px;background:url(_{k}.svg)"></div>{k}</div>'
            else:
                if f=='sello' and not k.endswith('rojo'):continue
                x+=f'<div style="width:{w}px">{s.replace("<svg ","<svg width=100% ",1)}<br>{k}</div>'
        open(f'/tmp/w/s-{f}.html','w').write(f'<body style="margin:10px;background:#FBE0DA;display:flex;flex-wrap:wrap;gap:14px;font:11px sans-serif">{x}')
    print({f:len(d_) for f,d_ in FAM.items()})
