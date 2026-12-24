/* Banner LXAM Studio cuoi trang.
   Nen: showreel ve lai den trang, doi 5 kieu (ASCII, cham halftone, khoi mosaic, vach khac, nhi phan 0/1),
   moi lan vet quet chay qua la thay kieu; thinh thoang giat glitch theo hang; phu lop cam.
   Logo: duc lo, ben trong hien chinh showreel dang am ban den trang.
   Video nguon (hero-scan.mp4) chi de lay mau, khong hien ra. Chi chay khi banner nam trong man hinh. */
(function () {
  var bands = document.querySelectorAll('.bandw');
  if (!bands.length) return;
  var calm = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var save = navigator.connection && navigator.connection.saveData;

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
    '@media (max-width:700px){.bx-h .s2,.bx-h .s3{display:none;}.bx-h{font-size:9px;}}';
  var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);

  // mot video nguon dung chung cho moi banner
  var v = document.createElement('video');
  v.muted = true; v.loop = true; v.playsInline = true; v.setAttribute('playsinline', ''); v.preload = 'none';
  v.setAttribute('aria-hidden', 'true');
  v.style.cssText = 'position:absolute;width:1px;height:1px;opacity:0;pointer-events:none;left:-9999px;';
  document.body.appendChild(v);

  var RAMP = ' .\'`,:;-~=+*ixcoaO#%&@', n = RAMP.length - 1;
  var BIN = ''; for (var bi = 0; bi < RAMP.length; bi++) BIN += bi === 0 ? ' ' : (bi * 7 % 3 ? '1' : '0');
  var MODES = ['ASCII', 'HALFTONE', 'MOSAIC', 'ENGRAVE', 'BINARY'];
  var FONT = 'ui-monospace,SFMono-Regular,Menlo,Consolas,"Liberation Mono",monospace';
  var S = document.createElement('canvas'), ctxS = S.getContext('2d', { willReadFrequently: true });
  var logo = new Image(); logo.src = 'assets/lxam-studio-wordmark.webp';
  var list = [];

  function mk(band) {
    var o = { band: band, on: false, img: band.querySelector('img') };
    o.A = document.createElement('canvas'); o.A.className = 'bx-c bx-a';
    var G = document.createElement('div'); G.className = 'bx-g';
    var T = document.createElement('div'); T.className = 'bx-t';
    o.B = document.createElement('canvas'); o.B.className = 'bx-c bx-b';
    o.N = document.createElement('canvas'); o.N.className = 'bx-c bx-n'; o.N.setAttribute('aria-hidden', 'true');
    var L = document.createElement('div'); L.className = 'bx-l';
    var H = document.createElement('div'); H.className = 'bx-h'; H.setAttribute('aria-hidden', 'true');
    H.innerHTML = '<i class="k1"></i><i class="k2"></i><i class="k3"></i><i class="k4"></i>' +
      '<span class="s1">SHOWREEL 2024</span><span class="s2">MODE ASCII</span>' +
      '<span class="s3">LXAM.STUDIO / VN</span><span class="s4">SCAN 000%</span>';
    [o.A, G, T, o.B, L, o.N, H].forEach(function (el) { band.appendChild(el); });
    o.sc = H.querySelector('.s4'); o.tc = H.querySelector('.s1'); o.md = H.querySelector('.s2');
    o.ctxA = o.A.getContext('2d'); o.ctxB = o.B.getContext('2d'); o.ctxN = o.N.getContext('2d');
    o.atlas = document.createElement('canvas'); o.atlasW = document.createElement('canvas'); o.atlasBin = document.createElement('canvas');
    size(o); return o;
  }
  function buildAtlas(o, cv, chars, boost) {
    var gw = Math.ceil(o.cw * o.dpr), gh = Math.ceil(o.ch * o.dpr);
    cv.width = gw * chars.length; cv.height = gh;
    var c = cv.getContext('2d'); c.clearRect(0, 0, cv.width, cv.height);
    c.font = Math.round(o.ch * 0.92 * o.dpr) + 'px ' + FONT; c.textBaseline = 'middle'; c.textAlign = 'center'; c.fillStyle = '#fff';
    for (var i = 1; i < chars.length; i++) { c.globalAlpha = Math.min(1, (0.3 + 0.7 * i / n) * boost); c.fillText(chars[i], (i + 0.5) * gw, gh / 2 + o.dpr * 0.5); }
  }
  function size(o) {
    var r = o.band.getBoundingClientRect();
    o.W = Math.max(1, Math.round(r.width)); o.H = Math.max(1, Math.round(r.height));
    o.dpr = Math.min(window.devicePixelRatio || 1, 2);
    var small = o.W < 700; o.cw = small ? 5 : 7; o.ch = small ? 8 : 11;
    o.cols = Math.ceil(o.W / o.cw); o.rows = Math.ceil(o.H / o.ch);
    [o.A, o.B, o.N].forEach(function (c) { c.width = Math.round(o.W * o.dpr); c.height = Math.round(o.H * o.dpr); });
    o.lum = new Float32Array(o.cols * o.rows); o.off = new Int16Array(o.rows);
    buildAtlas(o, o.atlas, RAMP, 1); buildAtlas(o, o.atlasW, RAMP, 0.9); buildAtlas(o, o.atlasBin, BIN, 1);
    // vi tri logo trong banner de khoet lo dung cho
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
  // logo duc lo: showreel am ban den trang nam gon trong hinh chu
  function negative(o, src, sw0, sh0) {
    var N = o.ctxN, lr = o.lr; if (!lr || !logo.complete || !logo.naturalWidth) return;
    var d = o.dpr, c = cover(sw0, sh0, o.W, o.H);
    N.globalCompositeOperation = 'source-over'; N.clearRect(0, 0, o.N.width, o.N.height);
    N.filter = 'grayscale(1) invert(1) contrast(1.35) brightness(1.08)';
    N.drawImage(src, c[0], c[1], c[2], c[3], 0, 0, o.N.width, o.N.height);
    N.filter = 'none';
    N.globalCompositeOperation = 'destination-in';
    N.drawImage(logo, lr.x * d, lr.y * d, lr.w * d, lr.h * d);
    N.globalCompositeOperation = 'source-over';
    if (!o.negOn) { o.negOn = true; o.band.classList.add('neg'); }
  }

  /* ===== 5 kieu ve, moi kieu ve mot dai cot [x0,x1) ===== */
  function L_(o, x, y) { var xx = x + o.off[y]; if (xx < 0) xx = 0; else if (xx >= o.cols) xx = o.cols - 1; return o.lum[y * o.cols + xx]; }
  function render(o, ctx, mode, x0, x1, boost) {
    x0 = Math.max(0, Math.floor(x0)); x1 = Math.min(o.cols, Math.ceil(x1)); if (x1 <= x0) return;
    var d = o.dpr, cw = o.cw, ch = o.ch, rows = o.rows, gw = Math.ceil(cw * d), gh = Math.ceil(ch * d), x, y, l, g;
    if (mode === 0 || mode === 4) {
      var at = mode === 4 ? o.atlasBin : (boost > 1 ? o.atlasW : o.atlas);
      for (x = x0; x < x1; x++) for (y = 0; y < rows; y++) {
        l = Math.min(1, L_(o, x, y) * boost); if (mode === 4 && l < 0.18) continue;
        g = Math.round(l * n); if (g > 0) ctx.drawImage(at, g * gw, 0, gw, gh, Math.round(x * cw * d), Math.round(y * ch * d), gw, gh);
      }
      return;
    }
    ctx.fillStyle = '#fff';
    if (mode === 1) { // cham halftone, luoi 2x1 o
      ctx.beginPath(); var cs = ch * 0.62;
      for (x = x0 - (x0 % 2); x < x1; x += 2) for (y = 0; y < rows; y++) {
        l = Math.min(1, ((L_(o, x, y) + L_(o, Math.min(x + 1, o.cols - 1), y)) / 2) * boost); if (l < 0.1) continue;
        var rr = cs * Math.sqrt(l) * d, cx = (x + 1) * cw * d, cy = (y + 0.5) * ch * d;
        ctx.moveTo(cx + rr, cy); ctx.arc(cx, cy, rr, 0, 6.2832);
      }
      ctx.fill(); return;
    }
    if (mode === 2) { // khoi mosaic 3x2 o, 6 bac xam
      var bw = 3, bh = 2;
      for (var lv = 1; lv <= 6; lv++) {
        ctx.globalAlpha = lv / 6; ctx.beginPath();
        for (x = x0 - (x0 % bw); x < x1; x += bw) for (y = 0; y < rows; y += bh) {
          l = Math.min(1, L_(o, Math.min(x + 1, o.cols - 1), Math.min(y + 1, rows - 1)) * boost);
          if (Math.round(l * 6) !== lv) continue;
          ctx.rect(x * cw * d + d, y * ch * d + d, bw * cw * d - 2 * d, bh * ch * d - 2 * d);
        }
        ctx.fill();
      }
      ctx.globalAlpha = 1; return;
    }
    if (mode === 3) { // vach khac ngang, day mong theo do sang
      ctx.beginPath();
      for (x = x0; x < x1; x++) for (y = 0; y < rows; y++) {
        l = Math.min(1, L_(o, x, y) * boost); if (l < 0.08) continue;
        var hh = Math.max(d * 0.8, ch * d * 0.78 * l);
        ctx.rect(x * cw * d, (y + 0.5) * ch * d - hh / 2, cw * d + 0.5, hh);
      }
      ctx.fill(); return;
    }
  }

  var t0 = performance.now(), PER = 4800, glitchUntil = 0, nextGlitch = 0;
  function draw(o, now) {
    var A = o.ctxA, B = o.ctxB, cols = o.cols;
    A.clearRect(0, 0, o.A.width, o.A.height); B.clearRect(0, 0, o.B.width, o.B.height);
    // glitch: vai dai hang truot ngang trong mot nhip ngan
    if (now > nextGlitch) { glitchUntil = now + 140 + Math.random() * 160; nextGlitch = now + 1800 + Math.random() * 2600; o.gseed = Math.random(); }
    o.off.fill(0);
    if (now < glitchUntil) {
      var k = 2 + Math.floor(o.gseed * 4);
      for (var q = 0; q < k; q++) {
        var r0 = Math.floor(Math.random() * o.rows), h0 = 1 + Math.floor(Math.random() * 4), sh = Math.round((Math.random() - 0.5) * cols * 0.18);
        for (var yy = r0; yy < Math.min(o.rows, r0 + h0); yy++) o.off[yy] = sh;
      }
    }
    // vet quet chay ngang, sau vet quet la kieu moi, truoc vet la kieu cu
    var el = now - t0, cyc = Math.floor(el / PER), p = (el % PER) / PER;
    var cur = cyc % MODES.length, prev = (cyc + MODES.length - 1) % MODES.length;
    var sc = p * (cols + 30) - 15, band = 14;
    render(o, A, cur, 0, sc - band, 1);
    render(o, A, prev, sc + 1, cols, 1);
    render(o, B, cur, sc - band, sc + 1, 1.35);
    var lx = Math.round((sc + 1) * o.cw * o.dpr), w = 60 * o.dpr;
    var gr = B.createLinearGradient(lx - w, 0, lx, 0);
    gr.addColorStop(0, 'rgba(255,255,255,0)'); gr.addColorStop(1, 'rgba(255,255,255,.12)');
    B.fillStyle = gr; B.fillRect(lx - w, 0, w, o.B.height);
    B.fillStyle = 'rgba(255,255,255,.9)'; B.fillRect(lx, 0, Math.max(1, o.dpr), o.B.height);
    o.sc.textContent = 'SCAN ' + ('00' + Math.round(p * 100)).slice(-3) + '%';
    o.md.textContent = 'MODE ' + MODES[cur] + ' / 0' + (cur + 1);
    if (v.currentTime) {
      var t = v.currentTime, f = Math.floor((t % 1) * 24), s = Math.floor(t) % 60, mm = Math.floor(t / 60);
      o.tc.textContent = 'SHOWREEL 2024  TC 00:' + ('0' + mm).slice(-2) + ':' + ('0' + s).slice(-2) + ':' + ('0' + f).slice(-2);
    }
  }

  var raf = 0, last = 0;
  function anyOn() { for (var i = 0; i < list.length; i++) if (list[i].on) return true; return false; }
  function loop(now) {
    raf = 0; if (!anyOn() || document.hidden) return;
    if (now - last > 40 && v.videoWidth) {
      last = now;
      list.forEach(function (o) { if (o.on) { sample(o, v, v.videoWidth, v.videoHeight); draw(o, now); negative(o, v, v.videoWidth, v.videoHeight); } });
    }
    raf = requestAnimationFrame(loop);
  }
  function kick() {
    if (anyOn() && !document.hidden) {
      if (!v.src) v.src = 'assets/hero-scan.mp4?v=2';
      v.play && v.play().catch(function () {});
      if (!raf) raf = requestAnimationFrame(loop);
    } else v.pause && v.pause();
  }
  // nguoi tat chuyen dong hoac tiet kiem du lieu: mot khung tinh tu poster
  function still(o) {
    var img = new Image();
    img.onload = function () {
      var go = function () { sample(o, img, img.naturalWidth, img.naturalHeight); o.off.fill(0); render(o, o.ctxA, 0, 0, o.cols, 1); negative(o, img, img.naturalWidth, img.naturalHeight); };
      if (logo.complete) go(); else logo.onload = go;
    };
    img.src = 'assets/reel-poster.jpg';
  }

  function init() {
    bands.forEach(function (b) { list.push(mk(b)); });
    var rt; window.addEventListener('resize', function () { clearTimeout(rt); rt = setTimeout(function () { list.forEach(function (o) { size(o); if (calm || save) still(o); }); }, 150); });
    // anh logo tai lazy: do lai vi tri khi no hien kich thuoc that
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
