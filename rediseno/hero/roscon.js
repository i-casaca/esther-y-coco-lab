// Roscón 3D hecho por código: masa, relleno y cobertura son piezas separadas.
// Uso: const r = await creaRoscon(canvas, { mantel, quieto }); r.momento(i); r.entra();
import * as THREE from './three.module.min.js';
import { MOMENTOS, CREMAS, ESCENA } from './datos.js';

const TAU = Math.PI * 2, { sin, cos, abs, max, min, PI, sqrt, pow } = Math;
const R = 1.5;                       // radio del aro
const CORTE = [1.24, 1.9];           // ángulos del trozo que se separa
const clamp = (x, a = 0, b = 1) => min(b, max(a, x));
const mix = (a, b, t) => a + (b - a) * t;
const paso = (a, b, x) => { const t = clamp((x - a) / (b - a)); return t * t * (3 - 2 * t); };
const azar = (s => () => ((s = Math.imul(s ^ (s >>> 15), 2246822519) + 0x6d2b79f5 | 0) >>> 0) / 4294967296)(20270106);
const C = h => new THREE.Color(h);
const respira = () => new Promise(r => setTimeout(r));   // deja pintar al loader entre piezas

/* ---------- Sombras: borde nítido al contacto y blando a distancia (PCSS) ---------- */
THREE.ShaderChunk.shadowmap_pars_fragment = THREE.ShaderChunk.shadowmap_pars_fragment
  .replace('float getShadow(', `
  vec2 disco( int i, float f ) { float r = sqrt( ( float( i ) + .5 ) / float( MUESTRAS ) ), t = float( i ) * 2.39996 + f; return r * vec2( cos( t ), sin( t ) ); }
  float lineal( float z ) { return 6. * 26. / ( 26. - z * 20. ); }
  float blanda( sampler2D m, vec2 uv, float z ) {
    float f = 6.28318 * fract( 52.9829189 * fract( dot( gl_FragCoord.xy, vec2( .06711056, .00583715 ) ) ) ), s = 0., n = 0., L = lineal( z );
    for ( int i = 0; i < MUESTRAS; i ++ ) { float b = unpackRGBAToDepth( texture2D( m, uv + disco( i, f ) * .03 ) ); if ( b < z ) { s += lineal( b ); n += 1.; } }
    if ( n < .5 ) return 1.;
    float w = clamp( ( L - s / n ) / ( s / n ) * .13, .0012, .035 ), v = 0.;
    for ( int i = 0; i < MUESTRAS; i ++ ) v += step( z, unpackRGBAToDepth( texture2D( m, uv + disco( i, f ) * w ) ) );
    return v / float( MUESTRAS );
  }
  float getShadow(`)
  .replace('#if defined( SHADOWMAP_TYPE_PCF )', '#if defined( MUESTRAS )\n shadow = blanda( shadowMap, shadowCoord.xy, shadowCoord.z );\n#elif defined( SHADOWMAP_TYPE_PCF )');

/* ---------- Masa ---------- */
const centro = u => R + 0.045 * sin(2 * u + 0.4) + 0.022 * sin(3 * u + 2);
// Punto de la corteza. u: vuelta al aro; v: vuelta a la sección (0 = fuera, PI/2 = arriba)
function masa(u, v, o, extra = 0) {
  const a = 1 + 0.045 * sin(3 * u + 0.6) + 0.032 * sin(5 * u + 2) + 0.016 * sin(11 * u + 1);
  const c = cos(v), s = sin(v), cu = cos(u), su = sin(u);
  const n = 0.02 * sin(7 * u + 2.5 * v) * s * s + 0.013 * sin(13 * u - 3 * v + 1) * s * s + extra;
  const rad = centro(u) + (0.74 * a + n) * c;
  const y = s > 0 ? (0.68 * a + n) * s : 0.58 * s * (1 - 0.2 * s * s) + n * s;
  return o.set(rad * cu, y, rad * su);
}

// Malla de una superficie paramétrica, con normales exactas (así los cortes no dejan costura)
function malla(fn, u0, u1, v0, v1, nu, nv, pinta, e = 0.004) {
  const P = [], N = [], U = [], K = [], I = [];
  const p = new THREE.Vector3(), a = p.clone(), b = p.clone(), a2 = p.clone(), b2 = p.clone(), c = new THREE.Color();
  for (let i = 0; i <= nu; i++) for (let j = 0; j <= nv; j++) {
    const u = mix(u0, u1, i / nu), v = mix(v0, v1, j / nv);
    fn(u, v, p); fn(u + e, v, a); fn(u - e, v, a2); fn(u, v + e, b); fn(u, v - e, b2);
    a.sub(a2); b.sub(b2); b.cross(a).normalize();
    P.push(p.x, p.y, p.z); N.push(b.x, b.y, b.z); U.push(u / TAU, v / TAU);
    if (pinta) { pinta(u, v, c); K.push(c.r, c.g, c.b); }
    if (i < nu && j < nv) { const k = i * (nv + 1) + j, l = k + nv + 1; I.push(k, k + 1, l, k + 1, l + 1, l); }
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3));
  g.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3));
  g.setAttribute('uv', new THREE.Float32BufferAttribute(U, 2));
  if (pinta) g.setAttribute('color', new THREE.Float32BufferAttribute(K, 3));
  g.setIndex(I);
  return g;
}
// Tapa plana de un corte radial, en abanico desde el centro de la sección
function tapa(fn, u, v0, v1, yc, n = 40) {
  const P = [], U = [], I = [], p = new THREE.Vector3(), q = centro(u);
  const mete = (x, y, z) => { P.push(x, y, z); U.push((Math.hypot(x, z) - 0.7) * 0.6, y * 0.6 + 0.4); };
  mete(q * cos(u), yc, q * sin(u));
  for (let j = 0; j <= n; j++) { fn(u, mix(v0, v1, j / n), p); mete(p.x, p.y, p.z); if (j) I.push(0, j, j + 1); }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3));
  g.setAttribute('uv', new THREE.Float32BufferAttribute(U, 2));
  g.setIndex(I); g.computeVertexNormals();
  return g;
}


