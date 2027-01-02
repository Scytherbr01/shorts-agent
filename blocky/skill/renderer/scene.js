// Blocky 3D story renderer. Everything is built from boxes in code.
// window.init({story, words, width, height}) then window.renderAt(t) -> base64 JPEG.
import * as THREE from 'three';

let W = 720, H = 1280;
let renderer, scene, camera, sun, hemi, fill, out, octx, vignette;
let story, words = [], shots = [], duration = 0;
const actors = {};          // id -> actor
const houses = {};          // id -> house
const crowdPool = [];
let curShot = -1, worldRoot, kitchenRoot, propRoot, skyTex = {};
let rnd = mulberry(7);
const INSIDE = s => s.set === 'kitchen' || s.set === 'bedroom';
let kwinM, tableG, snowCover, rainMesh, snowMesh, flashLevel = 0;
let towerHands = null;
function setTowerClock(h) { if (!towerHands) return; towerHands[0].rotation.z = -((h % 1) + 1) % 1 * Math.PI * 2; towerHands[1].rotation.z = -(((h % 12) + 12) % 12) / 12 * Math.PI * 2; }
function updateTowerClock(s, tt) { if (!towerHands) return; let h = s.clock ?? 3;
  if (s.clockTo != null) h = lerp(h, s.clockTo, ease(Math.max(0, Math.min(1, (tt - (s.clockStart || 0)) / (s.clockDur || 1)))));
  if (s.clockSpin) h += Math.max(0, tt - (s.clockStart || 0)) * s.clockSpin;
  setTowerClock(h); }

// ---------- utils ----------
function mulberry(a) { return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
const ease = x => x <= 0 ? 0 : x >= 1 ? 1 : x * x * (3 - 2 * x);
const lerp = (a, b, k) => a + (b - a) * k;
const D2R = Math.PI / 180;
function col(c) { return new THREE.Color(c); }
function canvasTex(w, h, draw, repeat) {
  const c = document.createElement('canvas'); c.width = w; c.height = h;
  draw(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace;
  t.magFilter = THREE.NearestFilter; t.anisotropy = 4;
  if (repeat) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(repeat[0], repeat[1]); }
  return t;
}
function noise1(x) { return Math.sin(x * 1.7) * 0.5 + Math.sin(x * 3.1 + 1.3) * 0.3 + Math.sin(x * 7.3 + 2.1) * 0.2; }
const MATS = {};
let _cg, _cm;
const COIN_GEO = () => _cg || (_cg = new THREE.CylinderGeometry(0.17, 0.17, 0.05, 14));
const COIN_MAT = () => _cm || (_cm = new THREE.MeshLambertMaterial({ color: 0xf2c230, emissive: 0x5a3a00 }));
function mat(color, opts = {}) {
  const key = color + JSON.stringify(opts);
  if (!MATS[key]) MATS[key] = new THREE.MeshLambertMaterial({ color: col(color), ...opts });
  return MATS[key];
}
function box(w, h, d, m, x = 0, y = 0, z = 0, parent) {
  const g = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m);
  g.position.set(x, y, z); g.castShadow = true; g.receiveShadow = true;
  if (parent) parent.add(g);
  return g;
}

// ---------- textures ----------
function brickTex(base) {
  return canvasTex(128, 128, (g, w, h) => {
    const b = col(base);
    g.fillStyle = '#' + b.clone().multiplyScalar(0.55).getHexString(); g.fillRect(0, 0, w, h);
    const r = mulberry(base.length * 13);
    for (let row = 0; row < 8; row++) for (let i = -1; i < 5; i++) {
      const k = 0.8 + r() * 0.35; const c = b.clone().multiplyScalar(k);
      g.fillStyle = '#' + c.getHexString();
      g.fillRect(i * 32 + (row % 2) * 16 + 1, row * 16 + 1, 30, 14);
    }
  }, [5, 3]);
}
function plankTex(base, rep = [1, 1]) {
  return canvasTex(64, 64, (g, w, h) => {
    const b = col(base); const r = mulberry(5);
    for (let i = 0; i < 4; i++) { g.fillStyle = '#' + b.clone().multiplyScalar(0.85 + r() * 0.3).getHexString(); g.fillRect(0, i * 16, w, 15); }
    g.fillStyle = 'rgba(0,0,0,.35)'; for (let i = 0; i < 4; i++) g.fillRect(0, i * 16 + 15, w, 1);
  }, rep);
}
function cobbleTex() {
  return canvasTex(256, 256, (g, w, h) => {
    g.fillStyle = '#5b5550'; g.fillRect(0, 0, w, h); const r = mulberry(11);
    for (let y = 0; y < 16; y++) for (let x = 0; x < 16; x++) {
      const v = 120 + r() * 50 | 0; g.fillStyle = `rgb(${v},${v - 8},${v - 18})`;
      g.fillRect(x * 16 + (y % 2) * 8 + 1, y * 16 + 1, 14, 14);
    }
  }, [12, 12]);
}
function roofTex(base) {
  return canvasTex(64, 64, (g, w, h) => {
    const b = col(base);
    for (let i = 0; i < 8; i++) { g.fillStyle = '#' + b.clone().multiplyScalar(i % 2 ? 0.8 : 1).getHexString(); g.fillRect(0, i * 8, w, 8); }
  }, [3, 2]);
}
function stripeTex(a, b) {
  return canvasTex(64, 8, (g) => { for (let i = 0; i < 8; i++) { g.fillStyle = i % 2 ? a : b; g.fillRect(i * 8, 0, 8, 8); } }, [3, 1]);
}
function skyGradient(top, mid, bot) {
  const t = canvasTex(4, 256, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, top); gr.addColorStop(0.55, mid); gr.addColorStop(1, bot); g.fillStyle = gr; g.fillRect(0, 0, w, h); });
  t.magFilter = THREE.LinearFilter; return t;
}
let glowTex, glowTexW;
function makeGlow() {
  glowTex = canvasTex(64, 64, (g, w, h) => { const gr = g.createRadialGradient(32, 32, 0, 32, 32, 32); gr.addColorStop(0, 'rgba(255,220,140,1)'); gr.addColorStop(0.25, 'rgba(255,190,90,.55)'); gr.addColorStop(1, 'rgba(255,160,60,0)'); g.fillStyle = gr; g.fillRect(0, 0, w, h); });
  glowTex.magFilter = THREE.LinearFilter;
  glowTexW = canvasTex(64, 64, (g, w, h) => { const gr = g.createRadialGradient(32, 32, 0, 32, 32, 32); gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(0.3, 'rgba(255,255,255,.45)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = gr; g.fillRect(0, 0, w, h); });
  glowTexW.magFilter = THREE.LinearFilter;
}
// ---------- memory jars / orbs: glowing glass jars (color, glow 0..1, glowTo, glowStart, glowDur, pulse) ----------
let JARS = [];
const JAR_COLS = ['#7fd6ff', '#ffd36b', '#ff8fc8', '#9dff8a', '#c49bff', '#ffb070'];
function makeJarInto(g, p, x = 0, y = 0, z = 0) {
  const j = new THREE.Group(); j.position.set(x, y, z); g.add(j);
  const c = col(p.color || '#7fd6ff');
  const glass = new THREE.Mesh(new THREE.CylinderGeometry(0.16, 0.16, 0.36, 12), new THREE.MeshLambertMaterial({ color: 0xdde8f0, transparent: true, opacity: 0.32, depthWrite: false }));
  glass.position.y = 0.18; j.add(glass);
  box(0.36, 0.07, 0.36, mat(p.lid || '#b08a3a'), 0, 0.39, 0, j);
  if (p.label) { box(0.22, 0.13, 0.02, mat('#fbf6e6'), 0, 0.24, 0.165, j); box(0.15, 0.025, 0.022, mat('#c0392b'), 0, 0.25, 0.167, j); }
  const coreM = new THREE.MeshBasicMaterial({ color: c.clone() });
  const core = new THREE.Mesh(new THREE.SphereGeometry(0.11, 12, 8), coreM); core.position.y = 0.17; j.add(core);
  const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTexW, color: c.clone(), blending: THREE.AdditiveBlending, depthWrite: false, transparent: true }));
  sp.scale.set(0.9, 0.9, 1); sp.position.y = 0.18; j.add(sp);
  const rec = { g: j, core, coreM, sp, c, p, seed: Math.random() * 6 }; JARS.push(rec); setJar(rec, p.glow ?? 1);
  return j;
}
function setJar(J, k) {
  k = Math.max(0, Math.min(1, k)); const d = new THREE.Color(0x2a2e36);
  J.coreM.color.copy(d).lerp(J.c, k); J.core.scale.setScalar(0.35 + 0.65 * k);
  J.sp.material.opacity = k * 0.95; J.sp.visible = k > 0.02;
}
// ---------- thought / speech bubbles: camera-facing sprite (text, size, speech, pop, popAt, color, textColor, wobble) ----------
let BUBBLES = [];
function makeBubbleInto(g, p) {
  const tex = canvasTex(512, 512, (c, W, H) => {
    c.fillStyle = p.color || '#ffffff'; c.strokeStyle = '#1d1a1a'; c.lineWidth = 10;
    const blob = () => { c.beginPath(); for (const [x, y, r] of [[256, 200, 130], [150, 220, 95], [362, 220, 95], [200, 130, 90], [320, 130, 90], [256, 270, 100]]) { c.moveTo(x + r, y); c.arc(x, y, r, 0, 7); } };
    blob(); c.stroke(); blob(); c.fill();
    if (p.speech) { c.beginPath(); c.moveTo(210, 330); c.lineTo(160, 470); c.lineTo(290, 340); c.closePath(); c.stroke(); c.fill(); blob(); c.fill(); }
    else for (const [x, y, r] of [[170, 390, 34], [120, 450, 20]]) { c.beginPath(); c.arc(x, y, r, 0, 7); c.stroke(); c.fill(); }
    if (p.text) { c.fillStyle = p.textColor || '#1d1a1a'; let fs = 120; c.font = `800 ${fs}px Cap, sans-serif`;
      while (c.measureText(p.text).width > 380 && fs > 40) { fs -= 8; c.font = `800 ${fs}px Cap, sans-serif`; }
      c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(p.text, 256, 210); }
  });
  const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex, transparent: true, depthWrite: false }));
  sp.renderOrder = 5; g.add(sp); const rec = { sp, p, size: p.size || 1.6 }; BUBBLES.push(rec); sp.scale.set(rec.size, rec.size, 1); return sp;
}
function updateBubbles(tt) {
  BUBBLES = BUBBLES.filter(B => { let o = B.sp; while (o.parent) o = o.parent; return o.isScene; });
  for (const B of BUBBLES) { const p = B.p; let k = 1;
    if (p.pop !== false) { const u = Math.max(0, Math.min(1, (tt - (p.popAt || 0)) / 0.3)); k = u <= 0 ? 0 : u < 1 ? 1 + 0.25 * Math.sin(u * Math.PI) * (1 - u) + (u - 1) * 0 : 1; k *= Math.min(1, u * 1.6); }
    const w = p.wobble === false ? 0 : Math.sin(tt * 2.2) * 0.04;
    B.sp.visible = k > 0.01; B.sp.scale.set(B.size * k * (1 + w), B.size * k * (1 - w), 1); }
}
function updateJars(tt) {
  JARS = JARS.filter(J => { let o = J.g; while (o.parent) o = o.parent; return o.isScene; });
  for (const J of JARS) { const p = J.p; let k = p.glow ?? 1;
    if (p.glowTo !== undefined) { const u = Math.max(0, Math.min(1, (tt - (p.glowStart || 0)) / (p.glowDur || 1.2))); k = k + (p.glowTo - k) * u; }
    if (p.pulse) k *= 0.75 + 0.25 * Math.sin(tt * 4 + J.seed);
    setJar(J, k); J.core.rotation.y = tt * 1.5; }
}

// ---------- faces ----------
// expressions: neutral happy grin sad surprised worried smug scared angry sleepy suspicious shocked
function drawShadowFace(g, S, expr, opt) {
  g.fillStyle = opt.skin; g.fillRect(0, 0, S, S);
  const s = S / 128; g.save(); g.scale(s, s);
  const ec = opt.eyeColor || '#ffe95a';
  const glow = (x, y, rx, ry, rot) => { g.save(); g.shadowColor = ec; g.shadowBlur = 14; g.fillStyle = ec; g.beginPath(); g.ellipse(x, y, rx, ry, rot, 0, 7); g.fill(); g.restore(); g.fillStyle = '#fffbe0'; g.beginPath(); g.ellipse(x, y, rx * 0.45, ry * 0.45, rot, 0, 7); g.fill(); };
  if (expr === 'angry') { glow(40, 58, 15, 6, 0.35); glow(88, 58, 15, 6, -0.35); }
  else if (expr === 'happy' || expr === 'grin') { g.save(); g.shadowColor = ec; g.shadowBlur = 14; g.strokeStyle = ec; g.lineWidth = 8; g.lineCap = 'round'; g.beginPath(); g.arc(40, 64, 12, Math.PI * 1.15, Math.PI * 1.85); g.moveTo(100, 64); g.arc(88, 64, 12, Math.PI * 1.15, Math.PI * 1.85); g.stroke(); g.restore(); }
  else if (expr === 'sad' || expr === 'worried' || expr === 'sleepy') { glow(40, 60, 13, 7, -0.3); glow(88, 60, 13, 7, 0.3); }
  else if (expr === 'surprised' || expr === 'shocked') { glow(40, 56, 14, 14, 0); glow(88, 56, 14, 14, 0); }
  else { glow(40, 56, 12, 14, 0); glow(88, 56, 12, 14, 0); }
  if (opt.shadowMouth) { g.save(); g.shadowColor = ec; g.shadowBlur = 10; g.strokeStyle = ec; g.lineWidth = 4; g.beginPath(); g.moveTo(44, 94); for (let i = 0; i < 6; i++) g.lineTo(50 + i * 7, i % 2 ? 90 : 98); g.stroke(); g.restore(); }
  g.restore();
}
function drawFace(g, S, expr, open, skin, opt) {
  if (opt.shadow) return drawShadowFace(g, S, expr, opt);
  g.fillStyle = skin; g.fillRect(0, 0, S, S);
  const s = S / 128; g.save(); g.scale(s, s);
  const ink = '#1d1a1a'; g.fillStyle = ink; g.strokeStyle = ink; g.lineCap = 'round'; g.lineJoin = 'round';
  const ex = [42, 86], ey = 56;
  const eye = (x, y, rw = 6, rh = 9) => { g.beginPath(); g.ellipse(x, y, rw, rh, 0, 0, 7); g.fillStyle = ink; g.fill(); g.beginPath(); g.arc(x + 2, y - 3, 2.2, 0, 7); g.fillStyle = '#fff'; g.fill(); g.fillStyle = ink; };
  const arcEye = (x, y) => { g.lineWidth = 5; g.beginPath(); g.arc(x, y + 5, 8, Math.PI * 1.15, Math.PI * 1.85); g.stroke(); };
  const lid = (x, y) => { eye(x, y + 2, 6, 6); g.fillStyle = skin; g.fillRect(x - 9, y - 10, 18, 9); g.fillStyle = ink; g.lineWidth = 4; g.beginPath(); g.moveTo(x - 9, y - 1); g.lineTo(x + 9, y - 1); g.stroke(); };
  const brow = (x, y, tilt) => { g.lineWidth = 4.5; g.beginPath(); g.moveTo(x - 9, y + tilt); g.lineTo(x + 9, y - tilt); g.stroke(); };
  const mouth = (kind) => {
    g.lineWidth = 5; g.beginPath();
    if (kind === 'smile') { g.arc(64, 74, 16, 0.2 * Math.PI, 0.8 * Math.PI); g.stroke(); }
    else if (kind === 'line') { g.moveTo(52, 90); g.lineTo(76, 90); g.stroke(); }
    else if (kind === 'frown') { g.arc(64, 104, 14, 1.2 * Math.PI, 1.8 * Math.PI); g.stroke(); }
    else if (kind === 'smirk') { g.moveTo(52, 90); g.quadraticCurveTo(70, 94, 80, 82); g.stroke(); }
    else if (kind === 'wobble') { g.moveTo(48, 92); g.quadraticCurveTo(54, 86, 60, 92); g.quadraticCurveTo(66, 98, 72, 92); g.quadraticCurveTo(76, 88, 80, 92); g.stroke(); }
    else if (kind === 'O') { g.beginPath(); g.ellipse(64, 92, 8, 11, 0, 0, 7); g.fill(); }
    else if (kind === 'bigO') { g.beginPath(); g.ellipse(64, 94, 11, 15, 0, 0, 7); g.fill(); g.fillStyle = '#c85a5a'; g.beginPath(); g.ellipse(64, 101, 7, 5, 0, 0, 7); g.fill(); g.fillStyle = ink; }
    else if (kind === 'grin') { g.beginPath(); g.moveTo(44, 82); g.quadraticCurveTo(64, 112, 84, 82); g.closePath(); g.fill(); g.fillStyle = '#fff'; g.fillRect(48, 82, 32, 6); g.fillStyle = ink; }
    else if (kind === 'openSmile') { g.beginPath(); g.moveTo(48, 84); g.quadraticCurveTo(64, 104, 80, 84); g.closePath(); g.fill(); g.fillStyle = '#c85a5a'; g.beginPath(); g.ellipse(64, 93, 7, 3.5, 0, 0, 7); g.fill(); g.fillStyle = ink; }
    else if (kind === 'openFlat') { g.beginPath(); g.ellipse(64, 91, 11, 6, 0, 0, 7); g.fill(); }
  };
  let m = 'smile';
  switch (expr) {
    case 'happy': arcEye(ex[0], ey); arcEye(ex[1], ey); m = open ? 'openSmile' : 'smile'; break;
    case 'grin': eye(ex[0], ey); eye(ex[1], ey); brow(ex[0], 38, 2); brow(ex[1], 38, -2); m = 'grin'; break;
    case 'neutral': eye(ex[0], ey); eye(ex[1], ey); m = open ? 'openFlat' : 'line'; break;
    case 'sad': eye(ex[0], ey + 2); eye(ex[1], ey + 2); brow(ex[0], 40, -5); brow(ex[1], 40, 5); m = open ? 'openFlat' : 'frown'; break;
    case 'surprised': g.fillStyle = '#fff'; g.beginPath(); g.arc(ex[0], ey, 11, 0, 7); g.arc(ex[1], ey, 11, 0, 7); g.fill(); g.fillStyle = ink; g.beginPath(); g.arc(ex[0], ey, 5.5, 0, 7); g.arc(ex[1], ey, 5.5, 0, 7); g.fill(); brow(ex[0], 32, 0); brow(ex[1], 32, 0); m = open ? 'bigO' : 'O'; break;
    case 'shocked': g.fillStyle = '#fff'; g.beginPath(); g.arc(ex[0], ey, 12, 0, 7); g.arc(ex[1], ey, 12, 0, 7); g.fill(); g.fillStyle = ink; g.beginPath(); g.arc(ex[0], ey, 3.5, 0, 7); g.arc(ex[1], ey, 3.5, 0, 7); g.fill(); brow(ex[0], 30, -2); brow(ex[1], 30, 2); m = 'bigO'; break;
    case 'worried': eye(ex[0], ey); eye(ex[1], ey); brow(ex[0], 40, -5); brow(ex[1], 40, 5); m = open ? 'openFlat' : 'wobble'; break;
    case 'scared': g.fillStyle = '#fff'; g.beginPath(); g.arc(ex[0], ey, 10, 0, 7); g.arc(ex[1], ey, 10, 0, 7); g.fill(); g.fillStyle = ink; g.beginPath(); g.arc(ex[0], ey + 1, 3, 0, 7); g.arc(ex[1], ey + 1, 3, 0, 7); g.fill(); brow(ex[0], 36, -6); brow(ex[1], 36, 6); m = open ? 'bigO' : 'wobble';
      g.fillStyle = '#7fc8ff'; g.beginPath(); g.moveTo(104, 30); g.quadraticCurveTo(112, 44, 104, 48); g.quadraticCurveTo(96, 44, 104, 30); g.fill(); g.fillStyle = ink; break;
    case 'smug': lid(ex[0], ey); lid(ex[1], ey); brow(ex[0], 40, 3); brow(ex[1], 36, -1); m = 'smirk'; break;
    case 'suspicious': lid(ex[0], ey); lid(ex[1], ey); brow(ex[0], 42, 5); brow(ex[1], 42, -5); m = open ? 'openFlat' : 'line'; break;
    case 'angry': eye(ex[0], ey + 2); eye(ex[1], ey + 2); brow(ex[0], 40, 6); brow(ex[1], 40, -6); m = open ? 'openFlat' : 'frown'; break;
    case 'sleepy': g.lineWidth = 4; g.beginPath(); g.moveTo(ex[0] - 8, ey); g.lineTo(ex[0] + 8, ey); g.moveTo(ex[1] - 8, ey); g.lineTo(ex[1] + 8, ey); g.stroke(); m = 'line'; break;
    default: eye(ex[0], ey); eye(ex[1], ey); m = open ? 'openSmile' : 'smile';
  }
  if (open && (m === 'smile' || m === 'line' || m === 'wobble' || m === 'frown' || m === 'smirk')) m = 'openFlat';
  mouth(m);
  if (opt.glasses) { g.strokeStyle = '#333'; g.lineWidth = 3; g.beginPath(); g.arc(ex[0], ey, 13, 0, 7); g.moveTo(ex[1] + 13, ey); g.arc(ex[1], ey, 13, 0, 7); g.moveTo(ex[0] + 13, ey); g.lineTo(ex[1] - 13, ey); g.stroke(); }
  if (opt.freckles) { g.fillStyle = 'rgba(150,80,40,.6)'; for (const [x, y] of [[30, 74], [36, 78], [26, 79], [92, 74], [98, 78], [102, 73]]) { g.beginPath(); g.arc(x, y, 1.8, 0, 7); g.fill(); } }
  if (opt.blush && (expr === 'happy' || expr === 'grin')) { g.fillStyle = 'rgba(255,110,110,.35)'; g.beginPath(); g.ellipse(26, 76, 9, 5, 0, 0, 7); g.ellipse(102, 76, 9, 5, 0, 0, 7); g.fill(); }
  if (opt.mustache) { g.fillStyle = opt.hairColor || '#3b2a1a'; g.beginPath(); g.ellipse(56, 80, 10, 4.5, 0.2, 0, 7); g.ellipse(72, 80, 10, 4.5, -0.2, 0, 7); g.fill(); }
  g.restore();
}
function faceTex(a, expr, open) {
  const key = expr + (open ? '_o' : '');
  if (!a.faces[key]) a.faces[key] = canvasTex(128, 128, (g, w) => drawFace(g, w, expr, open, a.spec.skin, a.spec));
  return a.faces[key];
}

