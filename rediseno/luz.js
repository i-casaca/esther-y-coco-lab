// Luz, relieve y sombra para las fotos de Esther.
// Cada sección con data-luz recibe un lienzo de fondo: escenario, sombra proyectada y producto en relieve.
// Un solo contexto WebGL dibuja todas las secciones; si no hay WebGL2, quedan las fotos recortadas con su sombra CSS.
const VS = `#version 300 es
in vec2 p; uniform vec4 caja; uniform vec2 lienzo, giro; uniform float margen, hondo, rota, relieve; uniform sampler2D N;
out vec2 uv; out vec3 pos;
void main(){ uv = mix(vec2(-margen), vec2(1.+margen), p);
  float h = relieve>0. ? textureLod(N, uv, 2.).b : 0.;
  vec3 q = vec3((uv-.5)*caja.zw, h*hondo);
  float c=cos(rota), s=sin(rota); q.xy = mat2(c,s,-s,c)*q.xy;
  c=cos(giro.x); s=sin(giro.x); q.xz = mat2(c,-s,s,c)*q.xz;
  c=cos(giro.y); s=sin(giro.y); q.yz = mat2(c,-s,s,c)*q.yz;
  float f = 1700./(1700.-q.z); q.xy*=f; pos=q;
  vec2 w = caja.xy + caja.zw*.5 + q.xy;
  gl_Position = vec4(w/lienzo*vec2(2,-2)+vec2(-1,1), 0, 1); }`;
const COMUN = `#version 300 es
precision highp float; in vec2 uv; in vec3 pos; out vec4 o; uniform vec3 pared, luz; uniform vec2 lienzo; uniform float fuerza, tiempo;
float h21(vec2 p){ p=fract(p*vec2(123.34,456.21)); p+=dot(p,p+45.32); return fract(p.x*p.y); }
float vn(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+1.),f.x),f.y); }
float fbm(vec2 p){ float s=0.,a=.5; for(int i=0;i<4;i++){ s+=a*vn(p); p=p*2.03+7.1; a*=.5; } return s; }
`;
// Escenario neutro y continuo. La única tela de la página es un paño doblado bajo la nota de encargo.
const FONDO = COMUN + `uniform vec4 pano;
float pliegue(vec2 p){ float g=fbm(p*vec2(.7,.9)+3.); return g*1.1+.28*sin(p.x*1.6+p.y*2.3+4.*g)+.10*fbm(p*3.5); }
float caja(vec2 q, vec2 m){ vec2 d=abs(q)-m; return length(max(d,0.))+min(max(d.x,d.y),0.); }
void main(){ vec2 px=uv*lienzo; vec3 c=pared;
  vec2 m=(uv-vec2(.56,.56)-luz.xy*.02)*vec2(1.7,2.1); float orilla=smoothstep(0.,.25,uv.y)*smoothstep(1.,.75,uv.y); c=mix(c,vec3(.937,.922,.918),exp(-dot(m,m)*2.)*orilla);   // halo muy suave tras el producto
  if(pano.z>0.){ vec2 q=px-pano.xy-pano.zw*.5; q=mat2(.985,.174,-.174,.985)*q; vec2 on=vec2(fbm(q/90.)-.5,fbm(q/90.+9.)-.5)*16.; float d=caja(q+on,pano.zw*.5);
    float so=1.-smoothstep(-20.,90.,caja(q+on-vec2(22.,34.),pano.zw*.5)); c*=1.-.20*so;
    vec2 p=q/330.; vec2 e=vec2(.014,0); float k=pliegue(p); vec3 n=normalize(vec3(k-pliegue(p+e),k-pliegue(p+e.yx),e.x*3.2));
    vec2 g=(q+n.xy*26.)/44., w=fwidth(g)*1.2, r=smoothstep(.5-w,.5+w,abs(fract(g*.5)*2.-1.)); vec3 t=mix(vec3(.985,.95,.94),vec3(.70,.11,.17),(r.x+r.y)*.5);
    vec2 h=sin(g*70.); t*=1.+.04*h.x*h.y*(1.-smoothstep(.01,.05,max(w.x,w.y)));
    t*=.46+.66*clamp(dot(n,normalize(vec3(-.6+luz.x*.3,-.48+luz.y*.2,.64))),0.,1.); c=mix(c,t,1.-smoothstep(-1.,1.,d)); }
  c+=(h21(gl_FragCoord.xy)-.5)*.008; o=vec4(c,1); }`;