/* ---------- Texturas ---------- */
const cargador = new THREE.TextureLoader();
const tex = (f, srgb) => cargador.loadAsync(new URL('tex/' + f, import.meta.url).href).then(t => { t.flipY = false; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 8; if (srgb) t.colorSpace = THREE.SRGBColorSpace; return t; });
function lienzo(w, pinta, srgb = true) {
  const c = document.createElement('canvas'); c.width = c.height = w; pinta(c.getContext('2d'), w);
  const t = new THREE.CanvasTexture(c); t.anisotropy = 16; t.wrapS = t.wrapT = THREE.RepeatWrapping; if (srgb) t.colorSpace = THREE.SRGBColorSpace; return t;
}
// Un cuadro vichy tejido: las franjas mezcladas llevan la sarga en diagonal
const texVichy = () => lienzo(512, (x, w) => {
  const d = x.createImageData(w, w), A = C(ESCENA.hilo), B = C(ESCENA.cuadro), g = c => [c.r, c.g, c.b].map(k => pow(k, 1 / 2.2) * 255), a = g(A), b = g(B);
  for (let j = 0; j < w; j++) for (let i = 0; i < w; i++) {
    const urd = (i >> 2) % 2 === (j >> 2) % 2 ? 1 : 0, sarga = ((i + j) >> 2) % 4 < 2 ? 1 : 0;
    const f1 = i < w / 2 ? 1 : 0, f2 = j < w / 2 ? 1 : 0, t = f1 + f2 === 2 ? 1 : f1 + f2 === 1 ? 0.28 + 0.44 * sarga : 0;
    const h = 0.9 + 0.1 * urd + (azar() - 0.5) * 0.07, k = (j * w + i) * 4;
    for (let n = 0; n < 3; n++) d.data[k + n] = mix(a[n], b[n], t) * h; d.data[k + 3] = 255;
  }
  x.putImageData(d, 0, 0);
});
const texHilo = () => lienzo(128, (x, w) => {
  const d = x.createImageData(w, w), q = 16;
  for (let j = 0; j < w; j++) for (let i = 0; i < w; i++) {
    const a = (i % q) / q - 0.5, b = (j % q) / q - 0.5, v = ((i / q | 0) + (j / q | 0)) % 2, k = (j * w + i) * 4;
    d.data[k] = 128 + (v ? a : a * 0.35) * 190 + (azar() - 0.5) * 24; d.data[k + 1] = 128 + (v ? b * 0.35 : b) * 190 + (azar() - 0.5) * 24; d.data[k + 2] = 235; d.data[k + 3] = 255;
  }
  x.putImageData(d, 0, 0);
}, false);
// Grano de las cremas: relieve suave y, en la pastelera, motas de vainilla
const texGrano = () => lienzo(256, (x, w) => { x.fillStyle = '#808080'; x.fillRect(0, 0, w, w); x.filter = 'blur(2.5px)';
  for (let i = 0; i < 900; i++) { const g = azar() > 0.5 ? 255 : 0; x.fillStyle = `rgba(${g},${g},${g},${0.05 + azar() * 0.16})`; x.beginPath(); x.ellipse(azar() * w, azar() * w, 2 + azar() * 9, 2 + azar() * 5, azar() * PI, 0, TAU); x.fill(); } }, false);
const texVainilla = () => lienzo(512, (x, w) => { x.fillStyle = '#fff'; x.fillRect(0, 0, w, w);
  for (let i = 0; i < 26; i++) { x.fillStyle = `rgba(70,38,14,${0.35 + azar() * 0.5})`; x.beginPath(); x.ellipse(azar() * w, azar() * w, 1.2 + azar() * 1.5, 1 + azar(), azar() * 3, 0, TAU); x.fill(); } });
// La ventana: lo que da forma a la luz
const texVentana = () => lienzo(512, (x, w) => {
  x.fillStyle = '#000'; x.fillRect(0, 0, w, w); x.filter = 'blur(9px)'; x.fillStyle = '#fff';
  x.fillRect(w * 0.04, w * 0.02, w * 0.92, w * 0.96); x.fillStyle = '#1c1210';
  for (const k of [0.27, 0.73]) { x.fillRect(w * k - 9, 0, 18, w); x.fillRect(0, w * k - 9, w, 18); }
});

/* ---------- Rellenos ---------- */
const ALTO = 0.46, ONDAS = 19;
let surco = 0;                       // profundidad del surco en el último punto calculado
const fase = u => { const f = u * ONDAS / TAU + 0.16 * sin(u * 3 + 1) + 0.1 * sin(u * 7); return f; };
const FORMAS = {
  // Manga pastelera: conchas que se montan unas sobre otras, con estrías de boquilla
  manga(u, v, o, suave = 0) {
    const c = cos(v), s = sin(v), f = fase(u), U = u - 0.055 * s, i = Math.floor(f), k = f - i, r = 0.5 + 0.5 * sin(((i % ONDAS + ONDAS) % ONDAS) * 12.9898 + 4);
    const bulto = max(0.16, pow(k, 0.42) * pow(1 - k, 0.62) * 1.95);
    const e = k * mix(3.1, 2.2, suave) + Math.atan2(s, abs(c)) * 1.05 + 0.55 * k * k + r, estria = pow(0.5 - 0.5 * cos(TAU * e), mix(0.55, 0.8, suave));
    const d = ((0.16 + 0.06 * r) * bulto + mix(0.058, 0.05, suave) * estria * min(1, bulto * 1.2)) * (0.35 + 0.65 * abs(c)) + 0.02 * sin(u * 5 + 1);
    surco = clamp(1.15 - bulto * 0.55 - estria * 0.62) * mix(1, 0.85, suave);
    const rad = centro(u) + (0.67 + d) * Math.sign(c) * pow(abs(c), 0.7);
    return o.set(rad * cos(U), ALTO / 2 - 0.02 + (0.25 + d * 0.62) * s, rad * sin(U));
  },
  // Crema pastelera: la misma manga con boquilla ancha, estrías más blandas y más cuerpo
  lisa(u, v, o) { FORMAS.manga(u, v, o, 1); o.y -= 0.02 * max(0, cos(v)); return o; },
};
function cierra(P, K, I) {
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3));
  g.setAttribute('color', new THREE.Float32BufferAttribute(K, 3));
  g.setIndex(I); g.computeVertexNormals(); return g;
}
// Almendra laminada: lágrima fina con el borde tostado
function geoAlmendra() {
  const P = [], K = [], I = [], M = 20, aros = [0, 0.5, 0.84, 1], tonos = ['#f6dfb4', '#f3d6a2', '#dfae6a', '#8a4a1c'].map(C);
  aros.forEach((r, a) => { for (let i = 0; i < M; i++) { const t = i / M * TAU;
    const punta = 1 - 0.42 * pow(max(0, cos(t)), 2) * abs(sin(t)) * 1.6;
    P.push(cos(t) * 0.125 * r, 0.014 * (1 - r * r) + 0.018 * r * r * cos(t) ** 2, sin(t) * 0.078 * punta * r);
    K.push(tonos[a].r, tonos[a].g, tonos[a].b);
    if (a) { const j = (i + 1) % M, x = a * M, y = x - M; I.push(y + i, x + j, x + i, y + i, y + j, x + j); } } });
  return cierra(P, K, I);
}


// Bulto irregular: guindas partidas y trozos de fruta
function geoBulto(sx, sy, sz, rug, sem) {
  const g = new THREE.SphereGeometry(1, 40, 28), p = g.attributes.position;
  for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i), z = p.getZ(i);
    const k = 1 + rug * (sin(x * 3.1 + sem) * cos(z * 2.7 + sem * 2) + 0.5 * sin(y * 6 + x * 5 + sem) + 0.25 * sin(z * 11 + x * 9));
    p.setXYZ(i, x * sx * k, y * sy * k * (y < 0 ? 0.5 : 1), z * sz * k); }
  g.computeVertexNormals(); return g;
}
function geoGrano() { const g = new THREE.IcosahedronGeometry(1, 1), p = g.attributes.position;
  for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i), z = p.getZ(i), k = 1 + 0.28 * sin(x * 5 + 1) * cos(y * 4 + z * 3); p.setXYZ(i, x * k, y * k * 0.85, z * k); }
  g.computeVertexNormals(); return g; }

