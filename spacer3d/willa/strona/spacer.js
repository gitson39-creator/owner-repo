// Spacer 360°: sfera 4096x2048 + oryginalne zdjecie w pelnej ostrosci + mapa glebi do przejsc.
// Jeden program WebGL2 rysuje oba miejsca naraz (przenikanie), bez bibliotek.
{
const M = window.MIEJSCA, PO = Object.fromEntries(M.map(m => [m.id, m]));
const $ = s => document.querySelector(s), RAD = Math.PI / 180;
const plotno = $('#widok'), warstwa = $('#przejscia'), tytul = $('#tytul'), pasek = $('#pasek'), lista = $('#lista'), opis = $('#opis');
const spokojnie = matchMedia('(prefers-reduced-motion: reduce)');
const gl = plotno.getContext('webgl2', { antialias: false, alpha: false, powerPreference: 'high-performance' });
if (!gl) { $('#blad').hidden = false; }
else {

// ---------- program ----------
const VS = `#version 300 es
in vec2 a; out vec2 v; void main(){ v=a; gl_Position=vec4(a,0.,1.); }`;
const wezel = n => `uniform sampler2D P${n},F${n},D${n}; uniform mat3 K${n},H${n}; uniform vec3 O${n}; uniform vec4 Z${n};`;
const FS = `#version 300 es
precision highp float; in vec2 v; out vec4 o;
uniform vec2 kat; uniform float gora, mix_, znacz, ziarno; uniform vec2 px;
${wezel(0)}${wezel(1)}
const float PI=3.14159265359;
vec2 sfera(vec3 d){ return vec2(atan(d.x,d.z)/(2.*PI)+.5, asin(clamp(d.y,-1.,1.))/PI+.5); }
// probkowanie Catmull-Rom (5 odczytow), ostrzejsze od liniowego przy powiekszeniu
vec3 ostro(sampler2D t, vec2 uv){
  vec2 s=vec2(textureSize(t,0)), p=uv*s-.5, f=fract(p); p=floor(p)+.5;
  vec2 w0=f*(-.5+f*(1.-.5*f)), w1=1.+f*f*(-2.5+1.5*f), w2=f*(.5+f*(2.-1.5*f)), w3=f*f*(-.5+.5*f), w12=w1+w2;
  vec2 a=(p-1.)/s, b=(p+2.)/s, c=(p+w2/w12)/s;
  vec4 r=vec4(texture(t,vec2(c.x,a.y)).rgb,1.)*w12.x*w0.y+vec4(texture(t,vec2(a.x,c.y)).rgb,1.)*w0.x*w12.y
        +vec4(texture(t,c).rgb,1.)*w12.x*w12.y+vec4(texture(t,vec2(b.x,c.y)).rgb,1.)*w3.x*w12.y+vec4(texture(t,vec2(c.x,b.y)).rgb,1.)*w12.x*w3.y;
  return clamp(r.rgb/r.a,0.,1.);
}
vec3 obraz(sampler2D P, sampler2D F, sampler2D D, mat3 K, mat3 H, vec3 O, vec4 Z){
  vec3 d=normalize(K*vec3(v*kat-vec2(0.,gora),1.)); vec3 q=d;
  if(dot(O,O)>1e-7){ // przesuniecie aparatu: szukanie punktu na mapie glebi
    float s=exp(mix(Z.x,Z.y,texture(D,sfera(d)).g));
    for(int i=0;i<9;i++){ q=O+s*d; float r=length(q); s=max(s+(exp(mix(Z.x,Z.y,texture(D,sfera(q/r)).g))-r)*.85,.03); }
    q=normalize(O+s*d);
  }
  vec2 uv=sfera(q); vec3 c=ostro(P,uv);
  vec3 h=H*q; vec2 fu=h.xy/h.z; vec2 gx=dFdx(fu), gy=dFdy(fu);
  if(Z.z>.001&&h.z>0.&&all(greaterThan(fu,vec2(0.)))&&all(lessThan(fu,vec2(1.)))){ vec4 f=textureGrad(F,fu,gx,gy); c=mix(c,f.rgb,f.a*Z.z); }
  if(znacz>.001){ // co jest dorobione
    float m=texture(D,uv).r, g=dot(c,vec3(.3,.59,.11)), dor=smoothstep(.55,.9,m), inne=smoothstep(.2,.42,m)*(1.-dor);
    float pas=smoothstep(.35,.65,abs(fract((gl_FragCoord.x+gl_FragCoord.y)/(18.*px.x))-.5)*2.);
    c=mix(c,mix(vec3(g),vec3(.98,.45,.72),.34+.20*pas),dor*znacz); c=mix(c,mix(vec3(g),vec3(1.,.80,.30),.40),inne*znacz);
  }
  return c;
}
float los(vec2 p){ return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453); }
void main(){
  vec3 c = mix_<.999 ? obraz(P0,F0,D0,K0,H0,O0,Z0) : vec3(0.);
  if(mix_>.001) c=mix(c,obraz(P1,F1,D1,K1,H1,O1,Z1),mix_);
  o=vec4(c+(los(gl_FragCoord.xy)-.5)*ziarno,1.);
}`;
const sh = (t, s) => { const x = gl.createShader(t); gl.shaderSource(x, s); gl.compileShader(x); if (!gl.getShaderParameter(x, gl.COMPILE_STATUS)) throw Error(gl.getShaderInfoLog(x)); return x; };
let U, PR;
const przygotuj = () => {
  PR = gl.createProgram(); gl.attachShader(PR, sh(gl.VERTEX_SHADER, VS)); gl.attachShader(PR, sh(gl.FRAGMENT_SHADER, FS)); gl.linkProgram(PR);
  if (!gl.getProgramParameter(PR, gl.LINK_STATUS)) throw Error(gl.getProgramInfoLog(PR));
  gl.useProgram(PR); gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
  const a = gl.getAttribLocation(PR, 'a'); gl.enableVertexAttribArray(a); gl.vertexAttribPointer(a, 2, gl.FLOAT, false, 0, 0);
  U = {}; for (const n of ['kat', 'gora', 'mix_', 'znacz', 'ziarno', 'px', ...[0, 1].flatMap(i => ['P', 'F', 'D', 'K', 'H', 'O', 'Z'].map(k => k + i))]) U[n] = gl.getUniformLocation(PR, n);
  for (const i of [0, 1]) { gl.uniform1i(U['P' + i], i * 3); gl.uniform1i(U['F' + i], i * 3 + 1); gl.uniform1i(U['D' + i], i * 3 + 2); }
};
przygotuj();

// ---------- pliki i tekstury ----------
const bloby = new Map(); let pobierane = 0;
const postep = (f) => { pasek.style.transform = `scaleX(${f})`; pasek.style.opacity = f >= 1 ? 0 : 1; };
const plik = (u, licz) => {
  if (!bloby.has(u)) bloby.set(u, fetch(u).then(async r => {
    if (!r.ok) throw Error(u + ' ' + r.status);
    const ile = +r.headers.get('content-length') || 0; if (!licz || !r.body) return r.blob();
    const c = r.body.getReader(), cz = []; let n = 0;
    for (;;) { const { done, value } = await c.read(); if (done) break; cz.push(value); n += value.length; licz(n, ile); }
    return new Blob(cz, { type: r.headers.get('content-type') || 'image/webp' });
  }).catch(e => { bloby.delete(u); throw e; }));
  return bloby.get(u);
};
const bitmapa = b => createImageBitmap(b, { premultiplyAlpha: 'none', colorSpaceConversion: 'none' }).catch(() => createImageBitmap(b));
const maxT = gl.getParameter(gl.MAX_TEXTURE_SIZE), ani = gl.getExtension('EXT_texture_filter_anisotropic');
const tex = (b, mip, ponad) => {
  const t = gl.createTexture(); gl.activeTexture(gl.TEXTURE6); gl.bindTexture(gl.TEXTURE_2D, t);
  gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, false); gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL, gl.NONE);
  if (b) gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, b); else gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, 1, 1, 0, gl.RGBA, gl.UNSIGNED_BYTE, new Uint8Array([0, 0, 0, 0]));
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, ponad ? gl.REPEAT : gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, mip ? gl.LINEAR_MIPMAP_LINEAR : gl.LINEAR);
  if (mip) { gl.generateMipmap(gl.TEXTURE_2D); if (ani) gl.texParameterf(gl.TEXTURE_2D, ani.TEXTURE_MAX_ANISOTROPY_EXT, 4); }
  if (b && b.close) b.close(); return t;
};
let pusta = tex(null);

