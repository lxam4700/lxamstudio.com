/* LXAM Studio, trợ lý mascot 3D ở góc trang. Bấm vào là mở khung chat. */
import * as THREE from './three.module.min.js';
import { GLTFLoader } from './GLTFLoader.js';
import { RoomEnvironment } from './RoomEnvironment.js';
import { MeshoptDecoder } from './meshopt_decoder.module.js';

const HERE = new URL('./', import.meta.url).href;
const REDUCED = matchMedia('(prefers-reduced-motion: reduce)').matches;

/* ---------- khung ở góc trang ---------- */
const css = `
.lxm{position:fixed;right:8px;bottom:0;z-index:9502;width:124px;height:150px;cursor:pointer;opacity:0;transform:translateY(16px);
  transition:opacity .5s ease,transform .7s cubic-bezier(.22,.9,.24,1);-webkit-tap-highlight-color:transparent;outline:none}
.lxm.beside{z-index:9500}
.lxm.on{opacity:1;transform:none}
.lxm canvas{display:block;width:100%;height:100%}
.lxm:after{content:"";position:absolute;left:28%;right:28%;bottom:9px;height:9px;border-radius:50%;background:radial-gradient(closest-side,rgba(0,0,0,.35),rgba(0,0,0,0));z-index:-1}
.lxm:focus-visible{outline:2px solid #ff7a1a;outline-offset:-4px;border-radius:16px}
.lxc-has-mascot .lxc-fab{opacity:0;pointer-events:none}
.lxc-has-mascot .lxc-panel{bottom:24px}
.lxc-has-mascot .lxc-teaser{bottom:150px;right:26px}
@media (max-width:520px){.lxm{width:96px;height:116px;right:4px}.lxc-has-mascot .lxc-teaser{bottom:116px;right:14px}
  .lxc-has-mascot .lxc-panel{bottom:0}.lxm.hide-m{opacity:0;pointer-events:none}}
`;
const st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
const box = document.createElement('div'); box.className = 'lxm'; box.setAttribute('role', 'button'); box.tabIndex = 0;
box.setAttribute('aria-label', 'Trợ lý LXAM Studio, bấm để chat');
document.body.appendChild(box);

const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, powerPreference: 'low-power' });
const MOBILE = matchMedia('(max-width:520px)').matches || matchMedia('(pointer:coarse)').matches;
renderer.setPixelRatio(Math.min(devicePixelRatio, MOBILE ? 1.5 : 2));
renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.outputColorSpace = THREE.SRGBColorSpace;
box.appendChild(renderer.domElement);
const scene = new THREE.Scene();
const pmrem = new THREE.PMREMGenerator(renderer);
scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture; scene.environmentIntensity = 0.45;
scene.add(new THREE.HemisphereLight(0xffffff, 0x2a2a2a, 0.9));
const key = new THREE.DirectionalLight(0xffffff, 2.2); key.position.set(-3, 5, 6); scene.add(key);
const rim = new THREE.DirectionalLight(0xffe2cc, 1.2); rim.position.set(4, 3, -4); scene.add(rim);
const camera = new THREE.PerspectiveCamera(22, 1, 0.1, 50);
function fit() {
  const w = box.clientWidth, h = box.clientHeight; renderer.setSize(w, h, false);
  camera.aspect = w / h; camera.position.set(1.1, 1.55, 8.6); camera.lookAt(0, 1.28, 0); camera.updateProjectionMatrix();
}
fit(); addEventListener('resize', fit);

