"""Formas blandas: siluetas gorditas con volumen y brillo, al estilo de la letra de nube.
Cada pieza usa los papeles de color del sabor (figura, clara, viva, sombra), nunca un color fijo."""
import math,re
from shapely.geometry import Point,LineString,Polygon,MultiPolygon,box
from shapely.ops import unary_union as U
from shapely.affinity import scale,rotate,translate
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import RecordingPen
import os
AQ=os.path.dirname(os.path.abspath(__file__))
c=lambda x,y,r:Point(x,y).buffer(r,64)
e=lambda x,y,a,b,g=0:rotate(scale(c(x,y,1),a,b),g)
cap=lambda pts,r:LineString(pts).buffer(r,48)
def blando(g,r=18):return g.buffer(-r,32).buffer(2*r,32).buffer(-r,32)          # redondea salientes y entrantes
pol=lambda r,a,x=300,y=300:(x+r*math.cos(math.radians(a)),y+r*math.sin(math.radians(a)))
def petalos(k,R,r,cen,a0=-90,x=300,y=300):return U([c(*pol(R,a0+i*360/k,x,y),r) for i in range(k)]+[c(x,y,cen)])
def astro(k,r1,r2,a0=-90):return Polygon([pol(r1 if i%2==0 else r2,a0+i*180/k) for i in range(2*k)])
def corazon(x=300,y=300,s=1):
    t=[i*math.pi/90 for i in range(180)];return Polygon([(x+s*16*math.sin(a)**3,y-s*(13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a))) for a in t])
def glifo(ch,alto=500):
    f=TTFont(f'{AQ}/fuentes/'+[z for z in os.listdir(f'{AQ}/fuentes') if 'apras' in z][0]);gs=f.getGlyphSet();p=RecordingPen();gs[f.getBestCmap()[ord(ch)]].draw(p)
    cs=[];cur=[]
    for o,a in p.value:
        if o=='moveTo':cur=[a[0]]
        elif o=='lineTo':cur.append(a[0])
        elif o=='qCurveTo':
            a=list(a);P0=cur[-1]
            for i,q in enumerate(a[:-1]):
                F=a[-1] if i==len(a)-2 else ((q[0]+a[i+1][0])/2,(q[1]+a[i+1][1])/2)
                cur+=[((1-t)**2*P0[0]+2*t*(1-t)*q[0]+t*t*F[0],(1-t)**2*P0[1]+2*t*(1-t)*q[1]+t*t*F[1]) for t in(.2,.4,.6,.8,1)];P0=F
        elif o=='curveTo':
            P0=cur[-1];A,B,F=a;cur+=[tuple((1-t)**3*P0[k]+3*t*(1-t)**2*A[k]+3*t*t*(1-t)*B[k]+t**3*F[k] for k in(0,1)) for t in(.2,.4,.6,.8,1)]
        elif o=='closePath':cs.append(cur)
    g=Polygon()
    for q in cs:g=g.symmetric_difference(Polygon(q).buffer(0))
    g=scale(g,1,-1,origin=(0,0));x0,y0,x1,y1=g.bounds;s=alto/(y1-y0);g=scale(g,s,s,origin=(0,0));x0,y0,x1,y1=g.bounds
    return blando(translate(g,300-(x0+x1)/2,300-(y0+y1)/2).buffer(9,32),9)
def d(g):
    o=''
    for p in(g.geoms if hasattr(g,'geoms') else[g]):
        for r in[p.exterior,*p.interiors]:
            q=list(r.simplify(.35).coords)[:-1];o+='M'+'L'.join('%.1f %.1f'%z for z in q)+'Z'
    return o.replace('.0 ',' ').replace('.0L','L').replace('.0Z','Z')
