"""Texto convertido a trazado: Caprasimo y Kiwi Maru (las dos OFL)"""
import os,math
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'fuentes')
F={k:TTFont(os.path.join(D,f)) for k,f in (('cap','caprasimo-latin-400-normal.woff2'),('kiwi','kiwi-maru-latin-500-normal.woff2'))}
def _g(f,t,tam,esp):
    ft=F[f];c=ft.getBestCmap();gs=ft.getGlyphSet();e=tam/ft['head'].unitsPerEm;x=0;o=[]
    for ch in t:
        n=c[ord(ch)];w=gs[n].width*e;o.append((n,x,w));x+=w+esp
    return gs,e,o,x-esp
def texto(t,x,y,tam,f='cap',esp=0,ancla='m',fill='currentColor'):
    gs,e,o,W=_g(f,t,tam,esp);x0=x-{'i':0,'m':W/2,'f':W}[ancla];p=SVGPathPen(gs,lambda v:f'{v:.1f}'.rstrip('0').rstrip('.'))
    for n,gx,w in o:gs[n].draw(TransformPen(p,(e,0,0,-e,x0+gx,y)))
    return f'<path d="{p.getCommands()}" fill="{fill}" stroke="none"/>'
def curva(t,cx,cy,r,tam,centro=-90,f='cap',esp=1,dentro=False,fill='currentColor'):
    """texto en arco; centro en grados; dentro=True: se lee por abajo"""
    gs,e,o,W=_g(f,t,tam,esp);p=SVGPathPen(gs,lambda v:f'{v:.1f}'.rstrip('0').rstrip('.'));s=-1 if dentro else 1
    for n,gx,w in o:
        a=math.radians(centro)+s*(gx+w/2-W/2)/r;px,py=cx+r*math.cos(a),cy+r*math.sin(a);rot=a+math.pi/2*s;c,q=math.cos(rot),math.sin(rot)
        gs[n].draw(TransformPen(p,(e*c,e*q,e*q,-e*c,px-w/2*c,py-w/2*q)))
    return f'<path d="{p.getCommands()}" fill="{fill}" stroke="none"/>'