// macierz: kierunek -> wspolrzedne zdjecia (zdjecie lezy na plaszczyznie)
const homo = r => {
  const a = r[0], u = [0, 1, 2].map(i => r[1][i] - a[i]), v = [0, 1, 2].map(i => r[2][i] - a[i]);
  const m = [u[0], v[0], a[0], u[1], v[1], a[1], u[2], v[2], a[2]], [A, B, C, D, E, F, G, H, I] = m, d = A * (E * I - F * H) - B * (D * I - F * G) + C * (D * H - E * G);
  const n = [E * I - F * H, C * H - B * I, B * F - C * E, F * G - D * I, A * I - C * G, C * D - A * F, D * H - E * G, B * G - A * H, A * E - B * D].map(x => x / d);
  return [n[0], n[3], n[6], n[1], n[4], n[7], n[2], n[5], n[8]];
};
for (const m of M) m.h = homo(m.r);
const S = {}; // zaladowane miejsca: { P, F, D, foto, pelne }
const zwolnij = id => { const s = S[id]; if (!s) return; for (const k of 'PFD') if (s[k] && s[k] !== pusta) gl.deleteTexture(s[k]); delete S[id]; };
const wczytaj = async (id, pokaz) => { // najpierw maly podglad, potem pelny obraz
  if (S[id]?.gotowe) return S[id].gotowe;
  const s = S[id] = { P: null, F: pusta, D: null, foto: 0 }; const ile = [0, 0], cale = [0, 0];
  const licz = i => (n, c) => { ile[i] = n; cale[i] = c || cale[i] || 1.2e6; if (pokaz && teraz === id) postep(Math.min(.97, (ile[0] + ile[1]) / ((cale[0] || 1.2e6) + (cale[1] || .4e6)))); };
  const pan = plik(`pano/${id}.webp`, licz(0)), fo = plik(`foto/${id}.webp`, licz(1));
  s.maly = (async () => {
    const [a, b] = await Promise.all([plik(`dane/${id}_m.jpg`).then(bitmapa), plik(`dane/${id}_z.png`).then(bitmapa)]);
    if (S[id] !== s) return; s.D = tex(b, false, true); if (!s.P) s.P = tex(a, false, true); brudne = true;
  })();
  s.gotowe = (async () => {
    await s.maly; const b = await pan.then(bitmapa); if (S[id] !== s) return; if (b.width > maxT) throw Error('tekstura');
    const st = s.P; s.P = tex(b, false, true); gl.deleteTexture(st); s.pelne = true; brudne = true;
    const f = await fo.then(bitmapa); if (S[id] !== s) return; s.F = tex(f, true, false); s.foto = spokojnie.matches ? 1 : .001; brudne = true; if (teraz === id) postep(1);
  })();
  s.gotowe.catch(e => { console.error(e); if (S[id] === s) { delete S[id]; if (teraz === id) $('#blad').hidden = false; } });
  return s.maly.then(() => s);
};