def brillos(g,hondo=40,n=2,w=17):
    """trazos de luz en el hombro de arriba a la izquierda de cada bulto"""
    i=g.buffer(-hondo);L=[]
    for p in(i.geoms if hasattr(i,'geoms') else[i]):
        if p.is_empty:continue
        q=list(p.exterior.segmentize(4).coords)
        if p.exterior.is_ccw:q=q[::-1]
        run=[]
        for a,b in zip(q,q[1:]+q[1:60]):
            an=math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]))  # sentido horario en pantalla o no: normal hacia fuera
            nx,ny=(b[1]-a[1]),-(b[0]-a[0]);v=-(nx*.62+ny*.78)
            m=math.hypot(nx,ny) or 1;ok=(-v/m)>.86 if True else 0
            if ok:run.append(a)
            else:
                if len(run)>3:L.append(run)
                run=[]
        if len(run)>3:L.append(run)
    L=[l for l in L];L.sort(key=lambda l:-LineString(l).length);vis=[];o=''
    for l in L:
        if any(math.dist(l[0],z[0])<8 for z in vis):continue
        vis.append(l)
        if len(vis)>n:break
        s=LineString(l).simplify(.6);o+=f'<path d="M'+'L'.join('%.1f %.1f'%z for z in s.coords)+f'" stroke="#fff" stroke-width="{w}" stroke-opacity=".9"/>'
    return o
