import json,re,os,sys
T=os.path.dirname(os.path.abspath(__file__))+'/';L=os.path.dirname(T[:-1])+'/';A=json.load(open(L+'catalogo.json'))
for a in A:
    if a['archivo'].endswith('.svg'):
        s=open(L+a['archivo']).read();k=re.sub(r'\W','',a['archivo'])
        for i in set(re.findall(r'id="([^"]+)"',s)):s=s.replace(f'id="{i}"',f'id="{k}{i}"').replace(f'url(#{i})',f'url(#{k}{i})')
        a['svg']=s.replace('<svg ','<svg aria-hidden="true" ',1)
import ast;_e=open(T+'exporta.py').read();GEO=re.search(r"GEO='([^']+)'",_e)[1].split();LIN=re.search(r"LIN='([^']+)'",_e)[1].split()
C=json.load(open(sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'origen','accent.json')))
q=lambda k,z='figura':C[k][z]
COMB=[
 dict(f=q('crema','fondo'),t='Blandas y línea: nube de crema, Esther y destellos',p=[['blandas/nube-larga.svg',4,44,92,0,'','crema'],['blandas/destellos.svg',58,8,34,0,'','crema'],['juntos/los-dos.svg',16,8,62,0,'','crema']]),
 dict(f=q('cacao','fondo'),t='Trufa: todo cambia con el sabor, también el volumen',p=[['blandas/bollo.svg',5,14,90,0,'','cacao'],['formas/sombra.svg',20,64,66,0,'#230802'],['fotos/huesitos.webp',18,26,64],['blandas/destello.svg',74,8,20,10,'','crema'],['coco/corre--oscuro.svg',6,68,50]]),
 dict(f=q('fresa','fondo'),t='Tartaleta: nube, sombra, Esther empujando y sello',p=[['formas/nube--plana.svg',8,10,92,0,q('fresa','figura-clara')],['formas/sombra.svg',24,67,72,0,q('fresa','sombra')],['fotos/tartaleta.webp',30,25,66],['escenas/empuja-tartaleta.svg',-2,46,44],['sellos/hecho-en-casa--rojo.svg',70,10,25,9]]),
 dict(f=q('lima','fondo'),t='Chocolate y Lima: rayos, Coco y dos rodajas',p=[['formas/rayos.svg',2,8,96,0,q('lima','figura-clara')],['formas/sombra.svg',14,58,74,0,q('lima','sombra')],['fotos/lima.webp',14,20,72],['ingredientes/lima-rodaja.svg',6,10,17,-12],['escenas/coco-huele-lima.svg',34,66,58]]),
 dict(f='#4A2418',t='Gran Tarta: estrella suave y dibujo para fondo oscuro',p=[['formas/estrella-suave--plana.svg',6,14,88,0,q('cacao')],['formas/sombra.svg',20,62,70,0,'#230802'],['fotos/gran.webp',20,20,66],['coco/salta--oscuro.svg',4,66,48],['sellos/feliz-cumple--blanco.svg',68,68,26,-8]]),
 dict(f=q('crema','fondo'),t='Corona: disco con la línea movida, almendras y Coco asomado',p=[['formas/disco--desfase.svg',8,8,84,0,q('crema')],['tramas/almendra-caida.svg',0,4,100],['formas/sombra.svg',14,60,74,0,q('crema','sombra')],['fotos/corona.webp',14,20,72],['coco/asoma.svg',30,70,40]]),
 dict(f=q('mora','fondo'),t='Bosque Rojo: forma de vichy y nada más de vichy',p=[['formas/margarita--vichy.svg',6,9,88,0,q('mora')],['formas/sombra.svg',16,58,70,0,q('mora','sombra')],['fotos/bosque.webp',16,24,68],['escenas/coco-corre-frambuesa.svg',36,70,56]]),
 dict(f=q('lima','fondo'),t='Roscón solo: peana, corona y fruta escarchada',p=[['formas/sol--plana.svg',8,6,84,0,q('lima','figura-clara')],['formas/peana.svg',6,4,88,0,q('lima')],['fotos/roscon-solo.webp',19,20,62],['coco/con-corona.svg',60,62,32],['ingredientes/fruta-escarchada.svg',8,84,26,-8]])]
open(L+'datos.js','w').write('const C='+json.dumps(C,ensure_ascii=False)+';\nconst GEO='+json.dumps(GEO)+',LIN='+json.dumps(LIN)+';\nconst COMB='+json.dumps(COMB,ensure_ascii=False)+';\nconst A=[\n'+',\n'.join(json.dumps(a,ensure_ascii=False) for a in A)+'];\n')
open(L+'index.html','w').write(open(T+'index.src.html').read())
