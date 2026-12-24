/* Hero LXAM Studio: showreel ve lai bang ky tu ASCII den trang, phu mot lop cam, vet quet chay doc kieu scanner.
   Video nguon (hero-scan.mp4) chi dung de lay mau sang toi, khong hien ra. */
(function () {
  var hero = document.getElementById('hero');
  var v = document.getElementById('hero-v');
  if (!hero || !v) return;

  var css =
    '.hero-media{opacity:0 !important;pointer-events:none;}' +
    '.hx-c{position:absolute;inset:0;width:100%;height:100%;display:block;pointer-events:none;}' +
    '.hx-a{z-index:0;}' +
    '.hx-t{position:absolute;inset:0;z-index:0;pointer-events:none;mix-blend-mode:multiply;' +
      'background:linear-gradient(100deg,#ff9a3a 0%,#ff6a1c 28%,#f04a12 52%,#c8350e 76%,#7a1d07 100%);}' +
    '.hx-b{z-index:1;}' +
    '.hx-l{position:absolute;inset:0;z-index:1;pointer-events:none;opacity:.5;' +
      'background:repeating-linear-gradient(180deg,rgba(0,0,0,0) 0,rgba(0,0,0,0) 2px,rgba(0,0,0,.28) 3px);}' +
    '.hx-h{position:absolute;inset:0;z-index:1;pointer-events:none;width:100%;height:100%;color:rgba(255,255,255,.42);' +
      'font:500 10px/1.3 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.12em;}' +
    '.hx-h text{fill:rgba(255,255,255,.62);font:inherit;letter-spacing:.14em;}' +
    '.hx-h .hx-dim{fill:rgba(255,255,255,.38);}' +
    '.hx-h line,.hx-h circle,.hx-h path,.hx-h rect{fill:none;stroke:currentColor;stroke-width:1;vector-effect:non-scaling-stroke;}' +
    '.hx-h .hx-ring{transform-origin:center;transform-box:fill-box;animation:hxSpin 40s linear infinite;stroke-dasharray:2 6;}' +
    '@keyframes hxSpin{to{transform:rotate(360deg)}}' +
    '.hero::after{background:linear-gradient(180deg,rgba(0,0,0,.5) 0%,rgba(0,0,0,0) 24%,rgba(0,0,0,0) 52%,rgba(0,0,0,.7) 78%,var(--bg) 100%) !important;z-index:1;}' +
    '@media (max-width:700px){.hx-h .hx-wide{display:none;}}' +
    '@media (prefers-reduced-motion:reduce){.hx-h .hx-ring{animation:none;}}';
  var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);

  // lop: ascii xam -> phu cam (multiply) -> vach quet trang -> vach mau CRT -> HUD
  var A = document.createElement('canvas'); A.className = 'hx-c hx-a';
  var T = document.createElement('div'); T.className = 'hx-t';
  var B = document.createElement('canvas'); B.className = 'hx-c hx-b';
  var L = document.createElement('div'); L.className = 'hx-l';
  var H = document.createElementNS('http://www.w3.org/2000/svg', 'svg'); H.setAttribute('class', 'hx-h'); H.setAttribute('aria-hidden', 'true');
  [A, T, B, L, H].forEach(function (el) { hero.insertBefore(el, v.nextSibling); v = el; });
  v = document.getElementById('hero-v');

  var RAMP = ' .\'`,:;-~=+*ixcoaO#%&@';
  var calm = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var save = navigator.connection && navigator.connection.saveData;
  var ctxA = A.getContext('2d'), ctxB = B.getContext('2d');
  var S = document.createElement('canvas'), ctxS = S.getContext('2d', { willReadFrequently: true });
  var atlas = document.createElement('canvas'), atlasW = document.createElement('canvas');
  var W = 0, Hh = 0, dpr = 1, cw = 7, ch = 12, cols = 0, rows = 0, lum = null;
  var FONT = 'ui-monospace,SFMono-Regular,Menlo,Consolas,"Liberation Mono",monospace';

  function buildAtlas(cv, color, boost) {
    cv.width = Math.ceil(cw * dpr) * RAMP.length; cv.height = Math.ceil(ch * dpr);
    var c = cv.getContext('2d'); c.clearRect(0, 0, cv.width, cv.height);
    c.font = Math.round(ch * 0.92 * dpr) + 'px ' + FONT; c.textBaseline = 'middle'; c.textAlign = 'center';
    for (var i = 1; i < RAMP.length; i++) {
      var k = i / (RAMP.length - 1);
      c.globalAlpha = Math.min(1, (0.28 + 0.72 * k) * boost);
      c.fillStyle = color;
      c.fillText(RAMP[i], (i + 0.5) * Math.ceil(cw * dpr), cv.height / 2 + dpr * 0.5);
    }
  }
  function size() {
    var r = hero.getBoundingClientRect();
    W = Math.max(1, Math.round(r.width)); Hh = Math.max(1, Math.round(r.height));
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    var small = W < 700;
    cw = small ? 6 : 8; ch = small ? 10 : 13;
    cols = Math.ceil(W / cw); rows = Math.ceil(Hh / ch);
    [A, B].forEach(function (c) { c.width = Math.round(W * dpr); c.height = Math.round(Hh * dpr); });
    S.width = cols; S.height = rows;
    lum = new Float32Array(cols * rows);
    buildAtlas(atlas, '#ffffff', 1);
    buildAtlas(atlasW, '#ffffff', 0.85);
    hud();
  }

  // HUD mong kieu bang ky thuat: vong tron, duong chi, khung goc, nhan nho
  var tcEl = null, scEl = null;
  function hud() {
    var w = W, h = Hh, cx = w * (w < 700 ? 0.5 : 0.66), cy = h * (w < 700 ? 0.3 : 0.24), R = Math.min(w, h) * (w < 700 ? 0.22 : 0.13);
    var m = 24, top = w < 700 ? 92 : 108;
    function br(x, y, sx, sy) { return '<path d="M' + x + ' ' + (y + sy * 14) + 'V' + y + 'H' + (x + sx * 14) + '"/>'; }
    H.setAttribute('viewBox', '0 0 ' + w + ' ' + h);
    H.innerHTML =
      br(m, top, 1, 1) + br(w - m, top, -1, 1) + br(m, h - m, 1, -1) + br(w - m, h - m, -1, -1) +
      '<circle cx="' + cx + '" cy="' + cy + '" r="' + R + '"/>' +
      '<circle class="hx-ring" cx="' + cx + '" cy="' + cy + '" r="' + (R * 1.16) + '"/>' +
      '<line x1="' + (cx - R * 1.35) + '" y1="' + cy + '" x2="' + (cx - R * 0.86) + '" y2="' + cy + '"/>' +
      '<line x1="' + (cx + R * 0.86) + '" y1="' + cy + '" x2="' + (cx + R * 1.35) + '" y2="' + cy + '"/>' +
      '<line x1="' + cx + '" y1="' + (cy - R * 1.35) + '" x2="' + cx + '" y2="' + (cy - R * 0.86) + '"/>' +
      '<text x="' + (cx - 22) + '" y="' + (cy + 4) + '">L X A M</text>' +
      '<g class="hx-wide">' +
        '<path d="M' + (cx - R * 0.72) + ' ' + (cy + R * 0.7) + 'L' + (cx - R * 1.45) + ' ' + (cy + R * 1.2) + 'H' + (cx - R * 2.9) + '"/>' +
        '<text x="' + (cx - R * 2.9) + '" y="' + (cy + R * 1.2 - 8) + '">SHOWREEL 2024</text>' +
        '<text class="hx-dim" x="' + (cx - R * 2.9) + '" y="' + (cy + R * 1.2 + 16) + '">TVC · AUTOMOTIVE · PRODUCT</text>' +
        '<path d="M' + (cx + R * 0.9) + ' ' + (cy - R * 0.42) + 'L' + (cx + R * 1.4) + ' ' + (cy - R * 0.8) + 'H' + (cx + R * 2.3) + '"/>' +
        '<text x="' + (cx + R * 1.46) + '" y="' + (cy - R * 0.8 - 8) + '" id="hx-sc">SCAN 000%</text>' +
        '<rect x="' + (w - m - 150) + '" y="' + (top + 26) + '" width="150" height="22"/>' +
        '<text x="' + (w - m - 140) + '" y="' + (top + 41) + '" id="hx-tc">TC 00:00:00:00</text>' +
        '<text class="hx-dim" x="' + (m + 22) + '" y="' + (top + 10) + '">LXAM.STUDIO / VN</text>' +
        '<text class="hx-dim" x="' + (m + 22) + '" y="' + (top + 26) + '">10.7769° N  106.7009° E</text>' +
      '</g>';
    tcEl = H.querySelector('#hx-tc'); scEl = H.querySelector('#hx-sc');
  }

  function sample() {
    // video co dang 'cover' tren luoi o ky tu (moi o cao gap ~1.7 lan rong)
    var vw = v.videoWidth, vh = v.videoHeight; if (!vw) return false;
    var gridAR = (cols * cw) / (rows * ch), vidAR = vw / vh, sx = 0, sy = 0, sw = vw, sh = vh;
    if (vidAR > gridAR) { sw = vh * gridAR; sx = (vw - sw) / 2; } else { sh = vw / gridAR; sy = (vh - sh) / 2; }
    ctxS.drawImage(v, sx, sy, sw, sh, 0, 0, cols, rows);
    var d = ctxS.getImageData(0, 0, cols, rows).data;
    for (var i = 0, j = 0; j < lum.length; i += 4, j++) {
      var l = (d[i] * 0.299 + d[i + 1] * 0.587 + d[i + 2] * 0.114) / 255;
      l = (l - 0.04) * 1.7; lum[j] = l < 0.05 ? 0.05 : l > 1 ? 1 : Math.pow(l, 0.72);
    }
    return true;
  }

  var t0 = performance.now(), last = 0, scanY = 0, PER = 6200;
  function draw(now) {
    var gw = Math.ceil(cw * dpr), gh = Math.ceil(ch * dpr), n = RAMP.length - 1;
    ctxA.clearRect(0, 0, A.width, A.height);
    ctxB.clearRect(0, 0, B.width, B.height);
    var p = ((now - t0) % PER) / PER, sr = p * (rows + 18) - 9, band = 7;
    for (var y = 0; y < rows; y++) {
      var dy = y - sr, inb = dy > -band && dy < 1.5, py = Math.round(y * ch * dpr);
      for (var x = 0; x < cols; x++) {
        var l = lum[y * cols + x], g;
        if (inb) {
          // vet quet: sang len, ky tu trang de len tren lop cam
          var k = dy > 0 ? 1 : 1 + dy / band;
          var lb = Math.min(1, l * (1 + 0.35 * k) + (l > 0.08 ? 0.04 * k : 0));
          g = Math.round(lb * n);
          if (g > 0) ctxB.drawImage(atlasW, g * gw, 0, gw, gh, Math.round(x * cw * dpr), py, gw, gh);
          if (k < 0.98) { g = Math.round(l * n); if (g > 0) ctxA.drawImage(atlas, g * gw, 0, gw, gh, Math.round(x * cw * dpr), py, gw, gh); }
        } else {
          g = Math.round(l * n);
          if (g > 0) ctxA.drawImage(atlas, g * gw, 0, gw, gh, Math.round(x * cw * dpr), py, gw, gh);
          // diem sang nhat giu mau trang, phan con lai an mau cam
          if (l > 0.9) ctxB.drawImage(atlas, g * gw, 0, gw, gh, Math.round(x * cw * dpr), py, gw, gh);
        }
      }
    }
    // duong quet sang
    var ly = Math.round((sr + 1) * ch * dpr);
    var gr = ctxB.createLinearGradient(0, ly - 40 * dpr, 0, ly);
    gr.addColorStop(0, 'rgba(255,255,255,0)'); gr.addColorStop(1, 'rgba(255,255,255,.10)');
    ctxB.fillStyle = gr; ctxB.fillRect(0, ly - 40 * dpr, B.width, 40 * dpr);
    ctxB.fillStyle = 'rgba(255,255,255,.85)'; ctxB.fillRect(0, ly, B.width, Math.max(1, dpr));
    if (scEl) scEl.textContent = 'SCAN ' + ('00' + Math.round(p * 100)).slice(-3) + '%';
    if (tcEl && v.currentTime) {
      var t = v.currentTime, f = Math.floor((t % 1) * 24), s = Math.floor(t) % 60, mm = Math.floor(t / 60);
      tcEl.textContent = 'TC 00:' + ('0' + mm).slice(-2) + ':' + ('0' + s).slice(-2) + ':' + ('0' + f).slice(-2);
    }
  }

  var on = true, raf = 0;
  function loop(now) {
    raf = 0;
    if (!on) return;
    if (now - last > 40) { last = now; if (sample()) draw(now); }
    raf = requestAnimationFrame(loop);
  }
  function start() { if (!raf && on) raf = requestAnimationFrame(loop); }

  size();
  var rt; window.addEventListener('resize', function () { clearTimeout(rt); rt = setTimeout(function () { size(); if (calm) still(); }, 150); });
  if ('IntersectionObserver' in window) new IntersectionObserver(function (es) {
    on = es[0].isIntersecting && !document.hidden;
    if (on) { v.play && v.play().catch(function () {}); start(); } else v.pause && v.pause();
  }).observe(hero);
  document.addEventListener('visibilitychange', function () { on = !document.hidden; if (on) { v.play && v.play().catch(function () {}); start(); } else v.pause && v.pause(); });

  // nguoi tat chuyen dong hoac tiet kiem du lieu: ve mot khung tinh tu poster
  function still() {
    var img = new Image(); img.onload = function () {
      var vw = img.naturalWidth, vh = img.naturalHeight, gridAR = (cols * cw) / (rows * ch), vidAR = vw / vh, sx = 0, sy = 0, sw = vw, sh = vh;
      if (vidAR > gridAR) { sw = vh * gridAR; sx = (vw - sw) / 2; } else { sh = vw / gridAR; sy = (vh - sh) / 2; }
      ctxS.drawImage(img, sx, sy, sw, sh, 0, 0, cols, rows);
      var d = ctxS.getImageData(0, 0, cols, rows).data;
      for (var i = 0, j = 0; j < lum.length; i += 4, j++) { var l = (d[i] * 0.299 + d[i + 1] * 0.587 + d[i + 2] * 0.114) / 255; l = (l - 0.05) * 1.45; lum[j] = l < 0 ? 0 : l > 1 ? 1 : l; }
      draw(t0 + PER * 0.999);
    };
    img.src = v.getAttribute('poster');
  }
  if (calm || save) { still(); return; }
  v.src = v.dataset.s || 'assets/hero-scan.mp4';
  v.play && v.play().catch(function () {});
  v.addEventListener('playing', start);
  start();
})();