// ---------- characters ----------
function makeCharacter(id, spec) {
  if (spec.shadow) { const sc = spec.shadowColor || '#1b1528'; spec = Object.assign({ skin: sc, shirt: sc, pants: sc, shoes: sc, hair: 'spiky', hairColor: sc }, spec); }
  spec = Object.assign({ skin: '#f2c79b', shirt: '#2f8fd8', pants: '#2b3a55', hair: 'short', hairColor: '#3b2a1a', scale: 1, shoes: '#222' }, spec);
  const root = new THREE.Group(); root.name = id;
  const body = new THREE.Group(); root.add(body);
  const skinM = mat(spec.skin), shirtM = mat(spec.shirt), pantsM = mat(spec.pants), shoeM = mat(spec.shoes);
  const legs = [];
  for (const sx of [-0.25, 0.25]) {
    const p = new THREE.Group(); p.position.set(sx, 1.0, 0); body.add(p);
    box(0.48, 0.82, 0.48, pantsM, 0, -0.41, 0, p); box(0.5, 0.2, 0.52, shoeM, 0, -0.9, 0.02, p);
    legs.push(p);
  }
  const torso = new THREE.Group(); torso.position.set(0, 1.0, 0); body.add(torso);
  box(1.0, 1.0, 0.5, shirtM, 0, 0.5, 0, torso);
  if (spec.apron) box(0.82, 1.25, 0.04, mat('#f4f1ea'), 0, 0.25, 0.27, torso);
  if (spec.stripes) for (let i = 0; i < 3; i++) box(1.02, 0.12, 0.52, mat(spec.stripes), 0, 0.2 + i * 0.3, 0, torso);
  if (spec.vest) { box(0.32, 1.0, 0.52, mat(spec.vest), -0.34, 0.5, 0, torso); box(0.32, 1.0, 0.52, mat(spec.vest), 0.34, 0.5, 0, torso); }
  const arms = [];
  for (const sx of [-0.75, 0.75]) {
    const p = new THREE.Group(); p.position.set(sx, 1.88, 0); body.add(p);
    box(0.48, 0.66, 0.48, spec.sleeves === false ? skinM : shirtM, 0, -0.3, 0, p);
    box(0.46, 0.3, 0.46, skinM, 0, -0.78, 0, p);
    arms.push(p);
  }
  const head = new THREE.Group(); head.position.set(0, 2.0, 0); body.add(head);
  const faceMat = new THREE.MeshLambertMaterial({ map: null, color: 0xffffff });
  const hm = [skinM, skinM, skinM, skinM, faceMat, skinM];
  const hmesh = new THREE.Mesh(new THREE.BoxGeometry(0.8, 0.76, 0.76), hm); hmesh.position.y = 0.4; hmesh.castShadow = true; head.add(hmesh);
  const hairM = new THREE.MeshLambertMaterial({ color: col(spec.hairColor) });
  const hs = spec.hair;
  if (hs === 'short' || hs === 'pigtails' || hs === 'long' || hs === 'bun' || hs === 'spiky' || hs === 'curly') {
    box(0.86, 0.2, 0.82, hairM, 0, 0.84, -0.01, head);
    box(0.86, 0.5, 0.14, hairM, 0, 0.6, -0.36, head);
    box(0.08, 0.32, 0.8, hairM, -0.42, 0.66, 0, head); box(0.08, 0.32, 0.8, hairM, 0.42, 0.66, 0, head);
    box(0.86, 0.1, 0.12, hairM, 0, 0.73, 0.36, head);
  }
  if (hs === 'long') { box(0.86, 0.8, 0.14, hairM, 0, 0.3, -0.4, head); box(0.1, 0.7, 0.4, hairM, -0.44, 0.38, -0.2, head); box(0.1, 0.7, 0.4, hairM, 0.44, 0.38, -0.2, head); }
  if (hs === 'pigtails') { box(0.24, 0.4, 0.24, hairM, -0.55, 0.55, -0.1, head); box(0.24, 0.4, 0.24, hairM, 0.55, 0.55, -0.1, head); box(0.12, 0.12, 0.12, mat(spec.bow || '#e0457b'), -0.5, 0.8, -0.1, head); box(0.12, 0.12, 0.12, mat(spec.bow || '#e0457b'), 0.5, 0.8, -0.1, head); }
  if (hs === 'bun') box(0.36, 0.3, 0.34, hairM, 0, 1.0, -0.22, head);
  if (hs === 'spiky') for (let i = -1; i <= 1; i++) { const s = box(0.22, 0.26, 0.22, hairM, i * 0.26, 1.0, 0.05, head); s.rotation.z = i * 0.3; }
  if (hs === 'curly') for (let i = -1; i <= 1; i++) for (let j = -1; j <= 0; j++) box(0.3, 0.2, 0.3, hairM, i * 0.28, 0.98, j * 0.3 + 0.1, head);
  if (spec.hat === 'baker') { const h = new THREE.Mesh(new THREE.CylinderGeometry(0.42, 0.42, 0.25, 10), mat('#ffffff')); h.position.y = 0.88; head.add(h); const t = new THREE.Mesh(new THREE.CylinderGeometry(0.55, 0.45, 0.45, 10), mat('#ffffff')); t.position.y = 1.2; head.add(t); }
  if (spec.hat === 'cap') { box(0.86, 0.24, 0.84, mat(spec.hatColor || '#c0392b'), 0, 0.88, 0, head); box(0.8, 0.06, 0.4, mat(spec.hatColor || '#c0392b'), 0, 0.78, 0.5, head); }
  if (spec.hat === 'top') { box(0.9, 0.06, 0.9, mat('#222'), 0, 0.82, 0, head); box(0.6, 0.55, 0.6, mat('#222'), 0, 1.1, 0, head); }
  root.scale.setScalar(spec.scale);
  const steam = [];
  for (let i = 0; i < 4; i++) { const m = new THREE.Mesh(new THREE.BoxGeometry(0.22, 0.22, 0.22), new THREE.MeshLambertMaterial({ color: 0xf2f2f2, transparent: true, opacity: 0.8 })); m.visible = false; head.add(m); steam.push(m); }
  const a = { id, kind: 'human', spec, root, body, legs, arms, head, torso, faceMat, faces: {}, props: {}, hairM, steam };
  if (spec.shadow) makeShadowy(a);
  return a;
}
// shadow creatures: private see-through dark materials (fade with opacity/fadeTo), glowing eye face
function makeShadowy(a) {
  a.fadeMats = []; const sc = col(a.spec.shadowColor || '#1b1528');
  a.root.traverse(o => { if (!o.isMesh) return; if (a.steam && a.steam.includes(o)) return;
    const clone = m => { if (m === a.faceMat) { m.transparent = true; m.emissive = new THREE.Color(0xffffff); a.fadeMats.push(m); return m; }
      const n = m.clone(); n.transparent = true; n.color = sc.clone(); n.emissive = new THREE.Color(a.spec.shadowGlow || '#140a24'); a.fadeMats.push(n); return n; };
    o.material = Array.isArray(o.material) ? o.material.map(clone) : clone(o.material); o.castShadow = false; });
  if (a.hairM) a.hairM = new THREE.MeshLambertMaterial(); // hair stays shadow-coloured
}
function applyFade(a, spec, tt) {
  if (!a.fadeMats) return;
  const o0 = spec.opacity ?? a.spec.opacity ?? 0.92;
  let o = o0; if (spec.fadeTo != null) { const k = Math.max(0, Math.min(1, (tt - (spec.fadeStart || 0)) / (spec.fadeDur || 1.2))); o = lerp(o0, spec.fadeTo, k); }
  for (const m of a.fadeMats) m.opacity = o;
  a.root.visible = o > 0.01;
}
function makeSpider(id, spec) {
  spec = Object.assign({ scale: 1, shadow: true, skin: spec.shadowColor || '#1b1528' }, spec);
  const sc = spec.skin; const root = new THREE.Group(); const body = new THREE.Group(); root.add(body);
  const m = mat(sc);
  box(1.1, 0.7, 1.3, m, 0, 0.95, -0.35, body);
  const head = new THREE.Group(); head.position.set(0, 0.9, 0.45); body.add(head);
  const faceMat = new THREE.MeshLambertMaterial({ color: 0xffffff });
  const hmesh = new THREE.Mesh(new THREE.BoxGeometry(0.7, 0.55, 0.5), [m, m, m, m, faceMat, m]); head.add(hmesh);
  const legs = [];
  for (let i = 0; i < 4; i++) for (const side of [-1, 1]) {
    const p = new THREE.Group(); p.position.set(side * 0.5, 0.95, 0.25 - i * 0.38); body.add(p);
    const up = box(0.9, 0.14, 0.14, m, side * 0.42, 0.22, 0, p); up.rotation.z = side * 0.55;
    box(0.14, 1.05, 0.14, m, side * 0.86, -0.2, 0, p);
    p.rotation.y = side * (0.45 - i * 0.3); legs.push({ p, side, i });
  }
  root.scale.setScalar(spec.scale);
  const faceT = canvasTex(64, 48, (g) => { g.fillStyle = sc; g.fillRect(0, 0, 64, 48); g.shadowColor = spec.eyeColor || '#ff5a5a'; g.shadowBlur = 8; g.fillStyle = spec.eyeColor || '#ff5a5a';
    for (const [x, y, r] of [[22, 20, 6], [42, 20, 6], [12, 12, 3.5], [52, 12, 3.5], [16, 32, 3], [48, 32, 3], [32, 10, 3]]) { g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); } });
  faceMat.map = faceT; faceMat.emissiveMap = faceT;
  const a = { id, kind: 'spider', spec, root, body, legs, head, faces: {}, props: {}, faceMat };
  makeShadowy(a); return a;
}
function poseSpider(a, spec, tt, dur, t, s) {
  let pos = [spec.pos[0], spec.pos[1]]; let yaw = (spec.rot || 0) * D2R;
  if (spec.faceTo) yaw = lookYaw(pos, spec.faceTo === 'cam' ? [camera.position.x, camera.position.z] : spec.faceTo);
  let walking = 0;
  if (spec.walkTo) { const k = Math.min(1, tt / (spec.walkDur || dur)); if (k < 1) { yaw = lookYaw(pos, spec.walkTo); walking = 1; } pos = [lerp(pos[0], spec.walkTo[0], k), lerp(pos[1], spec.walkTo[1], k)]; }
  const off = INSIDE(s) ? 300 : 0;
  a.root.position.set(pos[0] + off, spec.y || 0, pos[1]); a.root.rotation.y = yaw;
  const sp = walking ? 14 : 3, amp = walking ? 0.35 : 0.06;
  a.legs.forEach(L => { L.p.rotation.x = Math.sin(t * sp + L.i * 1.6 + (L.side > 0 ? Math.PI : 0)) * amp; });
  a.body.position.y = walking ? Math.abs(Math.sin(t * sp)) * 0.06 : Math.sin(t * 2) * 0.03;
  a.head.rotation.y = spec.anim === 'lookAround' ? Math.sin(t * 2) * 0.5 : 0;
  a.root.scale.setScalar(spec.scaleTo != null ? lerp(spec.scale ?? a.spec.scale, spec.scaleTo, ease(Math.max(0, Math.min(1, (tt - (spec.scaleStart || 0)) / (spec.scaleDur || 1.2))))) : (spec.scale ?? a.spec.scale));
  applyFade(a, spec, tt);
}
function makeDog(id, spec) {
  spec = Object.assign({ fur: '#a8743f', spot: '#6d4522', scale: 1 }, spec);
  const root = new THREE.Group(); const body = new THREE.Group(); root.add(body);
  const fm = mat(spec.fur), sm = mat(spec.spot);
  box(0.55, 0.5, 1.0, fm, 0, 0.62, 0, body); box(0.4, 0.2, 0.5, sm, 0, 0.88, -0.1, body);
  const legs = [];
  for (const [x, z] of [[-0.18, 0.35], [0.18, 0.35], [-0.18, -0.35], [0.18, -0.35]]) { const p = new THREE.Group(); p.position.set(x, 0.42, z); body.add(p); box(0.16, 0.42, 0.16, fm, 0, -0.21, 0, p); legs.push(p); }
  const head = new THREE.Group(); head.position.set(0, 0.9, 0.5); body.add(head);
  const faceMat = new THREE.MeshLambertMaterial({ color: 0xffffff });
  const hmesh = new THREE.Mesh(new THREE.BoxGeometry(0.5, 0.46, 0.46), [fm, fm, fm, fm, faceMat, fm]); hmesh.castShadow = true; head.add(hmesh);
  box(0.26, 0.2, 0.2, mat('#d8b08a'), 0, -0.1, 0.3, head); box(0.1, 0.08, 0.06, mat('#222'), 0, -0.02, 0.41, head);
  box(0.12, 0.3, 0.14, sm, -0.27, 0.1, -0.05, head); box(0.12, 0.3, 0.14, sm, 0.27, 0.1, -0.05, head);
  const jaw = new THREE.Group(); jaw.position.set(0, -0.2, 0.2); head.add(jaw); box(0.24, 0.06, 0.2, mat('#d8b08a'), 0, -0.03, 0.1, jaw); box(0.18, 0.03, 0.16, mat('#5a1f24'), 0, 0.005, 0.1, jaw);
  const tail = new THREE.Group(); tail.position.set(0, 0.8, -0.5); body.add(tail); box(0.1, 0.1, 0.4, fm, 0, 0.1, -0.15, tail); tail.rotation.x = 0.6;
  root.scale.setScalar(spec.scale);
  const faceT = canvasTex(64, 64, (g) => { g.fillStyle = spec.fur; g.fillRect(0, 0, 64, 64); g.fillStyle = '#1d1a1a'; g.beginPath(); g.arc(18, 26, 5, 0, 7); g.arc(46, 26, 5, 0, 7); g.fill(); g.fillStyle = '#fff'; g.beginPath(); g.arc(20, 24, 1.6, 0, 7); g.arc(48, 24, 1.6, 0, 7); g.fill(); });
  faceMat.map = faceT;
  return { id, kind: 'dog', spec, root, body, legs, head, tail, jaw, faces: {}, props: {} };
}