B={}
def pon(n,partes,uso='',W=600,H=600):B[n]=(W,H,partes,uso)
P_=lambda g,t='figura',h=40,n=2,w=17,k=1:(g,t,h,n,w,k)
nube=blando(U([c(170,350,112),c(290,250,140),c(420,310,118),c(300,380,110),c(430,380,92),c(215,390,90)]),10)
pon('nube',[P_(nube)],'Detrás de una foto, o como base de un texto corto')
pon('nube-larga',[P_(blando(U([c(110,150,86),c(215,110,96),c(340,125,104),c(470,105,92),c(590,140,98),c(690,160,74),box(110,130,690,234),c(690,165,70)]),12),h=34)],'Detrás de una palabra o un botón grande',800,260)
pon('nube-doble',[P_(translate(scale(nube,.72,.72),80,-90),'clara'),P_(translate(scale(nube,.8,.8),-50,70))],'Dos tonos del mismo sabor')
pon('bollo',[P_(blando(petalos(8,180,92,190),14),n=3)],'La forma redonda de base, detrás de una foto')
pon('flor',[P_(blando(petalos(5,160,116,120),12),n=3),P_(c(300,300,74),'clara',24,1,13,.6)],'')
pon('margarita',[P_(blando(petalos(8,190,82,120),8),'blanco',30,3,0),P_(c(300,300,86),'viva',26,1,14,.6)],'')
pon('corazon',[P_(blando(corazon(300,290,16.2),26))],'')
pon('corazones',[P_(rotate(blando(corazon(215,330,10.5),18),-12),h=30),P_(rotate(blando(corazon(425,215,7.4),14),14),'viva',24,1,13,.7)],'')
pon('estrella',[P_(blando(astro(5,300,168),40))],'')
pon('destello',[P_(blando(astro(4,300,120),26),h=34)],'Acento: brillo, novedad')
pon('destellos',[P_(translate(blando(astro(4,210,84),18),-60,50),h=26,w=13),P_(translate(blando(astro(4,100,42),9),170,-160),'viva',14,1,8,.5),P_(translate(blando(astro(4,70,30),7),190,140),'clara',10,1,6,.4)],'')
pon('sol',[P_(blando(astro(12,290,222),22),n=2)],'Detrás de una foto o con un precio dentro')
pon('pastilla',[P_(cap([(130,110),(670,110)],96),h=32)],'Base de botón, etiqueta o titular',800,220)
pon('gota',[P_(blando(U([c(300,380,180),Polygon([(300,20),(140,300),(460,300)])]),34))],'')
pon('mancha',[P_(blando(U([c(210,230,150),c(370,210,130),c(430,360,140),c(260,400,130)]),60))],'Detrás de una foto, más libre')
pon('puerta',[P_(blando(U([c(300,270,230),box(70,270,530,570)]),40))],'')
pon('roscon',[P_(blando(petalos(9,190,88,100),10).difference(c(300,300,92)).buffer(-6).buffer(6),h=36,n=3),],'')
frut=[('viva',(-62,205)),('clara',(18,200)),('viva',(112,196)),('clara',(196,204)),('viva',(246,206))]
pon('roscon-fruta',[*B['roscon'][2]]+[P_(rotate(e(*pol(r-8,a),34,22),a+70),t,9,1,7,.4) for t,(a,r) in frut],'')
pon('fresa',[P_(blando(U([c(205,270,135),c(395,270,135),c(300,430,120),Polygon([(75,290),(525,290),(300,585)])]),50),'viva'),P_(blando(U([e(300,150,46,90),e(215,160,42,92,-58),e(385,160,42,92,58),e(300,100,20,60,12)]),9),'hoja',18,2,10,.6)]+[P_(e(x,y,10,15),'clara',5,0,0,.2) for x,y in((190,300),(300,270),(410,300),(245,380),(355,380),(300,470))],'')
pon('cerezas',[P_(blando(cap([(215,370),(250,220),(350,90)],11).union(cap([(400,400),(390,230),(350,90)],11)),3),'hoja',4,0,0,.3),P_(rotate(e(430,110,84,40),-16),'hoja',18,1,10,.5),P_(c(205,420,125),'viva',34,1,16),P_(c(415,440,118),'viva',34,1,16)],'')
pon('nata',[P_(blando(U([e(300,470,235,92),e(300,370,180,86),e(300,275,126,76),e(300,190,76,66),Polygon([(240,180),(360,180),(330,40)])]),16),'blanco',28,3,0),],'Copete de nata')
pon('huella',[P_(blando(U([c(300,410,118),c(215,450,80),c(385,450,80)]),40)),P_(e(120,270,60,78,-22),h=24,n=1,w=13,k=.7),P_(e(235,160,62,84,-6),h=24,n=1,w=13,k=.7),P_(e(365,160,62,84,6),h=24,n=1,w=13,k=.7),P_(e(480,270,60,78,22),h=24,n=1,w=13,k=.7)],'La pisada de Coco')
pon('hueso',[P_(rotate(blando(U([box(150,120,450,220),c(125,110,76),c(125,230,76),c(475,110,76),c(475,230,76)]),16),0),'blanco',26,3,0)],'',600,340)
pon('corona',[P_(blando(Polygon([(80,500),(50,190),(190,310),(300,110),(410,310),(550,190),(520,500)]),26)),P_(c(50,170,44),'viva',14,1,9,.5),P_(c(300,84,48),'viva',14,1,9,.5),P_(c(550,170,44),'viva',14,1,9,.5),P_(cap([(104,500),(496,500)],44),'clara',15,1,10,.5)],'')
pon('bocadillo',[P_(blando(U([blando(U([c(150,230,120),c(300,190,140),c(450,230,120),c(230,320,110),c(380,320,110)]),14),Polygon([(150,360),(280,390),(110,540)])]),14))],'Coco opina')
pon('lazo',[P_(blando(U([e(165,230,140,100,24),e(435,230,140,100,-24)]),20)),P_(blando(U([cap([(270,300),(190,520)],44),cap([(330,300),(410,520)],44)]),12),'figura',20,2,11,.7),P_(e(300,262,66,74),'viva',20,1,11,.6)],'')
pon('globo',[P_(blando(U([e(300,260,200,236),Polygon([(300,470),(262,535),(338,535)])]),8)),],'')
pon('vela',[P_(cap([(300,290),(300,520)],58),h=20,n=1,w=12,k=.7),P_(blando(U([c(300,165,62),Polygon([(300,20),(244,150),(356,150)])]),16),'viva',20,1,11,.6)],'')
pon('burbujas',[P_(c(210,360,170),h=40),P_(c(450,200,106),'clara',28,1,13,.7),P_(c(470,450,62),'viva',18,1,9,.5)],'')
pon('grajeas',[P_(rotate(cap([(-60+180,150),(180+50,150)],32),30),'figura',12,1,8,.4),P_(rotate(cap([(400,140),(500,140)],32),-38),'viva',12,1,8,.4),P_(rotate(cap([(250,310),(350,310)],32),74),'clara',12,1,8,.4),P_(rotate(cap([(90,420),(190,420)],32),-20),'viva',12,1,8,.4),P_(rotate(cap([(400,440),(500,440)],32),22),'figura',12,1,8,.4)],'')
_n=[(70+i*117,70) for i in range(7)]+[(70+i*117,530) for i in range(7)]+[(70,70+i*115) for i in range(5)]+[(772,70+i*115) for i in range(5)]
M=U([c(x,y,68) for x,y in _n]+[box(70,70,772,530)]).buffer(-5).buffer(5).difference(blando(box(128,128,714,472),40))
pon('marco-nube',[P_(M,h=26,n=5,w=12)],'Marco para foto o texto',840,600)
pon('borde-nube',[P_(U([c(i*153,100,98) for i in range(9)]+[box(-120,100,1340,300)]).buffer(-6).buffer(6),h=34,n=9,w=14)],'Borde entre secciones: la nube tapa la de abajo. Se repite cada 153',1224,170)
for z in'0123456789':pon('numero-'+z,[P_(glifo(z),h=30,w=14)],'Para cumpleaños y raciones')