const enCorte = u => { u = ((u % TAU) + TAU) % TAU; return u > CORTE[0] && u < CORTE[1]; };
const dist = (a, b) => abs(((a - b + PI) % TAU + TAU) % TAU - PI);
const cercaDeCorte = (u, m) => CORTE.some(c => dist(u, c) < m);

// Pliegues de la tela: unas pocas arrugas largas, nunca bajo el roscón
const PLIEGUES = [[-9, -4.5, 1.5, -6.2, 0.34, 0.5], [-8.5, 1.2, -2.9, 4.6, 0.26, 0.42], [3.6, -2.4, 12, 1.8, 0.3, 0.46], [1.2, 4.1, 9, 6.2, 0.24, 0.5], [-12, -1, -4.4, -2.6, 0.3, 0.55], [-3, 5.2, 1, 9, 0.2, 0.45], [4, -7, 14, -5, 0.4, 0.7], [-14, -9, -2, -11, 0.45, 0.8]];
function tela(x, z) {
  let y = 0.018 * sin(x * 0.9 + z * 0.5) + 0.014 * sin(z * 1.3 - x * 0.4 + 2);
  for (const [x0, z0, x1, z1, h, w] of PLIEGUES) {
    const dx = x1 - x0, dz = z1 - z0, t = ((x - x0) * dx + (z - z0) * dz) / (dx * dx + dz * dz), k = clamp(t);
    const d = ((x - x0) * dz - (z - z0) * dx) / Math.hypot(dx, dz) + 0.35 * sin(t * 4 + x0), cae = paso(-0.12, 0.3, t) * (1 - paso(0.6, 1.15, t));
    const q = d / (w * (0.6 + 0.6 * k)); y += h * cae * Math.exp(-q * q * (q > 0 ? 1 : 2.6));
  }
  return y * paso(2.45, 3.5, Math.hypot(x, z));
}

// Luz que entra en la materia: suaviza el paso a sombra y lo tiñe
// Brillos acotados antes de suavizar bordes: sin esto saltan puntos blancos en la silueta
THREE.ShaderChunk.opaque_fragment = THREE.ShaderChunk.opaque_fragment.replace('vec4( outgoingLight,', 'vec4( min( outgoingLight, vec3( 1.7 ) ),');
const entraLuz = (m, r, g, b) => { m.onBeforeCompile = s => { s.fragmentShader = s.fragmentShader.replace('#include <lights_physical_pars_fragment>', THREE.ShaderChunk.lights_physical_pars_fragment
  .replace('vec3 irradiance = dotNL * directLight.color;', `vec3 sss = vec3( ${r}, ${g}, ${b} ); vec3 irradiance = pow( saturate( ( vec3( dot( geometryNormal, directLight.direction ) ) + sss ) / ( 1. + sss ) ), vec3( 1.25 ) ) * directLight.color;`))
  // En la silueta el brillo rasante se queda en el color del material: sin puntos blancos en el borde
  .replace('#include <opaque_fragment>', 'outgoingLight = min( outgoingLight, mix( diffuseColor.rgb * 1.05, vec3( 1.7 ), smoothstep( .04, .32, abs( dot( normalize( vNormal ), normalize( vViewPosition ) ) ) ) ) );\n#include <opaque_fragment>'); };
  m.customProgramCacheKey = () => `sss${r}${g}${b}`; return m; };