// ---------- painted lines (glowing ground stripes) ----------
const lines = {};
function makeLine(L) {
  const g = new THREE.Group(); const w = L.width || 0.6; const m = new THREE.MeshLambertMaterial({ color: col(L.color || '#2f7fe8'), emissive: col(L.color || '#2f7fe8'), emissiveIntensity: 0.35 });
  m.transparent = true;
  const pts = L.points.slice(); if (L.closed) pts.push(pts[0]); const segs = []; let cum = 0;
  for (let i = 0; i + 1 < pts.length; i++) { const [x0, z0] = pts[i], [x1, z1] = pts[i + 1]; const len = Math.hypot(x1 - x0, z1 - z0);
    const b = new THREE.Mesh(new THREE.BoxGeometry(w, 0.04, len + w), m); b.position.set((x0 + x1) / 2, 0.03, (z0 + z1) / 2); b.rotation.y = Math.atan2(x1 - x0, z1 - z0); b.receiveShadow = true; g.add(b);
    segs.push({ b, x0, z0, x1, z1, len, c0: cum }); cum += len; }
  const light = new THREE.PointLight(col(L.color || '#2f7fe8'), 0, 9, 1.4); g.add(light);
  worldRoot.add(g); return { g, m, spec: L, light, base: col(L.color || '#2f7fe8'), segs, total: cum, w };
}
function updateLines(s, tt, t) {
  const night = ['night', 'dusk'].includes(s.time || story.time);
  for (const id in lines) { const L = lines[id]; let md = (s.lines || {})[id] ?? (L.spec.hidden ? 'off' : 'on');
    if (typeof md === 'string') md = { mode: md };
    L.g.visible = md.mode !== 'off'; L.m.color.copy(md.color ? col(md.color) : L.base); L.m.emissive.copy(L.m.color);
    const k = ease(Math.min(1, tt / Math.max(0.01, s.dur)));
    let e = night ? 0.8 : 0.35;
    if (md.mode === 'pulse') e = e + 0.5 * (0.5 + 0.5 * Math.sin(t * 6));
    if (md.mode === 'flash') e = e + k * 2.2 + 0.3 * Math.sin(t * 20) * k;
    if (md.mode === 'glow') e = e + 0.9;
    L.m.emissiveIntensity = e;
    // draw: reveal the line along its points (from..to of its length over start..start+dur); fade: opacity to 0
    let p = 1; if (md.mode === 'draw' || md.draw) { const d = md.draw || md; const a = d.from ?? 0, b = d.to ?? 1;
      const kk = Math.max(0, Math.min(1, (tt - (d.start || 0)) / Math.max(0.01, d.dur || s.dur))); p = a + (b - a) * (d.ease === false ? kk : ease(kk)); }
    const reach = p * L.total;
    for (const S of L.segs) { const f = Math.max(0, Math.min(1, (reach - S.c0) / Math.max(0.001, S.len))); S.b.visible = f > 0.001;
      S.b.scale.z = Math.max(0.001, (f * S.len + L.w) / (S.len + L.w)); const fl = f * S.len / Math.max(0.001, S.len);
      S.b.position.set(S.x0 + (S.x1 - S.x0) * fl / 2, 0.03, S.z0 + (S.z1 - S.z0) * fl / 2); }
    let op = 1; if (md.fade) { const d = md.fade === true ? {} : md.fade; const kk = Math.max(0, Math.min(1, (tt - (d.start || 0)) / Math.max(0.01, d.dur || s.dur))); op = 1 - ease(kk); }
    L.m.opacity = op; L.m.depthWrite = op > 0.99; if (op < 0.01) L.g.visible = false;
    const at = md.light || (s.cam && s.cam.look && Array.isArray(s.cam.look) ? [s.cam.look[0], s.cam.look[2]] : null);
    if (night && at && md.mode !== 'off') { L.light.position.set(at[0], 1.2, at[1]); L.light.color.copy(L.m.color); L.light.intensity = (6 + e * 6) * op; } else L.light.intensity = 0;
  }
}