def tonos(T,S):
    """cada tono blando: (masa, luz, borde)"""
    n=S['nata'];l=S['lima']
    return dict(figura=(T['masa'],T['masa-luz'],T['masa-borde']),clara=(T['figura-clara'],'#FFFFFF',T['sombra']),viva=(T['viva'],T['masa-luz'],T['sombra']),
        blanco=(n['masa'],n['masa-luz'],n['masa-borde']),hoja=(l['masa'],l['masa-luz'],l['masa-borde']),sombra=T['sombra'])
def filtro(key,t,k,sombra):
    """El volumen de nube-filtro.svg con los colores fijos; k escala el relieve al tamaño de la pieza"""
    m,l,b=t;k*=1.7;q=lambda v:f'{v*k:.3g}'
    return (f'<filter id="{key}" x="-8%" y="-8%" width="116%" height="124%" color-interpolation-filters="sRGB"><feTurbulence type="fractalNoise" baseFrequency="{.035/k:.4f} {.05/k:.4f}" numOctaves="2" seed="4" result="n"/><feGaussianBlur in="SourceAlpha" stdDeviation="{q(13)}" result="b"/><feComposite in="b" in2="n" operator="arithmetic" k2="1" k3=".05" result="bn"/>'
    f'<feOffset in="SourceAlpha" dy="{q(-15)}" dx="{q(-5)}"/><feGaussianBlur stdDeviation="{q(11)}" result="o1"/><feFlood flood-color="{b}" flood-opacity=".62"/><feComposite in2="o1" operator="out"/><feComposite in2="SourceAlpha" operator="in" result="sh"/>'
    f'<feOffset in="SourceAlpha" dy="{q(11)}" dx="{q(5)}"/><feGaussianBlur stdDeviation="{q(8)}" result="o2"/><feFlood flood-color="{l}" flood-opacity=".85"/><feComposite in2="o2" operator="out"/><feComposite in2="SourceAlpha" operator="in" result="li"/>'
    f'<feSpecularLighting in="bn" surfaceScale="{11*k:.3g}" specularConstant=".95" specularExponent="26" lighting-color="{l}" result="sp0"><feDistantLight azimuth="240" elevation="52"/></feSpecularLighting><feComposite in="sp0" in2="SourceAlpha" operator="in" result="sp"/>'
    f'<feOffset in="SourceAlpha" dy="{q(8)}"/><feGaussianBlur stdDeviation="{q(7)}" result="d0"/><feFlood flood-color="{sombra}" flood-opacity=".34"/><feComposite in2="d0" operator="in" result="dr"/>'
    '<feMerge><feMergeNode in="dr"/><feMergeNode in="SourceGraphic"/><feMergeNode in="sh"/><feMergeNode in="li"/><feMergeNode in="sp"/></feMerge></filter>')
def blanda(n,T,plano=False):
    """plano=True: sin filtro y con el brillo dibujado, para Figma y para imprentas que no leen filtros"""
    W,H,ps,u=B[n];F={};x=''
    for g,t,h,nb,w,k in ps:
        key=f'v{t}{round(k*10)}';F[key]=filtro(key,T[t],k,T['sombra']);fi='' if plano else f' filter="url(#{key})"'
        x+=f'<path data-tono="{t}" d="{d(g)}" fill="{T[t][0]}" fill-rule="evenodd"{fi}/>'+(brillos(g,h,nb,w) if plano and nb and w else '')
    f='' if plano else '<defs>'+''.join(F.values())+'</defs>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" fill="none" stroke-linecap="round" stroke-linejoin="round">{f}{x}</svg>'
