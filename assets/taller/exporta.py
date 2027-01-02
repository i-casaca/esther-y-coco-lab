"""Genera toda la biblioteca: python3 exporta.py [carpeta]. Un archivo por asset y catalogo.json"""
import os,sys,json,re,shutil,subprocess,glob
AQ=os.path.dirname(os.path.abspath(__file__));os.chdir(AQ)
from sistema import *
from letra import texto
DES=sys.argv[1] if len(sys.argv)>1 else os.path.dirname(AQ);CAT=[]
def crema(s):
    """la silueta con un contorno #FFF1EC debajo: para fondos oscuros"""
    m=re.match(r'(<svg [^>]*>)(.*)</svg>$',s,re.S);c=re.sub(r'<defs>.*?</defs>','',m[2],flags=re.S)
    b_=re.sub(r' data-p="[^"]*"','',c);b_=re.sub(r'stroke="(?!none)[^"]*"','stroke="#FFF1EC"',b_);b_=re.sub(r'fill="(?!none)[^"]*"','fill="#FFF1EC"',b_)
    b_=re.sub(r'stroke-width="([\d.]+)"',lambda q:f'stroke-width="{float(q[1])*2.9:.2f}"',b_)
    return f'{m[1]}<g data-p="contorno" stroke="#FFF1EC" stroke-width="6">{b_}</g>{m[2]}</svg>'
def esc(fam,nom,s,uso='',**k):
    os.makedirs(f'{DES}/{fam}',exist_ok=True);f=f'{fam}/{nom}.svg';open(f'{DES}/{f}','w').write(s);vb=re.search(r'viewBox="([^"]+)"',s)[1].split()
    CAT.append(dict(archivo=f,familia=fam,nombre=nom,ancho=float(vb[2]),alto=float(vb[3]),uso=uso,**k))
for f_ in ('escenas','esther','coco','juntos','ingredientes','utensilios','celebracion','dulces','formas','patrones','marcos','separadores','sellos','pictogramas','tramas','blandas','letra-nube','sabores'):[os.remove(z) for z in glob.glob(f'{DES}/{f_}/**/*.svg',recursive=True)]   # los PNG y WebP se quedan; los rehace png.js
import tempfile
with tempfile.TemporaryDirectory() as t:
    for e in('e1','e2','e3','e4'):subprocess.run([sys.executable,f'{AQ}/{e}.py'],cwd=t,env={**os.environ,'PYTHONPATH':AQ},check=True)
    ES={'1-tartaleta':('empuja-tartaleta','Esther empuja un dulce grande hacia la derecha'),'2-corona':('coco-asoma-hueco','Coco asoma por un hueco: la corona, una caja, un borde'),'3-hojaldre':('levanta-hojaldre','Esther sostiene algo grande en alto'),'4-soplan':('soplan-velas','Esther y Coco soplan hacia la derecha'),'5-gran-tarta':('escalera-fresa','Esther en la escalera pone la fresa'),'6-nota':('coco-trae-nota','Coco trae el sobre: encargo enviado, contacto'),'7-ferrero':('lleva-bombon','Esther lleva un bombón hacia la izquierda'),'8-lima':('coco-huele-lima','Coco prueba el ácido'),'9-bosque':('coco-corre-frambuesa','Coco corre con la frambuesa, hacia la izquierda'),'10-alma':('esther-amasa','Imagen principal de quién es Esther')}
    for o_,(n_,u) in ES.items():
        s=open(f'{t}/{o_}.svg').read();esc('escenas',n_,s,u,web=o_);esc('escenas',n_+'--oscuro',crema(s),u+'. Para fondo oscuro')
for n_,(W,H,s,c) in PO.items():
    n_=n_.replace('paseo-coco','pasea');s=svg(W,H,f'{c}-{n_}',s);esc(c,n_,s);esc(c,n_+'--oscuro',crema(s),'Para fondo oscuro')
for n_,(W,H,s,c) in OB.items():
    fam={'ingrediente':'ingredientes','utensilio':'utensilios','celebracion':'celebracion','dulce':'dulces'}[c];esc(fam,n_,svg(W,H,f'{fam}-{n_}',s))
US={'forma':'Color con currentColor','patron':'Baldosa: se repite en las dos direcciones','separador':'Se repite en horizontal','sello':'','marco':'','pictograma':'Lienzo 48, línea 2','trama':'Detalle encima o alrededor del producto'}
PL={'forma':'formas','patron':'patrones','marco':'marcos','separador':'separadores','sello':'sellos','pictograma':'pictogramas','trama':'tramas'}
for f,d_ in FAM.items():
    for k,s in d_.items():
        for fin in('plana','desfase','vichy','rojo','tinta','blanco'):
            if k.endswith('-'+fin):k=k[:-len(fin)-1]+'--'+fin;break
        esc(PL[f],k,s,US[f])
# los pictogramas en un solo archivo para la web: <use href="pictogramas.svg#roscon">
sp=''.join(f'<symbol id="{k}" viewBox="0 0 48 48" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{re.sub(r"^<svg[^>]*>|</svg>$","",s)}</symbol>' for k,s in PI.items())
open(f'{DES}/pictogramas/_todos.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg">{sp}</svg>')
for f_,u in(('fotos','Foto recortada, fondo transparente'),('texturas','Capa que se repite sin corte, encima del color, con mezcla normal')):
    for p_ in sorted(glob.glob(f'{DES}/{f_}/*.webp')):
        q=open(p_,'rb').read(40);CAT.append(dict(archivo=f'{f_}/{os.path.basename(p_)}',familia=f_,nombre=os.path.basename(p_)[:-5],uso=u))
