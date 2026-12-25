/* Logo LXAM tren hero.
   Ra vao tung chu: chu do phat sang (loi trang, quang loang, vien sac am/lanh), anh sang tro theo chuot
   va tho nhe theo nhip rieng; ba chu con lai xam mo; ca trang toi nhe, chua mot vung quanh logo;
   slogan cua chu do truot xuong o hang duoi. Tach chu bang clip-path tren chinh anh wordmark. */
(function () {
  var img = document.querySelector('.hero-w');
  if (!img || img.dataset.lxl) return;
  img.dataset.lxl = 1;

  // Bien tung chu, do tu kenh alpha cua lxam-studio-wordmark.webp (1800x502)
  var IW = 1800, IH = 502, TOPH = 335, ROW = 28.1;
  var COLS = [
    { bx: [0, 426], clip: 'inset(0 75.94% ' + ROW + '% 0)',
      tag: 'LINH HỒN', line: 'Phần mềm chỉ là công cụ. Nghệ thuật mới là linh hồn của dự án.' },
    { bx: [441, 890], clip: 'inset(0 50.17% ' + ROW + '% 24.06%)',
      tag: 'XÚC CẢM', line: 'Hình đẹp chưa đủ. Phải chạm được tới cảm xúc người xem.' },
    { bx: [905, 1331], clip: 'inset(0 25.67% ' + ROW + '% 49.83%)',
      tag: 'ÁNH SÁNG', line: 'Nghệ thuật không chỉ là ánh sáng và màu sắc.' },
    { bx: [1346, 1795], clip: 'inset(0 0 ' + ROW + '% 74.33%)',
      tag: 'MỸ THUẬT', line: 'Nghệ thuật nằm ngay trong đời sống, chỉ cần chậm lại để thưởng lãm.' }
  ];
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;

  var E = 'cubic-bezier(.2,.7,.2,1)';
  var css = [
    'html,body{overflow-x:clip;}',
    '.lxl{position:relative;display:block;z-index:2;}',
    '.lxl>.hero-w{visibility:hidden;}',
    '.lxl-p{position:absolute;inset:0;background:url(' + JSON.stringify(img.currentSrc || img.src) + ') 0 0/100% 100% no-repeat;',
    'transition:opacity .6s ' + E + ',filter .6s ' + E + ';filter:drop-shadow(0 10px 40px rgba(0,0,0,.35));}',
    '.lxl.on .lxl-p{opacity:.16;filter:blur(1.2px);}',
    '.lxl.on .lxl-p.is{opacity:1;filter:none;}',
    '.lxl-g{position:absolute;left:-25%;top:-140%;width:150%;height:295%;pointer-events:none;opacity:0;',
    'mix-blend-mode:screen;transition:opacity .7s ' + E + ';}',
    '.lxl.on .lxl-g{opacity:1;}',
    '.lxl-dim{position:fixed;inset:0;z-index:9000;pointer-events:none;background:rgba(0,0,0,.5);opacity:0;',
    'transition:opacity .8s ' + E + ';}',
    '.lxl-dim.on{opacity:1;}',
    '.lxl-lift>*:not(.hero-h),.lxl-lift .hero-s{transition:opacity .8s ' + E + ';}',
    '.lxl-lift.lxl-up>*:not(.hero-h),.lxl-lift.lxl-up .hero-s{opacity:.4;}',
    '.lxl-s{position:absolute;left:0;top:74.5%;width:48%;pointer-events:none;overflow:hidden;',
    'font-family:"Google Sans","Be Vietnam Pro",system-ui,sans-serif;color:#ece4db;}',
    '.lxl-s i{display:block;font-style:normal;font-weight:600;font-size:clamp(9px,.72vw,11px);',
    'letter-spacing:.32em;color:var(--ac,#ff6a1a);margin:0 0 6px;}',
    '.lxl-s b{display:block;font-weight:400;font-size:clamp(12px,1.05vw,16px);line-height:1.35;letter-spacing:.01em;text-transform:none;}',
    '.lxl-s i,.lxl-s b{opacity:0;transform:translateY(-110%);transition:transform .55s cubic-bezier(.2,.8,.2,1),opacity .4s ease;}',
    '.lxl-s b{transition-delay:.06s;}',
    '.lxl-s.show i,.lxl-s.show b{opacity:1;transform:none;}',
    '@media (max-width:760px){.lxl-s{width:100%;top:auto;bottom:100%;padding-bottom:16px;}.lxl-s i,.lxl-s b{transform:translateY(-60%);}}',
    '@media (prefers-reduced-motion:reduce){.lxl-g,.lxl-p,.lxl-dim,.lxl-s i,.lxl-s b{transition:none;}}'
  ].join('');
  var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);

  var wrap = document.createElement('span'); wrap.className = 'lxl';
  img.parentNode.insertBefore(wrap, img); wrap.appendChild(img);

  // Lop toi cho ca trang, chua mot vung elip mem quanh logo
  var dim = document.createElement('div'); dim.className = 'lxl-dim'; dim.setAttribute('aria-hidden', 'true');
  document.body.appendChild(dim);
  // Nang khoi hero len tren lop toi de chi logo sang, phan con lai cua trang toi di
  var lift = wrap.closest('.hero-in') || wrap.parentNode, liftT;
  lift.classList.add('lxl-lift');
  function placeHole() {}
  function raise(on) {
    clearTimeout(liftT);
    if (on) { lift.style.position = lift.style.position || ''; lift.style.zIndex = '9001'; lift.classList.add('lxl-up'); }
    else { lift.classList.remove('lxl-up'); liftT = setTimeout(function () { if (cur < 0) lift.style.zIndex = ''; }, 850); }
  }

  var parts = COLS.map(function (c, i) {
    var p = document.createElement('span');
    p.className = 'lxl-p'; p.style.clipPath = p.style.webkitClipPath = c.clip;
    p.setAttribute('aria-hidden', 'true'); wrap.appendChild(p); return p;
  });
  var studio = document.createElement('span');
  studio.className = 'lxl-p'; studio.style.clipPath = studio.style.webkitClipPath = 'inset(71.9% 0 0 0)';
  studio.setAttribute('aria-hidden', 'true'); wrap.appendChild(studio);

  // Canvas phat sang, nam tren chu, cong sang (screen)
  var gl = document.createElement('canvas'); gl.className = 'lxl-g'; gl.setAttribute('aria-hidden', 'true');
  wrap.appendChild(gl);
  var g = gl.getContext('2d');

  var sl = document.createElement('span'); sl.className = 'lxl-s'; sl.setAttribute('aria-live', 'polite');
  sl.innerHTML = '<i></i><b></b>'; wrap.appendChild(sl);
  var tagEl = sl.firstChild, lineEl = sl.lastChild;

  // Sprite cho tung chu: ban sac net va cac lop loang, ve san mot lan theo kich thuoc hien tai
  var SP = {}, spW = 0;
  function mk(w, h) { var c = document.createElement('canvas'); c.width = w; c.height = h; return c; }
  function sprites(i) {
    var w = wrap.clientWidth; if (!w) return null;
    if (spW !== w) { SP = {}; spW = w; }
    if (SP[i]) return SP[i];
    var k = w / IW, b = COLS[i].bx, lw = (b[1] - b[0]) * k, lh = TOPH * k;
    var pad = Math.ceil(lw * 0.6), cw = Math.ceil(lw + pad * 2), ch = Math.ceil(lh + pad * 2);
    function layer(blur, tint) {
      var c = mk(cw, ch), x = c.getContext('2d');
      if (blur) x.filter = 'blur(' + blur + 'px)';
      x.drawImage(img, b[0], 0, b[1] - b[0], TOPH, pad, pad, lw, lh);
      if (tint) { x.filter = 'none'; x.globalCompositeOperation = 'source-in'; x.fillStyle = tint; x.fillRect(0, 0, cw, ch); }
      return c;
    }
    var s = lh / 100;   // do loang theo co chu
    SP[i] = {
      pad: pad, lw: lw, lh: lh, cw: cw, ch: ch,
      core: layer(0.6 * s),
      warm: layer(2.2 * s, 'rgb(255,150,70)'),
      cool: layer(2.2 * s, 'rgb(150,195,255)'),
      b1: layer(5 * s), b2: layer(16 * s), b3: layer(42 * s, 'rgb(255,236,220)'),
      tmp: mk(cw, ch),
      r1: rays(lw, lh, 11), r2: rays(lw, lh, 37)
    };
    return SP[i];
  }

  // God light: chum tia sang mo toa len tu sau chu. Hai ban ngau nhien khac nhau, hoa qua lai cho tia tu doi.
  function rnd(seed) { var x = seed; return function () { x = (x * 16807) % 2147483647; return (x - 1) / 2147483646; }; }
  function rays(lw, lh, seed) {
    var R = rnd(seed), RW = Math.ceil(lw * 2.6), RH = Math.ceil(lh * 2.6), c = mk(RW, RH), x = c.getContext('2d');
    var ox = RW / 2, oy = RH * 0.85, rad = Math.min(ox, oy) * 0.96;
    x.filter = 'blur(' + Math.max(3, lw * 0.045).toFixed(1) + 'px)';
    x.globalCompositeOperation = 'lighter';
    for (var n = 0; n < 34; n++) {
      var a = -Math.PI / 2 + (R() - 0.5) * Math.PI * 0.62, sp = 0.012 + R() * 0.05, len = rad * (0.45 + R() * 0.45);
      var gr = x.createRadialGradient(ox, oy, 0, ox, oy, len);
      var al = 0.07 + R() * 0.13;
      gr.addColorStop(0, 'rgba(255,232,200,' + al + ')'); gr.addColorStop(0.4, 'rgba(255,226,190,' + (al * 0.45) + ')');
      gr.addColorStop(1, 'rgba(255,220,180,0)');
      x.fillStyle = gr; x.beginPath(); x.moveTo(ox, oy);
      x.lineTo(ox + Math.cos(a - sp) * len, oy + Math.sin(a - sp) * len);
      x.lineTo(ox + Math.cos(a + sp) * len, oy + Math.sin(a + sp) * len); x.closePath(); x.fill();
    }
    // mat na tron mem: moi tia tan dan truoc khi cham mep, khong con vet cat
    x.filter = 'none'; x.globalCompositeOperation = 'destination-in';
    var m = x.createRadialGradient(ox, oy, 0, ox, oy, rad);
    m.addColorStop(0, 'rgba(0,0,0,1)'); m.addColorStop(0.55, 'rgba(0,0,0,.6)'); m.addColorStop(1, 'rgba(0,0,0,0)');
    x.fillStyle = m; x.fillRect(0, 0, RW, RH);
    c.ox = ox; c.oy = oy; return c;
  }
  // Hat bui sang troi lo lung trong vung sang, nhap nhay theo nhip rieng tung hat
  var dust = [], dustFor = -1;
  function seedDust(S) {
    dust = [];
    for (var n = 0; n < 90; n++) dust.push(spawn(S, true));
  }
  function spawn(S, any) {
    var W = S.lw * 2.4, H = S.lh * 2.6;
    return {
      x: (Math.random() - 0.5) * W, y: any ? -Math.random() * H + S.lh * 0.6 : S.lh * 0.6 + Math.random() * S.lh * 0.2,
      vx: (Math.random() - 0.5) * 0.12, vy: -(0.04 + Math.random() * 0.16),
      r: 0.7 + Math.random() * Math.random() * 2.2, ph: Math.random() * 6.28, f: 0.8 + Math.random() * 2.6,
      W: W, H: H
    };
  }

  var cur = -1, t, raf = 0, mx = 0, my = 0, tx = 0, ty = 0, t0 = performance.now();
  function frame(now) {
    raf = 0; if (cur < 0) return;
    var S = sprites(cur); if (!S) return;
    var w = wrap.clientWidth, h = wrap.clientHeight, k = w / IW;
    var GW = w * 1.5, GH = h * 2.95;
    if (gl.width !== Math.round(GW) || gl.height !== Math.round(GH)) { gl.width = Math.round(GW); gl.height = Math.round(GH); }
    // muot theo chuot
    mx += (tx - mx) * 0.08; my += (ty - my) * 0.08;
    var tt = (now - t0) / 1000;
    // nhip tho rieng: hai song cham chong len nhau, bien do nho
    var p = reduce ? 1 : 0.86 + 0.1 * Math.sin(tt * 2.1) + 0.04 * Math.sin(tt * 3.7 + 1.3);
    var ox = w * 0.25 + COLS[cur].bx[0] * k - S.pad, oy = h * 1.4 - S.pad;
    g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, gl.width, gl.height);
    g.globalCompositeOperation = 'lighter';
    // quang loang lon, troi theo chuot
    g.globalAlpha = 0.34 * p; g.drawImage(S.b3, ox + mx * S.lw * 0.08, oy + my * S.lh * 0.08);
    g.globalAlpha = 0.42 * p; g.drawImage(S.b2, ox + mx * S.lw * 0.04, oy + my * S.lh * 0.04);
    g.globalAlpha = 0.55 * p; g.drawImage(S.b1, ox + mx * S.lw * 0.015, oy + my * S.lh * 0.015);
    // vien sac: am phia xa nguon sang, lanh phia gan
    var d = Math.max(1, S.lh * 0.012);
    g.globalAlpha = 0.55; g.drawImage(S.warm, ox - d - mx * d, oy - my * d * 0.5);
    g.globalAlpha = 0.5; g.drawImage(S.cool, ox + d - mx * d, oy - my * d * 0.5);
    // diem sang theo chuot, chi nam quanh hinh chu
    var tc = S.tmp.getContext('2d');
    tc.globalCompositeOperation = 'copy'; tc.globalAlpha = 1; tc.drawImage(S.b1, 0, 0);
    tc.globalCompositeOperation = 'source-in';
    var hx = S.pad + S.lw * (0.5 + mx * 0.5), hy = S.pad + S.lh * (0.5 + my * 0.5);
    var rg = tc.createRadialGradient(hx, hy, 0, hx, hy, S.lw * 0.7);
    rg.addColorStop(0, 'rgba(255,255,255,1)'); rg.addColorStop(1, 'rgba(255,255,255,0)');
    tc.fillStyle = rg; tc.fillRect(0, 0, S.cw, S.ch);
    g.globalAlpha = 0.6 * p; g.drawImage(S.tmp, ox, oy);
    // god light: hai lop tia hoa qua lai, nghieng nhe theo chuot
    var cxL = ox + S.pad + S.lw / 2, cyL = oy + S.pad + S.lh * 0.78;
    var mixr = 0.5 + 0.5 * Math.sin(tt * 0.45) * Math.sin(tt * 0.27 + 0.8);
    var fl = reduce ? 1 : 0.88 + 0.12 * Math.sin(tt * 5.3) * Math.sin(tt * 1.7 + 2.1);   // lap loe nhe nhu anh sang qua suong
    g.save(); g.translate(cxL + mx * S.lw * 0.05, cyL); g.rotate(mx * 0.06 + Math.sin(tt * 0.3) * 0.015);
    g.globalAlpha = 0.32 * p * fl * (0.35 + 0.65 * mixr); g.drawImage(S.r1, -S.r1.ox, -S.r1.oy);
    g.globalAlpha = 0.32 * p * fl * (0.35 + 0.65 * (1 - mixr)); g.drawImage(S.r2, -S.r2.ox, -S.r2.oy);
    g.restore();
    // hat bui sang
    for (var q = 0; q < 0; q++) {   // bo hat bui sang
      var o = dust[q];
      if (!reduce) { o.x += o.vx + Math.sin(tt * 0.7 + o.ph) * 0.05; o.y += o.vy; }
      if (o.y < -o.H + S.lh * 0.6 || Math.abs(o.x) > o.W / 2) { dust[q] = o = spawn(S, false); }
      var fall = Math.max(0, 1 - Math.hypot(o.x / (o.W * 0.5), (o.y - S.lh * 0.1) / (o.H * 0.55)));
      var tw = 0.5 + 0.5 * Math.sin(tt * o.f + o.ph), al = (0.12 + 0.88 * tw * tw * tw) * fall * 1.0 * p;
      if (al < 0.02) continue;
      g.globalAlpha = al; g.fillStyle = '#fff3e4';
      g.beginPath(); g.arc(cxL + o.x, cyL - S.lh * 0.28 + o.y, o.r, 0, 6.2832); g.fill();
      g.globalAlpha = al * 0.25; g.beginPath(); g.arc(cxL + o.x, cyL - S.lh * 0.28 + o.y, o.r * 3.2, 0, 6.2832); g.fill();
    }
    // loi chu
    g.globalAlpha = 0.9; g.drawImage(S.core, ox, oy);
    placeHole();
    if (!reduce) raf = requestAnimationFrame(frame);
  }
  function kick() { if (!raf) raf = requestAnimationFrame(frame); }

  function show(i) {
    if (i === cur) return;
    clearTimeout(t);
    parts.forEach(function (p, j) { p.classList.toggle('is', j === i); });
    wrap.classList.add('on'); raise(true); dim.classList.add('on');
    var go = function () {
      tagEl.textContent = COLS[i].tag; lineEl.textContent = COLS[i].line;
      void sl.offsetWidth; sl.classList.add('show');
    };
    if (cur >= 0) { sl.classList.remove('show'); t = setTimeout(go, 160); } else go();
    cur = i; kick();
  }
  function hide() {
    clearTimeout(t); cur = -1;
    wrap.classList.remove('on'); sl.classList.remove('show'); dim.classList.remove('on'); raise(false);
    parts.forEach(function (p) { p.classList.remove('is'); });
  }
  function track(e) {
    if (cur < 0) return;
    var r = wrap.getBoundingClientRect(), b = COLS[cur].bx;
    var cx = r.left + r.width * (b[0] + b[1]) / 2 / IW, cy = r.top + r.height * (TOPH / 2) / IH;
    var hw = r.width * (b[1] - b[0]) / 2 / IW, hh = r.height * (TOPH / 2) / IH;
    tx = Math.max(-1, Math.min(1, (e.clientX - cx) / hw));
    ty = Math.max(-1, Math.min(1, (e.clientY - cy) / hh));
    kick();
  }

  // Vung bat chuot: moi cot chu mot vung, theo dung clip cua chu
  COLS.forEach(function (c, i) {
    var z = document.createElement('span');
    z.style.cssText = 'position:absolute;inset:0;cursor:default;';
    z.style.clipPath = z.style.webkitClipPath = c.clip;
    z.setAttribute('aria-hidden', 'true');
    z.addEventListener('pointerenter', function (e) { if (e.pointerType !== 'touch') { show(i); track(e); } });
    z.addEventListener('pointerup', function (e) { if (e.pointerType === 'touch') { cur === i ? hide() : show(i); } });
    wrap.appendChild(z);
  });
  wrap.addEventListener('pointermove', track);
  wrap.addEventListener('pointerleave', function (e) { if (e.pointerType !== 'touch') hide(); });
  document.addEventListener('click', function (e) { if (!wrap.contains(e.target)) hide(); });
  window.addEventListener('scroll', function () { if (cur >= 0) placeHole(); }, { passive: true });
})();