// ---------- bad-luck cloud: per actor "badCloud": true | {color, rain:false, storm:true, y, size, fadeIn} (follows the person, rains only on them) ----------
function updateBadCloud(a, bc, t, tt, baseY) {
  if (!bc && !a.badCloud) return;
  if (!a.badCloud) { const g = new THREE.Group(); const cm = new THREE.MeshLambertMaterial({ color: 0x55585f, transparent: true, opacity: 1 }); const r = mulberry(a.id.length * 7 + 3);
    for (let i = 0; i < 6; i++) { const sz = 0.35 + r() * 0.3; const b = new THREE.Mesh(new THREE.BoxGeometry(sz * 1.3, sz, sz), cm); b.position.set((i - 2.5) * 0.24, (i % 2) * 0.14 + r() * 0.08, (r() - 0.5) * 0.3); g.add(b); }
    const drops = []; const dm = new THREE.MeshBasicMaterial({ color: 0x9fc4ff, transparent: true, opacity: 0.85 });
    for (let i = 0; i < 12; i++) { const d = new THREE.Mesh(new THREE.BoxGeometry(0.025, 0.22, 0.025), dm); g.add(d); drops.push(d); }
    const bolt = new THREE.Group(); const bm = new THREE.MeshBasicMaterial({ color: 0xffe14a });
    [[0, -0.25, 0.4], [0.08, -0.5, -0.5], [0, -0.75, 0.4]].forEach(([x, y, rz]) => { const m = new THREE.Mesh(new THREE.BoxGeometry(0.06, 0.3, 0.06), bm); m.position.set(x, y, 0.1); m.rotation.z = rz; bolt.add(m); }); g.add(bolt);
    a.root.add(g); a.badCloud = { g, cm, drops, bolt }; }
  const B = a.badCloud; B.g.visible = !!bc; if (!bc) return;
  const o = typeof bc === 'object' ? bc : {}; const y = o.y ?? baseY;
  B.cm.color.set(col(o.color || '#55585f')); B.g.scale.setScalar(o.size || 1);
  const k = o.fadeIn ? Math.max(0, Math.min(1, tt / o.fadeIn)) : 1; B.cm.opacity = k;
  B.g.position.set(Math.sin(t * 1.3) * 0.06, y + Math.sin(t * 2.1) * 0.06 + (1 - k) * 1.5, 0);
  B.drops.forEach((d, i) => { d.visible = o.rain !== false && k > 0.5; const h = y - 0.2; const f = ((t * 1.6 + hash01(i, 5)) % 1);
    d.position.set((hash01(i, 6) - 0.5) * 1.1, -0.15 - f * h, (hash01(i, 7) - 0.5) * 0.5); });
  B.bolt.visible = !!o.storm && (Math.floor(t * 6) % 5 === 0);
}
// ---------- mirror / glass shards ----------
function mirrorTex(p) {
  return canvasTex(128, 192, (g, w, h) => {
    const gr = g.createLinearGradient(0, 0, w, h); gr.addColorStop(0, p.glass || '#cfe6f5'); gr.addColorStop(0.5, '#eef8ff'); gr.addColorStop(1, p.glass || '#a9c9e0');
    g.fillStyle = gr; g.fillRect(0, 0, w, h);
    g.fillStyle = 'rgba(255,255,255,0.7)'; g.save(); g.translate(w * 0.3, h * 0.3); g.rotate(-0.6); g.fillRect(-4, -40, 8, 80); g.fillRect(10, -30, 4, 60); g.restore();
    if (p.face) { g.fillStyle = 'rgba(20,10,30,0.55)'; g.fillRect(0, 0, w, h); const ec = p.eyeColor || '#ff3b3b';
      g.fillStyle = ec; g.shadowColor = ec; g.shadowBlur = 12; g.beginPath(); g.ellipse(w * 0.34, h * 0.42, 11, 8, 0.3, 0, 7); g.ellipse(w * 0.66, h * 0.42, 11, 8, -0.3, 0, 7); g.fill();
      g.lineWidth = 5; g.strokeStyle = ec; g.beginPath(); g.moveTo(w * 0.25, h * 0.6); g.quadraticCurveTo(w * 0.5, h * 0.76, w * 0.75, h * 0.6); g.stroke(); g.shadowBlur = 0; }
    if (p.broken) { const r = mulberry(p.seed || 4); g.strokeStyle = '#2b3440'; g.lineWidth = 2.5; const cx = w * 0.52, cy = h * 0.45;
      for (let i = 0; i < 11; i++) { const a = i / 11 * 6.28 + r() * 0.4; let x = cx, y = cy; g.beginPath(); g.moveTo(x, y);
        for (let j = 0; j < 4; j++) { x += Math.cos(a + (r() - 0.5) * 0.6) * 30; y += Math.sin(a + (r() - 0.5) * 0.6) * 30; g.lineTo(x, y); } g.stroke(); }
      for (let i = 1; i < 4; i++) { g.beginPath(); g.arc(cx, cy, i * 22 + r() * 6, 0, 6.28); g.stroke(); } }
  });
}
function makeMirrorInto(g, p) {
  const W = p.w || 1.0, H = p.h || 1.4; const fm = mat(p.frame || '#a0772c', { emissive: col('#2a1a00') });
  if (p.handle) box(0.12, 0.5, 0.1, fm, 0, -H / 2 - 0.22, 0, g);
  box(W + 0.16, H + 0.16, 0.08, fm, 0, 0, -0.03, g);
  const gl = new THREE.Mesh(new THREE.PlaneGeometry(W, H), new THREE.MeshBasicMaterial({ map: mirrorTex(p), toneMapped: false })); gl.position.z = 0.016; g.add(gl);
  if (p.stand) { g.position.y += 0; box(0.12, 0.12, 0.8, fm, 0, -H / 2 - 0.1, -0.3, g); }
}
// ---------- props ----------
function makeProp(p) {
  const g = new THREE.Group(); const t = p.type;
  if (t === 'cookie') { const c = new THREE.Mesh(new THREE.CylinderGeometry(0.16, 0.16, 0.05, 12), mat('#c98a45')); g.add(c); for (let i = 0; i < 4; i++) box(0.04, 0.03, 0.04, mat('#3a2010'), Math.cos(i * 1.7) * 0.08, 0.03, Math.sin(i * 1.7) * 0.08, g); }
  else if (t === 'coin') { const c = new THREE.Mesh(COIN_GEO(), COIN_MAT()); c.rotation.x = Math.PI / 2; g.add(c); }
  else if (t === 'coinPile') {
    const r = mulberry(p.seed || 9), n = Math.round((p.size || 1) * 70), R = 0.9 * (p.size || 1);
    const m = p.color ? mat(p.color) : COIN_MAT();
    for (let i = 0; i < n; i++) { const a = r() * 6.28, d = Math.sqrt(r()) * R; const h = (1 - d / R) * R * 0.8 + r() * 0.1;
      const c = new THREE.Mesh(COIN_GEO(), m); c.position.set(Math.cos(a) * d, Math.max(0.03, h), Math.sin(a) * d); c.rotation.set(r() * 0.8 - 0.4, r() * 6, r() * 0.8 - 0.4); c.castShadow = i % 4 === 0; g.add(c); }
  }
  else if (t === 'plate') { const c = new THREE.Mesh(new THREE.CylinderGeometry(0.35, 0.3, 0.04, 16), mat('#f4f4f4')); g.add(c); }
  else if (t === 'crumbs') { const r = mulberry(3); for (let i = 0; i < 9; i++) box(0.05, 0.05, 0.03, mat('#b5793a'), (r() - 0.5) * 0.5, (r() - 0.5) * 0.4, 0, g); }
  else if (t === 'bread') { for (let i = 0; i < (p.n || 1); i++) { const b = box(0.5, 0.22, 0.26, mat('#d39a4f'), i * 0.32 - (p.n || 1) * 0.16, 0, (i % 2) * 0.1, g); b.rotation.y = 0.3 * (i % 2 ? 1 : -1); } }
  else if (t === 'cloth') { box(0.9, 0.05, 0.8, mat(p.color || '#7a3b8c'), 0, 0, 0, g); }
  else if (t === 'crate') box(0.9, 0.9, 0.9, mat('#a0703d', { map: plankTex('#a0703d') }), 0, 0.45, 0, g);
  else if (t === 'barrel') { const c = new THREE.Mesh(new THREE.CylinderGeometry(0.45, 0.4, 1.1, 10), mat('#8a5a2b')); c.position.y = 0.55; c.castShadow = true; g.add(c); }
  else if (t === 'key') { box(0.06, 0.35, 0.04, mat(p.color || '#e8c140', { emissive: col('#3a2a00') }), 0, 0, 0, g); box(0.2, 0.2, 0.04, mat(p.color || '#e8c140'), 0, 0.22, 0, g); }
  else if (t === 'lantern') { const L = makeLantern(); g.add(L.group); g.userData.lantern = L; }
  else if (t === 'lanternPost') { box(0.22, 2.2, 0.22, mat('#2b2622'), 0, 1.1, 0, g); box(0.7, 0.1, 0.1, mat('#2b2622'), 0.3, 2.2, 0, g); const L = makeLantern(); L.group.position.set(0.6, 1.8, 0); g.add(L.group); g.userData.lantern = L; }
  else if (t === 'tree') addTree(g, 0, 0);
  else if (t === 'bench') { box(2, 0.12, 0.6, mat('#8a5a2b'), 0, 0.5, 0, g); box(0.12, 0.5, 0.5, mat('#444'), -0.8, 0.25, 0, g); box(0.12, 0.5, 0.5, mat('#444'), 0.8, 0.25, 0, g); }
  else if (t === 'ball') { const c = new THREE.Mesh(new THREE.SphereGeometry(p.r || 0.18, 14, 10), mat(p.color || '#e23b3b')); c.castShadow = true; c.position.y = p.r || 0.18; g.add(c); box(0.37, 0.05, 0.05, mat('#ffffff'), 0, (p.r || 0.18), 0, g); }
  else if (t === 'book') { const cv = mat(p.color || '#8a3b2a'), pg = mat('#fbf6e6'), ink = mat('#4a5a8a');
    if (p.open === false) { box(0.5, 0.08, 0.36, cv, 0, 0.04, 0, g); box(0.46, 0.06, 0.34, pg, 0.02, 0.04, 0, g); }
    else { for (const sx of [-1, 1]) { box(0.36, 0.03, 0.46, cv, sx * 0.19, 0.015, 0, g); box(0.33, 0.03, 0.42, pg, sx * 0.18, 0.04, 0, g);
      for (let i = 0; i < 5; i++) box(0.24, 0.012, 0.02, ink, sx * 0.18, 0.058, -0.14 + i * 0.07, g); } } }
  else if (t === 'note') { box(0.42, 0.02, 0.3, mat('#fbf6e6'), 0, 0.01, 0, g); for (let i = 0; i < 3; i++) box(0.3, 0.022, 0.025, mat('#4a5a8a'), 0, 0.012, -0.08 + i * 0.08, g); }
  else if (t === 'bubble') makeBubbleInto(g, p);
  else if (t === 'cake') { const c1 = new THREE.Mesh(new THREE.CylinderGeometry(0.42, 0.42, 0.26, 16), mat(p.color || '#f4c6d6')); c1.position.y = 0.13; c1.castShadow = true; g.add(c1);
    const c2 = new THREE.Mesh(new THREE.CylinderGeometry(0.43, 0.43, 0.05, 16), mat('#ffffff')); c2.position.y = 0.27; g.add(c2);
    if (p.candle !== false) { box(0.05, 0.2, 0.05, mat('#4aa3e0'), 0, 0.39, 0, g); box(0.05, 0.07, 0.05, mat('#ffd34a', { emissive: col('#ff9a00') }), 0, 0.53, 0, g); } }
  else if (t === 'slice') { box(0.3, 0.26, 0.18, mat(p.color || '#f4c6d6'), 0, 0.13, 0, g); box(0.3, 0.05, 0.18, mat('#ffffff'), 0, 0.28, 0, g); }
  else if (t === 'remote') { box(0.12, 0.04, 0.4, mat('#222'), 0, 0, 0, g); box(0.05, 0.02, 0.05, mat('#e23b3b'), 0, 0.03, -0.12, g); }
  else if (t === 'meter') { box(0.14, 1.3, 0.14, mat('#555'), 0, 0.65, 0, g); box(0.38, 0.5, 0.3, mat('#8a96a3'), 0, 1.5, 0, g); box(0.26, 0.18, 0.02, mat('#cfe8ff', { emissive: col('#203040') }), 0, 1.58, 0.16, g); }
  else if (t === 'bike') { const wm = mat('#222'), fm = mat(p.color || '#e23b3b');
    for (const z of [-0.55, 0.55]) { const w = new THREE.Mesh(new THREE.TorusGeometry(0.36, 0.06, 6, 16), wm); w.rotation.y = Math.PI / 2; w.position.set(0, 0.42, z); w.castShadow = true; g.add(w); }
    const f1 = box(0.07, 0.07, 1.1, fm, 0, 0.75, 0, g); const f2 = box(0.07, 0.5, 0.07, fm, 0, 0.6, -0.2, g); box(0.07, 0.5, 0.07, fm, 0, 0.75, 0.5, g);
    box(0.24, 0.07, 0.3, mat('#333'), 0, 0.98, -0.25, g); box(0.6, 0.06, 0.06, mat('#333'), 0, 1.02, 0.5, g); }
  else if (t === 'door') { box(1.7, 3.0, 0.12, mat('#6b4a2a'), 0, 1.5, 0, g);
    if (p.closed) { const lf = box(1.3, 2.7, 0.1, mat(p.color || '#8a5a2b'), 0, 1.35, 0.06, g); box(0.14, 0.14, 0.08, mat('#c9a227'), 0.45, 1.3, 0.13, g);
      if (p.knock) g.userData.knock = { leaf: lf, rate: p.knock === true ? 2.2 : p.knock }; }
    else box(1.3, 2.7, 0.14, new THREE.MeshBasicMaterial({ color: 0x14110e }), 0, 1.35, 0.01, g);
    if (p.glow) { const gc = col(p.glowColor || '#ffd36b');
      if (p.closed) { box(1.3, 0.08, 0.16, new THREE.MeshBasicMaterial({ color: gc }), 0, 0.04, 0.04, g); box(0.06, 2.7, 0.16, new THREE.MeshBasicMaterial({ color: gc }), -0.66, 1.35, 0.04, g); }
      else box(1.1, 2.4, 0.15, new THREE.MeshBasicMaterial({ color: gc, transparent: true, opacity: 0.85 }), 0, 1.25, 0.02, g);
      const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTexW, color: gc, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, opacity: 0.7 })); sp.scale.set(3.2, 3.2, 1); sp.position.set(0, p.closed ? 0.3 : 1.3, 0.3); g.add(sp); } }
  else if (t === 'rainbow') { const R = p.r || 8, cs = ['#e8413b', '#f28c2a', '#f5d63a', '#4cbf4f', '#3b8be0', '#7b4fc9'];
    cs.forEach((c, i) => { const m = new THREE.Mesh(new THREE.TorusGeometry(R - i * 0.42, 0.22, 6, 64, Math.PI), new THREE.MeshBasicMaterial({ color: col(c), transparent: true, opacity: p.opacity ?? 0.85, fog: false })); g.add(m); }); }
  else if (t === 'cloud') { const cm = mat(p.color || '#f4f6fa'); const r = mulberry(p.seed || 5);
    for (let i = 0; i < 7; i++) { const s = 0.9 + r() * 0.9; const b = box(s * 1.3, s, s, cm, (i - 3) * 0.75, (r() - 0.3) * 0.5 + (i % 2) * 0.35, (r() - 0.5) * 0.6, g); b.castShadow = false; } }
  else if (t === 'bed') { const wd = mat('#7a4f2c', { map: plankTex('#7a4f2c') });
    box(1.9, 0.5, 3.4, wd, 0, 0.25, 0, g); box(1.9, 1.3, 0.2, wd, 0, 0.65, -1.7, g); box(1.8, 0.25, 3.2, mat('#f2eee6'), 0, 0.62, 0, g);
    box(1.84, 0.12, 2.1, mat(p.color || '#4a7fd0'), 0, 0.78, 0.55, g); box(1.1, 0.22, 0.6, mat('#ffffff'), 0, 0.84, -1.25, g); }
  else if (t === 'clock') { const cm = mat(p.color || '#e23b3b');
    box(0.5, 0.5, 0.22, cm, 0, 0.32, 0, g); box(0.36, 0.36, 0.02, mat('#fbf6e6'), 0, 0.32, 0.12, g);
    box(0.03, 0.13, 0.02, mat('#222'), 0, 0.37, 0.135, g); box(0.1, 0.03, 0.02, mat('#222'), 0.04, 0.32, 0.135, g);
    for (const sx of [-1, 1]) { box(0.2, 0.12, 0.2, mat('#e8c140'), sx * 0.17, 0.62, 0, g); box(0.06, 0.08, 0.06, cm, sx * 0.18, 0.04, 0, g); }
    if (p.ring) g.userData.ring = true; }
  else if (t === 'bell') { const bm = mat(p.color || '#d9a520', { emissive: col('#3a2600') }); const pv = new THREE.Group(); g.add(pv); pv.position.y = 0;
    const cone = new THREE.Mesh(new THREE.CylinderGeometry(0.45, 1.1, 1.5, 12, 1, true), bm); cone.material.side = THREE.DoubleSide; cone.position.y = -0.95; pv.add(cone);
    const top = new THREE.Mesh(new THREE.SphereGeometry(0.46, 12, 8, 0, Math.PI * 2, 0, Math.PI / 2), bm); top.position.y = -0.2; pv.add(top);
    box(1.4, 0.18, 0.18, mat('#5b3a28'), 0, 0.05, 0, g); const lip = new THREE.Mesh(new THREE.TorusGeometry(1.08, 0.08, 6, 20), bm); lip.rotation.x = Math.PI / 2; lip.position.y = -1.7; pv.add(lip);
    const cl = new THREE.Mesh(new THREE.SphereGeometry(0.2, 10, 8), mat('#5a4a2a')); cl.position.y = -1.75; pv.add(cl);
    g.userData.bellPivot = pv; if (p.swing) g.userData.swing = p.swing; if (p.swingRate) g.userData.swingRate = p.swingRate; }
  else if (t === 'fridge') { box(1.3, 3.0, 1.1, mat('#eef2f5'), 0, 1.5, 0, g); box(1.32, 0.04, 1.12, mat('#b8c0c8'), 0, 2.0, 0, g);
    box(0.08, 0.6, 0.08, mat('#8a939e'), 0.5, 2.5, 0.58, g); box(0.08, 0.8, 0.08, mat('#8a939e'), 0.5, 1.3, 0.58, g); }
  else if (t === 'jar') { makeJarInto(g, p); g.userData.upright = true; }
  else if (t === 'orb') { const c = col(p.color || '#7fd6ff'); const m = new THREE.Mesh(new THREE.SphereGeometry(p.r || 0.14, 12, 8), new THREE.MeshBasicMaterial({ color: c }));
    g.add(m); const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTexW, color: c, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true }));
    const gs = p.glowSize || Math.max(1.2, (p.r || 0.14) * 6); sp.scale.set(gs, gs, 1); g.add(sp);
    if (p.bob || p.popAt !== undefined || p.appearAt !== undefined) g.userData.orb = { spec: p, ph: (p.pos[0] * 1.7 + p.pos[2]) % 6.28 }; }
  else if (t === 'shelf') { const wd = mat('#6b4a2a', { map: plankTex('#6b4a2a') }); const W = p.w || 3.2, n = p.per || 5, rows = p.rows || 3;
    box(W, 0.12, 0.7, wd, 0, 0.06, 0, g); box(0.12, rows * 0.9 + 0.3, 0.7, wd, -W / 2, (rows * 0.9 + 0.3) / 2, 0, g); box(0.12, rows * 0.9 + 0.3, 0.7, wd, W / 2, (rows * 0.9 + 0.3) / 2, 0, g);
    box(W, rows * 0.9 + 0.3, 0.06, mat('#4a3320'), 0, (rows * 0.9 + 0.3) / 2, -0.33, g);
    const r = mulberry(p.seed || 7); const gaps = new Set(p.gaps || []);
    for (let row = 0; row < rows; row++) { const y = 0.3 + row * 0.9; box(W, 0.08, 0.7, wd, 0, y - 0.04, 0, g);
      for (let i = 0; i < n; i++) { const idx = row * n + i; if (gaps.has(idx)) continue; const cc = (p.colors || JAR_COLS)[Math.floor(r() * (p.colors || JAR_COLS).length)];
        makeJarInto(g, { color: cc, glow: p.glow ?? 1, pulse: p.pulse, glowTo: p.glowTo, glowStart: p.glowStart, glowDur: p.glowDur }, -W / 2 + (i + 0.5) * W / n, y, 0.05); } }
    if (p.top !== false) box(W + 0.2, 0.12, 0.8, wd, 0, rows * 0.9 + 0.3, 0, g); }
  else if (t === 'counter') { box(p.w || 3, 1.1, 0.9, mat(p.color || '#7a4f2c', { map: plankTex(p.color || '#7a4f2c') }), 0, 0.55, 0, g); box((p.w || 3) + 0.2, 0.1, 1.0, mat('#5a3a20'), 0, 1.13, 0, g); }
  else if (t === 'photo') { box(0.5, 0.6, 0.05, mat('#6b4a2a'), 0, 0.3, 0, g); box(0.4, 0.5, 0.06, mat(p.color || '#cfe3f2'), 0, 0.3, 0.01, g); box(0.12, 0.2, 0.07, mat('#d94a4a'), -0.08, 0.22, 0.01, g); box(0.1, 0.16, 0.07, mat('#2fb0a8'), 0.08, 0.2, 0.01, g); }
  else if (t === 'sign') { box(1.8, 0.7, 0.1, mat(p.color || '#6b4a2a'), 0, 0, 0, g); }
  else if (t === 'pond') { const r = p.r || 4; const w = new THREE.Mesh(new THREE.CylinderGeometry(r, r, 0.06, 28), new THREE.MeshLambertMaterial({ color: col(p.color || '#3f8fd8'), emissive: col('#123a66'), emissiveIntensity: 0.25 })); w.position.y = 0.06; w.receiveShadow = true; g.add(w);
    const rim = new THREE.Mesh(new THREE.CylinderGeometry(r + 0.35, r + 0.35, 0.05, 28), mat('#5c9a46')); rim.position.y = 0.03; g.add(rim);
    for (let i = 0; i < 5; i++) { const a = i * 1.3; box(0.6, 0.03, 0.4, mat('#a9d4f5'), Math.cos(a) * r * 0.5, 0.1, Math.sin(a) * r * 0.45, g); } }
  else if (t === 'drum') { const c = new THREE.Mesh(new THREE.CylinderGeometry(0.42, 0.42, 0.7, 14), mat(p.color || '#d94a4a')); c.position.y = 0.55; c.castShadow = true; g.add(c);
    const top = new THREE.Mesh(new THREE.CylinderGeometry(0.43, 0.43, 0.04, 14), mat('#f4efe4')); top.position.y = 0.92; g.add(top);
    for (const lx of [-0.25, 0.25]) box(0.06, 0.2, 0.06, mat('#888'), lx, 0.1, 0, g); }
  else if (t === 'mirror') { const inner = new THREE.Group(); makeMirrorInto(inner, p); inner.position.y = p.stand ? (p.h || 1.4) / 2 + 0.2 : 0; g.add(inner); g.userData.upright = true;
    if (p.glint !== false) { const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTexW, color: col(p.face ? (p.eyeColor || '#ff3b3b') : '#ffffff'), blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, opacity: 0.5 })); sp.scale.set(0.6, 0.6, 1); sp.position.set((p.w || 1) * 0.25, inner.position.y + (p.h || 1.4) * 0.25, 0.1); g.add(sp); } }
  else if (t === 'shards') { const r = mulberry(p.seed || 8), n = p.n || 26, R = p.r || 1.2; const tex = mirrorTex({});
    const sm = new THREE.MeshBasicMaterial({ map: tex, toneMapped: false, side: THREE.DoubleSide });
    for (let i = 0; i < n; i++) { const a = r() * 6.28, d = Math.sqrt(r()) * R, sz = (0.12 + r() * 0.2) * (p.size || 1);
      const sh = new THREE.Shape(); sh.moveTo(0, 0); sh.lineTo(sz * (0.6 + r()), sz * 0.2); sh.lineTo(sz * 0.3, sz * (0.7 + r())); sh.lineTo(0, 0);
      const m = new THREE.Mesh(new THREE.ShapeGeometry(sh), sm); m.rotation.set(-Math.PI / 2 + (r() - 0.5) * 0.5, 0, r() * 6.28); m.position.set(Math.cos(a) * d, 0.12 + r() * 0.03, Math.sin(a) * d); g.add(m); }
    if (p.glow !== false) { const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTexW, color: col(p.glowColor || '#bfe3ff'), blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, opacity: 0.35 })); sp.scale.set(R * 2.2, R * 1.2, 1); sp.position.y = 0.1; g.add(sp); } }
  else if (t === 'bowl') { const b = new THREE.Mesh(new THREE.CylinderGeometry(0.3, 0.2, 0.2, 14), mat(p.color || '#d9d2c4')); b.position.y = 0.1; b.castShadow = true; g.add(b);
    const s = new THREE.Mesh(new THREE.CylinderGeometry(0.27, 0.27, 0.02, 14), mat(p.soup || '#c9a35a')); s.position.y = 0.18; g.add(s); }
  else if (t === 'bigwall') { // giant stone wall along local x: w long, h tall (hTo grows/shrinks it), crack:[x,y] glowing slit through it
    const W = p.w || 60, H = p.h || 10, Dp = p.d || 1.4; const body = new THREE.Group(); g.add(body);
    const tex = brickTex(p.color || '#9a948c'); tex.repeat.set(W / 4, H / 2.2);
    const wm = new THREE.MeshLambertMaterial({ map: tex }); const wb = box(W, 1, Dp, wm, 0, 0.5, 0, body);
    const cap = box(W, 0.3, Dp + 0.3, mat('#6f6a63'), 0, 1, 0, g); body.scale.y = H;
    g.userData.wall = { body, cap, H, spec: p }; cap.position.y = H + 0.15;
    if (p.crack) { const [cx, cy] = p.crack; const cm = new THREE.MeshBasicMaterial({ color: col(p.crackColor || '#ffe7a0') });
      for (let i = 0; i < 4; i++) box(0.1, 0.24, Dp + 0.06, cm, cx + (i % 2 ? 0.05 : -0.04), cy - 0.36 + i * 0.22, 0, g);
      if (p.crackGlow !== false) for (const sz of [-1, 1]) { const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTexW, color: col(p.crackColor || '#ffe7a0'), blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, opacity: 0.8 })); sp.scale.set(1.3, 1.6, 1); sp.position.set(cx, cy, sz * (Dp / 2 + 0.1)); g.add(sp); } } }
  else if (t === 'flower' || t === 'flowers') { // blocky flowers: "flower" = one, "flowers" = patch (w, d, n, seed, colors); face/turnTo heads, growAt/growStart pops them up
    const r = mulberry(p.seed || 11), cs = p.colors || (p.color ? [p.color] : ['#ff5a8a', '#ffd23a', '#ff8a2a', '#b06bff', '#ff4a4a', '#ffffff']);
    const n = t === 'flower' ? 1 : (p.n || 40), W = p.w || 4, Dd = p.d || 2; const list = [];
    for (let i = 0; i < n; i++) { const x = t === 'flower' ? 0 : (r() - 0.5) * W, z = t === 'flower' ? 0 : (r() - 0.5) * Dd;
      const f = new THREE.Group(); f.position.set(x, 0, z); g.add(f); const h = (p.h || 0.75) * (t === 'flower' ? 1 : 0.75 + r() * 0.5), sz = p.size || 1;
      const sb = box(0.06, h, 0.06, mat('#3f8f3a'), 0, h / 2, 0, f); sb.castShadow = false; box(0.22, 0.04, 0.09, mat('#4aa043'), 0.1, h * 0.45, 0, f).castShadow = false;
      const hd = new THREE.Group(); hd.position.y = h; hd.scale.setScalar(sz); f.add(hd); const pm = mat(cs[Math.floor(r() * cs.length)]);
      for (const [px, py] of [[0.13, 0], [-0.13, 0], [0, 0.13], [0, -0.13]]) box(0.16, 0.16, 0.05, pm, px, py, 0, hd).castShadow = false;
      box(0.13, 0.13, 0.08, mat(p.center || '#f2b51c'), 0, 0, 0.02, hd).castShadow = false;
      list.push({ f, hd, x, z, gd: r(), ph: r() * 6.28 }); }
    g.userData.flw = { spec: p, list }; if (t === 'flower') g.userData.upright = true; }
  else if (t === 'patch') { const pb = box(p.w || 6, 0.04, p.d || 3, mat(p.color || '#6b4a2e'), 0, 0.04, 0, g); pb.castShadow = false; pb.receiveShadow = true;
    const r = mulberry(p.seed || 4); for (let i = 0; i < (p.clods ?? 14); i++) box(0.2 + r() * 0.2, 0.08, 0.2 + r() * 0.2, mat(p.clodColor || '#58391f'), (r() - 0.5) * (p.w || 6) * 0.9, 0.08, (r() - 0.5) * (p.d || 3) * 0.9, g).castShadow = false; }
  else box(0.5, 0.5, 0.5, mat(p.color || '#999'), 0, 0.25, 0, g);
  if (p.pos) g.position.set(...p.pos);
  if (p.rot) g.rotation.y = p.rot * D2R;
  if (p.scale) g.scale.setScalar(p.scale);
  return g;
}
function makeLantern() {
  const group = new THREE.Group();
  const frame = mat('#2b2622');
  box(0.46, 0.08, 0.46, frame, 0, 0.32, 0, group); box(0.36, 0.08, 0.36, frame, 0, 0.4, 0, group); box(0.46, 0.06, 0.46, frame, 0, -0.3, 0, group);
  for (const [x, z] of [[-0.2, -0.2], [0.2, -0.2], [-0.2, 0.2], [0.2, 0.2]]) box(0.05, 0.6, 0.05, frame, x, 0, z, group);
  const glassM = new THREE.MeshBasicMaterial({ color: 0xffd27a });
  const glass = new THREE.Mesh(new THREE.BoxGeometry(0.34, 0.5, 0.34), glassM); group.add(glass);
  const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTex, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true }));
  sp.scale.set(2.6, 2.6, 1); group.add(sp);
  return { group, glassM, sprite: sp, level: 1 };
}
function setLantern(L, k) {
  L.level = k;
  L.glassM.color.setRGB(lerp(0.16, 1.0, k), lerp(0.14, 0.82, k), lerp(0.12, 0.45, k));
  L.sprite.material.opacity = k * (L.night ? 1 : 0.55);
  L.sprite.visible = k > 0.02;
}

