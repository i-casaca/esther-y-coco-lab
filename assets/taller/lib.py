import re
def cr(p,closed=False,k=.5):
    n=len(p);s='';g=lambda i:p[i%n] if closed else p[max(0,min(n-1,i))]
    for i in range(n if closed else n-1):
        a,b,c,d=g(i-1),g(i),g(i+1),g(i+2)
        s+='C%.1f %.1f %.1f %.1f %.1f %.1f'%(b[0]+(c[0]-a[0])*k/3*1,b[1]+(c[1]-a[1])*k/3,c[0]-(d[0]-b[0])*k/3,c[1]-(d[1]-b[1])*k/3,c[0],c[1])
    return s
def P(t,k=.56):
    """'x,y x,y / x,y' : tramos suaves; / marca esquina; Z final cierra; O inicial = curva cerrada"""
    t=t.strip();z=t.endswith('Z');t=t.rstrip('Z');o=t.startswith('O');t=t.lstrip('O')
    segs=[[tuple(map(float,q.split(','))) for q in s.split()] for s in t.split('/')]
    if o:return 'M%g %g'%segs[0][0]+cr(segs[0],True,k)+'Z'
    if z:segs[-1].append(segs[0][0])
    d='M%g %g'%segs[0][0];last=segs[0][0]
    for i,s in enumerate(segs):
        q=s if i==0 else [last]+s
        if len(q)==2:d+='L%g %g'%q[1]
        else:d+=cr(q,False,k)
        last=q[-1]
    return d+('Z' if z else '')
# color de cada clase: se escribe como atributo, asi el SVG sirve igual en linea, como <img> y en Figma
PELO='#F3CF7A';ROJO='#B5202E';TINTA='#3A0F16'
ATR={'b':'fill="#fff"','n':'fill="currentColor"','r':f'fill="{ROJO}" stroke="none"','rl':f'fill="{ROJO}"','v':'fill="url(#VICHY)"','m':'fill="#F3B9B4" stroke="none"','h':f'fill="{PELO}"','l':'','a':'fill="#F9DC9C"','y':'fill="#CFE0B4"','k':'fill="#8A4B2F"','p':'fill="#F6C3C4"','o':'fill="#E8BE5B"','av':'fill="#E2C69F"','li':'fill="#B0C888"','mo':'fill="#C6A7CA"','na':'fill="#F1A661"','nc':'fill="#FDC89B"','mt':'fill="#8ED0B3"','nt':'fill="#FBE0DA"','hueco':'','vidrio':'fill="#fff" fill-opacity=".45"'}
def attrs(a):return ''.join(f' {k.replace("_","-")}="{v}"' for k,v in a.items())
def tag(t,c,**a):return f'<path {ATR[c]} d="{P(t)}"'+attrs(a)+'/>'
def d(path,c='l',**a):return f'<path {ATR[c]} d="{path}"'+attrs(a)+'/>'
def o(x,y,r,c='b',ry=None,**a):return f'<ellipse {ATR[c]} cx="{x}" cy="{y}" rx="{r}" ry="{ry or r}"'+attrs(a)+'/>'
b=lambda t,**a:tag(t,'b',**a)   # relleno blanco y linea
l=lambda t,**a:tag(t,'l',**a)   # solo linea
n=lambda t,**a:tag(t,'n',**a)   # mancha de tinta
v=lambda t,**a:tag(t,'v',**a)   # cuadros
r=lambda t,**a:tag(t,'r',**a)   # fresa
h=lambda t,**a:tag(t,'h',**a)   # pelo
g=lambda i,*x,**a:f'<g data-p="{i}"'+attrs(a)+'>'+''.join(x)+'</g>'
import re as _re
def limpia(s):
    s=s.replace('class="b"',ATR['b']).replace('class="l" ','').replace('class="m"',ATR['m'])
    s=_re.sub(r' class="(\w)"',lambda m:' '+ATR[m[1]],s);s=_re.sub(r'<path  +','<path ',s)
    return _re.sub(r'(\d\.\d*?)0+(?=[^\d])',lambda m:m[1].rstrip('.'),s)