// ---------- kamera ----------
let teraz = null, yaw = 0, pit = 0, pole = 0, znacz = 0, znaczCel = 0, brudne = true, ruch = null, vy = 0, vp = 0, W = 1, Hh = 1, D = 1, gora = 0, stopka = 0, gorny = 120, wciecie = [0, 0];
const bazowe = () => W > Hh ? 62 : 80; let zblizenie = 1;
const katV = (z = zblizenie) => 2 * Math.atan(Math.tan(bazowe() * RAD / 2) / z) / RAD;
const norm = a => ((a + 540) % 360) - 180;
const kierunek = (y, p) => [Math.sin(y * RAD) * Math.cos(p * RAD), -Math.sin(p * RAD), Math.cos(y * RAD) * Math.cos(p * RAD)];
// ekran (y w gore) -> swiat (y w dol)
const kamera = (y, p) => { const f = kierunek(y, p), r = [Math.cos(y * RAD), 0, -Math.sin(y * RAD)], u = [f[1] * r[2] - f[2] * r[1], f[2] * r[0] - f[0] * r[2], f[0] * r[1] - f[1] * r[0]]; if (u[1] > 0) for (const i of [0, 1, 2]) u[i] *= -1; return { f, r, u }; };
const ustaw = (i, id, y, p, O, foto) => {
  const m = PO[id], s = S[id], k = kamera(y, p);
  gl.uniformMatrix3fv(U['K' + i], false, [...k.r, ...k.u, ...k.f]); gl.uniformMatrix3fv(U['H' + i], false, m.h); gl.uniform3fv(U['O' + i], O); gl.uniform4f(U['Z' + i], m.zl, m.zh, foto, 0);
  [s.P, s.F, s.D].forEach((t, j) => { gl.activeTexture(gl.TEXTURE0 + i * 3 + j); gl.bindTexture(gl.TEXTURE_2D, t || pusta); });
};
const rozmiar = () => {
  W = innerWidth; Hh = innerHeight; D = Math.min(devicePixelRatio || 1, W * Hh > 1.6e6 ? 1.5 : 2);
  stopka = $('footer').offsetHeight; gorny = Math.max(...['header', '#narzedzia'].map(q => $(q).getBoundingClientRect().bottom)) + 24; gora = Math.min(.24, stopka * .40 / (Hh / 2)); const st = getComputedStyle(document.documentElement); wciecie = ['--l', '--p'].map(n => parseFloat(st.getPropertyValue(n)) || 0); // srodek kadru nad paskiem miejsc
  plotno.width = Math.round(W * D); plotno.height = Math.round(Hh * D); gl.viewport(0, 0, plotno.width, plotno.height); brudne = true;
};
addEventListener('resize', rozmiar); rozmiar();