// ---------- world ----------
function addTree(parent, x, z, s = 1) {
  const g = new THREE.Group(); g.position.set(x, 0, z); g.scale.setScalar(s); parent.add(g);
  box(0.6, 2.4, 0.6, mat('#6b4a2a'), 0, 1.2, 0, g);
  box(2.4, 1.6, 2.4, mat('#3f8f3a'), 0, 3.0, 0, g); box(1.6, 1.0, 1.6, mat('#4aa043'), 0, 4.1, 0, g);
  return g;
}
function makeHouse(h) {
  const g = new THREE.Group();
  const w = h.w || 7, d = h.d || 6, ht = h.h || 4.6;
  const wallM = new THREE.MeshLambertMaterial({ map: brickTex(h.color || '#b35a3c') });
  box(w, ht, d, wallM, 0, ht / 2, -d / 2, g);
  const roofC = h.roof || '#7a3a2a';
  const shape = new THREE.Shape(); shape.moveTo(-w / 2 - 0.4, 0); shape.lineTo(w / 2 + 0.4, 0); shape.lineTo(0, 2.4); shape.closePath();
  const rg = new THREE.ExtrudeGeometry(shape, { depth: d + 0.6, bevelEnabled: false });
  const roof = new THREE.Mesh(rg, new THREE.MeshLambertMaterial({ color: col(roofC) })); roof.position.set(0, ht, -d - 0.3); roof.castShadow = true; g.add(roof);
  box(w + 0.2, 0.25, d + 0.2, mat('#4a4038'), 0, 0.12, -d / 2, g);
  const doorX = h.doorX ?? -1.2;
  const doorM = box(1.4, 2.4, 0.2, mat(h.doorColor || '#5a3a22', { map: plankTex(h.doorColor || '#5a3a22') }), doorX, 1.2, 0.02, g);
  box(1.7, 0.18, 0.3, mat('#3a2e26'), doorX, 2.48, 0.05, g);
  const knob = box(0.1, 0.1, 0.1, mat('#e0c050'), doorX + 0.45, 1.2, 0.15, g);
  // dark doorway behind the door (seen when it swings open)
  box(1.3, 2.3, 0.02, new THREE.MeshBasicMaterial({ color: 0x0a0806 }), doorX, 1.17, 0.012, g);
  const winM = new THREE.MeshBasicMaterial({ color: 0x9fc4e0 });
  const wins = [];
  for (const wx of (h.windows || [1.6])) {
    const wm = new THREE.Mesh(new THREE.BoxGeometry(1.3, 1.3, 0.1), winM); wm.position.set(wx, 2.3, 0.03); g.add(wm);
    box(1.5, 0.14, 0.2, mat('#3a2e26'), wx, 1.6, 0.08, g); box(0.1, 1.3, 0.14, mat('#3a2e26'), wx, 2.3, 0.07, g);
    wins.push(wm);
  }
  if (ht > 5) for (const wx of [-1.5, 1.6]) { const wm = new THREE.Mesh(new THREE.BoxGeometry(1.1, 1.1, 0.1), winM); wm.position.set(wx, ht - 1.4, 0.03); g.add(wm); }
  let lantern = null;
  if (h.lantern !== false) {
    lantern = makeLantern(); lantern.group.position.set(doorX + 1.25, 2.55, 0.42); g.add(lantern.group);
    box(0.08, 0.08, 0.5, mat('#2b2622'), doorX + 1.25, 2.95, 0.2, g);
  }
  if (h.sign) {
    const st = canvasTex(256, 64, (c) => { c.fillStyle = '#6b4a2a'; c.fillRect(0, 0, 256, 64); c.fillStyle = '#f5e6c8'; c.font = 'bold 40px Cap, sans-serif'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(h.sign, 128, 34); });
    st.magFilter = THREE.LinearFilter;
    const s = new THREE.Mesh(new THREE.BoxGeometry(3, 0.75, 0.12), [mat('#6b4a2a'), mat('#6b4a2a'), mat('#6b4a2a'), mat('#6b4a2a'), new THREE.MeshLambertMaterial({ map: st }), mat('#6b4a2a')]);
    s.position.set(0, ht - 0.7, 0.12); g.add(s);
  }
  if (h.awning) {
    const a = box(w - 1, 0.12, 1.6, new THREE.MeshLambertMaterial({ map: stripeTex(h.awning, '#f4efe4') }), 0.5, 3.3, 0.8, g); a.rotation.x = 0.25;
  }
  if (h.counter) { box(3, 1.0, 0.9, mat('#8a5a2b', { map: plankTex('#8a5a2b') }), 1.6, 0.5, 0.9, g); const b = makeProp({ type: 'bread', n: 4 }); b.position.set(1.6, 1.12, 0.9); g.add(b); }
  const side = h.side || 'n';
  const z = h.z ?? (side === 'n' ? -7 : 7);
  // outer group carries position; body (g) can be lifted onto legs (per shot "houseMoves")
  const outer = new THREE.Group(); outer.add(g);
  const legs = [], legM = mat(h.legColor || '#3a2e26'), footM = mat(h.footColor || '#2a221c');
  for (const [lx, lz] of [[-w / 2 + 1.1, -1.1], [w / 2 - 1.1, -1.1], [-w / 2 + 1.1, -d + 1.1], [w / 2 - 1.1, -d + 1.1]]) {
    const L = new THREE.Group(); L.position.set(lx, 1.4, lz); box(0.7, 1.4, 0.7, legM, 0, -0.7, 0, L); box(1.0, 0.3, 1.3, footM, 0, -1.25, 0.25, L);
    L.visible = false; outer.add(L); legs.push(L);
  }
  outer.position.set(h.x || 0, 0, z); outer.rotation.y = side === 'n' ? 0 : Math.PI;
  // snow load (per shot "snowRoofs"): white cap over the roof + drifts around the base, hidden by default
  const snowG = new THREE.Group(); snowG.visible = false; g.add(snowG); const snowM = new THREE.MeshLambertMaterial({ color: 0xf6f9ff });
  const cs = new THREE.Shape(); cs.moveTo(-w / 2 - 0.65, 0); cs.lineTo(w / 2 + 0.65, 0); cs.lineTo(0, 2.75); cs.closePath();
  const cap = new THREE.Mesh(new THREE.ExtrudeGeometry(cs, { depth: d + 0.9, bevelEnabled: false }), snowM); cap.position.set(0, ht + 0.02, -d - 0.45); cap.castShadow = true; snowG.add(cap);
  const ridge = box(1.2, 0.7, d + 0.9, snowM, 0, ht + 2.55, -d / 2, snowG);
  const drifts = [];
  for (const [dx, dz, sw, sd] of [[-w / 2 - 0.3, 0.7, 2.4, 1.6], [w / 2 + 0.2, 0.9, 2.8, 1.8], [doorX + 2.2, 1.3, 2.0, 1.2], [-w / 2 - 0.8, -d / 2, 1.6, d], [w / 2 + 0.8, -d / 2, 1.6, d]]) {
    const dr = box(sw, 1, sd, snowM, dx, 0.5, dz, snowG); dr.castShadow = false; drifts.push(dr); }
  const snowLoad = { g: snowG, cap, ridge, drifts, ht };
  return { id: h.id, spec: h, group: outer, body: g, legs, doorMesh: doorM, knob, base: { x: h.x || 0, z, rot: outer.rotation.y }, lantern, wins, winM, doorX, snowLoad };
}
function buildWorld(wspec) {
  worldRoot = new THREE.Group(); scene.add(worldRoot);
  const ground = new THREE.Mesh(new THREE.PlaneGeometry(240, 240), new THREE.MeshLambertMaterial({ map: cobbleTex() }));
  ground.rotation.x = -Math.PI / 2; ground.receiveShadow = true; worldRoot.add(ground);
  const grassM = mat('#5c9a46');
  for (const z of [-60, 60]) { const gr = box(240, 0.05, 80, grassM, 0, 0.02, z * 1.25, worldRoot); gr.castShadow = false; }
  const palette = ['#b35a3c', '#c98b52', '#9c6b4e', '#b9a47e', '#8f8f99', '#c46a4a', '#a6784c', '#d6c3a0'];
  const roofs = ['#6d2f22', '#4a3b33', '#7a3a2a', '#3d4a5a', '#5b3a28'];
  const hs = wspec.houses || [];
  hs.forEach((h, i) => {
    h = Object.assign({ color: palette[i % palette.length], roof: roofs[i % roofs.length] }, h);
    const H = makeHouse(h); H.group.userData.bld = true; worldRoot.add(H.group); houses[h.id || ('h' + i)] = H;
  });
  snowCover = new THREE.Mesh(new THREE.PlaneGeometry(240, 240), new THREE.MeshLambertMaterial({ color: 0xf4f8ff }));
  snowCover.rotation.x = -Math.PI / 2; snowCover.position.y = 0.07; snowCover.receiveShadow = true; snowCover.visible = false; worldRoot.add(snowCover);
  for (const t of (wspec.trees || [])) addTree(worldRoot, t[0], t[1], t[2] || 1);
  for (const L of (wspec.lines || [])) lines[L.id || 'line'] = makeLine(L);
  for (const p of (wspec.props || [])) { const g = makeProp(p); worldRoot.add(g); if (g.userData.lantern) houses[p.id || ('p' + Math.random())] = { id: p.id, lantern: g.userData.lantern, wins: [], spec: {} }; }
  if (wspec.tower) {
    const [tx, tz, trot] = wspec.tower; const g = new THREE.Group(); g.position.set(tx, 0, tz); g.rotation.y = (trot || 0) * D2R; g.userData.bld = true; worldRoot.add(g);
    box(4, 14, 4, new THREE.MeshLambertMaterial({ map: brickTex('#a89a88') }), 0, 7, 0, g);
    const cf = new THREE.Mesh(new THREE.CylinderGeometry(1.3, 1.3, 0.2, 20), mat('#f2eee2')); cf.rotation.x = Math.PI / 2; cf.position.set(0, 11.5, 2.05); g.add(cf);
    towerHands = [new THREE.Group(), new THREE.Group()]; towerHands.forEach(h => { h.position.set(0, 11.5, 2.2); g.add(h); });
    box(0.12, 0.95, 0.1, mat('#222'), 0, 0.42, 0, towerHands[0]); box(0.16, 0.62, 0.1, mat('#222'), 0, 0.27, 0.03, towerHands[1]);
    box(0.24, 0.24, 0.16, mat('#c9a227'), 0, 0, 0.05, g).position.set(0, 11.5, 2.25);
    for (let i = 0; i < 12; i++) { const a2 = i / 12 * Math.PI * 2; box(i % 3 ? 0.08 : 0.14, i % 3 ? 0.16 : 0.26, 0.06, mat('#333'), Math.sin(a2) * 1.1, 11.5 + Math.cos(a2) * 1.1, 2.17, g); }
    setTowerClock(3);
    const rf = new THREE.Mesh(new THREE.ConeGeometry(3.4, 3.5, 4), mat('#5b3a28')); rf.position.y = 15.7; rf.rotation.y = Math.PI / 4; g.add(rf);
  }
  // distant backdrop rows so the street never ends in void
  for (const z of [-22, 22]) for (let x = -80; x <= 80; x += 10) {
    const hh = 5 + ((x * 7 + z) % 4 + 4) % 4; const b = box(8, hh, 6, mat(palette[((x / 10 | 0) + 8) % 8]), x, hh / 2, z, worldRoot); b.castShadow = false; b.userData.bld = true;
  }
  // interior set (kitchen) far away
  kitchenRoot = new THREE.Group(); kitchenRoot.position.set(300, 0, 0); scene.add(kitchenRoot);
  const floor = box(12, 0.1, 10, mat('#9b6b3f', { map: plankTex('#9b6b3f', [4, 4]) }), 0, 0.05, 0, kitchenRoot);
  const wallM = mat('#e6d3b3');
  box(12, 6, 0.3, wallM, 0, 3, -5, kitchenRoot); box(0.3, 6, 10, wallM, -6, 3, 0, kitchenRoot); box(0.3, 6, 10, wallM, 6, 3, 0, kitchenRoot);
  box(12, 0.8, 0.35, mat('#8a5a2b'), 0, 0.4, -4.9, kitchenRoot);
  kwinM = new THREE.MeshBasicMaterial({ color: 0x1b2a55 }); const kwin = new THREE.Mesh(new THREE.BoxGeometry(2.2, 1.8, 0.1), kwinM); kwin.position.set(-2.5, 3.3, -4.8); kitchenRoot.add(kwin);
  box(2.5, 0.2, 0.3, mat('#6b4a2a'), -2.5, 2.3, -4.7, kitchenRoot);
  box(3, 2.2, 1, mat('#7b5233', { map: plankTex('#7b5233') }), 3.2, 1.1, -4.3, kitchenRoot); box(3, 1.4, 0.8, mat('#7b5233'), 3.2, 4.0, -4.4, kitchenRoot);
  tableG = new THREE.Group(); kitchenRoot.add(tableG);
  box(3.4, 0.2, 2, mat('#a0703d', { map: plankTex('#a0703d') }), 0, 1.5, 0, tableG);
  for (const [x, z] of [[-1.5, -0.8], [1.5, -0.8], [-1.5, 0.8], [1.5, 0.8]]) box(0.18, 1.4, 0.18, mat('#6b4a2a'), x, 0.7, z, tableG);
  const plate = makeProp({ type: 'plate' }); plate.position.set(0.3, 1.63, 0); tableG.add(plate);
  const lampG = new THREE.Group(); lampG.position.set(0, 5.0, 0); kitchenRoot.add(lampG);
  box(0.05, 1.0, 0.05, mat('#222'), 0, 0.5, 0, lampG); const lampM = new THREE.MeshBasicMaterial({ color: 0xffe0a0 }); const lb = new THREE.Mesh(new THREE.BoxGeometry(0.6, 0.35, 0.6), lampM); lampG.add(lb);
  const kl = new THREE.PointLight(0xffc98a, 30, 14, 1.6); kl.position.set(0, 4.2, 0); kitchenRoot.add(kl);
  propRoot = new THREE.Group(); scene.add(propRoot);
}

// ---------- lighting / time of day ----------
function applyTime(tod) {
  const night = tod === 'night', dawn = tod === 'dawn', dusk = tod === 'dusk';
  scene.background = skyTex[tod] || skyTex.day;
  const fogC = night ? 0x141c3a : dawn ? 0xe8b48a : dusk ? 0x7a5a8a : 0xbfd9f0;
  scene.fog.color.setHex(fogC); scene.fog.near = night ? 18 : 30; scene.fog.far = night ? 70 : 110;
  hemi.color.setHex(night ? 0x6a7ad0 : dawn ? 0xffd2b0 : 0xd8ecff); hemi.groundColor.setHex(night ? 0x141018 : 0x6a5a48);
  hemi.intensity = night ? 1.15 : dusk ? 1.05 : 1.25;
  fill.color.setHex(night ? 0xffc890 : 0xfff0e0); fill.intensity = night ? 1.0 : dusk ? 0.6 : dawn ? 0.5 : 0.3;
  sun.color.setHex(night ? 0x8aa0e0 : dawn ? 0xffb070 : dusk ? 0xff9a6a : 0xfff2dc);
  sun.intensity = night ? 0.7 : dawn ? 1.6 : 2.3;
  sun.userData.off = night ? new THREE.Vector3(-8, 14, 6) : dawn ? new THREE.Vector3(-18, 8, 10) : new THREE.Vector3(10, 18, 8);
  for (const k in houses) { const H = houses[k]; if (H.lantern) H.lantern.night = night || dusk; if (H.winM) H.winM.color.setHex(night ? 0xffc870 : dusk ? 0xffd9a0 : 0x9fc4e0); }
}