/* ---------- model ---------- */
const robot = new THREE.Group(); scene.add(robot);
const S = 1.36;
let headPivot = new THREE.Group(), body = new THREE.Group();
const head = new THREE.Group(); const HP0 = { y: 0 };
const led = document.createElement('canvas'); led.width = 400; led.height = 352;
const lx2 = led.getContext('2d');
const ledTex = new THREE.CanvasTexture(led); ledTex.colorSpace = THREE.SRGBColorSpace; ledTex.flipY = false; ledTex.anisotropy = 4;
const ORANGE = 0xe8530e, DARK = 0x1c1c1e;
const MATS = {
  Orange: new THREE.MeshStandardMaterial({ color: ORANGE, roughness: 0.6 }),
  Dark: new THREE.MeshStandardMaterial({ color: DARK, roughness: 0.8 }),
  ScreenBlack: new THREE.MeshPhysicalMaterial({ color: 0x060607, roughness: 0.12, clearcoat: 1, clearcoatRoughness: 0.04 }),
  LED: new THREE.MeshBasicMaterial({ map: ledTex, toneMapped: false }),
  Glass: new THREE.MeshPhysicalMaterial({ color: 0x000000, roughness: 0.03, clearcoat: 1, transparent: true, opacity: 0.1, depthWrite: false }),
  Glow: new THREE.MeshStandardMaterial({ color: ORANGE, roughness: 0.6 })
};
const markImg = new Image(); markImg.src = new URL('../logo-mark.png', HERE).href;

/* ---------- màn LED ---------- */
const fc = document.createElement('canvas'); fc.width = 1024; fc.height = 1024;
const fx = fc.getContext('2d');
const GX = 46, GY = 40, CELL = led.width / GX, CELLY = led.height / GY;
const small = document.createElement('canvas'); small.width = GX; small.height = GY; const sx = small.getContext('2d');
const off = document.createElement('canvas'); off.width = led.width; off.height = led.height;
const mask = document.createElement('canvas'); mask.width = led.width; mask.height = led.height;
(() => { const o = off.getContext('2d'), m = mask.getContext('2d'); o.fillStyle = '#040405'; o.fillRect(0, 0, off.width, off.height);
  for (let y = 0; y < GY; y++) for (let x = 0; x < GX; x++) { const px = x * CELL + 1, py = y * CELLY + 1, w = CELL - 2, h = CELLY - 2;
    o.fillStyle = 'rgb(16,16,18)'; o.beginPath(); o.roundRect(px, py, w, h, 1.5); o.fill(); m.fillStyle = '#fff'; m.beginPath(); m.roundRect(px, py, w, h, 1.5); m.fill(); } })();
const lit = document.createElement('canvas'); lit.width = led.width; lit.height = led.height; const lt = lit.getContext('2d');
const glowC = document.createElement('canvas'); glowC.width = 128; glowC.height = 112; const gx = glowC.getContext('2d');
function ledPass(t) {
  sx.clearRect(0, 0, GX, GY);
  const cropH = 960, cy = (1024 - cropH) / 2, dw = 1024 * GY / cropH;
  sx.drawImage(fc, 0, cy, 1024, cropH, (GX - dw) / 2, 0, dw, GY);
  lt.globalCompositeOperation = 'source-over'; lt.clearRect(0, 0, lit.width, lit.height);
  lt.imageSmoothingEnabled = false; lt.drawImage(small, 0, 0, lit.width, lit.height);
  lt.globalCompositeOperation = 'destination-in'; lt.drawImage(mask, 0, 0);
  lx2.globalCompositeOperation = 'source-over'; lx2.globalAlpha = 1; lx2.drawImage(off, 0, 0);
  lx2.globalCompositeOperation = 'lighter'; lx2.drawImage(lit, 0, 0); lx2.globalAlpha = 0.35; lx2.drawImage(lit, 0, 0);
  gx.clearRect(0, 0, 128, 112); gx.drawImage(small, 0, 0, 128, 112);
  lx2.filter = 'blur(4px)'; lx2.globalAlpha = 0.45; lx2.drawImage(glowC, 0, 0, led.width, led.height);
  lx2.filter = 'none'; lx2.globalAlpha = 1; lx2.globalCompositeOperation = 'source-over';
  ledTex.needsUpdate = true;
}