export async function creaRoscon(canvas, { quieto = false, mantel = false, movil = matchMedia('(pointer: coarse)').matches, avance = () => {}, alCambiar = () => {} } = {}) {
  const gl = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: !mantel, powerPreference: 'high-performance' });
  gl.toneMapping = THREE.ACESFilmicToneMapping; gl.toneMappingExposure = 1.12;
  gl.shadowMap.enabled = true; gl.shadowMap.type = THREE.BasicShadowMap;
  const escena = new THREE.Scene(), camara = new THREE.PerspectiveCamera(24, 1, 2, 80);
  const fondo = C(ESCENA.fondo).multiplyScalar(0.3);
  if (mantel) { escena.background = fondo; escena.fog = new THREE.Fog(fondo, 17, 33); }
  const pide = ['corteza-color.webp', 'corteza-normal.webp', 'miga-color.webp', 'miga-normal.webp'];
  let hechas = 0; const [tc, tn, mc, mn] = await Promise.all(pide.map((f, i) => tex(f, i % 2 === 0).then(t => (avance(0.15 + 0.45 * ++hechas / 4), t))));

  /* Luz. Plató neutro: una caja grande arriba a la izquierda y mucho rebote. Con mantel: ventana baja */
  if (!mantel) {
    const s = new THREE.Scene(), g = new THREE.BoxGeometry();
    const caja = (i, p, e, lado) => { const m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ color: C('#fffaf4').multiplyScalar(i), side: lado || THREE.FrontSide })); m.position.set(...p); m.scale.set(...e); s.add(m); };
    caja(0.62, [0, 0, 0], [20, 12, 20], THREE.BackSide); caja(13, [-6.5, 5, -5], [4, 2.4, 4]); caja(3.2, [2, 5.9, 2], [7, 0.1, 5]); caja(3, [8.5, 1.5, 4], [0.2, 5, 6]); caja(0.06, [0, 0.5, 9.8], [20, 2, 0.1]);
    const pm = new THREE.PMREMGenerator(gl); escena.environment = pm.fromScene(s, 0.03).texture; pm.dispose();
  } else {
    const s = new THREE.Scene(), g = new THREE.BoxGeometry();
    const caja = (col, i, p, e, lado) => { const m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ color: C(col).multiplyScalar(i), side: lado || THREE.FrontSide })); m.position.set(...p); m.scale.set(...e); s.add(m); };
    caja('#5a1a1c', 0.5, [0, 0, 0], [20, 12, 20], THREE.BackSide);
    for (const [x, z] of [[-8.6, -6], [-6.4, -8.2]]) for (const y of [2.2, 4.6]) caja(ESCENA.luz, 17, [x, y, z], [1.9, 2, 1.9]);
    caja('#ffe6cf', 1.5, [0, 5.9, 1], [9, 0.1, 7]);
    caja(ESCENA.relleno, 2.1, [7, 1.5, 8], [5, 5, 0.2]);
    const pm = new THREE.PMREMGenerator(gl); escena.environment = pm.fromScene(s, 0.02).texture; pm.dispose();
  }
  const sol = new THREE.SpotLight(mantel ? ESCENA.luz : '#fff0da', 1, 0, 0.46, 1, 0), KEY = mantel ? 7.2 : 4.9, REB = mantel ? 1.6 : 1.1, ENV = mantel ? 0.8 : 0.64;
  sol.position.set(...(mantel ? [-8.6, 8.6, -7.6] : [-7.4, 11.4, -4.6])); sol.target.position.set(0.2, 0, 0.1); if (mantel) sol.map = texVentana();
  sol.castShadow = true; sol.shadow.mapSize.setScalar(movil ? 1024 : 2048); sol.shadow.camera.near = 6; sol.shadow.camera.far = 26; sol.shadow.bias = -0.0012; sol.shadow.normalBias = 0.02;
  const rebote = new THREE.DirectionalLight(mantel ? '#ffd9c4' : '#fff4ea', 1.25); rebote.position.set(5, 4.5, 9); escena.add(sol, sol.target, rebote);
  // El color del fondo rebota en la parte baja de la pieza
  const suelo = new THREE.HemisphereLight('#fff6ec', '#efe0dc', mantel ? 0 : 0.7); escena.add(suelo);

  const F = THREE.MeshPhysicalMaterial, S = THREE.MeshStandardMaterial, D = m => { m.defines = { ...m.defines, MUESTRAS: movil ? 10 : 18 }; return m; };
  const V = k => new THREE.Vector2(k, k);
  const mCorteza = D(entraLuz(new F({ map: tc, color: mantel ? new THREE.Color(1.3, 1.16, 1) : new THREE.Color(0.97, 0.74, 0.42), normalMap: tn, normalScale: V(1), roughness: 0.56, clearcoat: 0.62, clearcoatRoughness: 0.24, clearcoatNormalMap: tn, clearcoatNormalScale: V(0.55) }), '.16', '.07', '.03'));
  const mMiga = D(entraLuz(new S({ map: mc, normalMap: mn, normalScale: V(1.1), color: mantel ? '#fff' : '#fff4e6', roughness: 1, side: THREE.DoubleSide }), '.5', '.36', '.18'));
  const mAlmendra = D(entraLuz(new S({ vertexColors: true, roughness: 0.5, side: THREE.DoubleSide }), '.4', '.28', '.15'));
  const mAzucar = D(entraLuz(new F({ color: '#ffffff', roughness: 0.45, emissive: '#ffe2cc', emissiveIntensity: 0.3 }), '.6', '.5', '.42'));
  const con = (g, m, sombra = true) => { const x = new THREE.Mesh(g, m); x.castShadow = sombra; x.receiveShadow = true; return x; };

  if (mantel) {
    const g = new THREE.PlaneGeometry(44, 36, movil ? 190 : 330, movil ? 155 : 270); g.rotateX(-PI / 2); g.translate(0, 0, -5);
    const p = g.attributes.position, uv = g.attributes.uv, K = new Float32Array(p.count * 3);
    for (let i = 0; i < p.count; i++) { const x = p.getX(i), z = p.getZ(i), q = 0.24; p.setY(i, tela(x, z)); uv.setXY(i, (x * cos(q) - z * sin(q)) / 1.15, (x * sin(q) + z * cos(q)) / 1.15);
      const r = Math.hypot(x, z), ao = mix(0.16, 1, paso(1.5, 2.9, r)) * mix(1, 0.5, paso(5, 15, r)); K.fill(ao, i * 3, i * 3 + 3); }
    g.setAttribute('color', new THREE.BufferAttribute(K, 3)); g.computeVertexNormals();
    const h = texHilo(); h.repeat.setScalar(5);
    escena.add(con(g, D(new F({ map: texVichy(), color: new THREE.Color(0.33, 0.25, 0.28), vertexColors: true, normalMap: h, normalScale: V(0.55), roughness: 0.94, sheen: 0.3, sheenRoughness: 0.5, sheenColor: C('#ff6a5a'), envMapIntensity: 0.7 })), true));
  }
  else {
    // Suelo invisible: solo recibe la sombra. Debajo, el contacto
    const sm = D(new THREE.ShadowMaterial({ color: '#2b0d08', opacity: 0.2 })), p = new THREE.Mesh(new THREE.PlaneGeometry(40, 40, 20, 20), sm); p.rotation.x = -PI / 2; p.receiveShadow = true; escena.add(p);
    const t = lienzo(256, (x, w) => { const g = x.createRadialGradient(w / 2, w / 2, w * 0.1, w / 2, w / 2, w / 2); for (const [a, b] of [[0, 0.3], [0.45, 0.5], [0.58, 0.24], [0.74, 0.06], [1, 0]]) g.addColorStop(a, `rgba(43,20,16,${b})`); x.fillStyle = g; x.fillRect(0, 0, w, w); });
    const c = new THREE.Mesh(new THREE.PlaneGeometry(6.6, 6.6), new THREE.MeshBasicMaterial({ map: t, transparent: true, depthWrite: false, toneMapped: false })); c.rotation.x = -PI / 2; c.position.y = 0.004; escena.add(c);
  }
  await respira();

  /* Roscón: dos tramos (aro y trozo), cada uno con base, relleno y tapa */
  const giro = new THREE.Group(); escena.add(giro);
  const BASE = 0.46, tramos = [], cortes = [], planos = [];
  for (const [u0, u1] of [[CORTE[1], CORTE[0] + TAU], CORTE]) {
    const g = new THREE.Group(), base = new THREE.Group(), relleno = new THREE.Group(), tapaG = new THREE.Group(), nu = Math.round((u1 - u0) * 62);
    g.position.y = BASE; g.add(base, relleno, tapaG); giro.add(g);
    for (const [dest, a, b, yc] of [[tapaG, 0, PI, 0.28], [base, PI, TAU, -0.18]]) {
      dest.add(con(malla(masa, u0, u1, a, b, nu, 40), mCorteza));
      for (const u of [u0, u1]) { const t = con(tapa(masa, u, a, b, yc), mMiga); cortes.push(t); dest.add(t); }
      const plano = (u, v, o) => { masa(u, 0, o); const r0 = Math.hypot(o.x, o.z); masa(u, PI, o); const r1 = Math.hypot(o.x, o.z), r = mix(r0, r1, v); return o.set(r * cos(u), 0, r * sin(u)); };
      const pg = malla(plano, u0, u1, 0, 1, nu >> 1, 4), pp = pg.attributes.position, pu = pg.attributes.uv; for (let i = 0; i < pu.count; i++) pu.setXY(i, pp.getX(i) * 0.6, pp.getZ(i) * 0.6);
      { const t = con(pg, mMiga, false); planos.push(t); dest.add(t); } await respira();
    }
    tramos.push({ g, base, relleno, tapa: tapaG, u0, u1 });
  }
  const tramoDe = u => tramos[enCorte(u) ? 1 : 0];
  avance(0.7);

  /* Cobertura */
  const MT = new THREE.Matrix4();
  const q = new THREE.Quaternion(), q2 = q.clone(), pos = new THREE.Vector3(), nor = pos.clone(), t1 = pos.clone(), t2 = pos.clone(), esc = pos.clone(), Y = new THREE.Vector3(0, 1, 0), EU = new THREE.Euler();
  function pegado(u, v, sube) { const e = 0.01;
    masa(u + e, v, t1); masa(u - e, v, pos); t1.sub(pos); masa(u, v + e, t2); masa(u, v - e, pos); t2.sub(pos);
    nor.copy(t2).cross(t1).normalize(); masa(u, v, pos).addScaledVector(nor, sube); }
  const jalea = col => D(entraLuz(new F({ color: col, roughness: 0.5, normalMap: tn, normalScale: V(1.1), clearcoat: 0.4, clearcoatRoughness: 0.34, clearcoatNormalMap: tn, clearcoatNormalScale: V(0.7), emissive: col, emissiveIntensity: mantel ? 0.16 : 0.05, specularIntensity: 1 }), '.75', '.6', '.5'));
  const frutas = [], sueltas = [], jRoja = jalea('#74060f'), jVerde = jalea('#213f1d'), jNaranja = jalea('#b9500f');
  // Tiras de fruta escarchada, cruzadas sobre el aro
  const PON = [[0.3, 1.5, jNaranja], [1.0, 1.62, jRoja], [1.57, 1.5, jVerde], [2.34, 1.6, jRoja], [3.0, 1.5, jNaranja], [3.7, 1.55, jVerde], [4.35, 1.5, jRoja], [4.95, 1.55, jNaranja], [5.66, 1.52, jVerde]];
  PON.forEach(([u, v, tono], i) => { const inc = 0.13 * (i % 2 ? 1 : -1), v0 = v - 0.5, v1 = v + 0.48; frutas.push([u, v0, v1, 0.12]);
      const fn = (s, a, o) => { const fin = pow(max(0, 1 - pow(abs(s * 2 - 1), 10)), 0.5); return masa(u + inc * (s - 0.5) + 0.045 * sin(s * PI) * (i % 3 ? 1 : -1) + cos(a) * 0.07 * fin * (1 + 0.1 * sin(s * 9 + i)), mix(v0, v1, s), o, pow(sin(a), 0.55) * 0.068 * fin - 0.012); };
      const m = con(malla(fn, 0.001, 0.999, 0.001, PI - 0.001, 48, 18, null, 0.0008), tono); m.material.side = THREE.DoubleSide;
    sueltas.push({ m, y: m.position.y, d: 0.08 * i }); tramoDe(u).tapa.add(m);
  });
  const lejosDeFruta = (u, v, m) => frutas.every(([f, a, b, w]) => v < a - 0.06 || v > b + 0.06 || dist(u, f) > w * m);
  const mallas = [];
  function siembra(geo, material, sitios, pinta) { for (const tr of tramos) { const l = sitios.filter(s => tramoDe(s.u) === tr), m = new THREE.InstancedMesh(geo, material, l.length);
    l.forEach((s, i) => { m.setMatrixAt(i, s.m); if (pinta) m.setColorAt(i, pinta()); }); m.castShadow = m.receiveShadow = true; m.frustumCulled = false; tr.tapa.add(m); mallas.push({ m, l }); } }
  const gA = geoAlmendra(), gG = geoGrano();
  {
    const alm = [], azu = [], puesto = [];
    for (let i = 0; alm.length < 210 && i < 9000; i++) { const nido = azar() < 0.72, h = Math.floor(azar() * 13), u = nido ? h / 13 * TAU + 0.18 * sin(h * 7) + (azar() - 0.5) * 0.36 : azar() * TAU, v = nido ? 1.35 + 0.28 * sin(h * 4.3) + (azar() + azar() - 1) * 0.72 : 0.45 + azar() * 1.9;
      if (!lejosDeFruta(u, v, 1.35) || cercaDeCorte(u, 0.075)) continue;
      pegado(u, v, 0.014 + azar() * 0.02); if (puesto.filter(p => p.distanceTo(pos) < 0.15).length > 2) continue; puesto.push(pos.clone());
      q.setFromUnitVectors(Y, nor).multiply(q2.setFromEuler(EU.set((azar() - 0.5) * 0.6, azar() * TAU, (azar() - 0.5) * 0.6)));
      alm.push({ u, d: azar(), m: new THREE.Matrix4().compose(pos, q, esc.setScalar(0.85 + azar() * 0.5)) }); }
    for (let g = 0; g < 38; g++) { const gu = azar() * TAU, gv = 0.85 + azar() * 1.2, tam = 0.6 + azar() * 0.7;
      for (let i = 0; i < (movil ? 45 : 75); i++) { const d = pow(azar(), 0.75), t = azar() * TAU, u = gu + cos(t) * d * 0.15 * tam, v = gv + sin(t) * d * 0.34 * tam;
        if (cercaDeCorte(u, 0.03) || !lejosDeFruta(u, v, azar() < 0.16 ? 0 : 0.85)) continue;
        pegado(u, v, 0.004 + (1 - d) * 0.06 * azar() * tam); q.setFromEuler(EU.set(azar() * 6, azar() * 6, azar() * 6));
        const k = 0.007 + pow(azar(), 3) * 0.022 * (1.3 - d); azu.push({ u, d: azar(), m: new THREE.Matrix4().compose(pos, q, esc.set(k, k, k * 1.15)) }); } }
    siembra(gA, mAlmendra, alm, () => new THREE.Color().setHSL(0.085, 0.35, 0.72 + azar() * 0.26)); siembra(gG, mAzucar, azu);
    if (mantel) { const nA = 11, nG = 130, a = new THREE.InstancedMesh(gA, mAlmendra, nA), s = new THREE.InstancedMesh(gG, mAzucar, nG), L = new THREE.Matrix4();
      const cae = (r0, r1) => { const t = -0.1 + azar() * 1.95, r = r0 + pow(azar(), 1.6) * (r1 - r0); pos.set(cos(t) * r, 0, sin(t) * r); pos.y = tela(pos.x, pos.z); };
      for (let i = 0; i < nA; i++) { cae(2.45, 3.9); pos.y += 0.02; a.setMatrixAt(i, L.compose(pos, q.setFromEuler(EU.set((azar() - 0.5) * 0.4, azar() * 6, (azar() - 0.5) * 0.4)), esc.setScalar(0.9 + azar() * 0.3))); a.setColorAt(i, new THREE.Color().setHSL(0.085, 0.35, 0.85)); }
      for (let i = 0; i < nG; i++) { cae(2.3, 3.6); const k = 0.007 + pow(azar(), 3) * 0.02; pos.y += k * 0.6; s.setMatrixAt(i, L.compose(pos, q.setFromEuler(EU.set(azar() * 6, azar() * 6, 0)), esc.setScalar(k))); }
      for (const m of [a, s]) { m.castShadow = m.receiveShadow = true; m.frustumCulled = false; escena.add(m); } }
  }
  // En el aire: almendra, miga y azúcar alrededor de la pieza (solo en el plató neutro)
  const aire = []; let mPedazo;
  if (!mantel) { const gM = geoBulto(1, 0.72, 0.85, 0.16, 3), pone = (geo, mt, n, t0, t1, pinta) => { const m = new THREE.InstancedMesh(geo, mt, n), l = [];
      for (let i = 0; i < n; i++) { const t = azar() < 0.72 ? 1.9 + azar() * 1.5 : -0.5 + azar() * 1.2, r = 2.3 + pow(azar(), 1.2) * 1.9, k = t0 + pow(azar(), 2) * (t1 - t0);
        const x = cos(t) * r * 1.15; l.push({ x, y: x < -2.3 ? 1.78 + azar() * 0.68 : 0.5 + azar() * 2.1, z: -sin(t) * r * 0.8 + 0.4, k, a: azar() * 6, b: azar() * 6, w: 0.12 + azar() * 0.25, f: azar() * 6, d: azar() }); if (pinta) m.setColorAt(i, pinta()); }
      m.frustumCulled = false; escena.add(m); aire.push({ m, l }); };
    pone(gA, mAlmendra, movil ? 6 : 9, 0.85, 1.35, () => new THREE.Color().setHSL(0.085, 0.35, 0.72 + azar() * 0.26));
    mPedazo = D(entraLuz(new S({ map: mc, normalMap: mn, color: '#e9b873', roughness: 1 }), '.4', '.28', '.15')); pone(gM, mPedazo, movil ? 16 : 30, 0.02, 0.12); pone(gG, mAzucar, movil ? 24 : 46, 0.008, 0.028); }
  function flota(t, p) { for (const { m, l } of aire) { l.forEach((s, i) => { const k = paso(s.d * 0.5, s.d * 0.5 + 0.5, p), e = 0.55 + 0.45 * k;
      pos.set(s.x * e, (s.y + baja * (1 + s.d * 2.5)) * e + 0.07 * sin(t * s.w * 2.4 + s.f), s.z * e); q.setFromEuler(EU.set(s.a + t * s.w * 0.5, s.b + t * s.w * 0.35, s.f)); MT.compose(pos, q, esc.setScalar(max(1e-4, s.k * k * (1 - min(1, baja * 1.5))))); m.setMatrixAt(i, MT); }); m.instanceMatrix.needsUpdate = true; } }
  await respira(); avance(0.82);
  // La cobertura cae al entrar: p = 0 (en el aire) … 1 (puesta)
  let ultimaLluvia = -1;
  function lluvia(p) { if (p === ultimaLluvia) return; ultimaLluvia = p;
    const h = d => { const k = clamp(p * 1.9 - d * 0.9); return k >= 1 ? 0 : k <= 0 ? 90 : 4.5 * (1 - k * k); };
    for (const { m, l } of mallas) { l.forEach((s, i) => { MT.copy(s.m); MT.elements[13] += h(s.d); m.setMatrixAt(i, MT); }); m.instanceMatrix.needsUpdate = true; }
    for (const s of sueltas) s.m.position.y = s.y + h(s.d); }

  /* Cremas */
  const hechos = {}, grano = texGrano(), vainilla = texVainilla(); grano.repeat.set(26, 8); vainilla.repeat.set(9, 4);
  function crema(id) {
    if (!id) return []; if (hechos[id]) return hechos[id];
    const d = CREMAS[id], fn = FORMAS[d.forma], lisa = d.forma === 'lisa', claro = C(d.color), hondo = C(d.surco), o = new THREE.Vector3();
    const piel = { nata: [0.5, 0.12], pastelera: [0.34, 0.6], trufa: [0.44, 0.2] }[id], mt = D(entraLuz(new F({ vertexColors: true, roughness: piel[0], clearcoat: piel[1], clearcoatRoughness: 0.3, bumpMap: grano, bumpScale: lisa ? 0.35 : 0.6, side: THREE.DoubleSide }), ...(id === 'trufa' ? ['.2', '.12', '.08'] : lisa ? ['.7', '.5', '.2'] : ['.62', '.46', '.32'])));
    if (lisa) { mt.map = vainilla; mt.emissive = C('#ff9d2e'); mt.emissiveIntensity = 0.07; }
    if (id === 'nata') { mt.emissive = C('#ffe6c8'); mt.emissiveIntensity = 0.09; }
    const pinta = (u, v, c) => { fn(u, v, o); const bajo = paso(0.25, 0.95, sin(v)) * 0.55; c.copy(claro).lerp(hondo, clamp(surco * surco * 0.95 + bajo)); };
    return hechos[id] = tramos.map(tr => { const g = new THREE.Group(), m = con(malla(fn, tr.u0, tr.u1, 0, TAU, Math.round((tr.u1 - tr.u0) * (movil ? 130 : 190)), 52, pinta), mt);
      g.add(m); g.userData.tubo = m.geometry;
      for (const u of [tr.u0, tr.u1]) { const gt = tapa(fn, u, 0, TAU, ALTO / 2, 60); gt.setAttribute('color', new THREE.Float32BufferAttribute(new Float32Array(gt.attributes.position.count * 3).map((_, i) => [claro.r, claro.g, claro.b][i % 3]), 3)); const t = con(gt, mt); cortes.push(t); g.add(t); }
      return g; });
  }
  let traza = 1, actual; // la crema se escudilla alrededor del aro
  const pon = id => { actual = id; tramos.forEach((t, k) => { t.relleno.clear(); const g = crema(id)[k]; if (g) t.relleno.add(g); }); };
  function escudilla() { const g = crema(actual); if (!g.length) return; const corte = (tramos[0].u1 - tramos[0].u0) / TAU;
    [clamp(traza / corte), clamp((traza - corte) / (1 - corte))].forEach((p, k) => { const t = g[k].userData.tubo, n = t.index.count, fila = 6 * 52; t.setDrawRange(0, p >= 1 ? n : Math.floor(n * p / fila) * fila); }); }
  pon('nata'); await respira(); crema('pastelera'); await respira(); crema('trufa'); await respira(); avance(0.95);

  /* ---------- Movimiento: muelles, siempre interrumpible ---------- */
  const muelle = (x, k, c) => ({ x, v: 0, a: x, k, c }), m0 = MOMENTOS[0];
  const M = { hueco: muelle(ALTO, 90, 17), alza: muelle(0, 70, 15), porcion: muelle(0, 42, 12), alto: muelle(m0.alto, 22, 9.5), zoom: muelle(m0.zoom, 22, 9.5), x: muelle(m0.x, 22, 9.5), y: muelle(m0.y, 22, 9.5), az: muelle(0, 30, 11), el: muelle(0, 30, 11), presion: muelle(0, 260, 24) };
  let mom = m0, auto = !quieto, angulo = 0.2, vel = 0, arrastra = null, suelto = 0, sucio = true, visible = true, antes = 0, reloj = 0, luz = 1, intro = -1, empuje = null, adapta = 0, lento = 0, dpr = 1, fijo = false, asoma = 0, baja = 0;
  const corteU = (CORTE[0] + CORTE[1]) / 2, cerca = (a, b) => b + Math.round((a - b) / TAU) * TAU;
  // Dos encuadres: la presentación y, al bajar, la pieza vista desde arriba que se sale por un lado
  let antesBaja = 0, paseo = 0;
  // En vertical, la pieza cenital ocupa justo el hueco que dejan la cabecera (64) y los precios (290)
  const hueco = () => altoPx - 354, vista = () => innerWidth / innerHeight > 1 ? { de: { x: 0.15, y: -0.08, zoom: 0.15 - clamp(1.62 - innerWidth / innerHeight, 0, 0.5) * 1.1 }, a: { alto: 74, zoom: 0.8, x: -0.21, y: -0.02 } } : { de: { x: 0, y: 0.19 - clamp(innerWidth / innerHeight - 0.76, 0, 0.24) * 5, zoom: -0.1 - clamp(innerWidth / innerHeight - 0.76, 0, 0.24) * 0.7 }, a: { alto: 74, zoom: 0.7 * min(1, hueco() / ancho / 0.95), x: 0, y: 10 * (0.5 - (64 + hueco() / 2) / altoPx) } };
  function avanza(dt) {
    let vivo = false; reloj += dt;
    const cambia = mom.relleno !== actual, hay = !!actual;
    if (intro >= 0) { intro += baja > 0.02 ? dt * 5 : dt;   // si ya se baja, el montaje termina deprisa
      traza = paso(0.1, 1.75, intro); luz = mix(0.05, 1, paso(1.1, 2.9, intro)); lluvia(clamp((intro - 2.05) / 1.25)); if (intro > 3.5) { intro = -1; lluvia(1); luz = 1; traza = 1; } vivo = true; }
    else if (cambia) { if (quieto || !hay || traza <= 0) { pon(mom.relleno); traza = quieto ? 1 : 0; } else if (M.alza.x > 0.3) traza = max(0, traza - dt * 3.4); vivo = true; }
    else if (traza < 1) { traza = min(1, traza + dt * 1.25); vivo = true; }
    const abierta = intro >= 0 && intro < 1.55 ? 5 : cambia || traza < 0.93 && hay ? 0.72 : 0;
    M.alza.a = max(mom.abrir * (1 - baja), abierta, asoma && mom.relleno && mom.abrir < 0.2 ? 0.16 : 0); M.hueco.a = mom.relleno || (cambia && hay) ? ALTO : 0; M.porcion.a = intro >= 0 || cambia ? 0 : mom.porcion * (1 - baja);
    { const v = vista(), b = paso(0.05, 0.95, baja); for (const k of ['alto', 'zoom', 'x', 'y']) { M[k].a = mix(mom[k] + (v.de[k] || 0), v.a[k], b); if (baja !== antesBaja) { M[k].x = M[k].a; M[k].v = 0; } } antesBaja = baja; } if (arrastra?.raton) M.el.a = arrastra.dy;
    for (const m of Object.values(M)) { if (quieto) { m.x = m.a; m.v = 0; continue; }
      for (let i = 0; i < 4; i++) { const h = dt / 4; m.v += ((m.a - m.x) * m.k - m.v * m.c) * h; m.x += m.v * h; } if (abs(m.a - m.x) > 1e-3 || abs(m.v) > 1e-3) vivo = true; }
    if (!arrastra) {
      suelto += dt;
      if (empuje !== null) { const d = empuje - angulo; quieto ? angulo = empuje : angulo += d * min(1, dt * 5); if (abs(d) < 0.004) empuje = null; suelto = 0; vivo = true; }
      else if (mom.giro !== null && (suelto > 2.5 || quieto && suelto === 0 || fijo)) { const g = cerca(angulo, mom.giro + corteU - PI / 2) + 0; quieto ? angulo = g : angulo += (g - angulo) * min(1, dt * 2.6); if (abs(g - angulo) > 0.002 ) vivo = true; }
      else { angulo += vel * dt; vel *= Math.exp(-dt * 2.4); if (abs(vel) > 0.01) vivo = true; else vel = 0; if (auto && !quieto && intro < 0 && paseo < 4.6) { paseo += dt; angulo += dt * 0.34 * sin(PI * paseo / 4.6); vivo = true; } }
    }
    return vivo || !!arrastra;
  }
  let ancho = 1, altoPx = 1;
  // Como una foto de cerca: el borde próximo nítido y el fondo de la pieza algo desenfocado, con grano fino
  const foco = mantel || movil ? null : (() => {
    const t = new THREE.WebGLRenderTarget(2, 2, { type: THREE.HalfFloatType, samples: 4, depthTexture: new THREE.DepthTexture(2, 2) });
    const m = new THREE.ShaderMaterial({ transparent: true, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.ZeroFactor, blendSrcAlpha: THREE.OneFactor, blendDstAlpha: THREE.ZeroFactor, depthTest: false, depthWrite: false,
      uniforms: { c: { value: t.texture }, z: { value: t.depthTexture }, px: { value: new THREE.Vector2() }, cn: { value: new THREE.Vector2() }, f: { value: 10 }, k: { value: 1 } },
      vertexShader: 'varying vec2 w; void main() { w = uv; gl_Position = vec4(position.xy, 0., 1.); }',
      fragmentShader: `varying vec2 w; uniform sampler2D c, z; uniform vec2 px, cn; uniform float f, k;
        float lejos(vec2 p) { float d = texture2D(z, p).x; return d > .99999 ? f : cn.x * cn.y / (cn.y - d * (cn.y - cn.x)); }
        float radio(float d) { return clamp((d - f) * 1.5 - .35, 0., 5.) * k + clamp((f - d) * 1.5 - 2., 0., 4.) * k; }
        void main() { float d0 = lejos(w), r0 = radio(d0), n = 1.; vec4 s = texture2D(c, w);
          float g = fract(sin(dot(gl_FragCoord.xy, vec2(12.9898, 78.233))) * 43758.5453), rm = max(r0, 1.5 * k);
          for (int i = 0; i < 28; i++) { float q = sqrt((float(i) + .5) / 28.) * rm, a = float(i) * 2.39996 + g * 6.283; vec2 p = w + vec2(cos(a), sin(a)) * q * px; float rp = radio(lejos(p)), h = smoothstep(q - 1., q + 1., min(rp, max(r0, rp))); h *= step(.01, max(r0, rp)); s += texture2D(c, p) * h; n += h; }
          s /= n; float al = s.a; gl_FragColor = vec4(al > 0. ? s.rgb / al : vec3(0.), 1.);
          #include <tonemapping_fragment>
          #include <colorspace_fragment>
          gl_FragColor.rgb += (g - .5) * .022; gl_FragColor = vec4(gl_FragColor.rgb * al, al); }` });
    const e = new THREE.Scene(), q = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), m); q.frustumCulled = false; e.add(q); return { t, m, e, cam: new THREE.Camera() }; })();
  function retrata(d) {
    if (!foco) return gl.render(escena, camara);
    const w = canvas.width, h = canvas.height, u = foco.m.uniforms; if (foco.t.width !== w || foco.t.height !== h) foco.t.setSize(w, h);
    u.px.value.set(1 / w, 1 / h); u.cn.value.set(camara.near, camara.far); u.f.value = d - 1.3 * Math.cos(M.alto.x * PI / 180); u.k.value = h / 900 * (1 - 0.6 * baja);
    gl.setRenderTarget(foco.t); gl.clear(); gl.render(escena, camara); gl.setRenderTarget(null); gl.render(foco.e, foco.cam);
  }
  function dibuja() {
    giro.rotation.y = angulo + baja * 2.4; const pr = M.presion.x; giro.scale.set(1 + pr * 0.022, 1 - pr * 0.075, 1 + pr * 0.022); flota(quieto ? 4 : reloj + 4, ultimaLluvia); escudilla(); sol.intensity = KEY * luz; rebote.intensity = REB * luz; escena.environmentIntensity = mix(mantel ? 0.1 : 0.3, ENV, luz);
    tramos.forEach((t, i) => { const a = M.alza.x; const abre = max(0, M.hueco.x) + a; t.tapa.position.y = abre > 0.004 ? abre : -0.005; const inc = min(a, 1); t.tapa.rotation.set(0.1 * inc, 0, -0.09 * inc);
      if (i) { t.g.position.x = cos(corteU) * M.porcion.x; t.g.position.z = sin(corteU) * M.porcion.x; } });
    for (const t of cortes) t.visible = M.porcion.x > 0.004;
    // Cerrado (Solo) es una sola masa: sin miga a la vista y con la tapa apenas encajada, para que no asome la junta
    { const abierto = max(0, M.hueco.x) + M.alza.x > 0.004; for (const t of planos) t.visible = abierto; }
    const asp = ancho / altoPx, e = clamp(M.alto.x + M.el.x, 8, 84) * PI / 180, d = 11.1 / M.zoom.x * max(1, 0.76 / asp), az = M.az.x, y = 0.5 + min(M.alza.x, 1) * 0.36;
    camara.position.set(sin(az) * cos(e) * d, y + sin(e) * d, cos(az) * cos(e) * d); camara.lookAt(0, y, 0);
    if (escena.fog) { escena.fog.near = d + 2.5; escena.fog.far = d + 17; }
    camara.setViewOffset(ancho, altoPx, -M.x.x * ancho, M.y.x * altoPx * (asp <= 1 ? 0.1 : 1), ancho, altoPx);
    retrata(d);
  }
  const tope = () => min(devicePixelRatio || 1, 2);
  const nitido = () => min(devicePixelRatio || 1, movil ? 2.5 : 2);   // quieto, el dibujo se repite a toda resolución
  let posado = false;
  function mide(k) { const w = canvas.clientWidth, h = canvas.clientHeight; if (!w) return; if (typeof k !== 'number') dpr = min(dpr || 9, tope()); ancho = w; altoPx = h; gl.setPixelRatio(dpr); gl.setSize(w, h, false); camara.aspect = w / h; camara.updateProjectionMatrix(); sucio = true; }
  function cuadro(t) { const bruto = t - antes, dt = clamp(bruto / 1000, 0, 0.05); antes = t; const vivo = avanza(dt);
    if (vivo || sucio) { if (posado) { posado = false; mide(1); } sucio = vivo; dibuja(); }
    else if (!posado) { posado = true; const d = dpr; dpr = nitido(); mide(1); dpr = d; sucio = false; dibuja(); }
    // Si el equipo no llega a ~45 fps, baja la resolución antes que la fluidez
    if (vivo && bruto < 400) { lento += bruto > 23 ? 1 : 0; if (++adapta > 45) { if (lento > 28 && dpr > 1.3) { dpr = max(1.3, dpr * 0.85); mide(1); } adapta = lento = 0; } } }
  const late = () => gl.setAnimationLoop(visible && !document.hidden && !fijo ? cuadro : null);
  dpr = tope(); new ResizeObserver(mide).observe(canvas);
  new IntersectionObserver(([e]) => { visible = e.isIntersecting; late(); }).observe(canvas);
  document.addEventListener('visibilitychange', late);

  /* Arrastrar gira. Con ratón también inclina; en táctil, el gesto vertical sigue siendo scroll */
  canvas.addEventListener('pointerdown', e => { if (e.button) return; canvas.setPointerCapture(e.pointerId); arrastra = { x: e.clientX, y: e.clientY, t: performance.now(), dy: 0, raton: e.pointerType === 'mouse' }; vel = 0; empuje = null; paseo = 9; recorrido = 0; M.presion.a = 1; canvas.dataset.agarrado = ''; sucio = true; });
  canvas.addEventListener('pointermove', e => { if (!arrastra) { if (e.pointerType === 'mouse' && !quieto) { M.az.a = -(e.clientX / innerWidth - 0.5) * 0.09; M.el.a = (e.clientY / innerHeight - 0.5) * 2.4; } return; }
    const t = performance.now(), d = (e.clientX - arrastra.x) / min(canvas.clientWidth, 900) * 4.6; recorrido += abs(e.clientX - arrastra.x); if (recorrido > 6) M.presion.a = 0.25; angulo += d; vel = mix(vel, d / max(0.008, (t - arrastra.t) / 1000), 0.35); arrastra.x = e.clientX; arrastra.t = t; arrastra.dy = clamp((e.clientY - arrastra.y) * 0.1, -22, 40); sucio = true; });
  let recorrido = 0;
  // Un toque sin arrastrar da un cuarto de vuelta: la alternativa al arrastre
  const suelta = e => { if (!arrastra) return; M.presion.a = 0; if (e.type === 'pointerup' && recorrido < 6) setTimeout(() => api.gira(e.clientX < innerWidth * 0.5 ? -PI / 3 : PI / 3)); if (performance.now() - arrastra.t > 80 || quieto) vel = 0; vel = clamp(vel, -6, 6); arrastra = null; suelto = 0; M.el.a = 0; delete canvas.dataset.agarrado; sucio = true; };
  canvas.addEventListener('pointerup', suelta); canvas.addEventListener('pointercancel', suelta);

  mide(); await gl.compileAsync(escena, camara); luz = 0.05; traza = 0; M.alza.x = M.alza.a = 5; lluvia(0); avanza(0); dibuja(); avance(1);
  const api = {
    momento(i) { if (MOMENTOS[i] === mom) return; mom = MOMENTOS[i]; empuje = null; vel = quieto ? 0 : 4.2; suelto = quieto ? 0 : 1.7; asoma = 0; paseo = 9; sucio = true; alCambiar(i); },
    gira(d) { paseo = 9; empuje = (empuje ?? angulo) + d; vel = 0; sucio = true; },
    asoma(v) { asoma = v; sucio = true; },
    // p de 0 a 1 mientras se baja: lo llama la página
    scroll(p) { baja = clamp(p); sucio = true; },
    quieto(v) { quieto = v; sucio = true; },
    // Secuencia de entrada: se escudilla la crema, baja la tapa, cae la cobertura y se enciende la ventana
    entra() { if (quieto) { luz = traza = 1; lluvia(1); M.alza.x = 0; } else { intro = 0; M.alza.x = 5; M.alza.v = 0; lluvia(0); traza = 0; } sucio = true; late(); },
    // Estado fijo para pruebas e imágenes fijas
    foto(i, a, t = null, otra = null) { fijo = true; late(); const qz = quieto; quieto = true; intro = -1; luz = traza = 1; lluvia(1); mom = { ...MOMENTOS[i], ...otra }; suelto = 0; avanza(0); avanza(0); avanza(0); if (a !== null) angulo = a;
      if (t !== null) { quieto = false; intro = 0; M.alza.x = 5; M.alza.v = 0; for (let k = 0; k < t * 60; k++) avanza(1 / 60); } dibuja(); quieto = qz; return canvas.toDataURL('image/png'); },
    sigue() { fijo = false; late(); },
  };
  return api;
}