// per shot "sky": "gray"|"snowy"|"clear" (rain/storm/snow weather turns the day sky gray automatically), "snowCover": true
function applySky(s) {
  const tod = s.time || story.time || 'day', night = tod === 'night';
  const types = wxSpecs(s).filter(w => !w.center).map(w => w.type);
  let sky = s.sky || (types.includes('snow') ? 'snowy' : (types.includes('rain') || types.includes('storm')) ? 'gray' : 'clear');
  if (types.includes('storm') && !s.sky) sky = 'storm';
  if (!night && sky !== 'clear') {
    scene.background = skyTex[sky]; const fc = sky === 'snowy' ? 0xdde3ea : sky === 'storm' ? 0x4a525e : 0x8a949f;
    scene.fog.color.setHex(fc); scene.fog.near = 14; scene.fog.far = 75;
    sun.intensity = sky === 'snowy' ? 1.0 : 0.6; hemi.color.setHex(0xdfe6ee); hemi.intensity = sky === 'storm' ? 1.1 : 1.45;
  }
  if (night && sky === 'storm') { scene.background = skyTex.night; }
  snowCover.visible = !!s.snowCover;
  tableG.visible = s.set !== 'bedroom';
  const winC = night ? 0x1b2a55 : sky === 'snowy' ? 0xe8eef6 : sky === 'storm' ? 0x3a4250 : sky === 'gray' ? 0x8a949f : tod === 'dawn' ? 0xf0b890 : tod === 'dusk' ? 0x8a5a8a : 0x9fd0f5;
  kwinM.color.setHex(s.window ? col(s.window).getHex() : winC);
}