/* ---------------- Biểu cảm ---------------- */
const C = { glow: '#ffb27a', eye: '#ff8a3d', ac: '#ff7a1a', cheek: 'rgba(255,90,60,.55)', tongue: '#ff4d5e' };
const EXPR = {
  idle:     { label: 'Bình thường', say: 'Chào bạn, hôm nay mình học tiếp nhé.', eyeL: 'square', eyeR: 'square', mouth: 'none', cheek: 0, tilt: 0, bounce: 0.6 },
  happy:    { label: 'Vui', say: 'Bạn vừa xong một bài, giỏi lắm!', eyeL: 'arcUp', eyeR: 'arcUp', mouth: 'grin', cheek: 0.7, tilt: 0.08, bounce: 1.4 },
  wink:     { label: 'Nháy mắt', say: 'Bí kíp hôm nay: bấm Shift+A để thêm vật thể.', eyeL: 'oval', eyeR: 'wink', mouth: 'tongue', cheek: 0.6, tilt: -0.12, bounce: 1 },
  excited:  { label: 'Phấn khích', say: 'Chuỗi 7 ngày liên tiếp! Giữ lửa nha.', eyeL: 'star', eyeR: 'star', mouth: 'open', cheek: 0.9, tilt: 0.05, bounce: 2.2 },
  surprised:{ label: 'Ngạc nhiên', say: 'Ồ, bạn quay lại rồi!', eyeL: 'round', eyeR: 'round', mouth: 'o', cheek: 0.2, tilt: 0, bounce: 1.2 },
  worried:  { label: 'Nhắc học', say: 'Hai hôm rồi chưa thấy bạn mở bài, mình hơi lo đó.', eyeL: 'worryL', eyeR: 'worryR', mouth: 'wobble', cheek: 0, tilt: 0.1, bounce: 0.3 },
  sad:      { label: 'Buồn', say: 'Một tuần rồi... mình nhớ bạn.', eyeL: 'sadL', eyeR: 'sadR', mouth: 'frown', cheek: 0, tilt: 0.18, bounce: 0.15, droop: 1 },
  sleepy:   { label: 'Buồn ngủ', say: 'Khuya rồi, học xong bài này rồi ngủ nha.', eyeL: 'line', eyeR: 'line', mouth: 'small', cheek: 0.1, tilt: -0.2, bounce: 0.2, zzz: true },
  focus:    { label: 'Tập trung', say: 'Đang theo dõi bạn học, cứ tập trung nhé.', eyeL: 'focus', eyeR: 'focus', mouth: 'flat', cheek: 0, tilt: 0, bounce: 0.3 },
  love:     { label: 'Thương', say: 'Bài render này đẹp quá, mình mê luôn.', eyeL: 'heart', eyeR: 'heart', mouth: 'grin', cheek: 0.9, tilt: 0.06, bounce: 1.2 },
  cool:     { label: 'Ngầu', say: 'Hoàn thành khoá Basic. Lên Master thôi.', eyeL: 'none', eyeR: 'none', mouth: 'smirk', cheek: 0, tilt: -0.06, bounce: 0.5, shades: true },
  thinking: { label: 'Suy nghĩ', say: 'Để mình xem bạn nên học bài nào tiếp...', eyeL: 'up', eyeR: 'up', mouth: 'side', cheek: 0, tilt: 0.12, bounce: 0.2, dots: true },
  angry:    { label: 'Giận dỗi', say: 'Hẹn học tối nay mà bạn lại trốn nữa rồi!', eyeL: 'angryL', eyeR: 'angryR', mouth: 'frown', cheek: 0.3, tilt: 0, bounce: 0.8, shake: true },
  dizzy:    { label: 'Chóng mặt', say: 'Nhiều node quá, xoay vòng vòng luôn.', eyeL: 'spiral', eyeR: 'spiral', mouth: 'wobble', cheek: 0.2, tilt: 0.1, bounce: 0.6 },
  loading:  { label: 'Đang tải', say: 'Đang đồng bộ tiến độ học của bạn...', special: 'loading', cheek: 0, tilt: 0, bounce: 0.2 },
  logo:     { label: 'Logo LXAM', say: 'LXAM Studio. Beyond the visible, lies the vision.', special: 'logo', cheek: 0, tilt: 0, bounce: 0.4 },
};
let cur = 'idle', target = 'idle', mix = 1;
let blink = 0, nextBlink = performance.now() + 2000, look = { x: 0, y: 0 };