// ---------- strzalki przejsc ----------
const STRZ = '<svg viewBox="0 0 96 52" aria-hidden="true"><ellipse cx="48" cy="26" rx="45" ry="23"/><path d="M26 33 48 17l22 16"/></svg>';
let strzalki = [];
const zbudujPrzejscia = () => {
  warstwa.replaceChildren(...PO[teraz].l.map(l => {
    const b = document.createElement('button'); b.className = 'strz'; b.type = 'button'; b.innerHTML = STRZ;
    const t = document.createElement('span'); t.textContent = l.t; b.append(t); b.addEventListener('click', () => idz(l.d, l)); b.addEventListener('pointerenter', () => plik(`pano/${l.d}.webp`).catch(() => {}));
    b.addEventListener('focus', () => { if (b.matches(':focus-visible') && !ruch) obroc(l.y, Math.min(0, l.p + 10)); }); b._l = l; return b;
  })); strzalki = [...warstwa.children];
};
const rozstaw = () => { // widoczne: strzalka w terenie; poza kadrem: etykieta przy krawedzi
  const k = kamera(yaw, pit), th = Math.tan(katV() * RAD / 2), dol = Hh - stopka - 44, boki = { l: [], p: [] }, teren = [];
  for (const b of strzalki) {
    const d = kierunek(b._l.y, b._l.p), z = d[0] * k.f[0] + d[1] * k.f[1] + d[2] * k.f[2], x = ((d[0] * k.r[0] + d[1] * k.r[1] + d[2] * k.r[2]) / z / th / (W / Hh) + 1) / 2 * W, y = (1 - gora - (d[0] * k.u[0] + d[1] * k.u[1] + d[2] * k.u[2]) / z / th) / 2 * Hh;
    const ok = z > .15 && x > 46 && x < W - 46 && y > 60 && Math.abs(norm(b._l.y - yaw)) < 80; b.classList.toggle('bok', !ok); b.style.visibility = 'visible';
    if (ok) { b.classList.remove('prawo'); const yy = Math.max(gorny, Math.min(y, dol)); teren.push([x, yy]); b.style.transform = `translate(${x.toFixed(1)}px,${yy.toFixed(1)}px) translate(-50%,-50%)`; } else boki[norm(b._l.y - yaw) < 0 ? 'l' : 'p'].push(b);
  }
  for (const s of 'lp') { const B = boki[s].sort((a, b) => Math.abs(norm(a._l.y - yaw)) - Math.abs(norm(b._l.y - yaw))), kol = teren.filter(a => (s === 'l' ? a[0] : W - a[0]) < 270).map(a => a[1]), wys = B.length * 48; let y0 = Math.max(gorny, (Hh - stopka) * .5 - wys / 2);
    if (kol.some(q => q + 48 > y0 && q - 46 < y0 + wys)) { const nad = Math.min(...kol) - 50 - wys, pod = Math.max(...kol) + 50; y0 = nad >= gorny - 30 ? nad : pod + wys < Hh - stopka + 20 ? pod : Math.max(gorny - 50, nad); } // etykiety omijaja strzalki
    B.forEach((b, i) => { b.classList.toggle('prawo', s === 'p'); b.style.transform = s === 'l' ? `translate(${12 + wciecie[0]}px,${y0 + i * 48}px)` : `translate(${W - 12 - wciecie[1]}px,${y0 + i * 48}px) translateX(-100%)`; }); }
};
const obroc = (y, p) => { ruch = { typ: 'obrot', t0: performance.now(), czas: spokojnie.matches ? 1 : 500, y0: yaw, dy: norm(y - yaw), p0: pit, dp: p - pit }; vy = vp = 0; brudne = true; };