// ---------- shots ----------
function resolveShots() {
  shots = (story.shots || []).map((s, i) => {
    let t = s.t;
    if (t == null && s.at != null) t = i === 0 ? 0 : Math.max(0, (words[s.at] ? words[s.at].s : 0) - 0.06);
    return Object.assign({}, s, { start: t ?? 0, idx: i });
  });
  shots.sort((a, b) => a.start - b.start);
  shots[0].start = 0;
  const lastWord = words.length ? words[words.length - 1].e : 5;
  duration = story.duration || (lastWord + (story.tail ?? 1.2));
  shots.forEach((s, i) => { s.end = i + 1 < shots.length ? shots[i + 1].start : duration; s.dur = s.end - s.start; });
}
function getActor(id) {
  if (actors[id]) return actors[id];
  const c = (story.cast || {})[id]; if (!c) throw new Error('unknown actor ' + id);
  const a = c.kind === 'dog' ? makeDog(id, c) : c.kind === 'spider' ? makeSpider(id, c) : makeCharacter(id, c);
  scene.add(a.root); actors[id] = a; return a;
}
function setupShot(s) {
  for (const k in actors) actors[k].root.visible = false;
  for (const a of crowdPool) a.root.visible = false;
  while (propRoot.children.length) propRoot.remove(propRoot.children[0]);
  applyTime(s.time || story.time || 'day');
  applySky(s);
  for (const c of worldRoot.children) if (c.userData.bld) c.visible = !s.hideWorld;
  s._actors = [];
  for (const spec of (s.actors || [])) {
    const a = getActor(spec.id); a.root.visible = true; a.cur = spec; s._actors.push(a);
    for (const k in a.props) { a.props[k].parent && a.props[k].parent.remove(a.props[k]); }
    a.props = {};
    if (a.kind === 'spider') continue;
    if (a.kind === 'dog') {
      if (spec.hold) { const p = makeProp(typeof spec.hold === 'string' ? { type: spec.hold } : spec.hold); p.position.set(0, -0.32, 0.36); a.head.add(p); a.props.hold = p; }
      if (spec.holdL) { const p = makeProp(typeof spec.holdL === 'string' ? { type: spec.holdL } : spec.holdL); p.position.set(0, 0.7, 0.52); p.rotation.x = 1.3; a.body.add(p); a.props.holdL = p; }
      continue;
    }
    if (spec.hold) { const p = makeProp(typeof spec.hold === 'string' ? { type: spec.hold } : spec.hold); p.position.set(0, -0.95, 0.28); if (p.userData.upright) { p.rotation.x = 1.1; p.position.set(0, -0.85, 0.2); } a.arms[1].add(p); a.props.hold = p; }
    if (spec.holdL) { const p = makeProp(typeof spec.holdL === 'string' ? { type: spec.holdL } : spec.holdL); p.position.set(0, -0.95, 0.28); a.arms[0].add(p); a.props.holdL = p; }
    if (spec.crumbs) { const p = makeProp({ type: 'crumbs' }); p.position.set(0, 0.45, 0.27); a.torso.add(p); a.props.crumbs = p; }
  }
  // crowd
  if (s.crowd) {
    const c = s.crowd, r = mulberry(c.seed || 3), n = Math.min(c.n || 10, crowdPool.length);
    s._crowd = [];
    for (let i = 0; i < n; i++) {
      const a = crowdPool[i]; a.root.visible = true;
      let x, z, tries = 0;
      do { x = c.center[0] + (r() - 0.5) * 2 * c.spread[0]; z = c.center[1] + (r() - 0.5) * 2 * c.spread[1]; tries++; }
      while (tries < 20 && s._crowd.some(o => Math.hypot(o.x - x, o.z - z) < 1.3));
      const faces = c.faces || ['surprised']; const anims = c.anims || [c.anim || 'idle'];
      s._crowd.push({ a, x, z, face: faces[i % faces.length], anim: anims[i % anims.length], phase: r() * 6 });
    }
  } else s._crowd = [];
  s._coins = [];
  for (const rs of (s.coinRain || [])) {
    const r = mulberry(rs.seed || 17), rate = rs.rate || 3, st = rs.start || 0, dur = rs.dur ?? 99;
    for (let i = 0; ; i++) { const ts = st + i / rate; if (ts > Math.min(s.dur, st + dur) || i > 90) break;
      const c = new THREE.Mesh(COIN_GEO(), rs.color ? mat(rs.color) : COIN_MAT()); c.castShadow = true; propRoot.add(c);
      s._coins.push({ c, ts, rs, ox: (r() - 0.5) * (rs.spread || 0.5), oz: (r() - 0.5) * (rs.spread || 0.5), ang: r() * 6.28, spin: 6 + r() * 8 }); }
  }
  for (const p of (s.props || [])) { const g = makeProp(p); g.position.add(p.interior ? kitchenRoot.position : new THREE.Vector3()); propRoot.add(g);
    if (p.to) g.userData.move = { from: g.position.clone(), to: new THREE.Vector3(...p.to).add(p.interior ? kitchenRoot.position : new THREE.Vector3()), spec: p }; }
}
// props with "to":[x,y,z] travel there over the shot ("moveDur", "moveStart"); "hop": bounce height, "hops": bounce count, "spin": roll
// per shot "houseMoves": {houseId|'*': {pos:[x,z], to:[x,z], moveStart, moveDur, ease:false, rot:deg, rotTo:deg, legs:true, rumble:1, door:'open'|'opening'}}
function updateHouses(s, tt, t) {
  const M = s.houseMoves || {};
  for (const k in houses) { const H = houses[k]; if (!H.base) continue; const m = M[k] || M['*']; const b = H.base;
    let x = b.x, z = b.z, r = b.rot, legs = false, walking = false;
    if (m) {
      if (m.pos) { x = m.pos[0]; z = m.pos[1]; } if (m.rot !== undefined) r = m.rot * D2R;
      const kk = Math.max(0, Math.min(1, (tt - (m.moveStart || 0)) / (m.moveDur || s.dur)));
      if (m.to) { const e = m.ease === false ? kk : ease(kk); walking = kk > 0 && kk < 1; x = lerp(x, m.to[0], e); z = lerp(z, m.to[1], e); }
      if (m.rotTo !== undefined) { r = lerp(r, m.rotTo * D2R, ease(kk)); walking = walking || (kk > 0 && kk < 1); }
      legs = !!m.legs;
    }
    H.group.position.set(x, 0, z); H.group.rotation.y = r;
    H.legs.forEach(L => { L.visible = legs; L.rotation.x = 0; });
    H.body.position.set(0, legs ? 1.4 : 0, 0); H.body.rotation.set(0, 0, 0);
    if (legs && walking) { const ph = t * 7 + k.length;
      H.legs.forEach((L, i) => { L.rotation.x = Math.sin(ph + ((i === 1 || i === 2) ? Math.PI : 0)) * 0.5; });
      H.body.position.y += Math.abs(Math.sin(ph)) * 0.18; H.body.rotation.z = Math.sin(ph) * 0.035; }
    else if (!legs && walking) { H.body.rotation.z = Math.sin(t * 9 + k.length) * 0.012; }
    if (m && m.rumble) { const a = m.rumble * 0.06; H.body.position.x += noise1(t * 31 + k.length * 7) * a; H.body.rotation.z += noise1(t * 23 + k.length) * a * 0.25; }
    if (!H.door && H.doorMesh) { const pv = new THREE.Group(); pv.position.set(H.doorX - 0.7, 0, 0.12); H.body.add(pv);
      H.body.remove(H.doorMesh); H.doorMesh.position.set(0.7, 1.2, -0.1); pv.add(H.doorMesh);
      H.body.remove(H.knob); H.knob.position.set(1.15, 1.2, 0.03); pv.add(H.knob); H.door = H.doorMesh; H.door.userData.pivot = pv; }
    // per shot "snowRoofs": {houseId|'*': amount 0..1 | {amt, to, start, dur}} snow piled on that house only
    if (H.snowLoad) { const SR = s.snowRoofs || {}; let sv = SR[k] ?? SR['*']; let amt = 0;
      if (typeof sv === 'number') amt = sv; else if (sv) { amt = sv.amt ?? 0; if (sv.to !== undefined) amt = lerp(amt, sv.to, ease(Math.max(0, Math.min(1, (tt - (sv.start || 0)) / (sv.dur || s.dur))))); }
      const L = H.snowLoad; L.g.visible = amt > 0.01;
      if (L.g.visible) { L.cap.position.y = L.ht + 0.02 + 0.45 * amt; L.ridge.scale.y = 0.3 + 1.4 * amt; L.ridge.position.y = L.ht + 0.45 * amt + 2.5 + 0.35 * (0.3 + 1.4 * amt) - 0.3;
        L.drifts.forEach((dr, i) => { const hh = Math.max(0.05, amt * (i < 3 ? 0.9 : 2.4)); dr.scale.y = hh; dr.position.y = hh / 2; }); } }
    if (H.door) {
      const dm = m && m.door; const open = dm === 'open' ? 1 : dm === 'opening' ? ease(Math.max(0, Math.min(1, (tt - (m.doorStart || 0)) / (m.doorDur || 2.0)))) : 0;
      H.door.userData.pivot.rotation.y = -open * 1.6; }
  }
}
function updateMovingProps(s, tt) {
  for (const g of propRoot.children) { const m = g.userData.move; if (!m) continue; const p = m.spec;
    const k = Math.max(0, Math.min(1, (tt - (p.moveStart || 0)) / (p.moveDur || s.dur)));
    g.position.lerpVectors(m.from, m.to, p.ease === false ? k : ease(k));
    if (p.hop) g.position.y += Math.abs(Math.sin(k * Math.PI * (p.hops || 2))) * p.hop * (1 - k * 0.6);
    if (p.spin) g.rotation.x = k * (p.spin === true ? 12 : p.spin); }
  for (const g of propRoot.children) { const w = g.userData.wall; if (!w || w.spec.hTo === undefined) continue; const p = w.spec;
    const k = Math.max(0, Math.min(1, (tt - (p.growStart || 0)) / (p.growDur || 1.2))); const h = w.H + (p.hTo - w.H) * ease(k);
    w.body.scale.y = h; w.cap.position.y = h + 0.15; }
  // orbs (wishes): "bob" float amplitude, "appearAt" sec grows it in, "popAt" sec bursts it (quick swell then gone)
  for (const g of propRoot.children) { const o = g.userData.orb; if (!o) continue; const p = o.spec;
    if (p.bob) { if (!g.userData.move) { o.baseY ??= g.position.y; g.position.y = o.baseY; } g.position.y += Math.sin(tt * 1.8 + o.ph) * p.bob; }
    let sc = 1; if (p.appearAt !== undefined) { const a = (tt - p.appearAt) / 0.6; sc = a <= 0 ? 0.001 : a >= 1 ? 1 : ease(a) * (1 + 0.25 * Math.sin(a * Math.PI)); }
    if (p.popAt !== undefined && tt >= p.popAt) { const a = (tt - p.popAt) / 0.22; sc = a >= 1 ? 0.001 : 1 + a * 0.7; }
    g.scale.setScalar((p.scale || 1) * sc); }
  // flowers: heads face "face":[x,z] (or turn to "turnTo" over turnStart/turnDur), sway; "growAt" (flower) / "growStart"+"growDur" (patch, staggered) pop them up
  for (const g of propRoot.children) { const F = g.userData.flw; if (!F) continue; const p = F.spec;
    const kt = p.turnTo ? ease(Math.max(0, Math.min(1, (tt - (p.turnStart || 0)) / (p.turnDur || 1.2)))) : 0;
    for (const q of F.list) { const wx = g.position.x + q.x, wz = g.position.z + q.z;
      const yaw = (pt) => pt ? Math.atan2(pt[0] - wx, pt[1] - wz) : (p.type === 'flower' ? 0 : (q.ph - 3.14) * 0.6);
      let a0 = yaw(p.face), a = a0; if (p.turnTo) { let a1 = yaw(p.turnTo); while (a1 - a0 > Math.PI) a1 -= 6.283; while (a0 - a1 > Math.PI) a1 += 6.283; a = lerp(a0, a1, kt); }
      q.hd.rotation.set(-0.25, a, Math.sin(tt * 2 + q.ph) * 0.08);
      let sc = 1; const gs = p.growAt !== undefined ? p.growAt : p.growStart !== undefined ? p.growStart + q.gd * (p.growDur || 1.5) : undefined;
      if (gs !== undefined) { const k = (tt - gs) / 0.35; sc = k <= 0 ? 0.001 : k >= 1 ? 1 : ease(k) * (1 + 0.3 * Math.sin(k * Math.PI)); }
      q.f.scale.setScalar(sc); } }
  for (const g of propRoot.children) if (g.userData.bellPivot && g.userData.swing) g.userData.bellPivot.rotation.z = Math.sin(tt * (g.userData.swingRate || 5)) * 0.35 * g.userData.swing;
  for (const g of propRoot.children) if (g.userData.knock) { const K = g.userData.knock; const ph = (tt * K.rate) % 1; const hit = ph < 0.3 ? Math.sin(ph / 0.3 * Math.PI * 3) : 0; K.leaf.position.z = 0.06 + Math.abs(hit) * 0.09; K.leaf.rotation.x = hit * 0.02; }
  for (const g of propRoot.children) if (g.userData.ring) { g.children.forEach(c => { c.position.x += 0; }); g.rotation.z = Math.sin(tt * 70) * 0.14; g.position.y = (g.userData.baseY ??= g.position.y) + Math.abs(Math.sin(tt * 35)) * 0.05; }
}
// ---------- weather: per shot "weather": "rain"|"snow"|"storm" (follows camera) or [{type, center:[x,z], spread:[sx,sz], top, n}] ----------
function wxSpecs(s) { const w = s.weather; if (!w) return []; return (Array.isArray(w) ? w : [w]).map(x => typeof x === 'string' ? { type: x } : x); }
function hash01(i, k) { const x = Math.sin(i * 127.1 + k * 311.7) * 43758.5453; return x - Math.floor(x); }
const _m4 = new THREE.Matrix4();
function updateWeather(s, tt, t) {
  let nr = 0, ns = 0; const off = INSIDE(s) ? 300 : 0;
  for (const w of wxSpecs(s)) {
    const snow = w.type === 'snow'; const mesh = snow ? snowMesh : rainMesh;
    let cx, cz;
    if (w.center) { cx = w.center[0] + off; cz = w.center[1]; }
    else { const d = new THREE.Vector3(); camera.getWorldDirection(d); d.y = 0; d.normalize(); cx = camera.position.x + d.x * 6; cz = camera.position.z + d.z * 6; }
    const sp = w.spread || [9, 9], top = w.top || 11, n = Math.min(w.n || (snow ? 700 : 1100), 2000);
    const speed = snow ? 1.4 : 15;
    for (let i = 0; i < n; i++) {
      const idx = snow ? ns++ : nr++; if (idx >= 2000) break;
      let x = cx + (hash01(i, 1) - 0.5) * 2 * sp[0], z = cz + (hash01(i, 2) - 0.5) * 2 * sp[1];
      const y = top - ((t * speed * (0.8 + hash01(i, 4) * 0.4) + hash01(i, 3) * top) % top);
      if (snow) { x += Math.sin(t * 1.3 + i) * 0.3; z += Math.cos(t * 1.1 + i * 0.7) * 0.3; }
      _m4.makeTranslation(x, y, z); if (w.type === 'storm') _m4.multiply(new THREE.Matrix4().makeRotationZ(0.25));
      mesh.setMatrixAt(idx, _m4);
    }
  }
  rainMesh.count = Math.min(nr, 2000); snowMesh.count = Math.min(ns, 2000);
  rainMesh.instanceMatrix.needsUpdate = true; snowMesh.instanceMatrix.needsUpdate = true;
  // lightning: storms flash automatically, or per shot "flash":[sec,...]
  const fl = s.flash || (wxSpecs(s).some(w => w.type === 'storm') ? [0.4, 2.6, 4.8] : []);
  flashLevel = 0; for (const f of fl) { const d = tt - f; if (d >= 0 && d < 0.45) flashLevel = Math.max(flashLevel, d < 0.08 ? 1 : d < 0.16 ? 0.3 : d < 0.24 ? 0.8 : (0.45 - d) / 0.21 * 0.5); }
}
function lookYaw(from, to) { return Math.atan2(to[0] - from[0], to[1] - from[1]); }
function poseHuman(a, spec, tt, dur, t, s) {
  const anim = spec.anim || 'idle';
  let pos = [spec.pos[0], spec.pos[1]];
  let yaw = (spec.rot || 0) * D2R;
  const camXZ = [camera.position.x - (INSIDE(s) ? 300 : 0), camera.position.z];
  if (spec.faceTo) yaw = spec.faceTo === 'cam' ? lookYaw(pos, camXZ) : lookYaw(pos, spec.faceTo);
  let walking = 0;
  if (spec.walkTo) {
    const wd = spec.walkDur || dur; const k = Math.min(1, tt / wd);
    const kk = spec.walkEase === false ? k : ease(k) * 0.3 + k * 0.7;
    const np = [lerp(pos[0], spec.walkTo[0], kk), lerp(pos[1], spec.walkTo[1], kk)];
    if (k < 1) { yaw = lookYaw(pos, spec.walkTo); walking = 1; }
    else if (spec.faceTo === undefined && spec.endRot != null) yaw = spec.endRot * D2R;
    pos = np;
  }
  const off = INSIDE(s) ? 300 : 0;
  a.root.position.set(pos[0] + off, spec.y || 0, pos[1]);
  a.root.rotation.y = yaw;
  const B = a.body, L = a.legs, A = a.arms, Hd = a.head;
  // reset
  L[0].rotation.set(0, 0, 0); L[1].rotation.set(0, 0, 0); A[0].rotation.set(0, 0, 0); A[1].rotation.set(0, 0, 0);
  Hd.rotation.set(0, 0, 0); B.position.set(0, 0, 0); B.rotation.set(0, 0, 0);
  const ph = (spec.phase || 0) + t;
  const breath = Math.sin(ph * 2.2) * 0.02;
  A[0].rotation.z = -0.06 - breath; A[1].rotation.z = 0.06 + breath; Hd.rotation.x = Math.sin(ph * 1.3) * 0.03;
  const run = anim === 'run';
  if (walking) {
    const f = run ? 13 : 8.5, amp = run ? 0.9 : 0.6;
    L[0].rotation.x = Math.sin(tt * f) * amp; L[1].rotation.x = -Math.sin(tt * f) * amp;
    A[0].rotation.x = -Math.sin(tt * f) * amp * 0.9; A[1].rotation.x = Math.sin(tt * f) * amp * 0.9;
    B.position.y = Math.abs(Math.cos(tt * f)) * 0.08;
  }
  switch (anim) {
    case 'wave': A[1].rotation.z = 2.6 + Math.sin(t * 9) * 0.35; break;
    case 'point': A[1].rotation.x = -1.5; A[1].rotation.y = 0; break;
    case 'pointUp': A[1].rotation.x = -2.9; break;
    case 'armsUp': case 'cheer': A[0].rotation.z = -2.5 - Math.sin(t * 8) * 0.2; A[1].rotation.z = 2.5 + Math.sin(t * 8) * 0.2; B.position.y = Math.max(0, Math.sin(t * 8)) * 0.12; break;
    case 'shrug': A[0].rotation.z = -0.5; A[1].rotation.z = 0.5; A[0].rotation.x = -0.6; A[1].rotation.x = -0.6; Hd.rotation.z = 0.15; break;
    case 'nervous': B.position.x = Math.sin(t * 40) * 0.02; Hd.rotation.y = Math.sin(t * 2.5) * 0.5; A[0].rotation.x = -0.4; A[1].rotation.x = -0.4; A[0].rotation.z = 0.3; A[1].rotation.z = -0.3; break;
    case 'scared': A[0].rotation.x = -2.2; A[1].rotation.x = -2.2; A[0].rotation.z = 0.35; A[1].rotation.z = -0.35; B.position.x = Math.sin(t * 50) * 0.025; B.rotation.x = -0.08; break;
    case 'cross': A[0].rotation.x = -1.2; A[1].rotation.x = -1.2; A[0].rotation.z = 0.75; A[1].rotation.z = -0.75; break;
    case 'hold': A[1].rotation.x = -1.1; break;
    case 'holdBoth': A[0].rotation.x = -1.1; A[1].rotation.x = -1.1; A[0].rotation.z = 0.3; A[1].rotation.z = -0.3; break;
    case 'offer': A[1].rotation.x = -1.35 + Math.sin(t * 3) * 0.05; break;
    case 'lookAround': Hd.rotation.y = Math.sin(t * 1.8) * 0.7; break;
    case 'nod': Hd.rotation.x = Math.max(0, Math.sin(t * 7)) * 0.25; break;
    case 'shake': Hd.rotation.y = Math.sin(t * 12) * 0.35; break;
    case 'jump': B.position.y = Math.abs(Math.sin(t * 6)) * 0.6; A[0].rotation.z = -1.8; A[1].rotation.z = 1.8; break;
    case 'facepalm': A[1].rotation.x = -2.4; A[1].rotation.z = -0.55; Hd.rotation.x = 0.25; break;
    case 'hips': A[0].rotation.z = -0.7; A[1].rotation.z = 0.7; A[0].rotation.x = 0.3; A[1].rotation.x = 0.3; break;
    case 'think': A[1].rotation.x = -2.0; A[1].rotation.z = -0.4; Hd.rotation.z = 0.12; break;
    case 'lean': B.rotation.x = 0.18; break;
    case 'laugh': { const b = Math.sin(t * 15); Hd.rotation.x = -0.28 + b * 0.07; B.rotation.x = -0.06 + Math.abs(b) * 0.05; B.position.y = Math.abs(b) * 0.05; A[0].rotation.x = -0.75; A[1].rotation.x = -0.75; A[0].rotation.z = 0.55; A[1].rotation.z = -0.55; break; }
    case 'lie': B.rotation.x = -Math.PI / 2; B.position.y = 0.35; A[0].rotation.z = -0.15; A[1].rotation.z = 0.15; break;
    case 'sit': L[0].rotation.x = -1.5; L[1].rotation.x = -1.5; B.position.y = -0.5; break;
    // dance moves (noon dance): dance (disco point), twist, robot, flail, spin, chicken
    case 'dance': { const b = Math.sin(ph * 7); A[1].rotation.z = 1.6 + 1.1 * b; A[0].rotation.z = -0.5; A[0].rotation.x = -0.9; B.rotation.z = 0.12 * b; Hd.rotation.z = -0.12 * b; B.position.y = Math.abs(Math.sin(ph * 7)) * 0.1; L[0].rotation.z = 0.15 * Math.max(0, b); L[1].rotation.z = -0.15 * Math.max(0, -b); break; }
    case 'twist': { const b = Math.sin(ph * 9); B.rotation.y = b * 0.55; A[0].rotation.x = -1.0; A[1].rotation.x = -1.0; A[0].rotation.z = 0.35 * b; A[1].rotation.z = 0.35 * b; L[0].rotation.x = -0.2; L[1].rotation.x = 0.2; B.position.y = -0.06 + Math.abs(b) * 0.05; break; }
    case 'robot': { const q = Math.floor(ph * 4) % 4; A[0].rotation.x = q % 2 ? -1.57 : 0; A[1].rotation.x = q % 2 ? 0 : -1.57; A[0].rotation.z = q < 2 ? -0.2 : -1.57; A[1].rotation.z = q < 2 ? 1.57 : 0.2; Hd.rotation.y = [0.45, 0, -0.45, 0][q]; B.position.y = q % 2 ? 0.04 : 0; break; }
    case 'flail': A[0].rotation.z = -1.5 - Math.sin(ph * 13) * 1.2; A[1].rotation.z = 1.5 + Math.sin(ph * 11 + 1) * 1.2; A[0].rotation.x = Math.sin(ph * 9) * 0.8; A[1].rotation.x = Math.cos(ph * 8) * 0.8;
      L[0].rotation.x = Math.sin(ph * 10) * 0.6; L[1].rotation.x = Math.sin(ph * 10 + 2) * 0.6; B.position.y = Math.abs(Math.sin(ph * 10)) * 0.15; B.rotation.z = Math.sin(ph * 5) * 0.15; Hd.rotation.z = Math.sin(ph * 7) * 0.25; break;
    case 'spin': A[0].rotation.z = -1.5; A[1].rotation.z = 1.5; B.position.y = Math.abs(Math.sin(ph * 6)) * 0.08; break;
    case 'chicken': { const b = Math.sin(ph * 14); A[0].rotation.x = -0.4; A[1].rotation.x = -0.4; A[0].rotation.z = -0.5 - 0.5 * b; A[1].rotation.z = 0.5 + 0.5 * b; Hd.rotation.x = Math.sin(ph * 7) * 0.2; L[0].rotation.x = Math.max(0, Math.sin(ph * 6)) * -0.9; L[1].rotation.x = Math.max(0, -Math.sin(ph * 6)) * -0.9; B.position.y = Math.abs(Math.sin(ph * 6)) * 0.1; B.rotation.z = Math.sin(ph * 3) * 0.12; break; }
  }
  if (anim === 'spin') a.root.rotation.y = yaw + ph * (spec.spinRate || 7);
  // per-shot hair colour / size changes and anger steam
  const hc0 = spec.hairColor || a.spec.hairColor;
  if (spec.hairTo) { const k = Math.max(0, Math.min(1, (tt - (spec.hairStart || 0)) / (spec.hairDur || 1.2))); a.hairM.color.copy(col(hc0)).lerp(col(spec.hairTo), k); }
  else a.hairM.color.set(col(hc0));
  const sc0 = spec.scale ?? a.spec.scale;
  if (spec.scaleTo != null) { const k = Math.max(0, Math.min(1, (tt - (spec.scaleStart || 0)) / (spec.scaleDur || 1.2))); a.root.scale.setScalar(lerp(sc0, spec.scaleTo, ease(k))); }
  else a.root.scale.setScalar(sc0);
  a.steam.forEach((m, i) => { m.visible = !!spec.steam; if (!spec.steam) return; const k = ((t * 0.9 + i / 4) % 1); const side = i % 2 ? 1 : -1;
    m.position.set(side * (0.5 + k * 0.35), 0.9 + k * 1.1, 0); m.scale.setScalar(0.6 + k * 1.3); m.material.opacity = 0.85 * (1 - k); });
  if (spec.headTo) { const target = spec.headTo === 'cam' ? camXZ : spec.headTo; let hy = lookYaw(pos, target) - yaw; hy = Math.atan2(Math.sin(hy), Math.cos(hy)); Hd.rotation.y = Math.max(-1.1, Math.min(1.1, hy)); }
  if (spec.headUp) Hd.rotation.x = -spec.headUp * D2R;
  updateBadCloud(a, spec.badCloud, t, tt, 3.0);
  // face + talking
  let expr = spec.face || 'happy';
  if (spec.faceAt) for (const [k, e] of spec.faceAt) if (tt >= k) expr = e;
  let open = false;
  if (spec.talk) { open = isSpeaking(t) && Math.floor(t * 9 + (spec.phase || 0)) % 2 === 0; }
  if (spec.mouthOpen) open = true;
  const ft = faceTex(a, expr, open); if (a.faceMat.map !== ft) { a.faceMat.map = ft; if (a.fadeMats) a.faceMat.emissiveMap = ft; a.faceMat.needsUpdate = true; }
  applyFade(a, spec, tt);
}
function poseDog(a, spec, tt, dur, t, s) {
  updateBadCloud(a, spec.badCloud, t, tt, 1.9);
  let pos = [spec.pos[0], spec.pos[1]]; let yaw = (spec.rot || 0) * D2R;
  if (spec.faceTo) yaw = lookYaw(pos, spec.faceTo === 'cam' ? [camera.position.x, camera.position.z] : spec.faceTo);
  let walking = 0;
  if (spec.walkTo) { const k = Math.min(1, tt / (spec.walkDur || dur)); if (k < 1) { yaw = lookYaw(pos, spec.walkTo); walking = 1; } pos = [lerp(pos[0], spec.walkTo[0], k), lerp(pos[1], spec.walkTo[1], k)]; }
  const off = INSIDE(s) ? 300 : 0;
  a.root.position.set(pos[0] + off, spec.y || 0, pos[1]); a.root.rotation.y = yaw;
  a.tail.rotation.y = Math.sin(t * (spec.anim === 'wag' ? 18 : 6)) * 0.6;
  a.legs.forEach((l, i) => l.rotation.x = walking ? Math.sin(tt * 12 + (i % 2) * Math.PI) * 0.6 : 0);
  a.body.position.y = walking ? Math.abs(Math.sin(tt * 12)) * 0.05 : 0;
  a.head.rotation.x = spec.anim === 'sniff' ? 0.35 + Math.sin(t * 10) * 0.08 : Math.sin(t * 2) * 0.05;
  a.head.rotation.z = spec.anim === 'tilt' ? 0.35 : spec.anim === 'wiggle' ? Math.sin(t * 9) * 0.3 : 0;
  if (spec.anim === 'chase') { a.root.rotation.y = yaw + tt * 8; a.root.position.x += Math.sin(tt * 8) * 0.25; a.root.position.z += Math.cos(tt * 8) * 0.25; a.tail.rotation.y = Math.sin(t * 22) * 0.8; a.legs.forEach((l, i) => l.rotation.x = Math.sin(tt * 16 + (i % 2) * Math.PI) * 0.6); }
  if (spec.anim === 'wiggle') { a.tail.rotation.y = Math.sin(t * 22) * 0.8; a.body.rotation.z = Math.sin(t * 9) * 0.25; a.body.position.y = Math.abs(Math.sin(t * 9)) * 0.12; a.root.rotation.y = yaw + Math.sin(t * 4.5) * 0.35; } else a.body.rotation.z = 0;
  a.jaw.rotation.x = spec.talk && isSpeaking(t) ? (Math.floor(t * 9) % 2 === 0 ? 0.55 : 0.1) : 0;
  if (spec.headUp) a.head.rotation.x -= spec.headUp * D2R;
  if (spec.anim === 'sit') { a.legs[2].rotation.x = -1.2; a.legs[3].rotation.x = -1.2; a.body.rotation.x = -0.35; a.body.position.y = -0.15; } else a.body.rotation.x = 0;
}
let wordIdx = 0;
function isSpeaking(t) { for (const w of words) { if (t >= w.s && t <= w.e) return true; if (w.s > t) break; } return false; }

