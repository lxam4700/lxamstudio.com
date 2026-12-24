/* Logo LXAM tren hero: ra vao tung chu thi chu do sang len, ba chu con lai xam di,
   va mot cau slogan truot xuong o hang duoi. Tach chu bang clip-path tren chinh anh wordmark. */
(function () {
  var img = document.querySelector('.hero-w');
  if (!img || img.dataset.lxl) return;
  img.dataset.lxl = 1;

  // Bien cua tung chu, tinh tu kenh alpha cua lxam-studio-wordmark.webp (1800x502)
  var ROW = 28.1;            // % tinh tu duoi len: hang chu LXAM chiem phan tren
  var COLS = [
    { k: 'L', clip: 'inset(0 75.94% ' + ROW + '% 0)',
      tag: 'LINH HỒN', line: 'Phần mềm chỉ là công cụ. Nghệ thuật mới là linh hồn của dự án.' },
    { k: 'X', clip: 'inset(0 50.17% ' + ROW + '% 24.06%)',
      tag: 'XÚC CẢM', line: 'Hình đẹp chưa đủ. Phải chạm được tới cảm xúc người xem.' },
    { k: 'A', clip: 'inset(0 25.67% ' + ROW + '% 49.83%)',
      tag: 'ÁNH SÁNG', line: 'Nghệ thuật không chỉ là ánh sáng và màu sắc.' },
    { k: 'M', clip: 'inset(0 0 ' + ROW + '% 74.33%)',
      tag: 'MỸ THUẬT', line: 'Nghệ thuật nằm ngay trong đời sống, chỉ cần chậm lại để thưởng lãm.' }
  ];

  var css = [
    '.lxl{position:relative;display:block;}',
    '.lxl>.hero-w{visibility:hidden;}',
    '.lxl-p{position:absolute;inset:0;background:url(' + JSON.stringify(img.currentSrc || img.src) + ') 0 0/100% 100% no-repeat;',
    'transition:opacity .45s cubic-bezier(.2,.7,.2,1),filter .45s cubic-bezier(.2,.7,.2,1);',
    'filter:drop-shadow(0 10px 40px rgba(0,0,0,.35));}',
    '.lxl-p.k{cursor:default;}',
    '.lxl-r{position:absolute;left:0;top:-20%;width:170%;height:140%;pointer-events:none;opacity:0;mix-blend-mode:screen;',
    'transform:translateX(-1.5%);transition:opacity .7s cubic-bezier(.2,.7,.2,1),transform 1.1s cubic-bezier(.2,.7,.2,1);}',
    '.lxl.on .lxl-r.vis{opacity:1;transform:none;}',
    '.lxl.on .lxl-p{opacity:.22;}',
    '.lxl.on .lxl-p.is{opacity:1;filter:none;}',
    '.lxl-s{position:absolute;left:0;top:74.5%;width:48%;pointer-events:none;overflow:hidden;',
    'font-family:"Google Sans","Be Vietnam Pro",system-ui,sans-serif;color:#ece4db;}',
    '.lxl-s i{display:block;font-style:normal;font-weight:600;font-size:clamp(9px,.72vw,11px);',
    'letter-spacing:.32em;color:var(--ac,#ff6a1a);margin:0 0 6px;}',
    '.lxl-s b{display:block;font-weight:400;font-size:clamp(12px,1.05vw,16px);line-height:1.35;letter-spacing:.01em;text-transform:none;}',
    '.lxl-s i,.lxl-s b{opacity:0;transform:translateY(-110%);transition:transform .55s cubic-bezier(.2,.8,.2,1),opacity .4s ease;}',
    '.lxl-s b{transition-delay:.06s;}',
    '.lxl-s.show i,.lxl-s.show b{opacity:1;transform:none;}',
    '@media (max-width:760px){.lxl-s{width:100%;top:104%;}}',
    '@media (prefers-reduced-motion:reduce){.lxl-r,.lxl-p,.lxl-s i,.lxl-s b{transition:none;}}'
  ].join('');
  var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);

  var wrap = document.createElement('span'); wrap.className = 'lxl';
  img.parentNode.insertBefore(wrap, img); wrap.appendChild(img);

  // Gate light: vet sang keo dai phia sau chu, ve mot lan moi khi doi chu
  var ray = document.createElement('canvas'); ray.className = 'lxl-r'; ray.setAttribute('aria-hidden', 'true');
  wrap.appendChild(ray);
  var BX = [[0, 426], [441, 890], [905, 1331], [1346, 1795]], TOPH = 335, IW = 1800, IH = 502;
  function drawRay(i) {
    var w = wrap.clientWidth, h = wrap.clientHeight; if (!w) return;
    var dpr = Math.min(2, window.devicePixelRatio || 1);
    var cw = w * 1.7, ch = h * 1.4, k = w / IW;
    ray.width = Math.round(cw * dpr); ray.height = Math.round(ch * dpr);
    var c = ray.getContext('2d'); c.setTransform(dpr, 0, 0, dpr, 0, 0); c.clearRect(0, 0, cw, ch);
    var x0 = BX[i][0], x1 = BX[i][1], dx = x0 * k, dy = h * 0.2, dw = (x1 - x0) * k, dh = TOPH * k;
    var ox = dx - dw * 0.5, oy = dy + dh * 0.4, N = 40;
    c.globalCompositeOperation = 'lighter';
    try { c.filter = 'blur(3px)'; } catch (e) {}
    for (var n = N; n >= 2; n--) {
      var f = n / N, s = 1 + f * 1.9, a = 0.04 * Math.pow(1 - f, 1.8);
      c.save(); c.globalAlpha = a;
      c.translate(ox, oy); c.scale(s, 1 + f * 0.6); c.translate(-ox, -oy);
      c.drawImage(img, x0, 0, x1 - x0, TOPH, dx, dy, dw, dh);
      c.restore();
    }
    // quang sang loang ra tu trong long chu, nhu anh sang lot qua khe cua
    try { c.filter = 'blur(18px)'; } catch (e) {}
    c.globalAlpha = 0.16; c.drawImage(img, x0, 0, x1 - x0, TOPH, dx, dy, dw, dh);
    c.globalAlpha = 1;
    // nhuom am nhe cho vet sang, chu khong lanh nhu ref
    c.filter = 'none'; c.globalCompositeOperation = 'source-atop';
    var g = c.createLinearGradient(dx, 0, dx + dw * 3, 0);
    g.addColorStop(0, 'rgba(255,246,236,.0)'); g.addColorStop(1, 'rgba(255,190,150,.3)');
    c.fillStyle = g; c.fillRect(0, 0, cw, ch);
  }

  var parts = COLS.map(function (c, i) {
    var p = document.createElement('span');
    p.className = 'lxl-p k'; p.style.clipPath = p.style.webkitClipPath = c.clip;
    p.setAttribute('aria-hidden', 'true'); p.dataset.i = i;
    wrap.appendChild(p); return p;
  });
  var studio = document.createElement('span');
  studio.className = 'lxl-p'; studio.style.clipPath = studio.style.webkitClipPath = 'inset(71.9% 0 0 0)';
  studio.setAttribute('aria-hidden', 'true'); wrap.appendChild(studio);

  var sl = document.createElement('span'); sl.className = 'lxl-s'; sl.setAttribute('aria-live', 'polite');
  sl.innerHTML = '<i></i><b></b>'; wrap.appendChild(sl);
  var tagEl = sl.firstChild, lineEl = sl.lastChild, cur = -1, t;

  function show(i) {
    if (i === cur) return;
    clearTimeout(t);
    parts.forEach(function (p, j) { p.classList.toggle('is', j === i); });
    wrap.classList.add('on');
    ray.classList.remove('vis'); drawRay(i); void ray.offsetWidth; ray.classList.add('vis');
    var go = function () {
      tagEl.textContent = COLS[i].tag; lineEl.textContent = COLS[i].line;
      void sl.offsetWidth; sl.classList.add('show');
    };
    if (cur >= 0) { sl.classList.remove('show'); t = setTimeout(go, 160); } else go();
    cur = i;
  }
  function hide() {
    clearTimeout(t); cur = -1;
    wrap.classList.remove('on'); sl.classList.remove('show'); ray.classList.remove('vis');
    parts.forEach(function (p) { p.classList.remove('is'); });
  }
  parts.forEach(function (p, i) {
    p.addEventListener('pointerenter', function (e) { if (e.pointerType !== 'touch') show(i); });
    p.addEventListener('click', function () { cur === i ? hide() : show(i); });
  });
  wrap.addEventListener('pointerleave', function (e) { if (e.pointerType !== 'touch') hide(); });
  document.addEventListener('click', function (e) { if (!wrap.contains(e.target)) hide(); });
})();