// ---------- przejscie do miejsca ----------
const opisz = () => {
  const m = PO[teraz]; tytul.textContent = m.n; document.title = `${m.n}: spacer po willi`; const pr = Math.round(m.pr * 100), i = Math.round(m.i * 100);
  opis.textContent = `W tym miejscu ${pr}% widoku dookoła to oryginalne zdjęcie${i ? `, a ${i}% pochodzi z innych zdjęć obiektu` : ''}. Reszta jest dorobiona.`;
  for (const b of lista.querySelectorAll('button')) { const a = b.dataset.id === teraz; b.setAttribute('aria-current', a ? 'true' : 'false'); if (a) { const o = b.offsetLeft - (lista.clientWidth - b.offsetWidth) / 2; lista.scrollTo({ left: o, behavior: spokojnie.matches ? 'auto' : 'smooth' }); } }
};
let kolejne = null;
const idz = async (id, l) => {
  if (id === teraz) return; if (teraz) $('#wskazowka').classList.add('ukryte'); if (ruch?.typ === 'idz') { kolejne = [id, null]; return; }
  $('#blad').hidden = true; const z = teraz, m = PO[id]; kolejne = null; postep(.05); const s = wczytaj(id, true);
  if (!z) { await s; if (kolejne) return idz(...kolejne); teraz = id; yaw = m.y; pit = m.p; zblizenie = 1; zbudujPrzejscia(); opisz(); brudne = true; sasiedzi(); return; }
  ruch = { typ: 'czekaj' }; if (l && !spokojnie.matches && Math.abs(norm(l.y - yaw)) > 1) { obroc(l.y, Math.max(-8, Math.min(4, pit))); ruch.czas = Math.min(650, 220 + Math.abs(ruch.dy) * 3.2); }
  const obr = ruch.typ === 'obrot' ? ruch : null;
  try { await Promise.all([s, new Promise(r => { if (obr) obr.koniec = r; else r(); })]); } catch { ruch = null; return; }
  const y0 = l && !spokojnie.matches ? l.y : yaw, da = l ? Math.min(.62 * l.z, 1.7) : 0, db = Math.min(.5 * m.b, l ? 1.2 : .35);
  warstwa.classList.add('ukryte');
  ruch = { typ: 'idz', id, z, t0: performance.now(), czas: spokojnie.matches ? 220 : l ? 1050 : 650, y: yaw, p0: pit, a: kierunek(y0, 0).map(x => x * (spokojnie.matches ? 0 : da)), b: kierunek(m.y, 0).map(x => -x * (spokojnie.matches ? 0 : db)), z0: zblizenie };
  teraz = id; postep(S[id]?.foto ? 1 : .4); opisz(); try { history.replaceState(null, '', '#' + m.s); } catch {} brudne = true;
};
const sasiedzi = () => { // sprzatanie i pobieranie na zapas
  const bl = new Set([teraz]); for (const id of Object.keys(S)) if (!bl.has(id)) zwolnij(id);
  if (navigator.connection?.saveData) return; const kto = teraz;
  S[kto]?.gotowe?.then(async () => { for (const l of PO[kto].l) for (const u of [`dane/${l.d}_m.jpg`, `dane/${l.d}_z.png`, `pano/${l.d}.webp`, `foto/${l.d}.webp`]) { if (teraz !== kto) return; await plik(u).catch(() => {}); } }).catch(() => {});
};