const SOMBRA = COMUN + `uniform sampler2D T; uniform float largo, peso;
float al(vec2 p,float l){ vec2 b=smoothstep(vec2(-.02),vec2(.02),p)*smoothstep(vec2(-.02),vec2(.02),1.-p); return textureLod(T,p,l).a*b.x*b.y; }
void main(){ vec2 d=vec2(.62-luz.x*.5,.34-luz.y*.3)*largo; float s=0.,t=0.,r=h21(gl_FragCoord.xy)*.9;
  for(int i=0;i<16;i++){ float k=(float(i)+r)/16.; float l=2.6+k*4.4; float a=al(uv-d*k,l); s=max(s,a*(1.-k*.72)); t+=a; }
  s=mix(s,t/16.,.55); float toca=al(uv-vec2(.006,.016),3.6)*.5+al(uv-vec2(.014,.05),5.4)*.3;
  float f=1.-(1.-s*.40)*(1.-toca*.6); o=vec4(.17,.085,.09,1.)*clamp(f*peso,0.,1.); }`;
const PIEZA = COMUN + `uniform sampler2D T,N; uniform vec2 giro; uniform float peso, rota, rebote;
void main(){ vec4 t=texture(T,uv); if(t.a<.004) discard; vec3 c=t.rgb/t.a; vec3 m=texture(N,uv).rgb; vec3 n=vec3(m.r*2.-1.,m.g*2.-1.,0.)*.62; n.z=sqrt(max(.03,1.-dot(n.xy,n.xy)));
  float k=cos(rota),s=sin(rota); n.xy=mat2(k,s,-s,k)*n.xy; n=normalize(n+vec3(giro.x,giro.y,0.)*.9);
  vec3 L=normalize(vec3(-.66+luz.x*.9,-.52+luz.y*.7,.56)); float d=dot(n,L), dif=smoothstep(-.35,1.,d);
  vec3 lin=pow(c,vec3(2.2)), p=pow(pared,vec3(2.2)); float lum=dot(lin,vec3(.3,.59,.11));
  vec3 e=lin*(vec3(1.12,1.,.86)*dif*.95+.55) + lin*p*.16*(.35+.65*clamp(n.x*.6+n.y*.8,0.,1.));
  vec3 H=normalize(L+vec3(0,0,1)); float es=pow(max(dot(n,H),0.),46.), bri=smoothstep(.02,.35,lum)*.35+.18; e+=vec3(1.,.95,.86)*es*bri*.45;
  e*=mix(.74,1.,smoothstep(.0,.42,m.b)); e=e/(1.+max(e-.75,0.)*.55);
  c=pow(clamp(e,0.,1.),vec3(1./2.2)); o=vec4(c,1)*t.a*peso; }`;

const rgb = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16) / 255);
const suave = matchMedia('(prefers-reduced-motion: reduce)');

