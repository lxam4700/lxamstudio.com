/* Banner LXAM Studio cuoi trang.
   Nen: chi lay tu cac du an video (Porsche GT3, JHM, VPLAS), ve lai den trang theo 13 kieu, vet quet chay ngang la thay kieu,
   thinh thoang giat glitch, phu lop cam. Logo duc lo, ben trong hien video dang am ban den trang.
   Video nguon (lx-band.mp4) chi de lay mau, khong hien ra. Chi chay khi banner nam trong man hinh. */
(function () {
  var bands = document.querySelectorAll('.bandw');
  if (!bands.length) return;
  var calm = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var save = navigator.connection && navigator.connection.saveData;
  var SRC = 'assets/lx-band.mp4?v=3';

  var css =
    '.bandw{position:relative;overflow:hidden;isolation:isolate;background:#050505 !important;}' +
    '.bandw > img{position:relative;z-index:3;transition:opacity .4s;}' +
    '.bandw.neg > img{opacity:0;}' +
    '.bx-c{position:absolute;inset:0;width:100%;height:100%;display:block;pointer-events:none;}' +
    '.bx-a{z-index:0;}' +
    '.bx-t{position:absolute;inset:0;z-index:1;pointer-events:none;mix-blend-mode:multiply;background:linear-gradient(90deg,#ff8a24 0%,#f0520f 45%,#c8360c 72%,#6d1a04 100%);}' +
    '.bx-g{position:absolute;inset:0;z-index:1;pointer-events:none;mix-blend-mode:screen;background:linear-gradient(90deg,#ff7a1a 0%,#e5400c 55%,#6d1a04 100%);opacity:.62;}' +
    '.bx-b{z-index:2;}' +
    '.bx-n{z-index:4;opacity:0;transition:opacity .5s;}' +
    '.bandw.neg .bx-n{opacity:1;}' +
    '.bx-l{position:absolute;inset:0;z-index:2;pointer-events:none;opacity:.45;background:repeating-linear-gradient(180deg,rgba(0,0,0,0) 0,rgba(0,0,0,0) 2px,rgba(0,0,0,.3) 3px);}' +
    '.bx-h{position:absolute;inset:0;z-index:5;pointer-events:none;font:500 10px/1 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.16em;color:rgba(255,255,255,.75);}' +
    '.bx-h i{position:absolute;width:14px;height:14px;border:solid rgba(255,255,255,.7);}' +
    '.bx-h .k1{left:14px;top:12px;border-width:1px 0 0 1px;}.bx-h .k2{right:14px;top:12px;border-width:1px 1px 0 0;}' +
    '.bx-h .k3{left:14px;bottom:12px;border-width:0 0 1px 1px;}.bx-h .k4{right:14px;bottom:12px;border-width:0 1px 1px 0;}' +
    '.bx-h span{position:absolute;white-space:nowrap;}' +
    '.bx-h .s1{left:36px;top:15px;}.bx-h .s2{right:36px;top:15px;}.bx-h .s3{left:36px;bottom:14px;opacity:.7;}.bx-h .s4{right:36px;bottom:14px;}' +
    '@media (max-width:700px){.bx-h .s3{display:none;}.bx-h{font-size:9px;}}';
  var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);

  var v = document.createElement('video');
  v.muted = true; v.loop = true; v.playsInline = true; v.setAttribute('playsinline', ''); v.preload = 'none';
  v.setAttribute('aria-hidden', 'true');
  v.style.cssText = 'position:absolute;width:1px;height:1px;opacity:0;pointer-events:none;left:-9999px;';
  document.body.appendChild(v);

  var MODES = ['CODE OVERLAY', 'MOTION TRACKING'], MID = [10, 11];
  var RAMP = ' .\'`,:;-~=+*ixcoaO#%&@', NR = RAMP.length - 1;
  var KANA = 'ｱｲｳｴｵｶｷｸｹｺｻｼｽｾｿﾀﾁﾂﾃﾄ0123456789LXAM';
  var SCR = '!<>-_\\/[]{}=+*^?#@$%&';
  var WORD = 'LXAMSTUDIO';
  var EDGE = '|\\-/';
  // moc thoi gian cua video banner: moi doan la mot du an that
  var PROJ = [
    [0, 'MERCEDES G63', 'g63'], [5, 'PORSCHE GT3 MARTINI', 'gt3'], [10.5, 'AXE EXHIBITION', 'axe'],
    [13.7, 'JHM MASONRY', 'jhm'], [17.7, 'VICKINI 39717', 'vck'], [22.7, 'PORSCHE GT3 MARTINI', 'gt3'],
    [27.7, 'VIETNAM DEFENCE', 'vnd'], [32.7, 'MERCEDES G63', 'g63'], [37.7, 'VPLAS', 'vpl'],
    [40.7, 'PORSCHE GT3RS', 'gt3rs'], [46.7, 'JHM MASONRY', 'jhm'], [51.7, 'PORSCHE GT3RS', 'gt3rs'], [54.7, 'PORSCHE GT3 MARTINI', 'gt3']
  ];
  var SCRIPT = {
    g63: ['import bpy', 'scn = bpy.context.scene', 'car = bpy.data.objects["G63_body"]', 'car.data.materials[0] = paint_obsidian', 'rig = car.constraints["Follow Path"]', 'rig.offset_factor = frame / 240', 'scn.render.engine = "CYCLES"', 'scn.cycles.samples = 512'],
    gt3: ['import bpy', 'gt3 = bpy.data.objects["GT3_Martini"]', 'livery = gt3.material_slots["livery"]', 'livery.material = load("martini_26")', 'wheel_rot = speed / (2 * pi * 0.34)', 'cam = scn.objects["CAM_tracking"]', 'cam.data.lens = 85', 'scn.frame_end = 3360'],
    axe: ['import bpy', 'booth = bpy.data.collections["AXE_booth"]', 'logo = booth.objects["axe_logo"]', 'logo.material.emission_strength = 12', 'light = scn.objects["area_key"]', 'light.data.energy = 4000', 'scn.view_settings.look = "High Contrast"', 'render_still("axe_booth_v03")'],
    jhm: ['import bpy', 'part = bpy.data.objects["masonry_hanger"]', 'mod = part.modifiers.new("Bevel", "BEVEL")', 'mod.width = 0.0008', 'mat = load("galvanized_steel")', 'glass = scn.objects["cube_glass"]', 'glass.material.ior = 1.52', 'scn.render.film_transparent = True'],
    vck: ['import bpy', 'stage = bpy.data.collections["VCK_39717"]', 'for led in stage.objects:', '    led.material.emission_strength = 30', 'gn = stage.modifiers["GN_light_rows"]', 'gn["Input_2"] = 64', 'scn.eevee.use_bloom = True', 'scn.frame_end = 720'],
    vnd: ['import bpy', 'truck = bpy.data.objects["launcher_truck"]', 'pods = truck.children["rocket_pods"]', 'pods.rotation_euler.x = radians(38)', 'smoke = scn.objects["smoke_domain"]', 'smoke.modifiers["Fluid"].domain_settings', '    .resolution_max = 256', 'bake_cache("vnd_smoke")'],
    vpl: ['import bpy', 'prod = bpy.data.collections["VPLAS_pipe"]', 'for i, p in enumerate(prod.objects):', '    p.location.z = i * explode * 0.12', 'mat = load("pvc_satin_white")', 'scn.cycles.samples = 384', 'scn.render.resolution_x = 1920', 'render_anim("vplas_explode")'],
    gt3rs: ['import bpy', 'rs = bpy.data.objects["GT3RS_white"]', 'rs.data.materials["paint"].roughness = 0.18', 'track = load_hdri("pit_lane_overcast")', 'cam = scn.objects["CAM_low_front"]', 'cam.data.dof.focus_object = rs', 'cam.data.dof.aperture_fstop = 2.8', 'scn.render.fps = 24']
  };
  function projAt(tt) { var k = 0; for (var i = 0; i < PROJ.length; i++) if (tt >= PROJ[i][0]) k = i; var st = PROJ[k][0], en = k + 1 < PROJ.length ? PROJ[k + 1][0] : 59.7; return { name: PROJ[k][1], key: PROJ[k][2], p: Math.max(0, Math.min(1, (tt - st) / (en - st))), st: st }; }
  var FONT = 'ui-monospace,SFMono-Regular,Menlo,Consolas,"Liberation Mono",monospace';
  var S = document.createElement('canvas'), ctxS = S.getContext('2d', { willReadFrequently: true });
  var logo = new Image(); logo.src = 'assets/lxam-studio-wordmark.webp';
  var list = [];
  function rnd(s) { var x = Math.sin(s * 12.9898) * 43758.5453; return x - Math.floor(x); }

  function mk(band) {
    var o = { band: band, on: false, img: band.querySelector('img'), mx: -1, my: -1 };
    o.A = document.createElement('canvas'); o.A.className = 'bx-c bx-a';
    var G = document.createElement('div'); G.className = 'bx-g';
    var T = document.createElement('div'); T.className = 'bx-t';
    o.B = document.createElement('canvas'); o.B.className = 'bx-c bx-b';
    o.N = document.createElement('canvas'); o.N.className = 'bx-c bx-n'; o.N.setAttribute('aria-hidden', 'true');
    var L = document.createElement('div'); L.className = 'bx-l';
    var H = document.createElement('div'); H.className = 'bx-h'; H.setAttribute('aria-hidden', 'true');
    H.innerHTML = '<i class="k1"></i><i class="k2"></i><i class="k3"></i><i class="k4"></i>' +
      '<span class="s1">SHOWREEL</span><span class="s2">CODE OVERLAY</span>' +
      '<span class="s3">LXAM.STUDIO / VN</span><span class="s4">MERCEDES G63</span>';
    [o.A, G, T, o.B, L, o.N, H].forEach(function (el) { band.appendChild(el); });
    o.sc = H.querySelector('.s4'); o.tc = H.querySelector('.s1'); o.md = H.querySelector('.s2');
    o.ctxA = o.A.getContext('2d'); o.ctxB = o.B.getContext('2d'); o.ctxN = o.N.getContext('2d');
    band.addEventListener('pointermove', function (e) { var r = band.getBoundingClientRect(); o.mx = e.clientX - r.left; o.my = e.clientY - r.top; o.mt = performance.now(); });
    band.addEventListener('pointerleave', function () { o.mx = -1; });
    size(o); return o;
  }
  // atlas: moi ky tu ve san mot lan, khi ve chi viec chep o
  function atlas(o, chars, weight) {
    var gw = Math.ceil(o.cw * o.dpr), gh = Math.ceil(o.ch * o.dpr), cv = document.createElement('canvas');
    cv.width = gw * chars.length; cv.height = gh;
    var c = cv.getContext('2d'); c.font = (weight || '400') + ' ' + Math.round(o.ch * 0.92 * o.dpr) + 'px ' + FONT;
    c.textBaseline = 'middle'; c.textAlign = 'center'; c.fillStyle = '#fff';
    for (var i = 0; i < chars.length; i++) c.fillText(chars[i], (i + 0.5) * gw, gh / 2 + o.dpr * 0.5);
    return { cv: cv, gw: gw, gh: gh, n: chars.length };
  }
  function size(o) {
    var r = o.band.getBoundingClientRect();
    o.W = Math.max(1, Math.round(r.width)); o.H = Math.max(1, Math.round(r.height));
    o.dpr = Math.min(window.devicePixelRatio || 1, 2);
    var small = o.W < 700; o.cw = small ? 5 : 7; o.ch = small ? 8 : 11;
    o.cols = Math.ceil(o.W / o.cw); o.rows = Math.ceil(o.H / o.ch);
    [o.A, o.B, o.N].forEach(function (c) { c.width = Math.round(o.W * o.dpr); c.height = Math.round(o.H * o.dpr); });
    o.lum = new Float32Array(o.cols * o.rows); o.off = new Int16Array(o.rows);
    o.aR = atlas(o, RAMP); o.aK = atlas(o, KANA); o.aS = atlas(o, SCR); o.aW = atlas(o, WORD, '700'); o.aE = atlas(o, EDGE);
    if (o.img) { var ir = o.img.getBoundingClientRect(); o.lr = { x: ir.left - r.left, y: ir.top - r.top, w: ir.width, h: ir.height }; }
  }
  function cover(sw0, sh0, w, h) {
    var ar = sw0 / sh0, gar = w / h, sx = 0, sy = 0, sw = sw0, sh = sh0;
    if (ar > gar) { sw = sh0 * gar; sx = (sw0 - sw) / 2; } else { sh = sw0 / gar; sy = (sh0 - sh) / 2; }
    return [sx, sy, sw, sh];
  }
  function sample(o, src, sw0, sh0) {
    S.width = o.cols; S.height = o.rows;
    var c = cover(sw0, sh0, o.cols * o.cw, o.rows * o.ch);
    ctxS.drawImage(src, c[0], c[1], c[2], c[3], 0, 0, o.cols, o.rows);
    var d = ctxS.getImageData(0, 0, o.cols, o.rows).data, lum = o.lum;
    for (var i = 0, j = 0; j < lum.length; i += 4, j++) {
      var l = (d[i] * 0.299 + d[i + 1] * 0.587 + d[i + 2] * 0.114) / 255;
      l = (l - 0.04) * 1.7; lum[j] = l < 0.05 ? 0.05 : l > 1 ? 1 : Math.pow(l, 0.72);
    }
  }
  function negative(o, src, sw0, sh0) {
    var N = o.ctxN, lr = o.lr; if (!lr || !logo.complete || !logo.naturalWidth) return;
    var d = o.dpr, c = cover(sw0, sh0, o.W, o.H);
    N.globalCompositeOperation = 'source-over'; N.clearRect(0, 0, o.N.width, o.N.height);
    N.drawImage(src, c[0], c[1], c[2], c[3], 0, 0, o.N.width, o.N.height);
    N.globalCompositeOperation = 'difference'; N.fillStyle = '#fff'; N.fillRect(0, 0, o.N.width, o.N.height);
    N.globalCompositeOperation = 'destination-in';
    N.drawImage(logo, lr.x * d, lr.y * d, lr.w * d, lr.h * d);
    N.globalCompositeOperation = 'source-over';
    if (!o.negOn) { o.negOn = true; o.band.classList.add('neg'); }
  }

  /* ===== 13 kieu ve. Moi kieu ve dai cot [x0,x1) cua luoi o. lp: tien do cua kieu (0..1), t: giay ===== */
  function Lx(o, x, y) { var xx = x + o.off[y]; if (xx < 0) xx = 0; else if (xx >= o.cols) xx = o.cols - 1; return o.lum[y * o.cols + xx]; }
  function put(o, ctx, at, i, x, y, a, sc) {
    if (a <= 0.02) return; ctx.globalAlpha = a > 1 ? 1 : a;
    var px = x * o.cw * o.dpr, py = y * o.ch * o.dpr;
    if (sc && sc !== 1) { var w = at.gw * sc, h = at.gh * sc; ctx.drawImage(at.cv, i * at.gw, 0, at.gw, at.gh, px + (at.gw - w) / 2, py + (at.gh - h) / 2, w, h); }
    else ctx.drawImage(at.cv, i * at.gw, 0, at.gw, at.gh, px, py, at.gw, at.gh);
  }
  function ramp(o, ctx, x, y, l, b) { var g = Math.round(Math.min(1, l * b) * NR); if (g) put(o, ctx, o.aR, g, x, y, (0.3 + 0.7 * l) * b); }
  function photo(o, ctx, x0, x1, src, bright) {
    // nen anh xam cho cac kieu ve kieu HUD
    var d = o.dpr, c = cover(src.videoWidth || src.naturalWidth, src.videoHeight || src.naturalHeight, o.W, o.H);
    ctx.save(); ctx.beginPath(); ctx.rect(x0 * o.cw * d, 0, (x1 - x0) * o.cw * d, o.H * d); ctx.clip();
    ctx.globalAlpha = 1; ctx.drawImage(src, c[0], c[1], c[2], c[3], 0, 0, o.W * d, o.H * d);
    ctx.globalAlpha = 1 - bright; ctx.fillStyle = '#000'; ctx.fillRect(0, 0, o.W * d, o.H * d); ctx.globalAlpha = 1;
    return function () { ctx.restore(); };
  }
  function peaks(o, bs, thr, max) {
    var out = [], cols = o.cols, rows = o.rows;
    for (var y = bs; y < rows - bs; y += bs) for (var x = bs; x < cols - bs; x += bs) {
      var l = o.lum[y * cols + x], ok = l > thr;
      for (var b = -bs; ok && b <= bs; b += bs) for (var a = -bs; ok && a <= bs; a += bs) if ((a || b) && o.lum[(y + b) * cols + x + a] >= l) ok = false;
      if (ok) out.push([x, y, l]);
    }
    out.sort(function (p, q) { return q[2] - p[2]; }); return out.slice(0, max);
  }
  // vung trong duoi chu L-X cua logo: noi chu code doc duoc, khong bi logo che
  function zone(o) {
    var lr = o.lr, d = o.dpr;
    var sm = o.W < 700, lh = sm ? 10 : 17, x = sm ? 10 : 26;
    if (!lr) return { x: x * d, y: (o.H - 3 * lh - 20) * d, w: (o.W - 2 * x) * d, n: 3 };
    var y0 = Math.max(lr.y + lr.h * 0.7, sm ? 16 : 30), y1 = o.H - (sm ? 14 : 30);
    return { x: x * d, y: y0 * d, w: Math.max(sm ? 120 : 200, lr.x + lr.w * 0.49 - x) * d, n: Math.max(2, Math.floor((y1 - y0) / lh)) };
  }
  var TID = 0;
  function track(o, P) {
    // ghep diem moi voi diem cu gan nhat, lam muot, diem mat dau thi mo dan roi bo
    var T = o.trk || (o.trk = []), used = [];
    T.forEach(function (k) {
      var best = -1, bd = 9e9;
      P.forEach(function (p, i) { if (used[i]) return; var dd = (p[0] - k.tx) * (p[0] - k.tx) + (p[1] - k.ty) * (p[1] - k.ty); if (dd < bd) { bd = dd; best = i; } });
      if (best >= 0 && bd < 64) { used[best] = 1; k.tx = P[best][0]; k.ty = P[best][1]; k.miss = 0; k.life = Math.min(1, k.life + 0.2); } else { k.miss++; k.life -= 0.12; }
      k.h.push([k.x, k.y]); if (k.h.length > 10) k.h.shift();
      k.x += (k.tx - k.x) * 0.35; k.y += (k.ty - k.y) * 0.35; k.age++;
    });
    for (var i = T.length - 1; i >= 0; i--) if (T[i].life <= 0) T.splice(i, 1);
    P.forEach(function (p, i) { if (!used[i] && T.length < 12) T.push({ id: ++TID, x: p[0], y: p[1], tx: p[0], ty: p[1], age: 0, miss: 0, life: 0.4, h: [] }); });
    return T;
  }
  function render(o, ctx, mode, x0, x1, b, lp, t, src) {
    x0 = Math.max(0, Math.floor(x0)); x1 = Math.min(o.cols, Math.ceil(x1)); if (x1 <= x0) return;
    var rows = o.rows, cols = o.cols, x, y, l, i, d = o.dpr;
    switch (mode) {
      case 0: for (x = x0; x < x1; x++) for (y = 0; y < rows; y++) ramp(o, ctx, x, y, Lx(o, x, y), b); break;
      case 1: // mua ky tu roi, hinh chi hien noi vet roi di qua
        for (x = x0; x < x1; x++) {
          var len = 8 + rnd(x * 7.7) * 22, sp = 6 + rnd(x * 3.3) * 14, head = (rnd(x * 3.1) * rows * 1.4 + t * sp) % (rows + len);
          for (y = 0; y < rows; y++) { var dd = head - y; if (dd < 0 || dd > len) continue; l = Lx(o, x, y);
            put(o, ctx, o.aK, Math.floor(rnd(x * 13 + y * 7 + Math.floor(t * 8 + x)) * KANA.length), x, y, dd < 1 ? 1 : (0.15 + l) * (1 - dd / len) * 1.3 * b); }
        } break;
      case 2: // giai ma: ky tu lon xon khoa dan thanh hinh tu trai sang phai
        for (y = 0; y < rows; y++) { var ed = cols * (lp * 1.15 - 0.1) + 6 * Math.sin(y * 0.7 + t * 3);
          for (x = x0; x < x1; x++) { l = Lx(o, x, y);
            if (x < ed) ramp(o, ctx, x, y, l, b);
            else if (x < ed + 60) put(o, ctx, o.aS, Math.floor(rnd(x * 1.3 + y * 9.1 + Math.floor(t * 14)) * SCR.length), x, y, (1 - (x - ed) / 60) * 0.9 * (0.4 + 0.6 * l) * b);
            else if (rnd(x + y * 31 + Math.floor(t * 6)) < 0.05) put(o, ctx, o.aS, Math.floor(rnd(x * 5 + y) * SCR.length), x, y, 0.25);
          } } break;
      case 3: // go may: tung hang hien ra, con tro nhap nhay
        var tot = rows * cols, upto = Math.floor(tot * Math.min(1, lp * 1.25)), ry = Math.floor(upto / cols), rx = upto % cols;
        for (y = 0; y <= Math.min(ry, rows - 1); y++) for (x = x0; x < x1; x++) { if (y === ry && x >= rx) break; ramp(o, ctx, x, y, Lx(o, x, y), b); }
        if (ry < rows && rx >= x0 && rx < x1 && Math.floor(t * 3) % 2) { ctx.globalAlpha = 1; ctx.fillStyle = '#fff'; ctx.fillRect(rx * o.cw * d + d, ry * o.ch * d + d, (o.cw - 1) * d, (o.ch - 2) * d); }
        break;
      case 4: // chi ve duong vien theo huong canh
        for (y = 1; y < rows - 1; y++) for (x = Math.max(1, x0); x < Math.min(cols - 1, x1); x++) {
          var p = function (a, c) { return Lx(o, x + a, y + c); };
          var gx = -p(-1, -1) - 2 * p(-1, 0) - p(-1, 1) + p(1, -1) + 2 * p(1, 0) + p(1, 1), gy = -p(-1, -1) - 2 * p(0, -1) - p(1, -1) + p(-1, 1) + 2 * p(0, 1) + p(1, 1), m = Math.sqrt(gx * gx + gy * gy);
          if (m > 0.5) { var an = (Math.atan2(gy, gx) * 57.3 + 180) % 180; put(o, ctx, o.aE, an < 22.5 || an >= 157.5 ? 0 : an < 67.5 ? 1 : an < 112.5 ? 2 : 3, x, y, (0.35 + m * 0.5) * b); }
          else if ((x + y) % 6 === 0) put(o, ctx, o.aR, 1, x, y, 0.18);
        } break;
      case 5: // ky tu to nho theo do sang, cho cam giac chieu sau
        for (x = x0; x < x1; x++) for (y = 0; y < rows; y++) { l = Lx(o, x, y); if (l < 0.09) continue; put(o, ctx, o.aR, Math.round(l * NR), x, y, (0.25 + 0.75 * l * l) * b, 0.55 + l * 1.25); } break;
      case 6: // tan chay: tung cot nho giot xuong roi bat lai
        var melt = Math.sin(Math.min(1, lp) * Math.PI);
        for (x = x0; x < x1; x++) { var dr = Math.floor(rnd(x * 4.7) * rnd(x * 0.31) * 16 * melt);
          for (y = 0; y < rows; y++) { var sy = y - dr; if (sy < 0) { l = Lx(o, x, 0) * 0.6 * (1 + sy / (dr || 1)); if (l > 0.08) put(o, ctx, o.aR, 6, x, y, l); continue; } ramp(o, ctx, x, y, Lx(o, x, sy), b); } } break;
      case 7: // gon song quanh con tro, khong co chuot thi tu xoay
        var cx = o.mx >= 0 ? o.mx : o.W * (0.5 + 0.3 * Math.cos(t * 0.6)), cy = o.mx >= 0 ? o.my : o.H * (0.5 + 0.25 * Math.sin(t * 0.9));
        for (y = 0; y < rows; y++) for (x = x0; x < x1; x++) {
          var px = x * o.cw, py = y * o.ch, ds = Math.sqrt((px - cx) * (px - cx) + (py - cy) * (py - cy) * 1.9), w = Math.sin(ds / 26 - t * 5) * Math.exp(-ds / 480);
          var sx = x + Math.round(w * 3); sx = sx < 0 ? 0 : sx >= cols ? cols - 1 : sx; l = Math.min(1, o.lum[y * cols + sx] + Math.max(0, w) * 0.45); ramp(o, ctx, x, y, l, b);
        } break;
      case 8: var k = 0; for (y = 0; y < rows; y++) for (x = x0; x < x1; x++) { l = Lx(o, x, y); if (l < 0.1) continue; put(o, ctx, o.aW, (x + y * 3 + Math.floor(t * 2)) % WORD.length, x, y, (0.2 + 0.8 * l) * b); } break;
      case 9: // mat tin hieu roi khoa lai net
        var lost = lp < 0.7 ? 1 - lp / 0.7 * 0.4 : Math.max(0, (0.85 - lp) / 0.15) * 0.6, fr = Math.floor(t * 12);
        for (y = 0; y < rows; y++) { var sh = rnd(Math.floor(y / 3) * 1.7 + fr) < 0.35 * lost ? Math.round((rnd(y * 0.9 + fr) - 0.5) * 120 * lost) : 0;
          for (x = x0; x < x1; x++) {
            if (rnd(x * 91 + y * 17 + fr) < 0.06 * lost) { put(o, ctx, o.aS, Math.floor(rnd(x + y + fr) * SCR.length), x, y, 0.8); continue; }
            var bx = Math.floor(x / 6), by = Math.floor(y / 2);
            if (rnd(bx * 3.3 + by * 7.1 + fr) < 0.22 * lost) { l = Math.round(o.lum[Math.min(rows - 1, by * 2) * cols + Math.min(cols - 1, bx * 6)] * 3) / 3; }
            else { var xx = x + sh; xx = xx < 0 ? 0 : xx >= cols ? cols - 1 : xx; l = o.lum[y * cols + xx]; }
            ramp(o, ctx, x, y, l, b);
          } } break;
      case 10: { // script Blender cua du an dang chieu, go dan theo tien do doan phim + log render
        var done = photo(o, ctx, x0, x1, src, 0.6); done();
        var O = o.ctxB, tt = src.currentTime || 0, pj = projAt(tt), lines = SCRIPT[pj.key], Z = zone(o);
        var fz = o.W < 700 ? 7 : 12, lh = (o.W < 700 ? 10 : 17) * d; O.font = Math.round(fz * d) + 'px ' + FONT; O.textBaseline = 'top'; O.fillStyle = '#fff';
        var total = lines.join('').length, chars = o.still ? total : Math.floor(Math.min(1, pj.p * 1.25) * total), used = 0, cur2 = 0, vis2 = 0;
        for (var q = 0; q < lines.length; q++) { var v2 = Math.max(0, Math.min(lines[q].length, chars - used)); used += lines[q].length; cur2 = q; vis2 = v2; if (v2 < lines[q].length) break; }
        var first = Math.max(0, cur2 - Z.n + 1);
        for (q = first; q <= cur2; q++) {
          var ln = q < cur2 ? lines[q] : lines[q].slice(0, vis2), yq = Z.y + (q - first) * lh;
          O.globalAlpha = 0.5; O.fillText(('0' + (q + 1)).slice(-2), Z.x, yq);
          O.globalAlpha = q === cur2 ? 1 : 0.82; O.fillText(ln, Z.x + fz * 2 * d, yq);
          if (q === cur2 && !o.still && Math.floor(t * 2.5) % 2) O.fillRect(Z.x + fz * 2 * d + O.measureText(ln).width + 2 * d, yq, Math.round(fz * 0.6 * d), Math.round(fz * d));
        }
        if (o.W >= 700) { // log render, so khung lay tu thoi gian video
          var fr = Math.floor((tt - pj.st) * 24), smp = Math.min(512, 32 + fr * 4), rx2 = Z.x + Math.min(Z.w * 0.56, 330 * d), bw = Math.min(220 * d, Z.x + Z.w - rx2 - 10 * d);
          var log = [pj.name, 'Cycles / OptiX  ' + (o.W > 1200 ? '3840x1200' : '1920x600'), 'Fra:' + ('000' + fr).slice(-4) + '  Sample ' + smp + '/512'];
          log.forEach(function (ln2, k) { O.globalAlpha = k ? 0.78 : 1; O.fillText(ln2, rx2, Z.y + k * lh); });
          var yb = Z.y + 3 * lh + 3 * d; O.globalAlpha = 0.3; O.fillRect(rx2, yb, bw, 2 * d); O.globalAlpha = 1; O.fillRect(rx2, yb, bw * smp / 512, 2 * d);
        }
        O.globalAlpha = 1; break; }
      case 11: { // bam diem that: diem giu danh tinh qua tung khung, di muot theo chuyen dong
        var done2 = photo(o, ctx, x0, x1, src, 0.55); done2(); var O = o.ctxB, TR = track(o, peaks(o, 3, 0.42, o.W < 700 ? 6 : 16)), sm = o.W < 700, bs2 = sm ? 6 : 11;
        var pts = TR.filter(function (k) { return k.age > 3; }).sort(function (m, n) { return m.x - n.x; });
        function PX(k) { return (k.x + 0.5) * o.cw * d; } function PY(k) { return (k.y + 0.5) * o.ch * d; }
        O.lineWidth = d; O.setLineDash([4 * d, 4 * d]); O.strokeStyle = 'rgba(255,255,255,.5)'; O.globalAlpha = 1; O.beginPath();
        pts.forEach(function (k, j) { if (!j) O.moveTo(PX(k), PY(k)); else O.lineTo(PX(k), PY(k)); });
        O.stroke(); O.setLineDash([]);
        O.font = '500 ' + Math.round((sm ? 7 : 11) * d) + 'px ' + FONT; O.textBaseline = 'alphabetic';
        pts.forEach(function (k) {
          var X = PX(k), Y = PY(k), a2 = Math.min(1, (k.age - 3) / 8) * k.life; O.globalAlpha = a2;
          O.strokeStyle = 'rgba(255,255,255,.35)'; O.beginPath(); O.moveTo(X, Y); for (var h = k.h.length - 1; h >= 0; h--) O.lineTo((k.h[h][0] + 0.5) * o.cw * d, (k.h[h][1] + 0.5) * o.ch * d); O.stroke();
          O.fillStyle = '#3dff8a'; O.fillRect(X - bs2 * 0.27 * d, Y - bs2 * 0.27 * d, bs2 * 0.54 * d, bs2 * 0.54 * d);
          O.strokeStyle = 'rgba(255,70,60,.9)'; O.strokeRect(X - bs2 * d, Y - bs2 * d, 2 * bs2 * d, 2 * bs2 * d);
          O.fillStyle = '#fff'; O.fillText('TRK' + ('0' + k.id % 100).slice(-2) + (sm ? '' : '  ' + Math.round(k.x * o.cw * 1.25) + ', ' + Math.round(k.y * o.ch * 1.25)), X + (bs2 + 3) * d, Y - (bs2 - 3) * d);
        });
        O.globalAlpha = 1; break; }
      case 12: { // khung nhan dien kem do tin cay
        var done3 = photo(o, ctx, x0, x1, src, 0.58), Q = peaks(o, 5, 0.5, 8);
        ctx.strokeStyle = 'rgba(255,255,255,.85)'; ctx.lineWidth = d; ctx.font = '500 ' + Math.round(11 * d) + 'px ' + FONT; ctx.textBaseline = 'alphabetic'; ctx.fillStyle = '#fff';
        Q.forEach(function (pt, j) { var w2 = (60 + rnd(j * 4.1) * 200) * d, h2 = (40 + rnd(j * 8.3) * 140) * d, X = Math.min(o.W * d - w2 - 10 * d, pt[0] * o.cw * d - w2 / 2), Y = Math.max(16 * d, Math.min(o.H * d - h2 - 10 * d, pt[1] * o.ch * d - h2 / 2));
          ctx.globalAlpha = 0.85; ctx.strokeRect(X, Y, w2, h2); ctx.beginPath(); ctx.arc(X + w2, Y, 3 * d, 0, 6.3); ctx.fill();
          ctx.fillText((0.5 + pt[2] * 0.45 + rnd(j + Math.floor(t * 4)) * 0.04).toFixed(6), X + w2 - 62 * d, Y - 6 * d);
          ctx.globalAlpha = 0.45; ctx.beginPath(); ctx.moveTo(X + w2, Y); ctx.lineTo(X + w2, Y + h2); ctx.stroke(); });
        done3(); break; }
    }
    ctx.globalAlpha = 1;
  }

  var t0 = performance.now(), PER = 7200, glitchUntil = 0, nextGlitch = 0;
  function draw(o, now, src) {
    var A = o.ctxA, B = o.ctxB, cols = o.cols;
    A.clearRect(0, 0, o.A.width, o.A.height); B.clearRect(0, 0, o.B.width, o.B.height);
    var el = now - t0 + (window.__lxbOff || 0), cyc = Math.floor(el / PER), p = (el % PER) / PER, t = el / 1000;
    var cur = cyc % MODES.length;
    // doi kieu bang mot nhip glitch ngan, khong con vet quet
    if (o.lastCyc !== cyc) { o.lastCyc = cyc; glitchUntil = now + 260; nextGlitch = now + 1800 + Math.random() * 2600; }
    if (now > nextGlitch) { glitchUntil = now + 140 + Math.random() * 160; nextGlitch = now + 1800 + Math.random() * 2600; }
    o.off.fill(0);
    if (now < glitchUntil) for (var q = 0, k = 2 + Math.floor(Math.random() * 4); q < k; q++) {
      var r0 = Math.floor(Math.random() * o.rows), h0 = 1 + Math.floor(Math.random() * 4), sh = Math.round((Math.random() - 0.5) * cols * 0.18);
      for (var yy = r0; yy < Math.min(o.rows, r0 + h0); yy++) o.off[yy] = sh;
    }
    render(o, A, MID[cur], 0, cols, 1, p, t, src);
    o.sc.textContent = projAt(src.currentTime || 0).name;
    o.md.textContent = MODES[cur];
    if (v.currentTime) {
      var tt = v.currentTime, f = Math.floor((tt % 1) * 24), s = Math.floor(tt) % 60, mm = Math.floor(tt / 60);
      o.tc.textContent = 'SHOWREEL  TC 00:' + ('0' + mm).slice(-2) + ':' + ('0' + s).slice(-2) + ':' + ('0' + f).slice(-2);
    }
  }

  var raf = 0, last = 0;
  function anyOn() { for (var i = 0; i < list.length; i++) if (list[i].on) return true; return false; }
  function loop(now) {
    raf = 0; if (!anyOn() || document.hidden) return;
    if (now - last > 40 && v.videoWidth) {
      last = now;
      list.forEach(function (o) { if (o.on) { sample(o, v, v.videoWidth, v.videoHeight); draw(o, now, v); negative(o, v, v.videoWidth, v.videoHeight); } });
    }
    raf = requestAnimationFrame(loop);
  }
  function kick() {
    if (anyOn() && !document.hidden) {
      if (!v.src) v.src = SRC;
      v.play && v.play().catch(function () {});
      if (!raf) raf = requestAnimationFrame(loop);
    } else v.pause && v.pause();
  }
  function still(o) {
    var img = new Image();
    img.onload = function () {
      var go = function () { o.still = 1; sample(o, img, img.naturalWidth, img.naturalHeight); o.off.fill(0); render(o, o.ctxA, 10, 0, o.cols, 1, 1, 0, img); negative(o, img, img.naturalWidth, img.naturalHeight); };
      if (logo.complete) go(); else logo.onload = go;
    };
    img.src = 'assets/reel-poster.jpg';
  }

  function init() {
    bands.forEach(function (b) { list.push(mk(b)); });
    var rt; window.addEventListener('resize', function () { clearTimeout(rt); rt = setTimeout(function () { list.forEach(function (o) { size(o); if (calm || save) still(o); }); }, 150); });
    list.forEach(function (o) { if (o.img && !o.img.complete) o.img.addEventListener('load', function () { size(o); }); });
    if (calm || save) { list.forEach(still); return; }
    if ('IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (es) {
        es.forEach(function (e) { list.forEach(function (o) { if (o.band === e.target) { o.on = e.isIntersecting; if (o.on) size(o); } }); });
        kick();
      }, { rootMargin: '200px 0px' });
      list.forEach(function (o) { io.observe(o.band); });
    } else { list.forEach(function (o) { o.on = true; }); kick(); }
    document.addEventListener('visibilitychange', kick);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
