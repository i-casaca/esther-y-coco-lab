from objetos import *
def mano_d(x,y,rot,f=1):return f'<g transform="translate({x} {y}) scale({f} 1) rotate({rot})">{mano()}</g>'
# 10 · Esther amasa en su mesa, Coco a los pies
mesa=(d('M112 420V604M130 420V604M590 420V604M608 420V604')+b('112,420 112,606 / 130,606 / 130,420')+b('590,420 590,606 / 608,606 / 608,420'))
s=svg(720,640,'10',
 g('estante',d('M40 196H236V207H40Z','av'),l('66,206 66,222 58,230'),l('206,206 206,222 214,230'),
   poner('tarro',76,151,.78),poner('tarro-cucharas',136,138,.78),poner('tarro',194,155,.7)),
 g('colgador',l('492,70 676,70',stroke_width=3.4),d('M520 70v10M566 70v10M612 70v10M652 70v10'),
   f'<g transform="translate(520 142) rotate(180)" stroke-width="2.1">{OB["varillas"][2].replace("translate(35 76)","translate(0 0)")}</g>',
   poner('cuchara-madera',566,142,.84,180),poner('espatula',612,140,.8,180),poner('cortapastas',652,104,.62)),
 g('piernas',at(334,594,0,f'<g transform="scale(-1 1)">{zueco}</g>'),at(388,594,0,zueco),b('312,400 314,500 320,586 / 350,586 / 356,500 360,440 / 364,500 372,586 / 402,586 / 408,500 408,400'),
   v('306,400 304,486 / 330,494 390,494 416,486 / 414,400Z')),
 g('cuerpo',at(360,214,0,cuerpofrente(192,False))),
 g('cabeza',at(360,214,4,cabezafrente('abajo','sonrie',1))),
 g('mesa',mesa,d('M88 384H632L676 410H44Z','av'),d('M44 410H676V426H44Z','av'),l('96,418 240,418',stroke_width=1.4),l('470,418 610,418',stroke_width=1.4)),
 g('harina-mesa',f'<path d="{P("O262,398 300,390 360,388 430,391 470,398 440,405 360,407 290,405")}" fill="#fff" stroke="none"/>',d('M246 394h.1M484 394h.1M498 400h.1M232 401h.1M478 404h.1',stroke='#fff',stroke_width=4)),
 g('cosas',poner('harina',136,338,.86),poner('huevera',214,370,.62),poner('bol-varillas',562,340,.84),poner('fresa',496,388,.34,24),poner('fresa',514,394,.34,-60),poner('fresa',478,392,.3,80)),
 g('masa',d('M304 394C300 372 318 362 338 366C350 358 372 358 384 365C404 360 422 372 417 394C414 404 308 404 304 394Z','a'),l('330,378 342,384 352,378',stroke_width=1.6),l('372,376 384,383 394,377',stroke_width=1.6)),
 g('brazo-atras',b('414,238 428,276 432,316 422,344 396,374 / 384,359 / 400,334 402,312 398,286 396,262')+l('402,342 415,356'),mano_d(392,364,48,-1)),
 g('brazo-delante',b('306,238 292,276 288,316 298,344 324,374 / 336,359 / 320,334 318,312 322,286 324,262')+l('318,342 305,356'),mano_d(328,364,48)),
 g('coco',espejo(1016,at(508,606,0,cocosentado('lengua','arriba',-20)))),
 g('polvo',d('M268 360h.1M286 346h.1M450 352h.1M466 366h.1M438 338h.1',stroke='#fff',stroke_width=4.4)),
 d('M30 606H84M150 606H300M430 606H440M578 606H586M630 606H692',stroke_width=1.6))
open('10-alma.svg','w').write(s)
# 7 · pone un bombon arriba, hacia la izquierda
s=svg(340,520,'7',espejo(340,
 g('pierna-atras',at(72,478,30,zueco),b('114,330 112,390 96,432 64,466 / 88,488 / 128,452 150,404 156,340')),
 g('brazo-atras',b('160,214 200,234 236,238 270,232 / 274,249 / 236,258 196,254 160,240'),at(270,240,-4,mano())),
 g('pierna-delante',at(196,488,0,zueco),b('122,334 148,374 166,420 176,480 / 210,478 / 208,414 196,362 174,324')),
 g('cuerpo',at(134,320,4,torso())),
 g('cabeza',at(146,204,12,cabeza('abajo','sonrie'))),
 g('bombon',poner('bombon',304,247,.46)),
 g('brazo-delante',b('120,216 130,250 156,274 206,276 266,264 / 263,246 / 208,257 172,254 158,238 152,214 140,202 124,204 120,216')+l('250,268 247,249'),at(264,255,-8,manita()))))
open('7-ferrero.svg','w').write(s)
# 8 · Coco huele la lima y pone cara de acido, hacia la izquierda
s=svg(300,210,'8',espejo(300,
 at(104,200,0,cocoperfil('pie','acido','acido',cab=(54,-90,-16))),
 g('lima',poner('lima-rodaja',232,160,.72,-8),f'<g transform="translate(232 196)">{l("-24,2 24,2",stroke_width=1.5)}</g>'),
 g('soplo',l('206,112 216,104 212,96 222,88'),l('222,118 232,110 228,102 238,94')),
 g('tirita',l('128,62 122,52'),l('146,54 145,42'),l('164,56 170,46'))))
open('8-lima.svg','w').write(s)
# 9 · Coco corre con una frambuesa en la boca, hacia la izquierda
fr=f'<g transform="translate(44 17) rotate(12) scale(.36) translate(-50 -40)" stroke-width="5.2">{OB["frambuesa"][2]}</g>'
s=svg(300,190,'9',espejo(300,at(128,176,0,cocoperfil('corre','nada','feliz',extra=fr)),
 g('soplo',l('10,96 30,94'),l('4,116 26,115'),l('14,136 32,136'))))
open('9-bosque.svg','w').write(s)