def svg(W,H,uid,*x,sw=2.1,y0=0):
    x=''.join(x).replace('#VICHY',f'#v{uid}')
    df=f'<defs><pattern id="v{uid}" width="13" height="13" patternUnits="userSpaceOnUse" patternTransform="rotate(12)"><path fill="#fff" stroke="none" d="M0 0h13v13H0z"/><path d="M0 0h6.5v13H0zM0 0h13v6.5H0z" fill="#B5202E" fill-opacity=".42" stroke="none"/><path d="M0 0h6.5v6.5H0z" fill="#B5202E" stroke="none"/></pattern></defs>' if f'#v{uid}' in x else ''
    return limpia(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 {y0} {W} {H}" fill="none" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" color="#3A0F16">{df}{x}</svg>')
# cabeza de Esther de perfil, mirando a la derecha. Origen: base del cuello (0,0)
def rizo(x,y,r,rot=0,**a):
    """un rizo suelto: caracol abierto"""
    return f'<path transform="translate({x} {y}) rotate({rot})" d="M{-r} {r*.5:.1f}C{-r*1.1:.1f} {-r*.9:.1f} {r*1.0:.1f} {-r*1.1:.1f} {r*.9:.1f} {r*.1:.1f}C{r*.8:.1f} {r*.9:.1f} {-r*.35:.1f} {r*.7:.1f} {-r*.2:.1f} {-r*.05:.1f}" stroke-width="1.6"'+attrs(a)+'/>'
OJOS={'feliz':lambda:l('13,-41 17,-44.5 21,-41.5'),'mira':lambda:o(17.5,-42,1.9,'n',stroke='none'),'abajo':lambda:l('12.5,-42 16.5,-39.5 21,-41'),'guino':lambda:l('13,-41.5 21,-41.5')}
BOCAS={'sonrie':lambda:d('M28 -24.5C26 -20.6 22.6 -19.6 19.6 -21.2',stroke_width=1.6),'sopla':lambda:o(29,-26.5,2.2,'b',2.8),
 'rie':lambda:d('M28.2 -25C24 -24.6 21 -24.8 18.6 -25.6C19 -20.6 22.4 -17.8 26 -19.4C27.8 -20.4 28.4 -22.6 28.2 -25Z','rl',stroke_width=1.5)}
def cabeza(ojo='feliz',boca='sonrie',pelo='suelto'):
    """Esther de perfil hacia la derecha: melena corta rubia, suelta y rizada. Origen: base del cuello"""
    cara=b('-9,6 -9,-14 / 8,-60 24,-57 28,-46 / 35,-38 35.5,-33.5 29,-32 / 31,-29 28,-26.5 / 29.5,-24 27.5,-21.5 / 28,-15 22,-11 15,-10.5 10,-11 / 10,6')
    fino=dict(stroke_width=1.6)
    lock=lambda x,y,r_,e=1:at(x,y,r_,h('-7,-10 -9,1 -5,9 3,12 7,9 4,5 3,0 7,-9'),esc=e)
    if pelo=='suelto':
        puntas=lock(-30,-16,62)+lock(-20,-8,40)+lock(-7,-10,12,.9)
        mel='-1,-16 -12,-7 -26,-9 -36,-20 -40,-35 -38,-50 -33,-64 -21,-76 -5,-82 11,-81 24,-73 30,-62 25,-53 13,-52 4,-45 2,-31'
        riz=l('27,-62 20,-69 10,-67 6,-60 12,-57 16,-61',**fino)+l('1,-79 -7,-71 -4,-61 -11,-53 -6,-43 -11,-33 -7,-24 -11,-15',**fino)+l('-15,-74 -23,-64 -18,-54 -26,-45 -20,-35 -27,-26 -21,-18',**fino)+l('-32,-56 -35,-47 -31,-39 -35,-31',**fino)+l('12,-76 20,-72 24,-67',stroke='#fff',stroke_width=1.7)
    else:
        puntas=lock(-54,-36,88)+lock(-46,-25,74)+lock(-32,-15,58)+lock(-12,-10,24,.9)
        mel='-1,-16 -12,-9 -27,-13 -40,-21 -51,-32 -57,-45 -55,-58 -45,-67 -33,-74 -19,-79 -4,-83 11,-81 24,-73 30,-62 25,-53 13,-52 4,-45 2,-31'
        riz=l('27,-62 20,-69 10,-67 6,-60 12,-57 16,-61',**fino)+l('1,-79 -11,-72 -10,-61 -21,-54 -18,-42 -28,-34 -25,-24',**fino)+l('-18,-75 -28,-67 -27,-57 -38,-51 -37,-40 -46,-35',**fino)+l('-5,-46 -9,-37 -6,-28 -11,-19',**fino)+l('12,-76 20,-72 24,-67',stroke='#fff',stroke_width=1.7)
    return puntas+cara+OJOS[ojo]()+BOCAS[boca]()+o(13,-30,5.5,'m',3.6)+o(2.5,-16.5,2.1,'r')+nube(mel,'h',bulto=.57)+riz
def at(x,y,rot,*s,esc=1):return f'<g transform="translate({x} {y}) rotate({rot}) scale({esc})" stroke-width="{2.1/esc:.2f}">'+''.join(s)+'</g>'
# zueco: origen en el tobillo, punta a la derecha
zueco=n('-9,-4 -12,8 -8,13 10,13 30,13 33,7 24,1 10,-5Z')
def mano():  # origen muñeca; palma apoyada, dedos arriba a la derecha
    return b('-2,-6 8,-8 16,-13 23,-15 / 26,-12 20,-7 / 29,-9 30,-5 22,-2 / 30,-1 29,3 21,3 / 27,6 24,9 18,8 10,9 -2,6')
import math
def nube(t,c='b',bulto=.62,extra='',cerrada=True):
    """contorno de rizos: un arco entre cada par de puntos (sentido horario)"""
    p=[tuple(map(float,q.split(','))) for q in t.split()];q=p+[p[0]] if cerrada else p
    d='M%g %g'%q[0]
    for a,e in zip(q,q[1:]):
        L=math.dist(a,e);d+='A%.1f %.1f 0 0 1 %g %g'%(L*bulto,L*bulto,*e)
    return f'<path {ATR[c]} d="{d}{"Z" if cerrada else ""}"{extra}/>'
def cococara(mira=0,lengua=True,hocico=True):
    """cara de Coco, algo girada; centro 0,0; unos 86 de ancho"""
    m=mira
    oi=b('-25,-24 -38,-20 -46,0 -44,20 -38,31 -31,27 -26,12 -23,-4')+l('-38,4 -37,14 -40,21')
    od=b('27,-24 39,-20 46,0 44,20 38,31 31,27 27,12 25,-4')+l('38,4 37,14 40,21')
    h=(nube(f'{-15+m},9 {-13+m},3 {-5+m},2 {5+m},2 {13+m},3 {15+m},9 {11+m},17 {m},20 {-11+m},17',bulto=.62)+
      (f'<path class="r" d="M{-3+m} 16.500h6v5.500a3 3 0 0 1-6 0z" style="stroke:currentColor"/>' if lengua else '')+
      l(f'{-9+m},14 {-5+m},17 {m},14.5 {5+m},17 {9+m},14')+l(f'{m},9 {m},14')+n(f'O{-5.5+m},3.500 {m},1.500 {5.5+m},3.500 {2.6+m},8 {m},9.200 {-2.6+m},8'))
    return ('<ellipse cx="0" cy="2" rx="33" ry="24" fill="#fff" stroke="none"/>'+nube('-27,-14 -27,-28 -17,-39 -3,-42 12,-40 24,-31 29,-17 29,0 26,16 16,28 1,33 -14,29 -24,18 -28,2',bulto=.56)+oi+od+
     l('-12,-33 -10,-27 -4,-25 1,-29')+l('3,-33 7,-27 13,-27')+l('-18,20 -14,24')+l('19,18 15,23')+
     l(f'{-15+m},-11 {-11.5+m},-13 {-8+m},-11.5')+l(f'{8+m},-11.5 {11.5+m},-13 {15+m},-11')+
     f'<circle cx="{-11+m}" cy="-4" r="2.500" fill="currentColor"/><circle cx="{11+m}" cy="-4" r="2.500" fill="currentColor"/>'+(h if hocico else ''))
def cocohocico(m=0):
    return nube(f'{-15+m},9 {-13+m},3 {-5+m},2 {5+m},2 {13+m},3 {15+m},9 {11+m},17 {m},20 {-11+m},17',bulto=.62)+l(f'{-9+m},14 {-5+m},17 {m},14.5 {5+m},17 {9+m},14')+l(f'{m},9 {m},14')+n(f'O{-5.5+m},3.500 {m},1.500 {5.5+m},3.500 {2.6+m},8 {m},9.200 {-2.6+m},8')
def cabezacoco(boca='normal',ojo='punto'):
    """cabeza de Coco de perfil, hacia la derecha; centro 0,0"""
    oj={'punto':'<circle cx="15" cy="-7" r="2.500" fill="currentColor"/>'+l('11,-14 14.500,-16 18,-14.500'),
        'feliz':l('10.500,-6 15,-10 19.500,-6'),'acido':d('M10.500 -11.500L18 -7.500L11 -3.500')+l('9,-17 14,-16 19,-13'),
        'dormido':l('10.500,-8 15,-5 19.500,-8'),'arriba':'<circle cx="16" cy="-9" r="2.500" fill="currentColor"/>'+l('11,-17 15,-19 19,-17')}[ojo]
    bo={'normal':l('38,9 32,14 25,12'),'sopla':o(38,11,2.6,'b',3.2),
        'lengua':l('38,9 32,14 25,12')+d('M29 13.500C28 20 29 25 33 25C37 25 36 17 35 12Z','rl'),
        'acido':d('M38 10l-3.500 3-3-3-3.500 3-3-2.500',stroke_width=1.8),
        'abierta':d('M38 9C34 12 29 12 24 11C25 19 33 22 37 16Z','rl'),'nada':''}[boca]
    return (nube('-24,-12 -22,-25 -11,-34 3,-35 15,-29 22,-18 24,-7 37,-3 41,6 36,15 24,18 12,22 -2,22 -15,17 -24,5',bulto=.56)+
        b('-10,-22 -22,-18 -30,-2 -30,16 -24,27 -16,24 -9,10 -5,-6')+l('-22,4 -21,14 -24,20')+l('2,-27 5,-22 10,-22')+oj+n('O36,-4 42,-3 44,2 39,6 35,3')+bo)
def pierna(x,y,r_=0,esc=1):return at(x,y,r_,nube('-8,0 8,0 8,14 6,28 9,34 0,37 -7,34 -6,24 -8,12',bulto=.6)+l('3,30 4,35'),esc=esc)
COLA=lambda:nube('-60,-50 -74,-58 -85,-68 -84,-81 -73,-85 -61,-77 -50,-66',bulto=.6)+l('-62,-66 -70,-73')
def cocoperfil(pose='corre',boca='normal',ojo='punto',cab=(52,-84,-6),extra=''):
    """Coco entero de perfil, hacia la derecha; suelo en y=0; unos 150 de ancho"""
    P4={'corre':[(-44,-34,38),(-30,-34,14),(28,-34,-34),(40,-36,-58)],'pie':[(-42,-34,4),(-28,-34,-4),(26,-34,4),(38,-34,-4)],
        'salta':[(-46,-38,62),(-34,-34,44),(34,-40,-64),(44,-46,-84)],'paseo':[(-42,-34,18),(-28,-34,-12),(26,-34,16),(38,-34,-16)]}[pose]
    return (g('coco-patas-atras',pierna(*P4[1]),pierna(*P4[2]))+g('coco-cola',COLA())+
      g('coco-cuerpo',nube('-54,-62 -40,-72 -22,-75 -4,-74 14,-75 32,-74 46,-66 50,-50 44,-36 30,-28 12,-25 -6,-25 -24,-26 -42,-29 -54,-40',bulto=.56)+l('-30,-60 -25,-55 -19,-58')+l('-8,-46 -3,-41 3,-44')+l('10,-62 15,-57 21,-60'))+
      g('coco-patas-delante',pierna(*P4[0]),pierna(*P4[3]))+g('coco-cabeza',at(*cab,cabezacoco(boca,ojo)+extra)))
def cocosentado(boca='lengua',ojo='arriba',rot=-16,extra=''):
    """Coco sentado de perfil, hacia la derecha; suelo en y=0; unos 110 de ancho y 130 de alto"""
    return (g('coco-cola',at(14,38,0,COLA()))+g('coco-patas-atras',pierna(14,-37,-3))+
      g('coco-cuerpo',nube('8,-80 24,-74 34,-62 37,-46 35,-30 28,-16 16,-6 0,-1 -18,0 -36,-3 -49,-13 -52,-29 -46,-44 -35,-56 -23,-68 -10,-78',bulto=.56)+l('-20,-50 -15,-45 -9,-48')+l('2,-62 7,-57 13,-60')+l('-6,-36 -24,-36 -34,-22 -28,-8'))+
      g('coco-patas-delante',pierna(26,-37,-6),nube('-26,-8 -14,-12 -2,-9 0,-1 -12,1 -26,1',bulto=.6))+
      g('coco-cabeza',at(14,-92,rot,cabezacoco(boca,ojo)+extra)))
def espejo(W,*x):return f'<g transform="translate({W}) scale(-1 1)">'+''.join(x)+'</g>'
def manita():  # mano cerrada que sujeta algo, hacia la derecha
    return b('-2,-6 8,-8 15,-9 22,-7 23,-3 / 24,1 21,3 / 20,7 15,8 / 8,9 -2,6')+l('12,-3 23,-3')+l('13,2 21,3')
def cabezafrente(ojo='feliz',boca='sonrie',mira=0):
    """Esther de frente, melena rubia, suelta y rizada. Origen: base del cuello"""
    m=mira;f=dict(stroke_width=1.6)
    oj={'feliz':l(f'{-14+m},-38 {-9.5+m},-42 {-5+m},-38')+l(f'{7+m},-38 {11.5+m},-42 {16+m},-38'),
        'abajo':l(f'{-14+m},-40 {-9.5+m},-36.500 {-5+m},-39')+l(f'{7+m},-39 {11.5+m},-36.500 {16+m},-40'),
        'mira':o(-9+m,-39,2,'n',stroke='none')+o(12+m,-39,2,'n',stroke='none')}[ojo]+l(f'{-15+m},-47 {-10+m},-49 {-5+m},-47.500',**f)+l(f'{8+m},-47.500 {13+m},-49 {17+m},-46.500',**f)
    bo={'sonrie':l(f'{-5+m},-22.500 {2+m},-19.500 {9+m},-23',stroke_width=1.8),'rie':d(f'M{-6+m} -24C{-2+m} -23 {6+m} -23 {10+m} -24.500C{9+m} -17 {5+m} -15 {2+m} -15C{-2+m} -15 {-5+m} -18 {-6+m} -24Z','rl',stroke_width=1.6),'sopla':o(2+m,-21,2.6,'b',3)}[boca]
    lock=lambda x,y,r_,e=1:at(x,y,r_,h('-7,-10 -9,1 -5,9 3,12 7,9 4,5 3,0 7,-9'),esc=e)
    return (lock(-36,-10,34)+lock(-24,-3,10)+at(0,0,0,f'<g transform="scale(-1 1)">'+lock(-36,-10,34)+lock(-24,-3,10)+'</g>')+
      nube('-20,-2 -34,-6 -44,-18 -46,-34 -20,-50 20,-50 47,-34 45,-18 35,-6 21,-2','h',bulto=.6)+
      b('-9,8 -9,-16 / 9,-16 / 9,8')+b('O-23,-44 -21,-27 -11,-14 2,-10 14,-15 23,-28 24,-45 14,-62 -12,-62')+
      oj+l(f'{2+m},-37 {5.5+m},-30 {1+m},-28.500',stroke_width=1.8)+bo+o(-15+m*.5,-29,4.6,'m',3.2)+o(18+m*.5,-29.500,4.6,'m',3.2)+
      nube('-23,-9 -36,-11 -46,-22 -48,-38 -44,-54 -34,-68 -19,-78 -2,-82 16,-79 31,-70 42,-56 47,-40 46,-24 37,-12 25,-9 24,-25 25,-40 17,-52 4,-57 -7,-63 -15,-53 -22,-42 -22,-26','h',bulto=.57)+
      l('-8,-76 -20,-70 -22,-60 -33,-53 -31,-43 -39,-35 -35,-25 -38,-17',**f)+l('2,-77 14,-72 22,-64 32,-57 31,-46 39,-38 34,-27 38,-18',**f)+l('-7,-64 -6,-72 1,-76',**f)+l('-28,-39 -32,-30 -28,-22 -31,-14',**f)+l('29,-38 32,-29 29,-21 32,-13',**f)+l('20,-72 27,-67 32,-61',stroke='#fff',stroke_width=1.7)+l('-30,-66 -36,-58',stroke='#fff',stroke_width=1.7)+
      o(-24,-8.5,2,'r')+o(25.5,-8.5,2,'r'))
def cuerpofrente(largo=190,falda=True):
    """torso de frente con delantal. Origen: base del cuello"""
    L=largo
    de=v('-27,44 27,44 / 31,100 47,122 / 56,196 56,272 / 30,280 -30,280 -56,272 / -56,196 -47,122 / -31,100 -27,44') if falda else v(f'-27,44 27,44 / 31,100 47,122 / 52,{L} / -52,{L} / -47,122 -31,100 -27,44')
    return (b(f'-10,2 -34,8 -56,24 / -50,70 -44,120 -46,{L} / 46,{L} / 44,120 50,70 56,24 / 34,8 10,2')+l('-14,3 -8,15 2,19 10,15 14,3')+
      de+l('-27,44 -22,7')+l('27,44 22,7')+l('-47,122 0,129 47,122')+(l('-20,160 -20,186 0,190 20,186 20,160 -20,160',stroke_width=1.6) if falda else ''))
# cuerpo recto de perfil (mirando a la derecha). cadera en 0,0; suelo en y=190
def torso(incl=0):
    return (b('-14,-116 -32,-100 -38,-66 -36,-30 -40,2 / 0,14 34,4 / 32,-40 30,-80 20,-112 8,-120')+
      v('18,-96 24,-60 32,-6 / 42,30 44,72 / 16,84 -24,84 -48,70 / -46,34 -40,2 / -20,-20 -10,-60 -8,-98Z')+
      l('-40,2 -4,10 32,-6')+l('-8,-98 -4,-118')+l('18,-96 12,-118')+l('-40,2 -58,-8 -66,2 -52,8 -40,2 -50,20 -62,36'))