function rr(x, y, w, h, r) { fx.beginPath(); fx.roundRect(x - w / 2, y - h / 2, w, h, r); fx.fill(); }
function eye(kind, cx, cy, s, lx, ly, bl, side) {
  fx.save(); fx.translate(cx + lx * 26, cy + ly * 20);
  fx.fillStyle = C.eye; fx.strokeStyle = C.eye; fx.lineCap = 'round'; fx.lineWidth = 34 * s;
  const sq = 1 - bl;
  switch (kind) {
    case 'oval': rr(0, 0, 92 * s, 150 * s * Math.max(.08, sq), 46 * s); break;
    case 'round': fx.beginPath(); fx.ellipse(0, 0, 66 * s, 74 * s * Math.max(.08, sq), 0, 0, 7); fx.fill();
      fx.fillStyle = '#0a0a0b'; fx.beginPath(); fx.arc(10, -14, 16 * s, 0, 7); fx.fill(); break;
    case 'arcUp': fx.beginPath(); fx.arc(0, 30 * s, 58 * s, Math.PI * 1.12, Math.PI * 1.88); fx.stroke(); break;
    case 'wink': fx.beginPath(); fx.moveTo(-50 * s, 6); fx.quadraticCurveTo(0, -34 * s, 50 * s, 6); fx.stroke(); break;
    case 'line': fx.beginPath(); fx.moveTo(-52 * s, 10); fx.quadraticCurveTo(0, 30 * s, 52 * s, 10); fx.stroke(); break;
    case 'focus': rr(0, 0, 104 * s, 54 * s * Math.max(.15, sq), 27 * s); break;
    case 'square': { const g = fx.createLinearGradient(0, -30, 0, 150); g.addColorStop(0, '#ffa463'); g.addColorStop(1, '#ff7424'); fx.fillStyle = g;
      rr(side === 'L' ? -22 : 22, 60, 172 * s, 180 * s * Math.max(.08, sq), 26 * s); break; }
    case 'none': break;
    case 'heart': { const hs = 1.05 * s * (1 + Math.sin(performance.now() / 160) * 0.06); fx.fillStyle = '#ff5a6e'; fx.shadowColor = '#ff5a6e';
      fx.beginPath(); fx.moveTo(0, 44 * hs); fx.bezierCurveTo(-96 * hs, -14 * hs, -54 * hs, -86 * hs, 0, -40 * hs); fx.bezierCurveTo(54 * hs, -86 * hs, 96 * hs, -14 * hs, 0, 44 * hs); fx.fill(); break; }
    case 'up': rr(10, -26, 80 * s, 120 * s * Math.max(.08, sq), 40 * s); break;
    case 'angryL': case 'angryR': { const d = kind === 'angryL' ? 1 : -1;
      rr(0, 16, 84 * s, 96 * s * Math.max(.08, sq), 38 * s);
      fx.lineWidth = 24 * s; fx.beginPath(); fx.moveTo(-52 * s * d, -84 * s); fx.lineTo(48 * s * d, -50 * s); fx.stroke(); break; }
    case 'spiral': { fx.lineWidth = 16 * s; fx.beginPath(); const rot = performance.now() / 260 * (side === 'L' ? 1 : -1);
      for (let i = 0; i < 70; i++) { const a = rot + i * 0.3, r = i * 0.95 * s; fx.lineTo(Math.cos(a) * r, Math.sin(a) * r); } fx.stroke(); break; }
    case 'star': { fx.beginPath(); for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, r = (i % 2 ? 30 : 74) * s; fx.lineTo(Math.cos(a) * r, Math.sin(a) * r); } fx.closePath(); fx.fill(); break; }
    case 'worryL': case 'worryR': { const d = kind === 'worryL' ? 1 : -1;
      rr(0, 14, 84 * s, 120 * s * Math.max(.08, sq), 42 * s);
      fx.lineWidth = 22 * s; fx.beginPath(); fx.moveTo(-50 * s * d, -96 * s); fx.lineTo(44 * s * d, -122 * s); fx.stroke(); break; }
    case 'sadL': case 'sadR': { const d = kind === 'sadL' ? 1 : -1;
      fx.beginPath(); fx.ellipse(0, 18, 46 * s, 62 * s * Math.max(.08, sq), 0, 0, 7); fx.fill();
      fx.lineWidth = 20 * s; fx.beginPath(); fx.moveTo(-46 * s * d, -60 * s); fx.lineTo(46 * s * d, -84 * s); fx.stroke();
      if (side === 'L') { fx.fillStyle = '#7fc8ff'; fx.beginPath(); fx.ellipse(-20, 106 * s, 12 * s, 18 * s, 0, 0, 7); fx.fill(); } break; }
  }
  fx.restore();
}
function mouth(kind, t, lx, ly) {
  fx.save(); fx.translate(512 + lx * 18, 690 + ly * 14);
  fx.strokeStyle = C.eye; fx.fillStyle = C.eye; fx.lineWidth = 30; fx.lineCap = 'round'; fx.lineJoin = 'round';
  switch (kind) {
    case 'none': break;
    case 'smile': fx.beginPath(); fx.arc(0, -40, 74, Math.PI * .22, Math.PI * .78); fx.stroke(); break;
    case 'grin': fx.beginPath(); fx.moveTo(-96, -20); fx.quadraticCurveTo(0, 96, 96, -20); fx.closePath(); fx.fill(); break;
    case 'open': { const o = 1 + Math.sin(t * 9) * .12; fx.beginPath(); fx.ellipse(0, 10, 78, 58 * o, 0, 0, 7); fx.fill();
      fx.fillStyle = C.tongue; fx.beginPath(); fx.ellipse(0, 40 * o, 44, 22, 0, 0, 7); fx.fill(); break; }
    case 'tongue': fx.beginPath(); fx.moveTo(-90, -24); fx.quadraticCurveTo(0, 50, 90, -24); fx.stroke();
      fx.fillStyle = C.tongue; fx.beginPath(); fx.ellipse(26, 28, 34, 40, 0.2, 0, 7); fx.fill(); break;
    case 'o': fx.beginPath(); fx.ellipse(0, 6, 34, 44, 0, 0, 7); fx.fill(); break;
    case 'frown': fx.beginPath(); fx.arc(0, 70, 70, Math.PI * 1.22, Math.PI * 1.78); fx.stroke(); break;
    case 'wobble': fx.beginPath(); for (let i = 0; i <= 24; i++) { const x = -78 + i * 6.5; fx.lineTo(x, Math.sin(i * .8 + t * 6) * 10); } fx.stroke(); break;
    case 'small': fx.beginPath(); fx.arc(0, -10, 30, Math.PI * .2, Math.PI * .8); fx.stroke(); break;
    case 'smirk': fx.beginPath(); fx.moveTo(-70, 10); fx.quadraticCurveTo(10, 40, 80, -20); fx.stroke(); break;
    case 'side': fx.beginPath(); fx.moveTo(10, 0); fx.lineTo(80, -6); fx.stroke(); break;
    case 'flat': fx.beginPath(); fx.moveTo(-50, 0); fx.lineTo(50, 0); fx.stroke(); break;
  }
  fx.restore();
}
function drawFace(t) {
  const e = EXPR[mix < 0.5 ? cur : target];
  const k = mix < 0.5 ? 1 - mix * 2 : (mix - 0.5) * 2; // biên độ chuyển cảnh
  fx.clearRect(0, 0, fc.width, fc.height);
  // nền màn hình
  const g = fx.createRadialGradient(512, 430, 60, 512, 450, 620);
  g.addColorStop(0, 'rgba(255,122,26,0.10)'); g.addColorStop(1, 'rgba(0,0,0,0)');
  // đường quét màn hình
  const s = 0.92 + 0.08 * k;
  fx.save(); fx.translate(512, 500); fx.scale(1.3, 1.3); fx.translate(-512, -470);
  fx.shadowBlur = 0;
  const lx = look.x, ly = -look.y;
  if (e.special === 'logo') {
    const p = 0.85 + Math.sin(t * 2.2) * 0.06, sz = 430 * p;
    fx.save(); fx.shadowColor = C.ac; fx.shadowBlur = 70; fx.globalAlpha = 0.95;
    if (markImg.complete) { fx.filter = 'brightness(1.2) sepia(1) saturate(6) hue-rotate(-12deg)'; fx.drawImage(markImg, 512 - sz / 2 + lx * 20, 380 - sz / 2 + ly * 16, sz, sz); fx.filter = 'none'; }
    fx.shadowBlur = 24; fx.fillStyle = C.eye; fx.font = '800 140px "Google Sans", "Arial", sans-serif'; fx.textAlign = 'center';
    fx.globalAlpha = 0.9; fx.letterSpacing = '30px'; fx.fillText('LXAM', 512 + 15, 760); fx.restore();
    finishFace(k, t); return;
  }
  if (e.special === 'loading') {
    fx.save(); fx.lineCap = 'round'; fx.lineWidth = 36; fx.strokeStyle = 'rgba(255,255,255,.12)';
    fx.beginPath(); fx.arc(512, 470, 170, 0, 7); fx.stroke();
    fx.strokeStyle = C.ac; fx.shadowColor = C.ac; fx.shadowBlur = 40; const a0 = t * 4;
    fx.beginPath(); fx.arc(512, 470, 170, a0, a0 + Math.PI * (0.6 + 0.5 * Math.sin(t * 2))); fx.stroke();
    fx.shadowBlur = 0; fx.fillStyle = C.eye; fx.font = '500 70px "Google Sans", sans-serif'; fx.textAlign = 'center';
    fx.fillText(Math.floor((t * 23) % 100) + '%', 512, 495); fx.restore();
    finishFace(k, t); return;
  }
  if (e.shake) { fx.translate(Math.sin(t * 40) * 6, 0); }
  eye(e.eyeL, 330, 460, s, lx, ly, /oval|round|focus|worry|sad|up|angry/.test(e.eyeL||'') ? blink : 0, 'L');
  eye(e.eyeR, 694, 460, s, lx, ly, /oval|round|focus|worry|sad|up|angry/.test(e.eyeR||'') ? blink : 0, 'R');
  mouth(e.mouth, t, lx, ly);
  fx.shadowBlur = 0;
  if (e.cheek) { fx.fillStyle = C.cheek; fx.globalAlpha = e.cheek * k;
    fx.beginPath(); fx.ellipse(220 + lx * 20, 560, 58, 26, 0, 0, 7); fx.fill();
    fx.beginPath(); fx.ellipse(804 + lx * 20, 560, 58, 26, 0, 0, 7); fx.fill(); fx.globalAlpha = 1; }
  if (e.shades) { fx.save(); fx.shadowBlur = 0; fx.fillStyle = '#0a0a0c'; fx.strokeStyle = C.eye; fx.lineWidth = 14;
    const yy = 400 + ly * 20, xx = lx * 26;
    fx.beginPath(); fx.roundRect(200 + xx, yy - 70, 250, 130, [20, 20, 70, 70]); fx.fill(); fx.stroke();
    fx.beginPath(); fx.roundRect(574 + xx, yy - 70, 250, 130, [20, 20, 70, 70]); fx.fill(); fx.stroke();
    fx.beginPath(); fx.moveTo(450 + xx, yy - 40); fx.lineTo(574 + xx, yy - 40); fx.stroke();
    fx.fillStyle = 'rgba(255,255,255,.35)'; fx.beginPath(); fx.roundRect(230 + xx, yy - 50, 60, 16, 8); fx.fill(); fx.beginPath(); fx.roundRect(604 + xx, yy - 50, 60, 16, 8); fx.fill(); fx.restore(); }
  if (e.dots) { fx.fillStyle = C.eye; for (let i = 0; i < 3; i++) { fx.globalAlpha = 0.3 + 0.7 * Math.max(0, Math.sin(t * 4 - i)); fx.beginPath(); fx.arc(800 + i * 44, 230 - i * 30, 14 + i * 4, 0, 7); fx.fill(); } fx.globalAlpha = 1; }
  if (e.zzz) { fx.fillStyle = C.ac; fx.font = '700 70px "Google Sans", sans-serif';
    for (let i = 0; i < 3; i++) { const p = (t * .35 + i / 3) % 1; fx.globalAlpha = Math.sin(p * Math.PI);
      fx.fillText('z', 800 + p * 90, 260 - p * 170); } fx.globalAlpha = 1; }
  finishFace(k, t);
}
function finishFace(k, t) {
  fx.restore();
  if (k < 1) { fx.fillStyle = 'rgba(0,0,0,' + (1 - k) * .9 + ')'; fx.fillRect(0, 0, fc.width, fc.height); }
  ledPass(t);
}