// ---------- petla ----------
const gl_ = t => t * t * (3 - 2 * t), wygas = t => 1 - (1 - t) ** 3;
let ost = 0;
const klatka = t => {
  requestAnimationFrame(klatka); const dt = Math.min(.05, (t - ost) / 1000 || .016); ost = t;
  if (gl.isContextLost() || !teraz) return;
  if (!ruch && (Math.abs(vy) > .4 || Math.abs(vp) > .4)) { yaw = norm(yaw + vy * dt); pit = Math.max(-85, Math.min(85, pit + vp * dt)); const h = Math.exp(-dt * 4.5); vy *= h; vp *= h; brudne = true; }
  if (klaw.x || klaw.y) { yaw = norm(yaw + klaw.x * 70 * dt / zblizenie); pit = Math.max(-85, Math.min(85, pit + klaw.y * 50 * dt)); brudne = true; }
  if (ruch?.typ === 'obrot') { const k = Math.min(1, (t - ruch.t0) / ruch.czas), e = gl_(k); yaw = norm(ruch.y0 + ruch.dy * e); pit = ruch.p0 + ruch.dp * e; brudne = true; if (k >= 1) { const f = ruch.koniec; ruch = f ? { typ: 'czekaj' } : null; f?.(); } }
  if (Math.abs(znacz - znaczCel) > .004) { znacz += (znaczCel - znacz) * Math.min(1, dt * 9); brudne = true; } else if (znacz !== znaczCel) { znacz = znaczCel; brudne = true; }
  for (const id in S) { const s = S[id]; if (s.foto > 0 && s.foto < 1) { s.foto = Math.min(1, s.foto + dt * 3.2); brudne = true; } }
  if (!brudne && ruch?.typ !== 'idz') return; brudne = false;
  const cel = ruch?.typ === 'idz' ? ruch : null, glowne = cel ? cel.z : teraz; if (!S[glowne]?.P) return;
  let th = Math.tan(katV() * RAD / 2), m = 0;
  if (cel) {
    const k = Math.min(1, Math.max(0, (t - cel.t0) / cel.czas)), e = gl_(k); m = gl_(Math.min(1, Math.max(0, (k - .30) / .5)));
    zblizenie = cel.z0 + (1 - cel.z0) * e; th = Math.tan(katV() * RAD / 2);
    ustaw(0, cel.z, yaw, cel.p0, cel.a.map(x => x * e), S[cel.z].foto); ustaw(1, cel.id, PO[cel.id].y, cel.p0 + (PO[cel.id].p - cel.p0) * e, cel.b.map(x => x * (1 - wygas(k))), S[cel.id].foto);
    if (k >= 1) { yaw = PO[cel.id].y; pit = PO[cel.id].p; zblizenie = 1; vy = vp = 0; ruch = null; zbudujPrzejscia(); warstwa.classList.remove('ukryte'); if (S[cel.id].foto >= 1) postep(1); sasiedzi(); brudne = true; if (kolejne) idz(...kolejne); }
  } else { ustaw(0, teraz, yaw, pit, [0, 0, 0], S[teraz].foto); }
  gl.uniform2f(U.kat, th * W / Hh, th); gl.uniform1f(U.gora, gora * th); gl.uniform1f(U.mix_, m); gl.uniform1f(U.znacz, znacz); gl.uniform1f(U.ziarno, .014); gl.uniform2f(U.px, D, D);
  gl.drawArrays(gl.TRIANGLES, 0, 3); rozstaw();
};