function subjectPos(ref, s) {
  if (Array.isArray(ref)) return new THREE.Vector3(ref[0] + (INSIDE(s) ? 300 : 0), ref[1], ref[2]);
  if (typeof ref === 'string' && ref.startsWith('lantern:')) { const H = houses[ref.slice(8)]; const v = new THREE.Vector3(); H.lantern.group.getWorldPosition(v); return v; }
  if (typeof ref === 'string' && ref.startsWith('house:')) { const H = houses[ref.slice(6)]; const v = new THREE.Vector3(); H.group.getWorldPosition(v); v.y = 2.6; const f = new THREE.Vector3(0, 0, 1).applyAxisAngle(new THREE.Vector3(0, 1, 0), H.group.rotation.y); v.addScaledVector(f, 0.5); return v; }
  const a = actors[ref]; const v = a.root.position.clone(); v.y += (a.kind === 'dog' ? 0.8 : a.kind === 'spider' ? 1.0 : 2.35) * a.spec.scale; return v;
}
function subjectFwd(ref) {
  if (typeof ref === 'string' && (ref.startsWith('lantern:') || ref.startsWith('house:'))) { const H = houses[ref.split(':')[1]]; return new THREE.Vector3(0, 0, 1).applyAxisAngle(new THREE.Vector3(0, 1, 0), H.group.rotation.y); }
  if (typeof ref === 'string' && actors[ref]) return new THREE.Vector3(0, 0, 1).applyAxisAngle(new THREE.Vector3(0, 1, 0), actors[ref].root.rotation.y);
  return new THREE.Vector3(0, 0, 1);
}
// camera presets: close | medium | wide | extreme | low | high | raw
function placeCamera(s, tt) {
  const c = s.cam || { shot: 'medium', on: (s.actors && s.actors[0] && s.actors[0].id) };
  const k = ease(tt / Math.max(0.01, s.dur));
  let pos, look;
  if (c.pos) {
    const off = INSIDE(s) ? new THREE.Vector3(300, 0, 0) : new THREE.Vector3();
    const p0 = new THREE.Vector3(...c.pos).add(off), p1 = c.to ? new THREE.Vector3(...c.to).add(off) : p0;
    pos = p0.lerp(p1, k);
    const l0 = c.look ? (typeof c.look === 'string' ? subjectPos(c.look, s) : new THREE.Vector3(...c.look).add(off)) : new THREE.Vector3(0, 2, 0);
    const l1 = c.lookTo ? (typeof c.lookTo === 'string' ? subjectPos(c.lookTo, s) : new THREE.Vector3(...c.lookTo).add(off)) : l0;
    look = l0.lerp(l1, k);
  } else {
    const ref = c.on; const tgt = subjectPos(ref, s); const fwd = subjectFwd(ref);
    const objScale = typeof ref === 'string' && ref.startsWith('lantern:') ? 1.7 : (actors[ref] ? actors[ref].spec.scale * (actors[ref].kind === 'dog' || actors[ref].kind === 'spider' ? 0.6 : 1) : 1);
    const dist = { extreme: 2.0, close: 3.0, medium: 5.2, wide: 12, full: 7.5 }[c.shot || 'medium'] * (c.dist || 1) * (c.shot === 'wide' ? 1 : objScale);
    const hgt = { extreme: 0.05, close: 0.05, medium: 0.25, wide: 2.8, full: 0.6 }[c.shot || 'medium'] + (c.y || 0);
    let ang = (c.angle || 0) * D2R + (c.orbit || 0) * D2R * (k - 0.5);
    const dir = fwd.clone().applyAxisAngle(new THREE.Vector3(0, 1, 0), ang);
    let d = dist * (c.push ? lerp(1.18, 0.88, k) * (c.push < 0 ? -1 : 1) : 1);
    if (c.push < 0) d = dist * lerp(0.88, 1.2, k);
    pos = tgt.clone().addScaledVector(dir, d); pos.y = tgt.y + hgt + (c.rise || 0) * (k - 0.5);
    if (c.shot === 'low') pos.y = 0.6;
    look = tgt.clone(); look.y += (c.lookY || 0) - (c.shot === 'wide' ? 0.8 : 0.1);
    if (c.slide) { const side = new THREE.Vector3(-dir.z, 0, dir.x); pos.addScaledVector(side, c.slide * (k - 0.5)); }
  }
  const tAbs = s.start + tt;
  const sh = (c.shake ?? 1) * 0.025;
  pos.x += noise1(tAbs * 0.9) * sh * 2; pos.y += noise1(tAbs * 1.1 + 4) * sh * 1.5;
  camera.position.copy(pos); camera.fov = c.fov || 42; camera.updateProjectionMatrix();
  camera.lookAt(look);
  fill.position.copy(pos).add(new THREE.Vector3(0, 1.5, 0)); fill.target.position.copy(look); fill.target.updateMatrixWorld();
  // keep the sun's shadow box around what we see
  const off = sun.userData.off || new THREE.Vector3(10, 18, 8);
  sun.position.copy(look).add(off); sun.target.position.copy(look); sun.target.updateMatrixWorld();
}
function lanternLevel(mode, tt, t, i) {
  if (typeof mode === 'string') mode = { mode };
  const m = mode.mode, st = (mode.stagger || 0) * i;
  switch (m) {
    case 'off': return 0;
    case 'flicker': return 0.55 + 0.45 * Math.max(-1, Math.min(1, noise1(t * 9 + i * 3) * 1.6));
    case 'blink': return (Math.floor((t + i * 0.13) * (mode.rate || 3)) % 2) ? 1 : 0.05;
    case 'goOff': { const at = (mode.at || 0) + st; if (tt < at) return 1; if (tt < at + 0.25) return Math.floor(tt * 30) % 2 ? 1 : 0.2; return 0; }
    case 'goOn': { const at = (mode.at || 0) + st; return tt < at ? 0 : Math.min(1, (tt - at) * 5); }
    case 'pulse': return 0.75 + 0.25 * Math.sin(t * 4);
    case 'dim': { const lv = mode.level ?? 0.25; return lv * (0.8 + 0.2 * Math.max(-1, Math.min(1, noise1(t * 7 + i * 3) * 1.5))); }
    case 'level': { const a = mode.level ?? 0.25, b = mode.to ?? a, at = (mode.at || 0) + st, d = mode.dur || 1.2;
      const k = Math.max(0, Math.min(1, (tt - at) / d)); return a + (b - a) * k; }
    default: return 1;
  }
}
function updateLanterns(s, tt, t) {
  const L = s.lanterns || { '*': 'on' };
  let i = 0;
  for (const k in houses) { const H = houses[k]; if (!H.lantern) continue; const mode = L[k] ?? L['*'] ?? 'on'; setLantern(H.lantern, lanternLevel(mode, tt, t, i++)); }
  let j = 0; for (const g of propRoot.children) if (g.userData.lantern) { g.userData.lantern.night = true; setLantern(g.userData.lantern, lanternLevel(L.props || 'on', tt, t, j++)); }
  updateWindows(s, tt);
}
// per shot "windows": {"houseId"|"*": "dark"|"on"|{"mode":"goOn"|"goOff","at":s,"dur":s,"flicker":true}} (unlisted = normal for the time of day)
const WIN_DARK = new THREE.Color(0x14171d), WIN_WARM = new THREE.Color(0xffc870);
function updateWindows(s, tt) {
  const W = s.windows; if (!W) return;
  for (const k in houses) { const H = houses[k]; if (!H.winM) continue; let m = W[k] ?? W['*']; if (m === undefined) continue;
    if (typeof m === 'string') m = { mode: m };
    let lv = m.mode === 'on' ? 1 : 0;
    if (m.mode === 'goOn' || m.mode === 'goOff') { const kk = Math.max(0, Math.min(1, (tt - (m.at || 0)) / (m.dur || 0.35)));
      lv = m.mode === 'goOn' ? kk : 1 - kk;
      if (m.flicker !== false && kk > 0 && kk < 1) lv *= (Math.sin(tt * 60) > 0 ? 1 : 0.3); }
    H.winM.color.copy(WIN_DARK).lerp(WIN_WARM, lv); }
}

// ---------- captions & frame ----------
function captionAt(t) {
  for (let i = 0; i < words.length; i++) {
    const w = words[i], nx = words[i + 1];
    const end = nx ? Math.min(nx.s, w.e + 0.5) : w.e + 0.6;
    if (t >= w.s && t < end) return { text: w.w.replace(/[.,!?;:"“”]/g, ''), age: t - w.s };
    if (w.s > t) break;
  }
  return null;
}
function drawCaption(t) {
  const c = captionAt(t); if (!c || !c.text) return;
  const pop = c.age < 0.09 ? lerp(1.18, 1, c.age / 0.09) : 1;
  const size = Math.round(W * 0.1 * pop);
  octx.save(); octx.font = `800 ${size}px Cap, sans-serif`; octx.textAlign = 'center'; octx.textBaseline = 'middle';
  const x = W / 2, y = H * (story.captionY || 0.64);
  octx.lineJoin = 'round'; octx.lineWidth = size * 0.2; octx.strokeStyle = '#000'; octx.strokeText(c.text, x, y);
  octx.fillStyle = '#fff'; octx.fillText(c.text, x, y); octx.restore();
}
function renderAt(t, opts = {}) {
  let si = 0; while (si + 1 < shots.length && shots[si + 1].start <= t) si++;
  const s = shots[si];
  if (si !== curShot) { setupShot(s); curShot = si; }
  const tt = t - s.start;
  // position subjects first (camera presets track them), then pose with the final camera
  for (const a of s._actors) { a.kind === 'dog' ? poseDog(a, a.cur, tt, s.dur, t, s) : a.kind === 'spider' ? poseSpider(a, a.cur, tt, s.dur, t, s) : poseHuman(a, a.cur, tt, s.dur, t, s); }
  placeCamera(s, tt);
  for (const a of s._actors) { a.kind === 'dog' ? poseDog(a, a.cur, tt, s.dur, t, s) : a.kind === 'spider' ? poseSpider(a, a.cur, tt, s.dur, t, s) : poseHuman(a, a.cur, tt, s.dur, t, s); }
  for (const c of s._crowd) {
    const bcf = s.crowd.badCloud; const spec = { badCloud: bcf ? ((typeof bcf === 'number' ? hash01(c.phase * 100, 9) < bcf : true) ? (s.crowd.badCloudSpec || true) : false) : false, pos: [c.x, c.z], anim: c.anim, face: c.face, phase: c.phase, faceTo: s.crowd.look === 'cam' ? 'cam' : (s.crowd.look || [c.x, c.z + 5]) };
    poseHuman(c.a, spec, tt, s.dur, t, s);
  }
  updateLanterns(s, tt, t);
  updateLines(s, tt, t);
  updateHouses(s, tt, t); updateMovingProps(s, tt); updateJars(tt); updateBubbles(tt); updateTowerClock(s, tt);
  updateWeather(s, tt, t);
  const hemi0 = hemi.intensity; hemi.intensity = hemi0 + flashLevel * 3;
  for (const k of s._coins) {
    const a = tt - k.ts; if (a < 0) { k.c.visible = false; continue; } k.c.visible = true;
    const on = k.rs.on; let tx, tz, hy;
    if (typeof on === 'string' && actors[on]) { const v = subjectPos(on, s); tx = v.x; tz = v.z; hy = v.y + 0.45 * actors[on].spec.scale; }
    else { const off = INSIDE(s) ? 300 : 0; tx = on[0] + off; tz = on[1]; hy = on[2] || 0.05; }
    const G = 25, H0 = 9, tf = Math.sqrt(2 * (H0 - hy) / G);
    if (a < tf) { k.c.position.set(tx + k.ox, H0 - 0.5 * G * a * a, tz + k.oz); k.c.rotation.set(a * k.spin, k.ang, a * k.spin * 0.7); }
    else { const b = Math.min(1, (a - tf) / 0.45); const dx = Math.cos(k.ang) * (0.6 + Math.abs(k.ox) * 3), dz = Math.sin(k.ang) * (0.6 + Math.abs(k.oz) * 3);
      k.c.position.set(tx + k.ox + dx * b, lerp(hy, 0.04, b * b) + Math.sin(b * Math.PI) * 0.5, tz + k.oz + dz * b);
      k.c.rotation.set(b < 1 ? a * k.spin : Math.PI / 2, k.ang, 0); }
  }
  renderer.render(scene, camera); hemi.intensity = hemi0;
  octx.drawImage(renderer.domElement, 0, 0, W, H);
  if (flashLevel > 0) { octx.fillStyle = `rgba(235,240,255,${flashLevel * 0.45})`; octx.fillRect(0, 0, W, H); }
  octx.drawImage(vignette, 0, 0);
  if (!opts.noCaption) drawCaption(t);
  const fadeIn = Math.min(1, t / 0.35), fadeOut = Math.min(1, (duration - t) / 0.6);
  const f = Math.min(fadeIn, fadeOut); if (f < 1) { octx.fillStyle = `rgba(0,0,0,${1 - Math.max(0, f)})`; octx.fillRect(0, 0, W, H); }
  if (opts.label) { octx.fillStyle = 'rgba(0,0,0,.6)'; octx.fillRect(0, 0, W, 70); octx.fillStyle = '#fff'; octx.font = '800 40px Cap, sans-serif'; octx.textAlign = 'left'; octx.fillText(opts.label, 20, 50); }
  return out.toDataURL('image/jpeg', opts.q || 0.9).split(',')[1];
}

async function init(cfg) {
  W = cfg.width || 720; H = cfg.height || 1280;
  story = await (await fetch(cfg.story)).json();
  try { words = await (await fetch(cfg.words)).json(); } catch (e) { words = []; }
  await document.fonts.load('800 40px Cap');
  renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
  renderer.setSize(W, H); renderer.setPixelRatio(1);
  renderer.shadowMap.enabled = cfg.shadows !== false; renderer.shadowMap.type = THREE.PCFShadowMap;
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  scene = new THREE.Scene(); scene.fog = new THREE.Fog(0xbfd9f0, 30, 110);
  camera = new THREE.PerspectiveCamera(42, W / H, 0.1, 400);
  hemi = new THREE.HemisphereLight(0xd8ecff, 0x6a5a48, 1.2); scene.add(hemi);
  sun = new THREE.DirectionalLight(0xfff2dc, 2.2); sun.castShadow = true; sun.shadow.mapSize.set(1024, 1024);
  Object.assign(sun.shadow.camera, { left: -16, right: 16, top: 16, bottom: -16, near: 1, far: 60 }); sun.shadow.bias = -0.0008;
  scene.add(sun); scene.add(sun.target);
  fill = new THREE.DirectionalLight(0xffc890, 0.5); scene.add(fill); scene.add(fill.target);
  makeGlow();
  skyTex.day = skyGradient('#4f9de8', '#8cc4f2', '#d9ecfb');
  skyTex.night = skyGradient('#070b1f', '#121a3e', '#24305e');
  skyTex.dawn = skyGradient('#6a7fc0', '#f0a77a', '#ffd9a8');
  skyTex.dusk = skyGradient('#2a2a66', '#a0507a', '#f59a6a');
  skyTex.gray = skyGradient('#59626e', '#858f9a', '#aeb6bf');
  skyTex.snowy = skyGradient('#9aa6b4', '#c4cdd6', '#e6ebf0');
  skyTex.storm = skyGradient('#22262e', '#3a414c', '#596270');
  rainMesh = new THREE.InstancedMesh(new THREE.BoxGeometry(0.035, 0.6, 0.035), new THREE.MeshBasicMaterial({ color: 0xb8d0f0, transparent: true, opacity: 0.6 }), 2000);
  snowMesh = new THREE.InstancedMesh(new THREE.BoxGeometry(0.11, 0.11, 0.11), new THREE.MeshBasicMaterial({ color: 0xffffff }), 2000);
  for (const m of [rainMesh, snowMesh]) { m.count = 0; m.frustumCulled = false; scene.add(m); }
  buildWorld(story.world || {});
  const r = mulberry(21);
  const shirts = ['#d94a4a', '#3b8be0', '#46a35b', '#e0a63b', '#8e5bd0', '#e07a3b', '#2fb0a8', '#d05b9a', '#6b7a8f', '#c9c13b'];
  const skins = ['#f2c79b', '#e0ac7e', '#c68a5c', '#8d5a3a', '#f6d5b5'];
  const hairs = ['short', 'long', 'bun', 'spiky', 'curly', 'short'];
  const hcs = ['#3b2a1a', '#1d1a1a', '#7a4a22', '#d9b26a', '#9a9a9a', '#5a2a12'];
  for (let i = 0; i < 24; i++) {
    const a = makeCharacter('crowd' + i, { skin: skins[i % 5], shirt: shirts[(i * 3) % 10], pants: ['#2b3a55', '#3a2e26', '#444', '#1f3b2a'][i % 4], hair: hairs[(i * 5) % 6], hairColor: hcs[(i * 7) % 6], scale: 0.85 + r() * 0.2, hat: i % 7 === 3 ? 'cap' : null, hatColor: shirts[(i + 4) % 10] });
    a.root.visible = false; scene.add(a.root); crowdPool.push(a);
  }
  for (const id in (story.cast || {})) getActor(id).root.visible = false;
  out = document.createElement('canvas'); out.width = W; out.height = H; octx = out.getContext('2d');
  vignette = document.createElement('canvas'); vignette.width = W; vignette.height = H;
  const vg = vignette.getContext('2d'); const gr = vg.createRadialGradient(W / 2, H / 2, H * 0.3, W / 2, H / 2, H * 0.72);
  gr.addColorStop(0, 'rgba(0,0,0,0)'); gr.addColorStop(1, 'rgba(0,0,0,.38)'); vg.fillStyle = gr; vg.fillRect(0, 0, W, H);
  resolveShots();
  window.duration = duration;
  window.coinHits = [];
  for (const sh of shots) for (const rs of (sh.coinRain || [])) { const rate = rs.rate || 3, st = rs.start || 0, dur = rs.dur ?? 99;
    const tf = Math.sqrt(2 * (9 - (typeof rs.on === 'string' ? 2.3 : 0.05)) / 25);
    for (let i = 0; i <= 90; i++) { const ts = st + i / rate; if (ts > Math.min(sh.dur, st + dur)) break; const th = sh.start + ts + tf; if (th < sh.end) window.coinHits.push(+th.toFixed(3)); } }
  // per shot "dings": {"rate":r,"start":s,"dur":d} or [sec,...]: extra ding sounds (e.g. a ringing bell), mixed by finish.sh like coin hits
  for (const sh of shots) { const dg = sh.dings; if (!dg) continue;
    const list = Array.isArray(dg) ? dg : (() => { const o = [], r = dg.rate || 3, st = dg.start || 0, du = dg.dur ?? 99; for (let ts = st; ts <= Math.min(sh.dur, st + du); ts += 1 / r) o.push(ts); return o; })();
    for (const ts of list) { const th = sh.start + ts; if (th < sh.end) window.coinHits.push(+th.toFixed(3)); } }
  window.coinHits.sort((a, b) => a - b);
  return { duration, shots: shots.map(s => ({ idx: s.idx, start: s.start, end: s.end, note: s.note || '' })) };
}
window.init = init; window.renderAt = renderAt;
window.ready = true;