export function enciende() {
  const lz = document.createElement('canvas'), gl = lz.getContext('webgl2', { alpha: false, antialias: true, preserveDrawingBuffer: true });
  if (!gl) return null;
  const prog = fs => { const p = gl.createProgram(); for (const [t, s] of [[gl.VERTEX_SHADER, VS], [gl.FRAGMENT_SHADER, fs]]) { const o = gl.createShader(t); gl.shaderSource(o, s); gl.compileShader(o); if (!gl.getShaderParameter(o, gl.COMPILE_STATUS)) throw Error(gl.getShaderInfoLog(o)); gl.attachShader(p, o); }
    gl.bindAttribLocation(p, 0, 'p'); gl.linkProgram(p); const u = {}; for (let i = gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS); i--;) { const n = gl.getActiveUniform(p, i).name; u[n] = gl.getUniformLocation(p, n); } return { p, u }; };
  let fondo, sombra, pieza; try { fondo = prog(FONDO); sombra = prog(SOMBRA); pieza = prog(PIEZA); } catch (e) { console.error(e); return null; }
  const M = 110, V = [], I = []; for (let y = 0; y <= M; y++) for (let x = 0; x <= M; x++) { V.push(x / M, y / M); if (x < M && y < M) { const a = y * (M + 1) + x; I.push(a, a + 1, a + M + 1, a + 1, a + M + 2, a + M + 1); } }
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(V), gl.STATIC_DRAW);
  gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, new Uint16Array(I), gl.STATIC_DRAW);
  gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0); gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
  const pinta = () => gl.drawElements(gl.TRIANGLES, I.length, gl.UNSIGNED_SHORT, 0);

  const textura = async (src, pre) => { const r = await fetch(src), b = await createImageBitmap(await r.blob(), { premultiplyAlpha: pre ? 'premultiply' : 'none', colorSpaceConversion: 'none' });
    const t = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, t); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, b); gl.generateMipmap(gl.TEXTURE_2D);
    for (const [k, v] of [[gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]]) gl.texParameteri(gl.TEXTURE_2D, k, v); return t; };

  const punt = { x: 0, y: 0, tx: 0, ty: 0 };
  addEventListener('pointermove', e => { if (e.pointerType !== 'mouse' || suave.matches) return; punt.tx = e.clientX / innerWidth * 2 - 1; punt.ty = e.clientY / innerHeight * 2 - 1; pide(); }, { passive: true });

  const salas = [...document.querySelectorAll('[data-luz]')].map(el => {
    const c = document.createElement('canvas'); c.className = 'luz'; c.setAttribute('aria-hidden', 'true'); el.prepend(c);
    const s = { el, c, x: c.getContext('2d'), cerca: false, pared: rgb(el.dataset.luz), pano: el.querySelector('[data-pano]'),
      piezas: [...el.querySelectorAll('[data-pieza]')].map(f => ({ f, img: f.querySelector('img'), peso: f.hidden ? 0 : 1, meta: f.hidden ? 0 : 1, dir: 1, hondo: +f.dataset.hondo || .1, rota: (+f.dataset.rota || 0) * Math.PI / 180, largo: +f.dataset.largo || .5 })) };
    new IntersectionObserver(([e]) => { s.cerca = e.isIntersecting; if (s.cerca && !s.pide) { s.pide = true; s.piezas.forEach(carga); } pide(); }, { rootMargin: '150% 0px' }).observe(el);
    return s;
  });
  async function carga(p) { const u = p.img.getAttribute('src'); try { [p.T, p.N] = await Promise.all([textura(u, true), textura(u.replace('.webp', '-n.webp'), false)]); p.f.classList.add('con-luz'); } catch (e) { console.error(e); } pide(); }

  let pedido = 0, antes = 0;
  const pide = () => { if (!pedido) pedido = requestAnimationFrame(cuadro); };
  function dibuja(s, t) {
    const r = s.el.getBoundingClientRect(), vh = innerHeight; if (r.bottom < -40 || r.top > vh + 40 || !r.width) return;
    const dpr = Math.min(devicePixelRatio || 1, 1.75), e = Math.min(dpr, Math.sqrt(2.6e6 / (r.width * r.height))), W = Math.round(r.width * e), H = Math.round(r.height * e);
    if (s.c.width !== W || s.c.height !== H) { s.c.width = W; s.c.height = H; }
    if (lz.width < W || lz.height < H) { lz.width = Math.max(lz.width, W); lz.height = Math.max(lz.height, H); }
    gl.viewport(0, lz.height - H, W, H); gl.enable(gl.SCISSOR_TEST); gl.scissor(0, lz.height - H, W, H);
    const entra = Math.min(1, Math.max(0, (vh - r.top) / (vh * .9))), fuerza = entra * entra * (3 - 2 * entra), sc = (r.top + r.height / 2 - vh / 2) / vh;
    const usa = (P, caja, margen, x = {}) => { gl.useProgram(P.p); const u = P.u; gl.uniform4f(u.caja, ...caja); gl.uniform2f(u.lienzo, r.width, r.height); gl.uniform1f(u.margen, margen);
      gl.uniform2f(u.giro, ...(x.giro || [0, 0])); gl.uniform1f(u.rota, x.rota || 0); gl.uniform1f(u.hondo, x.hondo || 0); gl.uniform1f(u.relieve, x.relieve || 0);
      gl.uniform3f(u.pared, ...s.pared); gl.uniform3f(u.luz, punt.x, punt.y, 0); gl.uniform1f(u.fuerza, fuerza); gl.uniform1f(u.tiempo, suave.matches ? 4 : t / 1000);
      for (const k of ['peso', 'largo', 'rebote']) if (u[k] && k in x) gl.uniform1f(u[k], x[k]);
      if (x.T) { gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, x.T); gl.uniform1i(u.T, 0); gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, x.N); gl.uniform1i(u.N, 1); } pinta(); };
    const b = s.pano?.getBoundingClientRect(); gl.useProgram(fondo.p); gl.uniform4f(fondo.u.pano, b ? b.left - r.left : 0, b ? b.top - r.top : 0, b ? b.width : 0, b ? b.height : 0);
    usa(fondo, [0, 0, r.width, r.height], 0);
    for (const p of s.piezas) { if (!p.T || p.peso < .004) continue; const b = p.img.getBoundingClientRect(); if (!b.width) continue;
      const k = 1 - p.peso, q = suave.matches ? 0 : k * k, z = 1 - q * .16, w = b.width * z, h = b.height * z, caja = [b.left - r.left + (b.width - w) / 2 + p.dir * q * r.width * .34, b.top - r.top + (b.height - h) / 2, w, h];
      const giro = suave.matches ? [0, 0] : [punt.x * .15 + p.dir * q * .7, -punt.y * .1 + Math.max(-.22, Math.min(.22, sc * .26))], rota = p.rota + (suave.matches ? 0 : sc * -.05 + p.dir * q * .5), x = { T: p.T, N: p.N, giro, rota, peso: Math.min(1, p.peso * 1.6), largo: p.largo, rebote: 1 };
      usa(sombra, caja, .75, x); usa(pieza, caja, 0, { ...x, relieve: 1, hondo: p.hondo * w }); }
    s.x.drawImage(lz, 0, 0, W, H, 0, 0, W, H);
  }
  function cuadro(t) {
    pedido = 0; const dt = Math.min(.05, (t - antes) / 1000 || .016); antes = t; let vivo = false;
    const ac = (a, b, k) => suave.matches ? b : a + (b - a) * (1 - Math.exp(-dt * k));
    punt.x = ac(punt.x, punt.tx, 5); punt.y = ac(punt.y, punt.ty, 5); if (Math.abs(punt.x - punt.tx) + Math.abs(punt.y - punt.ty) > .002) vivo = true;
    for (const s of salas) { if (!s.cerca) continue;
      for (const p of s.piezas) { p.peso = ac(p.peso, p.meta, p.meta ? 4.2 : 7); if (Math.abs(p.peso - p.meta) > .003) vivo = true; else p.peso = p.meta; }
      dibuja(s, t); }
    if (vivo) pide(); 
  }
  addEventListener('scroll', pide, { passive: true }); addEventListener('resize', pide); document.addEventListener('visibilitychange', pide); suave.addEventListener('change', pide);
  document.documentElement.classList.add('gl'); pide();
  return { muestra(el, nombre, dir) { const s = salas.find(s => s.el === el); for (const p of s.piezas) { const si = p.f.dataset.pieza === nombre; if (si) p.dir = dir; else if (p.meta) p.dir = -dir; p.meta = +si; } pide(); }, pide };
}