// ---------- sterowanie ----------
const palce = new Map(); let szczyp = 0, zostalo = [];
const naKat = () => katV() / Hh;
plotno.addEventListener('pointerdown', e => { plotno.setPointerCapture(e.pointerId); palce.set(e.pointerId, [e.clientX, e.clientY]); vy = vp = 0; zostalo = []; if (ruch?.typ === 'obrot' && !ruch.koniec) ruch = null; plotno.classList.add('trzyma'); szczyp = 0; $('#wskazowka').classList.add('ukryte'); });
plotno.addEventListener('pointermove', e => {
  const s = palce.get(e.pointerId); if (!s) return; const dx = e.clientX - s[0], dy = e.clientY - s[1]; palce.set(e.pointerId, [e.clientX, e.clientY]);
  if (palce.size === 2) { const [a, b] = [...palce.values()], r = Math.hypot(a[0] - b[0], a[1] - b[1]); if (szczyp) przybliz(r / szczyp); szczyp = r; }
  if (ruch) return; const q = naKat() / palce.size; yaw = norm(yaw - dx * q); pit = Math.max(-85, Math.min(85, pit + dy * q)); zostalo.push([performance.now(), dx * q, dy * q]); if (zostalo.length > 8) zostalo.shift(); brudne = true;
});
// przeciaganie zaczete na strzalce tez obraca widok; zwykle dotkniecie zostaje kliknieciem
let zStrz = null, bezKlik = 0;
warstwa.addEventListener('pointerdown', e => { bezKlik = 0; zStrz = [e.pointerId, e.clientX, e.clientY]; });
addEventListener('pointermove', e => { if (!zStrz || zStrz[0] !== e.pointerId || Math.hypot(e.clientX - zStrz[1], e.clientY - zStrz[2]) < 9) return; zStrz = null; bezKlik = performance.now() + 60000; plotno.setPointerCapture(e.pointerId); palce.set(e.pointerId, [e.clientX, e.clientY]); vy = vp = 0; zostalo = []; plotno.classList.add('trzyma'); });
for (const t of ['pointerup', 'pointercancel']) addEventListener(t, () => { zStrz = null; if (bezKlik) bezKlik = performance.now() + 80; });
warstwa.addEventListener('click', e => { if (performance.now() < bezKlik) { e.stopPropagation(); e.preventDefault(); } bezKlik = 0; }, true);
const pusc = e => {
  if (!palce.delete(e.pointerId)) return; szczyp = 0; if (palce.size) return; plotno.classList.remove('trzyma'); const n = performance.now(), z = zostalo.filter(a => n - a[0] < 90);
  if (z.length > 1 && !spokojnie.matches) { const d = Math.max(.016, (n - z[0][0]) / 1000), g = x => Math.max(-260, Math.min(260, x)); vy = g(-z.reduce((s, a) => s + a[1], 0) / d); vp = g(z.reduce((s, a) => s + a[2], 0) / d); }
};
for (const t of ['pointerup', 'pointercancel']) plotno.addEventListener(t, pusc);
const przybliz = k => { if (ruch) return; zblizenie = Math.max(.72, Math.min(4, zblizenie * k)); brudne = true; };
plotno.addEventListener('wheel', e => { e.preventDefault(); przybliz(Math.exp(-e.deltaY * (e.ctrlKey ? .01 : .0014))); }, { passive: false });
const klaw = { x: 0, y: 0 }, KL = { ArrowLeft: ['x', -1], ArrowRight: ['x', 1], ArrowUp: ['y', 1], ArrowDown: ['y', -1] };
addEventListener('keydown', e => {
  if (e.ctrlKey || e.metaKey || e.altKey) return; if (e.target.closest?.('#lista')) { if (e.key === 'ArrowLeft' || e.key === 'ArrowRight') { const b = [...lista.querySelectorAll('button')], n = b[b.indexOf(e.target) + (e.key === 'ArrowRight' ? 1 : -1)]; if (n) { n.focus(); e.preventDefault(); } } return; }
  const k = KL[e.key]; if (k) { klaw[k[0]] = k[1]; e.preventDefault(); } else if (e.key === '+' || e.key === '=') przybliz(1.2); else if (e.key === '-') przybliz(1 / 1.2);
});
addEventListener('keyup', e => { const k = KL[e.key]; if (k && klaw[k[0]] === k[1]) klaw[k[0]] = 0; }); addEventListener('blur', () => { klaw.x = klaw.y = 0; });