/* ---------- trạng thái theo khung chat ---------- */
let poke = 0, back, chatOpen = false;
function setExpr(k, ms) {
  if (k !== target) { cur = target; target = k; mix = 0; }
  poke = 1; clearTimeout(back);
  if (ms) back = setTimeout(() => setExpr(chatOpen ? 'focus' : 'idle'), ms);
}
const chat = () => window.LXChat;
// khi khung chat mở: robot ló ra sát mép trái khung chat, ngang giữa chiều cao khung
let beside = false;
function place() {
  const w = document.querySelector('.lxc'), p = w && w.querySelector('.lxc-panel');
  if (!beside || !p || innerWidth <= 520) { box.classList.remove('beside'); box.style.transform = ''; return; }
  const cs = getComputedStyle(p), pw = parseFloat(cs.width), ph = parseFloat(cs.height);
  const pr = parseFloat(cs.right), pb = parseFloat(cs.bottom);
  const bw = box.offsetWidth, bh = box.offsetHeight;
  const left = innerWidth - pr - pw - bw * 0.84, top = innerHeight - pb - ph / 2 - bh * 0.62;
  const baseL = innerWidth - 8 - bw, baseT = innerHeight - bh;
  box.classList.add('beside'); box.style.transform = 'translate(' + (left - baseL) + 'px,' + (top - baseT) + 'px)';
}
addEventListener('resize', place);
function toggle() { const c = chat(); if (c) c.toggle(); else setExpr('dizzy', 1600); }
box.addEventListener('click', toggle);
box.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); toggle(); } });
addEventListener('lxchat', e => {
  const ty = e.detail && e.detail.type;
  if (ty === 'open') { chatOpen = true; beside = true; place(); box.classList.add('hide-m'); setExpr('happy', 1600); }
  else if (ty === 'close') { chatOpen = false; beside = false; place(); box.classList.remove('hide-m'); setExpr('wink', 1500); }
  else if (ty === 'busy') setExpr('thinking');
  else if (ty === 'reply') setExpr('happy', 2600);
  else if (ty === 'error') setExpr('sad', 2600);
  else if (ty === 'typing') { if (target !== 'thinking') setExpr('focus', 2500); }
  else if (ty === 'login') setExpr('love', 2600);
});