# blandas, letra de nube y un juego completo por sabor
from blandas import B as BL,blanda,tonos,filtro
from sabores import SAB
GEO='espiga grajeas lunares lunares-finos mantel-hilo ondas rayas rayas-finas toldo vichy-s vichy-m vichy-l vichy-suave corazones nubes huellas cocos utensilios'.split()
LIN='feston onda onda-doble piping puntada puntos hilo vichy corazon lazo huella rodillo coco fila-huellas borde-mantel borde-toldo'.split()
def cambia(s,m):return re.sub('#[0-9A-Fa-f]{6}',lambda q:m.get(q[0].upper(),q[0]),s)
def delantal(s,T):return re.sub(r'<pattern.*?</pattern>',lambda q:q[0].replace('#B5202E',T['viva']),s,flags=re.S)
NUB=f'{AQ}/origen/letra-nube/'
def palabra(w,T,S):
    s=open(f'{NUB}{w}.svg').read();vb=[float(v) for v in re.search(r'viewBox="([^"]+)"',s)[1].split()];ls=re.findall(r'<path class="letra"[^>]*?/>',s)
    t=tonos(T,S);x=''.join(l.replace('class="letra" ','').replace('#fff',t['figura'][0]).replace('/>',' filter="url(#n)"/>') for l in ls)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb[0]-10:g} {vb[1]-10:g} {vb[2]+20:g} {vb[3]+40:g}" fill="none"><title>{w}</title><defs>{filtro("n",t["figura"],.62,T["sombra"])}</defs>{x}</svg>'
for n_,(W,H,ps,u) in BL.items():esc('blandas',n_,blanda(n_,tonos(SAB['fresa'],SAB)),u)
for w,k in(('nata','nata'),('crema','crema'),('trufa','cacao'),('solo','naranja'),('roscon','fresa')):esc('letra-nube',w,palabra(w,SAB[k],SAB),'Palabra del hero, en el color de su sabor')
CAT_B=CAT[:];J={}
for k,T in SAB.items():
    osc=k=='cacao';m={'#E7A1A3':T['figura'],'#B5202E':T['viva'],'#CF4B50':T['masa'],'#7A111D':T['accion-pulsar'],'#F6C3C4':T['fondo'],'#E98D88':T['figura'],'#FBE0DA':T['figura-clara'],'#FDEEEB':T['figura-clara'],'#76363B':T['sombra']}
    if k=='fresa':m={}
    linea={**m,'#3A0F16':T['tinta']}
    def sale(f,n,s):
        os.makedirs(f'{DES}/sabores/{k}/{f}',exist_ok=True);open(f'{DES}/sabores/{k}/{f}/{n}.svg','w').write(s);J.setdefault(f,[]);J[f]+=[n] if n not in J[f] else []
    for n_ in BL:sale('blandas',n_,blanda(n_,tonos(T,SAB)))
    sale('letra-nube','roscon',palabra('roscon',T,SAB))
    for w,z in(('nata','nata'),('crema','crema'),('trufa','cacao'),('solo','naranja')):
        if z==k:sale('letra-nube',w,palabra(w,T,SAB))
    if k=='solo':sale('letra-nube','solo',palabra('solo',SAB['naranja'],SAB))   # letra de masa naranja sobre fondo lima
    for a in CAT_B:
        f,n=a['familia'],a['nombre']
        if not a['archivo'].endswith('.svg'):continue
        s=open(f"{DES}/{a['archivo']}").read()
        if f=='formas':sale(f,n,cambia(s,linea))
        elif f=='marcos' or(f=='separadores' and n in LIN):
            z={**linea,'#B5202E':T['masa']} if osc and f=='separadores' else linea
            if n=='coco':s=s.replace('color="#B5202E"',f'color="{z.get("#B5202E","#B5202E")}"',1);z={**z,'#B5202E':'#B5202E'}   # la lengua de Coco no cambia
            sale(f,n,cambia(s,z))
        elif f=='patrones' and n in GEO:
            mm=dict(m)
            if n=='cocos':mm.pop('#B5202E',0)
            if osc and n in('utensilios','cocos','huellas','corazones'):mm.update({'#FBE0DA':T['masa-luz'],'#F6C3C4':T['masa-luz'],'#FDEEEB':T['masa-luz']})
            sale(f,n,cambia(s,mm))
        elif f in('escenas','esther','juntos') and '<pattern' in s and n.endswith('--oscuro')==osc:sale('dibujos',(f+'-' if f!='esther' else '')+n.replace('--oscuro',''),delantal(s,T))
json.dump(dict(sabores={k:v.get('uso','') for k,v in SAB.items()},piezas=J),open(f'{DES}/sabores/indice.json','w'),ensure_ascii=False,indent=0)
for p_ in sorted(glob.glob(f'{DES}/pegatinas/*.svg')):
    vb=re.search(r'viewBox="([^"]+)"',open(p_).read())[1].split();CAT.append(dict(archivo='pegatinas/'+os.path.basename(p_),familia='pegatinas',nombre=os.path.basename(p_)[:-4],ancho=float(vb[2]),alto=float(vb[3]),uso='Pegatina, compuesta en el hilo de piezas físicas'))
json.dump(CAT,open(f'{DES}/catalogo.json','w'),ensure_ascii=False,indent=0)
from collections import Counter;print(len(CAT),Counter(c['familia'] for c in CAT))
