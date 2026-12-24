/* Banner LXAM Studio cuoi trang: showreel ve lai bang ky tu ASCII den trang, phu lop cam, vet quet chay ngang kieu scanner.
   Video nguon (hero-scan.mp4) chi de lay mau sang toi, khong hien ra. Chi chay khi banner nam trong man hinh. */
(function () {
  var bands = document.querySelectorAll('.bandw');
  if (!bands.length) return;
  var calm = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var save = navigator.connection && navigator.connection.saveData;

  var css =
    '.bandw{position:relative;overflow:hidden;isolation:isolate;background:#050505 !important;}' +
    '.bandw > img{position:relative;z-index:3;}' +
    '.bx-c{position:absolute;inset:0;width:100%;height:100%;display:block;pointer-events:none;}' +
    '.bx-a{z-index:0;}' +
    '.bx-t{position:absolute;inset:0;z-index:1;pointer-events:none;mix-blend-mode:multiply;background:linear-gradient(90deg,#ff8a24 0%,#f0520f 45%,#c8360c 72%,#6d1a04 100%);}' +
    '.bx-g{position:absolute;inset:0;z-index:1;pointer-events:none;mix-blend-mode:screen;background:linear-gradient(90deg,#ff7a1a 0%,#e5400c 55%,#6d1a04 100%);opacity:.62;}' +
    '.bx-b{z-index:2;}' +
    '.bx-l{position:absolute;inset:0;z-index:2;pointer-events:none;opacity:.45;background:repeating-linear-gradient(180deg,rgba(0,0,0,0) 0,rgba(0,0,0,0) 2px,rgba(0,0,0,.3) 3px);}' +
    '.bx-h{position:absolute;inset:0;z-index:2;pointer-events:none;font:500 10px/1 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.16em;color:rgba(255,255,255,.75);}' +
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
  var FONT = 'ui-monospace,SFMono-Regular,Menlo,Consolas,"Liberation Mono",monospace';
  var S = document.createElement('canvas'), ctxS = S.getContext('2d', { willReadFrequently: true });
  var list = [];

  function mk(band) {
    var o = { band: band, on: false };
    o.A = document.createElement('canvas'); o.A.className = 'bx-c bx-a';
    var G = document.createElement('div'); G.className = 'bx-g';
    var T = document.createElement('div'); T.className = 'bx-t';
    o.B = document.createElement('canvas'); o.B.className = 'bx-c bx-b';
    var L = document.createElement('div'); L.className = 'bx-l';
    var H = document.createElement('div'); H.className = 'bx-h'; H.setAttribute('aria-hidden', 'true');
    H.innerHTML = '<i class="k1"></i><i class="k2"></i><i class="k3"></i><i class="k4"></i>' +
      '<span class="s1">SHOWREEL 2024</span><span class="s2">TVC · AUTOMOTIVE · PRODUCT</span>' +
      '<span class="s3">LXAM.STUDIO / VN</span><span class="s4">SCAN 000%</span>';
    [G, o.A, T, o.B, L, H].forEach(function (el) { band.insertBefore(el, band.firstChild); });
    band.insertBefore(G, o.B);
    o.sc = H.querySelector('.s4'); o.tc = H.querySelector('.s1');
    o.ctxA = o.A.getContext('2d'); o.ctxB = o.B.getContext('2d');
    o.atlas = document.createElement('canvas'); o.atlasW = document.createElement('canvas');
    size(o); return o;
  }
  function buildAtlas(o, cv, boost) {
    var gw = Math.ceil(o.cw * o.dpr), gh = Math.ceil(o.ch * o.dpr);
    cv.width = gw * RAMP.length; cv.height = gh;
    var c = cv.getContext('2d'); c.clearRect(0, 0, cv.width, cv.height);
    c.font = Math.round(o.ch * 0.92 * o.dpr) + 'px ' + FONT; c.textBaseline = 'middle'; c.textAlign = 'center'; c.fillStyle = '#fff';
    for (var i = 1; i < RAMP.length; i++) { c.globalAlpha = Math.min(1, (0.3 + 0.7 * i / n) * boost); c.fillText(RAMP[i], (i + 0.5) * gw, gh / 2 + o.dpr * 0.5); }
  }
  function size(o) {
    var r = o.band.getBoundingClientRect();
    o.W = Math.max(1, Math.round(r.width)); o.H = Math.max(1, Math.round(r.height));
    o.dpr = Math.min(window.devicePixelRatio || 1, 2);
    var small = o.W < 700; o.cw = small ? 5 : 7; o.ch = small ? 8 : 11;
    o.cols = Math.ceil(o.W / o.cw); o.rows = Math.ceil(o.H / o.ch);
    [o.A, o.B].forEach(function (c) { c.width = Math.round(o.W * o.dpr); c.height = Math.round(o.H * o.dpr); });
    o.lum = new Float32Array(o.cols * o.rows);
    buildAtlas(o, o.atlas, 1); buildAtlas(o, o.atlasW, 0.9);
  }
  function sample(o, src, sw0, sh0) {
    S.width = o.cols; S.height = o.rows;
    var gridAR = (o.cols * o.cw) / (o.rows * o.ch), ar = sw0 / sh0, sx = 0, sy = 0, sw = sw0, sh = sh0;
    if (ar > gridAR) { sw = sh0 * gridAR; sx = (sw0 - sw) / 2; } else { sh = sw0 / gridAR; sy = (sh0 - sh) / 2; }
    ctxS.drawImage(src, sx, sy, sw, sh, 0, 0, o.cols, o.rows);
    var d = ctxS.getImageData(0, 0, o.cols, o.rows).data, lum = o.lum;
    for (var i = 0, j = 0; j < lum.length; i += 4, j++) {
      var l = (d[i] * 0.299 + d[i + 1] * 0.587 + d[i + 2] * 0.114) / 255;
      l = (l - 0.04) * 1.7; lum[j] = l < 0.05 ? 0.05 : l > 1 ? 1 : Math.pow(l, 0.72);
    }
  }
  var t0 = performance.now(), PER = 5200;
  function draw(o, now) {
    var gw = Math.ceil(o.cw * o.dpr), gh = Math.ceil(o.ch * o.dpr), cols = o.cols, rows = o.rows, lum = o.lum;
    var A = o.ctxA, B = o.ctxB;
    A.clearRect(0, 0, o.A.width, o.A.height); B.clearRect(0, 0, o.B.width, o.B.height);
    // banner dai va thap nen vet quet chay ngang, trai sang phai
    var p = ((now - t0) % PER) / PER, sc = p * (cols + 30) - 15, band = 14;
    for (var x = 0; x < cols; x++) {
      var dx = x - sc, inb = dx > -band && dx < 1.5, k = inb ? (dx > 0 ? 1 : 1 + dx / band) : 0, px = Math.round(x * o.cw * o.dpr);
      for (var y = 0; y < rows; y++) {
        var l = lum[y * cols + x], g = Math.round(l * n), py = Math.round(y * o.ch * o.dpr);
        if (inb) {
          var gb = Math.round(Math.min(1, l * (1 + 0.35 * k) + (l > 0.08 ? 0.04 * k : 0)) * n);
          if (gb > 0) B.drawImage(o.atlasW, gb * gw, 0, gw, gh, px, py, gw, gh);
          if (k < 0.98 && g > 0) A.drawImage(o.atlas, g * gw, 0, gw, gh, px, py, gw, gh);
        } else if (g > 0) {
          A.drawImage(o.atlas, g * gw, 0, gw, gh, px, py, gw, gh);
          if (l > 0.9) B.drawImage(o.atlas, g * gw, 0, gw, gh, px, py, gw, gh);
        }
      }
    }
    var lx = Math.round((sc + 1) * o.cw * o.dpr), w = 60 * o.dpr;
    var gr = B.createLinearGradient(lx - w, 0, lx, 0);
    gr.addColorStop(0, 'rgba(255,255,255,0)'); gr.addColorStop(1, 'rgba(255,255,255,.12)');
    B.fillStyle = gr; B.fillRect(lx - w, 0, w, o.B.height);
    B.fillStyle = 'rgba(255,255,255,.9)'; B.fillRect(lx, 0, Math.max(1, o.dpr), o.B.height);
    o.sc.textContent = 'SCAN ' + ('00' + Math.round(p * 100)).slice(-3) + '%';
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
      list.forEach(function (o) { if (o.on) { sample(o, v, v.videoWidth, v.videoHeight); draw(o, now); } });
    }
    raf = requestAnimationFrame(loop);
  }
  function kick() {
    if (anyOn() && !document.hidden) {
      if (!v.src) v.src = 'assets/hero-scan.mp4';
      v.play && v.play().catch(function () {});
      if (!raf) raf = requestAnimationFrame(loop);
    } else v.pause && v.pause();
  }
  // nguoi tat chuyen dong hoac tiet kiem du lieu: mot khung tinh tu poster
  function still(o) {
    var img = new Image();
    img.onload = function () { sample(o, img, img.naturalWidth, img.naturalHeight); draw(o, t0 + PER * 0.999); };
    img.src = 'assets/reel-poster.jpg';
  }

  function init() {
    bands.forEach(function (b) { list.push(mk(b)); });
    var rt; window.addEventListener('resize', function () { clearTimeout(rt); rt = setTimeout(function () { list.forEach(function (o) { size(o); if (calm || save) still(o); }); }, 150); });
    if (calm || save) { list.forEach(still); return; }
    if ('IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (es) {
        es.forEach(function (e) { list.forEach(function (o) { if (o.band === e.target) o.on = e.isIntersecting; }); });
        kick();
      }, { rootMargin: '200px 0px' });
      list.forEach(function (o) { io.observe(o.band); });
    } else { list.forEach(function (o) { o.on = true; }); kick(); }
    document.addEventListener('visibilitychange', kick);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