const mouse = { x: 0, y: 0 }; let lastMove = performance.now(), sleeping = false;
addEventListener('pointermove', e => {
  const r = box.getBoundingClientRect(), cx = r.left + r.width / 2, cy = r.top + r.height * 0.35;
  mouse.x = Math.max(-1, Math.min(1, (e.clientX - cx) / (innerWidth * 0.45)));
  mouse.y = Math.max(-1, Math.min(1, -(e.clientY - cy) / (innerHeight * 0.5)));
  lastMove = performance.now();
  if (sleeping) { sleeping = false; setExpr('surprised', 1400); }
}, { passive: true });
addEventListener('scroll', () => { lastMove = performance.now(); if (sleeping) { sleeping = false; setExpr('surprised', 1400); } }, { passive: true });
// thỉnh thoảng làm trò khi khách đang xem trang
setInterval(() => {
  if (chatOpen || document.hidden || target !== 'idle') return;
  if (performance.now() - lastMove > 70000) { sleeping = true; setExpr('sleepy'); return; }
  const pool = ['wink', 'logo', 'love', 'happy'];
  setExpr(pool[(Math.random() * pool.length) | 0], 2400);
}, 21000);

/* ---------- vòng lặp ---------- */
const clock = new THREE.Clock(); const sp = { yaw: 0, pitch: 0, vy: 0, vp: 0 };
let blinkVal = 0, frame = 0, mfr = 0, ready = false;
function tick() {
  requestAnimationFrame(tick);
  if (document.hidden || !ready) return;
  if (innerWidth <= 520 && chatOpen) return;                      // điện thoại: chat mở toàn màn hình thì robot nghỉ, nhường máy cho khung chat
  if (MOBILE && (mfr++ & 1)) return;                    // điện thoại: vẽ 30 hình/giây cho nhẹ máy
  const t = clock.getElapsedTime(), now = performance.now();
  mix = Math.min(1, mix + 0.08);
  if (now > nextBlink) { blink = 1; nextBlink = now + 2200 + Math.random() * 3200; }
  blink = Math.max(0, blink - 0.12); blinkVal = blink > 0 ? Math.sin(blink * Math.PI) : 0;
  const idle = now - lastMove > 3500;
  const tx = idle ? Math.sin(t * .45) * .4 : mouse.x, tyy = idle ? Math.sin(t * .31) * .15 : mouse.y;
  look.x += (tx - look.x) * .08; look.y += (tyy - look.y) * .08;
  const e = EXPR[target];
  const yaw = look.x * 0.7 + (beside ? 0.22 : 0), pitch = -look.y * 0.3 + (e.droop ? 0.2 : 0);
  sp.vy += (yaw - sp.yaw) * 0.09; sp.vy *= 0.78; sp.yaw += sp.vy;
  sp.vp += (pitch - sp.pitch) * 0.09; sp.vp *= 0.78; sp.pitch += sp.vp;
  headPivot.rotation.y = sp.yaw; headPivot.rotation.x = sp.pitch; body.rotation.y = sp.yaw * 0.25;
  head.rotation.z += ((e.tilt || 0) + Math.sin(t * 1.3) * 0.012 - head.rotation.z) * 0.08;
  poke *= 0.94;
  const m = REDUCED ? 0 : 1;
  const hop = (Math.abs(Math.sin(t * (2 + e.bounce))) * 0.03 * e.bounce + poke * 0.05 * Math.sin(t * 22)) * m;
  headPivot.position.y = HP0.y + (hop + (e.droop ? -0.03 : 0)) / S;
  robot.position.y = 0.14 + (Math.sin(t * 1.7) * 0.035 + poke * 0.08 * Math.abs(Math.sin(t * 9))) * m;
  head.position.x = e.shake ? Math.sin(t * 40) * 0.009 * m : 0;
  if ((frame++ & 1) === 0) { const b = blink; blink = blinkVal; drawFace(t); blink = b; }
  renderer.render(scene, camera);
}

new GLTFLoader().setMeshoptDecoder(MeshoptDecoder).load(HERE + 'mascot.glb?v=1', g => {
  const root = g.scene; root.scale.setScalar(S); robot.add(root);
  root.traverse(o => {
    if (!o.isMesh) return;
    const n = (o.material && o.material.name || '').replace(/\.\d+$/, '');
    if (MATS[n]) o.material = MATS[n];
    if (n === 'LED') o.renderOrder = 1; if (n === 'Glass') o.renderOrder = 2;
  });
  const hp = root.getObjectByName('HeadPivot');
  [...hp.children].forEach(k => head.add(k)); hp.add(head); headPivot = hp; HP0.y = hp.position.y;
  body = root.getObjectByName('BodyGroup') || body;
  ready = true;
  const w = document.querySelector('.lxc'); if (w) w.classList.add('lxc-has-mascot');
  requestAnimationFrame(() => box.classList.add('on'));
  setExpr('surprised', 1500);
}, undefined, () => box.remove());
requestAnimationFrame(tick);