// ---------- lista miejsc i przyciski ----------
let gr = null, ul = null;
for (const m of M) {
  if (m.g !== gr) { gr = m.g; const s = document.createElement('section'), h = document.createElement('h2'); h.textContent = gr; ul = document.createElement('ul'); s.append(h, ul); lista.append(s); }
  const li = document.createElement('li'), b = document.createElement('button'), i = new Image(300, 200), t = document.createElement('span'); i.src = `mini/${m.id}.jpg`; i.alt = ''; i.draggable = false; i.decoding = 'async'; t.textContent = m.n; b.type = 'button'; b.dataset.id = m.id; b.append(i, t); b.addEventListener('click', () => idz(m.id)); li.append(b); ul.append(li);
}
for (const [s, k] of [['#lewo', -1], ['#prawo', 1]]) $(s).addEventListener('click', () => lista.scrollBy({ left: k * lista.clientWidth * .8, behavior: spokojnie.matches ? 'auto' : 'smooth' }));
$('#dorobione').addEventListener('click', e => { const n = znaczCel < .5; znaczCel = n ? 1 : 0; e.currentTarget.setAttribute('aria-pressed', n); $('#legenda').hidden = !n; $('#wskazowka').classList.add('ukryte'); brudne = true; });
const pe = $('#pelny'); if (document.fullscreenEnabled) { pe.hidden = false; pe.addEventListener('click', () => (document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen()).catch(() => { pe.hidden = true; })); }
$('#plus').addEventListener('click', () => przybliz(1.3)); $('#minus').addEventListener('click', () => przybliz(1 / 1.3));
$('#ponow').addEventListener('click', () => { const id = teraz; $('#blad').hidden = true; if (id) { teraz = null; idz(id); } else idz(zAdresu()); });
const zAdresu = () => (M.find(m => '#' + m.s === location.hash) || M[0]).id; addEventListener('hashchange', () => idz(zAdresu()));
plotno.addEventListener('webglcontextlost', e => { e.preventDefault(); }); plotno.addEventListener('webglcontextrestored', () => { przygotuj(); pusta = tex(null); for (const k in S) delete S[k]; const id = teraz; teraz = null; ruch = null; rozmiar(); idz(id || M[0].id); });
window.SPACER = { stan: () => ({ teraz, yaw, pit, ruch: ruch?.typ || null, foto: S[teraz]?.foto || 0, pelne: !!S[teraz]?.pelne, tekstury: Object.keys(S).length }), patrz: (y, p, z = 1) => { yaw = y; pit = p; zblizenie = z; vy = vp = 0; brudne = true; }, idz };
idz(zAdresu()); requestAnimationFrame(klatka);
}
}
