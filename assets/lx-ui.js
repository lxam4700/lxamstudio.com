/* LXAM UI: nut cuon len dau trang + thanh dang ky co dinh (mobile).
   Tu chen style va markup, khong phu thuoc lx.css. */
(function () {
  if (window.__lxui) return;
  window.__lxui = 1;

  var CSS = [
    '.lxui-top{position:fixed;right:clamp(14px,2.4vw,26px);bottom:clamp(14px,2.4vw,26px);',
    'width:46px;height:46px;border-radius:50%;z-index:70;display:flex;align-items:center;justify-content:center;',
    'border:1px solid rgba(255,255,255,.2);background:rgba(0,0,0,.82);color:#ece4db;',
    '-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px);cursor:pointer;padding:0;',
    'opacity:0;visibility:hidden;transform:translateY(10px);',
    'transition:opacity .25s ease,transform .25s ease,visibility .25s,border-color .2s ease;}',
    '.lxui-top.on{opacity:1;visibility:visible;transform:none;}',
    '.lxui-top:hover{border-color:rgba(255,122,26,.65);color:#fff;}',
    '.lxui-top:focus-visible{outline:2px solid #ff7a1a;outline-offset:3px;}',
    '.lxui-top svg{width:17px;height:17px;display:block;}',

    '.lxui-bar,.lxui-top{font-family:\'Google Sans\',\'Be Vietnam Pro\',system-ui,-apple-system,sans-serif;}',
    '.lxui-bar{position:fixed;left:0;right:0;bottom:0;z-index:69;display:none;',
    'gap:10px;align-items:center;padding:10px clamp(12px,4vw,18px) calc(10px + env(safe-area-inset-bottom));',
    'background:#000000;box-shadow:0 -14px 30px rgba(0,0,0,.55);',
    'border-top:1px solid rgba(255,255,255,.12);',
    'transform:translateY(110%);transition:transform .28s ease;}',
    '.lxui-bar.on{transform:none;}',
    '.lxui-bar .lxui-txt{flex:1;min-width:0;}',
    '.lxui-bar .lxui-t1{font-family:\'Unbounded\',sans-serif;font-size:11.5px;font-weight:600;color:#fff;line-height:1.35;',
    'white-space:nowrap;overflow:hidden;text-overflow:ellipsis;}',
    '.lxui-bar .lxui-t2{font-size:11px;color:#9a9088;line-height:1.35;margin-top:2px;',
    'white-space:nowrap;overflow:hidden;text-overflow:ellipsis;}',
    '.lxui-cta{flex:0 0 auto;display:inline-flex;align-items:center;justify-content:center;',
    'padding:12px 20px;border-radius:999px;font-size:13.5px;font-weight:600;text-decoration:none;',
    'color:#140c06;background:#ff7a1a;white-space:nowrap;}',
    '.lxui-cta:focus-visible{outline:2px solid #fff;outline-offset:2px;}',

    '@media (max-width:820px){',
    '  .lxui-bar{display:flex;}',
    '  body{padding-bottom:74px;}',
    '  .lxui-top{bottom:calc(74px + env(safe-area-inset-bottom));width:42px;height:42px;}',
    '}',
    '@media (prefers-reduced-motion:reduce){',
    '  .lxui-top,.lxui-bar{transition:none;}',
    '}'
  ].join('');

  var st = document.createElement('style');
  st.textContent = CSS;
  document.head.appendChild(st);

  // --- nut cuon len dau trang -------------------------------------------
  var top = document.createElement('button');
  top.type = 'button';
  top.className = 'lxui-top';
  top.setAttribute('aria-label', 'Lên đầu trang');
  top.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" ' +
    'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' +
    '<path d="M12 19V5"></path><path d="M5 12l7-7 7 7"></path></svg>';
  top.addEventListener('click', function () {
    var soft = !window.matchMedia || !window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    window.scrollTo({ top: 0, behavior: soft ? 'smooth' : 'auto' });
  });

  // --- thanh dang ky co dinh --------------------------------------------
  var onPage = document.getElementById('dangky');
  var bar = document.createElement('div');
  bar.className = 'lxui-bar';
  bar.innerHTML =
    '<div class="lxui-txt">' +
    '<div class="lxui-t1">Khoá Blender 3D tại LXAM</div>' +
    '<div class="lxui-t2">Năm thẻ hội viên, từ 5tr tới trọn đời 30tr</div>' +
    '</div>' +
    '<a class="lxui-cta" href="' + (onPage ? '#dangky' : 'lo-trinh.html#dangky') + '">Đăng ký →</a>';

  function mount() {
    document.body.appendChild(bar);
    document.body.appendChild(top);
    onScroll();
  }

  // an thanh dang ky khi form ghi danh dang hien tren man hinh
  var formVisible = false;
  if (onPage && 'IntersectionObserver' in window) {
    new IntersectionObserver(function (es) {
      formVisible = es[0].isIntersecting;
      apply();
    }, { threshold: 0 }).observe(onPage);
  }

  var y = 0;
  function apply() {
    top.classList.toggle('on', y > 700);
    bar.classList.toggle('on', y > 400 && !formVisible);
  }
  var tick = false;
  function onScroll() {
    y = window.pageYOffset || document.documentElement.scrollTop || 0;
    if (tick) return;
    tick = true;
    requestAnimationFrame(function () { tick = false; apply(); });
  }

  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', onScroll, { passive: true });

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', mount);
  } else {
    mount();
  }
})();

/* Microsoft Clarity · theo dõi hành vi người dùng (project zrz3wzi6ce) */
(function(c,l,a,r,i,t,y){
  if(c[a]) return;
  c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};
  t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;
  y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);
})(window,document,"clarity","script","zrz3wzi6ce");

/* Menu gọn: thanh nổi kính, lối tắt có icon, nút + xổ bảng menu (thanh sáng chạy theo chuột) */
(function () {
  if (window.__lxmenu) return;
  window.__lxmenu = 1;
  var SP = 'cubic-bezier(.32,1.42,.5,1)', OUT = 'cubic-bezier(.2,.8,.2,1)';
  var CUR = 'background:linear-gradient(90deg,rgba(255,122,26,.26),rgba(255,122,26,.05));box-shadow:inset 0 0 0 1px rgba(255,150,80,.45),inset 0 1px 0 rgba(255,220,190,.18),0 0 22px -6px rgba(255,122,26,.6);color:#fff;';
  var CSS = [
    '.lxm-fab{position:relative;width:44px;height:44px;border:0;border-radius:50%;cursor:pointer;flex:none;padding:0;',
    'background:rgba(255,122,26,.78);-webkit-backdrop-filter:blur(14px) saturate(1.4);backdrop-filter:blur(14px) saturate(1.4);',
    'box-shadow:inset 0 0 0 1px rgba(255,190,140,.45),inset 0 1px 0 rgba(255,225,200,.35),0 6px 18px -8px rgba(255,122,26,.55);',
    'transition:transform .35s ' + SP + ',background .25s;}',
    '.lxm-fab:hover{background:rgba(255,122,26,.9);transform:scale(1.05);}.lxm-fab:active{transform:scale(.94);}',
    '.lxm-fab:focus-visible{outline:2px solid #fff;outline-offset:4px;}',
    '.lxm-fab i{position:absolute;left:50%;top:50%;width:18px;height:1.8px;margin:-.9px 0 0 -9px;background:#fff;border-radius:2px;transition:transform .55s ' + SP + ',opacity .25s ease,width .35s ease;}',
    '.lxm-fab i:nth-child(1){transform:translateY(-6px);}.lxm-fab i:nth-child(3){transform:translateY(6px);width:12px;}',
    '.lxm-fab:hover i:nth-child(3){width:18px;}',
    '.lxm-open .lxm-fab{background:rgba(255,122,26,.62);}',
    '.lxm-open .lxm-fab i:nth-child(1){transform:rotate(45deg);}.lxm-open .lxm-fab i:nth-child(2){opacity:0;transform:scaleX(.2);}.lxm-open .lxm-fab i:nth-child(3){transform:rotate(-45deg);width:18px;}',
    /* lối tắt giữa thanh */
    '.lxm-quick{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);display:flex;gap:clamp(18px,3vw,44px);}',
    '.lxm-q{position:relative;z-index:1;display:flex;align-items:center;height:40px;',
    'font-size:13.5px;font-weight:500;letter-spacing:.02em;color:rgba(242,235,228,.62);text-decoration:none;white-space:nowrap;transition:color .25s;}',
    '.lxm-q svg{display:none;}',
    '.lxm-q:hover{color:#fff;}',
    '.lxm-q.cur{color:#fff;}',
    '.lxm-qcur{position:absolute;z-index:0;bottom:2px;left:0;height:2px;border-radius:2px;pointer-events:none;opacity:0;background:#ff7a1a;box-shadow:0 0 12px rgba(255,122,26,.9),0 0 3px rgba(255,122,26,1);',
    'transition:transform .55s ' + SP + ',width .55s ' + SP + ',opacity .2s;}',
    '.lxm-qhl{position:absolute;z-index:0;bottom:2px;left:0;height:1px;pointer-events:none;opacity:0;',
    'background:rgba(255,255,255,.35);transition:transform .45s ' + SP + ',width .45s ' + SP + ',opacity .2s;}',
    '@media (max-width:980px){.lxm-quick{gap:18px;}.lxm-q{font-size:12.5px;}}',
    '@media (max-width:820px){.lxm-quick{display:none;}}',
    /* bảng xổ ra */
    '.lxnav{z-index:220;}',
    '.lxm-ov{position:fixed;inset:0;z-index:215;background:rgba(0,0,0,.5);-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px);opacity:0;visibility:hidden;transition:opacity .45s ease,visibility 0s .45s;}',
    '.lxm-on .lxm-ov{opacity:1;visibility:visible;transition:opacity .45s ease,visibility 0s;}',
    '.lxm-panel{position:fixed;top:12px;left:12px;bottom:12px;width:min(340px,calc(100vw - 76px));padding:14px 12px;border-radius:28px;z-index:230;overflow:auto;',
    'font-family:\'Google Sans\',\'Be Vietnam Pro\',system-ui,sans-serif;text-align:left;',
    'background:rgba(20,20,20,.9);-webkit-backdrop-filter:blur(26px) saturate(1.5);backdrop-filter:blur(26px) saturate(1.5);',
    'box-shadow:inset 0 0 0 1px rgba(255,255,255,.1),inset 0 1px 0 rgba(255,255,255,.14),30px 0 80px -20px rgba(0,0,0,.9);',
    'transform:translateX(calc(-100% - 24px));visibility:hidden;transition:transform .5s ' + OUT + ',visibility 0s .5s;}',
    '.lxm-on .lxm-panel{transform:none;visibility:visible;transition:transform .65s ' + SP + ',visibility 0s;}',
    '.lxm-hd{display:flex;align-items:center;gap:12px;padding:8px 10px 18px;margin-bottom:6px;border-bottom:1px solid rgba(255,255,255,.07);}',
    '.lxm-hd img{width:34px;height:34px;}',
    '.lxm-hd b{font-family:\'Unbounded\',sans-serif;font-weight:600;font-size:15px;letter-spacing:.06em;color:#fff;}',
    '.lxm-hd small{display:block;font-size:11px;color:#8d8580;letter-spacing:.04em;margin-top:2px;font-weight:400;font-family:\'Google Sans\',sans-serif;}',
    '.lxm-grp{font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:#6f6862;padding:12px 16px 6px;}',
    '.lxm-list{position:relative;list-style:none;padding:0;margin:0;}',
    '.lxm-hl{position:absolute;left:0;right:0;top:0;height:52px;border-radius:18px;pointer-events:none;opacity:0;',
    'background:rgba(255,255,255,.075);box-shadow:inset 0 0 0 1px rgba(255,255,255,.05),inset 0 1px 0 rgba(255,255,255,.07);',
    'transition:transform .45s ' + SP + ',height .45s ' + SP + ',opacity .2s ease;}',
    '.lxm-item{position:relative;display:flex;align-items:center;gap:16px;height:52px;padding:0 16px;border-radius:18px;',
    'font-size:16px;font-weight:400;letter-spacing:0;color:#e7e0d9;text-decoration:none;outline:none;',
    'opacity:0;transform:translateY(8px);transition:opacity .3s ease,transform .45s ' + SP + ',color .2s;}',
    '.lxm-on .lxm-item{opacity:1;transform:none;transition-delay:calc(var(--i)*28ms + 80ms);}',
    '.lxm-item svg{width:22px;height:22px;flex:none;color:#9a918a;transition:color .2s;}',
    '.lxm-item.on{color:#fff;}.lxm-item.on svg{color:#ff9a4d;}',
    '.lxm-item.cur{' + CUR + '}.lxm-item.cur svg{color:#ffb77f;}',
    '.lxm-item small{margin-left:auto;font-size:12px;color:#6f6862;}',
    '.lxnav .lxnav-actions .lxcta{color:#fff;letter-spacing:.06em;}',
    '.lxm-sep{height:1px;margin:8px 14px;background:rgba(255,255,255,.07);}',
    '@media (prefers-reduced-motion:reduce){.lxm-panel,.lxm-item,.lxm-hl,.lxm-qhl,.lxm-fab i{transition:none!important;}}'
  ].join('');

  var P = {
    course:'M2 9l10-5 10 5-10 5z M6 11v5c0 1.5 2.7 3 6 3s6-1.5 6-3v-5',
    path:'M6 18a2 2 0 1 1-4 0 2 2 0 0 1 4 0z M22 6a2 2 0 1 1-4 0 2 2 0 0 1 4 0z M6 18c6 0 2-12 12-12',
    play:'M3 5h18v12H3z M10 8.5l4.5 2.5-4.5 2.5z M8 21h8',
    book:'M5 4.5A1.5 1.5 0 0 1 6.5 3H19v15H6.5A1.5 1.5 0 0 0 5 19.5z M5 19.5A1.5 1.5 0 0 0 6.5 21H19 M9 7h6',
    image:'M3 4h18v16H3z M3 16l5-5 5 5 3-3 5 5 M15.5 8.5h.01',
    star:'M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z',
    pen:'M4 20h4L19 9l-4-4L4 16z M13 7l4 4',
    user:'M12 12a4 4 0 1 0 0-8 4 4 0 0 0 0 8z M4 21c1-4 4-6 8-6s7 2 8 6',
    bag:'M3 7h18v13H3z M8 7V5.5A1.5 1.5 0 0 1 9.5 4h5A1.5 1.5 0 0 1 16 5.5V7 M3 12h18',
    chat:'M4 5h16v11H9l-5 4z M8.5 10.5h.01 M12 10.5h.01 M15.5 10.5h.01'
  };
  function ic(n) {
    return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="' + P[n] + '"/></svg>';
  }

  function mount() {
    var nav = document.querySelector('.lxnav'), acts = nav && nav.querySelector('.lxnav-actions');
    if (!nav || !acts || nav.querySelector('.lxm-fab')) return;
    var file = (location.pathname.split('/').pop() || 'index.html');
    if (file === 'vao-hoc.html' || file === 'hoc-thu.html') file = 'hoc-vien.html';
    var home = file === 'index.html' ? '' : 'index.html';
    var MENU = [
      ['Learn', [['Courses','khoa-hoc.html','course'],['Pricing','lo-trinh.html','path'],['Classroom','hoc-vien.html','play','Enter'],['Handbook','cam-nang.html','book']]],
      ['Studio', [['Portfolio',home + '#portfolio','image'],['Student Work','du-an-hoc-vien.html','star'],['Blog','blog.html','pen'],['About Us','ve-chung-toi.html','user'],['Careers','nghe-nghiep.html','bag'],['Contact',home + '#lienhe','chat']]]
    ];
    var QUICK = [['Courses','khoa-hoc.html','course'],['Portfolio',home + '#portfolio','image'],['Blog','blog.html','pen'],['Classroom','hoc-vien.html','play']];
    var li = nav.querySelector('.lxlogo-icon'); if (li && /logo-lxam\.png/.test(li.getAttribute('src') || '')) li.setAttribute('src', li.getAttribute('src').replace('logo-lxam.png', 'logo-mark.png'));
    var bk = nav.querySelector('.lxnav-actions .lxcta'); if (bk) bk.textContent = 'ĐĂNG KÝ';
    var cur = function (h) { return h === file || (file !== 'blog.html' && h === 'blog.html' && /^(blog-|bai-viet)/.test(file)); };

    var st = document.createElement('style'); st.textContent = CSS; document.head.appendChild(st);

    /* lối tắt có icon thay cho dãy chữ cũ */
    var links = nav.querySelector('.lxnav-links');
    var q = document.createElement('nav');
    q.className = 'lxm-quick'; q.setAttribute('aria-label', 'Lối tắt');
    q.innerHTML = '<span class="lxm-qhl"></span>' + QUICK.map(function (it) {
      return '<a class="lxm-q' + (cur(it[1]) ? ' cur" aria-current="page' : '') + '" href="' + it[1] + '" title="' + it[0] + '">' + ic(it[2]) + '<span>' + it[0] + '</span></a>';
    }).join('');
    if (links) links.parentNode.replaceChild(q, links); else nav.insertBefore(q, acts);
    var qhl = q.querySelector('.lxm-qhl');
    /* khối cam trượt sang mục được bấm, sang trang mới thì trượt tiếp từ chỗ cũ */
    var qc = document.createElement('span'); qc.className = 'lxm-qcur'; q.insertBefore(qc, q.firstChild);
    var qs = [].slice.call(q.querySelectorAll('.lxm-q'));
    function place(a, anim) {
      if (!anim) qc.style.transition = 'none';
      qc.style.transform = 'translateX(' + a.offsetLeft + 'px)'; qc.style.width = a.offsetWidth + 'px'; qc.style.opacity = '1';
      if (!anim) { void qc.offsetWidth; qc.style.transition = ''; }
    }
    function sync() {
      var c = q.querySelector('.lxm-q.cur');
      if (!c) { qc.style.opacity = '0'; return; }
      var from = null;
      try { from = JSON.parse(sessionStorage.getItem('lxq') || 'null'); sessionStorage.removeItem('lxq'); } catch (e) {}
      if (from && getComputedStyle(c.querySelector('span')).display !== 'none') {
        qc.style.transition = 'none'; qc.style.transform = 'translateX(' + from.x + 'px)'; qc.style.width = from.w + 'px'; qc.style.opacity = '1';
        void qc.offsetWidth; qc.style.transition = '';
        requestAnimationFrame(function () { place(c, true); });
      } else place(c, false);
    }
    qs.forEach(function (a) {
      a.addEventListener('click', function (e) {
        if (e.metaKey || e.ctrlKey || e.shiftKey || e.button || a.classList.contains('cur')) return;
        var url = new URL(a.href, location.href);
        if (url.pathname === location.pathname) return;
        e.preventDefault();
        var x = qc.style.opacity === '1' ? parseFloat(qc.style.transform.replace(/[^0-9.\-]/g, '')) || 0 : a.offsetLeft;
        try { sessionStorage.setItem('lxq', JSON.stringify({ x: a.offsetLeft, w: a.offsetWidth })); } catch (er) {}
        if (qc.style.opacity !== '1') place(a, false); else place(a, true);
        qs.forEach(function (o) { o.classList.toggle('cur', o === a); });
        qhl.style.opacity = '0';
        setTimeout(function () { location.href = a.href; }, 320);
      });
    });
    sync();
    /* thanh trong suốt ở đầu trang, cuộn xuống thì thành kính */
    var onS = function () { nav.classList.toggle('lxm-s', (window.pageYOffset || 0) > 24); };
    onS(); window.addEventListener('scroll', onS, { passive: true });
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { var c = q.querySelector('.lxm-q.cur'); if (c) place(c, false); });
    window.addEventListener('resize', function () { var c = q.querySelector('.lxm-q.cur'); if (c) place(c, false); });
    [].forEach.call(q.querySelectorAll('.lxm-q'), function (a) {
      a.addEventListener('pointerenter', function () {
        if (qhl.style.opacity !== '1') { qhl.style.transition = 'none'; qhl.style.transform = 'translateX(' + a.offsetLeft + 'px)'; qhl.style.width = a.offsetWidth + 'px'; void qhl.offsetWidth; qhl.style.transition = ''; }
        qhl.style.transform = 'translateX(' + a.offsetLeft + 'px)'; qhl.style.width = a.offsetWidth + 'px';
        qhl.style.opacity = a.classList.contains('cur') ? '0' : '1';
      });
    });
    q.addEventListener('pointerleave', function () { qhl.style.opacity = '0'; });

    /* nút + và bảng menu */
    var n = 0, html = '';
    MENU.forEach(function (g, gi) {
      if (gi) html += '<div class="lxm-sep"></div>';
      html += '<div class="lxm-grp">' + g[0] + '</div><ul class="lxm-list" role="none"><span class="lxm-hl"></span>';
      g[1].forEach(function (it) {
        var c = cur(it[1]);
        html += '<li role="none"><a class="lxm-item' + (c ? ' cur' : '') + '" role="menuitem" href="' + it[1] + '" style="--i:' + (n++) + '"' +
          (c ? ' aria-current="page"' : '') + '>' + ic(it[2]) + '<span>' + it[0] + '</span>' + (it[3] ? '<small>' + it[3] + '</small>' : '') + '</a></li>';
      });
      html += '</ul>';
    });
    var fab = document.createElement('button');
    fab.type = 'button'; fab.className = 'lxm-fab';
    fab.setAttribute('aria-label', 'Open menu'); fab.setAttribute('aria-expanded', 'false'); fab.setAttribute('aria-controls', 'lxm-panel');
    fab.innerHTML = '<i></i><i></i><i></i>';
    nav.insertBefore(fab, nav.firstChild);
    var panel = document.createElement('div');
    panel.className = 'lxm-panel'; panel.id = 'lxm-panel'; panel.setAttribute('role', 'menu'); panel.setAttribute('aria-label', 'Menu');
    panel.innerHTML = html;
    panel.insertAdjacentHTML('afterbegin', '<div class="lxm-hd"><img src="assets/logo-mark.png" alt=""><div><b>LXAM STUDIO</b><small>3D Visual Art &amp; Academy</small></div></div>');
    var ov = document.createElement('div'); ov.className = 'lxm-ov';
    document.body.appendChild(ov); document.body.appendChild(panel);

    var items = [].slice.call(panel.querySelectorAll('.lxm-item')), lists = [].slice.call(panel.querySelectorAll('.lxm-list'));
    function focusItem(el) {
      items.forEach(function (i) { i.classList.toggle('on', i === el); });
      lists.forEach(function (l) {
        var hl = l.querySelector('.lxm-hl');
        if (el && l.contains(el) && !el.classList.contains('cur')) {
          if (hl.style.opacity !== '1') { hl.style.transition = 'none'; hl.style.transform = 'translateY(' + el.offsetTop + 'px)'; void hl.offsetWidth; hl.style.transition = ''; }
          hl.style.transform = 'translateY(' + el.offsetTop + 'px)'; hl.style.height = el.offsetHeight + 'px'; hl.style.opacity = '1';
        } else hl.style.opacity = '0';
      });
    }
    items.forEach(function (i) {
      i.addEventListener('pointerenter', function () { focusItem(i); });
      i.addEventListener('focus', function () { focusItem(i); });
      i.addEventListener('click', function () { setOpen(false); });
    });
    panel.addEventListener('pointerleave', function () { focusItem(null); });
    function isOpen() { return nav.classList.contains('lxm-open'); }
    function setOpen(v) {
      nav.classList.toggle('lxm-open', v);
      document.documentElement.classList.toggle('lxm-on', v);
      fab.setAttribute('aria-expanded', v); fab.setAttribute('aria-label', v ? 'Close menu' : 'Open menu');
      if (!v) focusItem(null);
    }
    fab.addEventListener('click', function (e) { e.stopPropagation(); setOpen(!isOpen()); });
    document.addEventListener('click', function (e) { if (isOpen() && !panel.contains(e.target)) setOpen(false); });
    document.addEventListener('keydown', function (e) {
      if (!isOpen()) return;
      if (e.key === 'Escape') { setOpen(false); fab.focus(); }
      if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
        e.preventDefault();
        var k = items.indexOf(document.activeElement);
        var nx = e.key === 'ArrowDown' ? (k + 1) % items.length : (k <= 0 ? items.length - 1 : k - 1);
        items[nx].focus();
      }
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', mount); else mount();
})();

/* Dự án: nghiêng nhẹ theo chuột, bấm thì sáng lên rồi mới chuyển trang */
(function () {
  if (window.__lxproj) return;
  window.__lxproj = 1;
  var calm = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function init() {
    if (!calm && window.matchMedia('(hover:hover)').matches) {
      [].forEach.call(document.querySelectorAll('.pk-it'), function (el) {
        el.addEventListener('pointermove', function (e) {
          var r = el.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
          el.style.setProperty('--ry', (x * 5).toFixed(2) + 'deg'); el.style.setProperty('--rx', (-y * 4).toFixed(2) + 'deg');
        });
        el.addEventListener('pointerleave', function () { el.style.setProperty('--ry', '0deg'); el.style.setProperty('--rx', '0deg'); });
      });
    }
    document.addEventListener('click', function (e) {
      var a = e.target.closest && e.target.closest('a.sl-card,a.pk-it');
      if (!a || e.defaultPrevented || e.metaKey || e.ctrlKey || e.shiftKey || e.button || a.target === '_blank') return;
      e.preventDefault();
      a.classList.add('lx-go');
      setTimeout(function () { location.href = a.href; }, calm ? 0 : 260);
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();

/* Slide dự án: tự chạy phải sang trái, kéo/vuốt có quán tính như iOS */
(function () {
  if (window.__lxsl) return;
  window.__lxsl = 1;
  function init() {
    var tr = document.getElementById('sl-track');
    if (!tr) return;
    var calm = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var cards = [].slice.call(tr.querySelectorAll('.sl-card'));
    function center(i) { var c = cards[i]; return c.offsetLeft + c.offsetWidth / 2 - tr.clientWidth / 2; }
    function nearest(x) { var b = 0, bd = 1e9; cards.forEach(function (c, i) { var d = Math.abs(center(i) - x); if (d < bd) { bd = d; b = i; } }); return b; }
    function goTo(i) { tr.scrollTo({ left: center(i), behavior: calm ? 'auto' : 'smooth' }); }

    /* quán tính khi kéo chuột: vuốt nhanh thì trượt xa hơn */
    var down = false, lx = 0, lt = 0, v = 0;
    tr.addEventListener('pointerdown', function (e) { if (e.pointerType !== 'mouse') return; down = true; lx = e.clientX; lt = performance.now(); v = 0; });
    window.addEventListener('pointermove', function (e) {
      if (!down) return; var now = performance.now(), dt = Math.max(now - lt, 1);
      v = .8 * ((e.clientX - lx) / dt) + .2 * v; lx = e.clientX; lt = now;
    });
    window.addEventListener('pointerup', function () {
      if (!down) return; down = false;
      if (performance.now() - lt > 120 || Math.abs(v) < .35) return;
      var target = nearest(tr.scrollLeft - v * 320);
      setTimeout(function () { goTo(target); }, 0);
    });

    /* tự chạy, dừng khi người xem đang rê, chạm hoặc kéo */
    if (calm || cards.length < 2) return;
    var hold = false, idle = 0, seen = true, timer;
    var sl = tr.closest('.sl') || tr;
    function pause(ms) { idle = performance.now() + (ms || 4000); }
    sl.addEventListener('pointerenter', function (e) { if (e.pointerType === 'mouse') hold = true; });
    sl.addEventListener('pointerleave', function () { hold = false; pause(1500); });
    tr.addEventListener('touchstart', function () { pause(6000); }, { passive: true });
    tr.addEventListener('pointerdown', function () { pause(6000); });
    tr.addEventListener('wheel', function () { pause(5000); }, { passive: true });
    if ('IntersectionObserver' in window) new IntersectionObserver(function (es) { seen = es[0].isIntersecting; }, { threshold: .3 }).observe(tr);
    timer = setInterval(function () {
      if (hold || !seen || document.hidden || performance.now() < idle) return;
      var i = nearest(tr.scrollLeft) + 1;
      goTo(i >= cards.length ? 0 : i);
    }, 3400);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();

/* Số quay như máy slot cho các ô số liệu (.stat, .sr-n) khi cuộn tới */
(function () {
  if (window.__lxnum) return;
  window.__lxnum = 1;
  function init() {
    var els = [].slice.call(document.querySelectorAll('.stat,.sr-n,.lxbig-n')).filter(function (e) { return /\d/.test(e.textContent) && !e.children.length; });
    if (!els.length) return;
    var calm = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    els.forEach(function (el) {
      var txt = el.textContent.trim(), di = 0;
      el.setAttribute('aria-label', txt);
      el.innerHTML = txt.split('').map(function (ch) {
        if (!/\d/.test(ch)) return '<span class="lxr-s" aria-hidden="true">' + ch + '</span>';
        var loops = 2 + di++, target = loops * 10 + (+ch), h = '';
        for (var k = 0; k <= target; k++) h += '<i>' + (k % 10) + '</i>';
        return '<span class="lxr" aria-hidden="true" data-t="' + target + '" style="--d:' + (1.3 + di * .35) + 's"><span>' + h + '</span></span>';
      }).join('');
    });
    function run(el) {
      [].forEach.call(el.querySelectorAll('.lxr'), function (c) { c.firstChild.style.transform = 'translateY(' + (-c.dataset.t * 1.1) + 'em)'; });
      el.classList.add('lxr-on');
    }
    if (calm || !('IntersectionObserver' in window)) { els.forEach(run); return; }
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { run(e.target); io.unobserve(e.target); } }); }, { threshold: .6 });
    els.forEach(function (el) { io.observe(el); });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();

/* Hiện dần khi cuộn tới: phần tử có data-rv */
(function () {
  function rv() {
  var els = document.querySelectorAll('[data-rv]');
  if (!els.length) return;
  if (!('IntersectionObserver' in window)) { [].forEach.call(els, function (e) { e.classList.add('rv-in'); }); return; }
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e, k) { if (e.isIntersecting) { var t = e.target; setTimeout(function () { t.classList.add('rv-in'); }, k * 90); io.unobserve(t); } });
  }, { threshold: .15, rootMargin: '0px 0px -8% 0px' });
  [].forEach.call(els, function (e) { io.observe(e); });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', rv); else rv();
})();

/* Phòng học: công tắc kính (Tắt đèn, Đã học xong) + chuyển bài mượt */
(function () {
  if (window.__lxroom) return;
  window.__lxroom = 1;
  var CSS = [
    '.lxsw{--p:0;position:relative;width:124px;height:44px;border:0;padding:0;background:none;cursor:pointer;flex:none;-webkit-tap-highlight-color:transparent;}',
    '.lxsw:focus-visible{outline:1px solid rgba(255,255,255,.6);outline-offset:6px;border-radius:999px;}',
    '.lxsw .tr{position:absolute;inset:0;border-radius:999px;overflow:hidden;background:linear-gradient(180deg,rgba(28,28,28,.92),rgba(8,8,8,.94));',
    'box-shadow:inset 0 0 0 1px rgba(255,255,255,.10),inset 0 1px 0 rgba(255,255,255,.22),inset 0 -1px 0 rgba(255,255,255,.06),0 12px 30px -12px rgba(0,0,0,.9);}',
    '.lxsw .gl{position:absolute;top:50%;left:0;width:70px;height:48px;border-radius:50%;opacity:var(--p);filter:blur(3px);',
    'transform:translate(calc(5px + var(--p)*80px - 18px),-50%);background:radial-gradient(closest-side,rgba(255,122,26,.95),rgba(255,122,26,.45) 45%,rgba(255,122,26,0));',
    'transition:transform .75s cubic-bezier(.3,1.5,.45,1),opacity .5s ease;}',
    '.lxsw .lb{position:absolute;top:50%;font:500 11px/1 "Google Sans",sans-serif;letter-spacing:.06em;text-transform:uppercase;transition:opacity .35s ease,transform .55s cubic-bezier(.3,1.5,.45,1);}',
    '.lxsw .on{left:16px;color:#ffd9bd;opacity:var(--p);transform:translate(calc((var(--p) - 1)*8px),-50%);}',
    '.lxsw .off{right:15px;color:#8d8d8d;opacity:calc(1 - var(--p));transform:translate(calc(var(--p)*8px),-50%);}',
    '.lxsw .kb{position:absolute;top:5px;left:0;width:34px;height:34px;border-radius:50%;transform:translateX(calc(5px + var(--p)*80px)) scale(var(--sx,1),var(--sy,1));',
    'background:radial-gradient(70% 70% at 50% 40%,rgba(255,150,70,calc(var(--p)*.35)),rgba(255,122,26,calc(var(--p)*.08)) 70%),linear-gradient(180deg,rgba(40,40,40,.55),rgba(12,12,12,.55));',
    '-webkit-backdrop-filter:blur(4px) brightness(1.15);backdrop-filter:var(--bf,blur(4px) brightness(1.15));',
    'box-shadow:inset 0 0 0 1px rgba(255,255,255,.14),inset 0 1px 0 rgba(255,255,255,.35),0 8px 18px -6px rgba(0,0,0,.8);transition:transform .6s cubic-bezier(.3,1.5,.45,1);}',
    '.lxsw .kb::before{content:"";position:absolute;inset:0;border-radius:inherit;padding:1.2px;pointer-events:none;',
    'background:conic-gradient(from 200deg,rgba(255,255,255,.75),rgba(255,255,255,.04) 22%,rgba(255,255,255,.02) 45%,rgba(255,255,255,.55) 60%,rgba(255,255,255,.04) 80%,rgba(255,255,255,.75));',
    '-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude;}',
    '.lxsw:active .kb{--sx:1.12;--sy:.92;transition-duration:.2s;}',
    '.lxsw-row{display:inline-flex;align-items:center;gap:12px;font-size:13px;color:#cfc6bd;}',
    '.lxsw-bar{display:flex;flex-wrap:wrap;align-items:center;gap:18px 26px;margin-top:16px;}',
    /* tắt đèn */
    '.lx-dim{position:fixed;inset:0;z-index:230;background:rgba(0,0,0,.9);-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px);opacity:0;visibility:hidden;',
    'transition:opacity .7s ease,visibility 0s .7s;pointer-events:none;}',
    '.lx-dark .lx-dim{opacity:1;visibility:visible;transition:opacity .7s ease,visibility 0s;}',
    '.lx-dark .pv-v{position:relative;z-index:240;box-shadow:0 0 0 1px rgba(255,150,80,.35),0 40px 120px -20px rgba(255,122,26,.35);}',
    '.lx-dark .lxsw-bar{position:relative;z-index:240;}',
    '.lx-shield{position:absolute;top:0;right:0;width:76px;height:76px;z-index:5;background:transparent;}',
    'html.lx-guard .pv-v,html.lx-guard .pv-v *{-webkit-user-select:none;user-select:none;-webkit-touch-callout:none;}',
    '.pv-v{transition:box-shadow .7s ease,transform .6s cubic-bezier(.2,.8,.2,1),filter .6s ease,opacity .6s ease;}',
    '.pv-v.swap{transform:scale(.965);filter:blur(10px) saturate(.6);opacity:.35;transition-duration:.25s;}',
    /* toàn màn hình: dùng được cả trên iPhone (phủ kín màn hình) */
    'html.lx-fs,html.lx-fs body{overflow:hidden!important;}',
    'html.lx-fs .pv-v{position:fixed!important;inset:0!important;z-index:400!important;width:100vw!important;height:100vh!important;height:100dvh!important;aspect-ratio:auto!important;border-radius:0!important;margin:0!important;background:#000!important;transform:none!important;box-shadow:none!important;}',
    '.pv-v:fullscreen{width:100%;height:100%;aspect-ratio:auto;border-radius:0;background:#000;}',
    '.pv-v iframe{position:absolute;inset:0;width:100%;height:100%;border:0;}',
    '.lx-fsx{position:absolute;left:12px;top:calc(12px + env(safe-area-inset-top,0px));z-index:6;display:none;align-items:center;gap:8px;padding:10px 16px;border-radius:999px;border:0;cursor:pointer;font:600 13px/1 inherit;color:#fff;background:rgba(18,18,18,.72);box-shadow:inset 0 0 0 1px rgba(255,255,255,.2);-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px);}',
    'html.lx-fs .lx-fsx,.pv-v:fullscreen .lx-fsx{display:inline-flex;}',
    '.lx-fsb{display:inline-flex;align-items:center;gap:10px;height:44px;padding:0 18px;border-radius:999px;border:0;cursor:pointer;font:500 13px/1 inherit;color:#f4eee8;background:linear-gradient(180deg,rgba(255,255,255,.08),rgba(255,255,255,.02));box-shadow:inset 0 0 0 1px rgba(255,255,255,.18),inset 0 1px 0 rgba(255,255,255,.18);}',
    '.lx-fsb:hover{box-shadow:inset 0 0 0 1px rgba(255,150,80,.6),0 0 24px -8px rgba(255,122,26,.8);}',
    /* điện thoại: ảnh bìa + nút phát, chạm là mở toàn màn hình cho video hiện đúng */
    '.lx-pst{position:absolute;inset:0;z-index:4;display:none;align-items:center;justify-content:center;border:0;padding:0;cursor:pointer;background:#0a0a0a center/cover no-repeat;}',
    '.lx-pst::before{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.1),rgba(0,0,0,.55));}',
    '.lx-pst i{position:relative;width:68px;height:68px;border-radius:50%;background:rgba(255,122,26,.85);box-shadow:inset 0 0 0 1px rgba(255,200,150,.5),0 10px 30px -8px rgba(255,122,26,.9);}',
    '.lx-pst i::after{content:"";position:absolute;left:27px;top:21px;border-left:19px solid #fff;border-top:13px solid transparent;border-bottom:13px solid transparent;}',
    '.lx-pst span{position:absolute;left:0;right:0;bottom:14px;text-align:center;font-size:12px;letter-spacing:.08em;color:rgba(255,255,255,.85);}',
    '@media (max-width:820px){.lx-mob .lx-pst{display:flex;}.lx-mob.lx-play .lx-pst,html.lx-fs .lx-pst{display:none!important;}}',
    '.lx-fsi{position:absolute;left:10px;top:10px;z-index:5;width:40px;height:40px;border-radius:12px;border:0;cursor:pointer;display:flex;align-items:center;justify-content:center;color:#fff;background:rgba(18,18,18,.6);box-shadow:inset 0 0 0 1px rgba(255,255,255,.2);-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px);opacity:.85;transition:opacity .3s,transform .3s;}',
    '.lx-fsi:hover{opacity:1;transform:scale(1.06);}html.lx-fs .lx-fsi,.pv-v:fullscreen .lx-fsi{display:none;}',
    '@media (prefers-reduced-motion:reduce){.lxsw *,.pv-v,.lx-dim{transition:none!important;}}'
  ].join('');

  function sw(on, off, label) {
    var b = document.createElement('button');
    b.type = 'button'; b.className = 'lxsw'; b.setAttribute('role', 'switch'); b.setAttribute('aria-checked', 'false'); b.setAttribute('aria-label', label);
    b.innerHTML = '<span class="tr"><span class="gl"></span><span class="lb on">' + on + '</span><span class="lb off">' + off + '</span></span><span class="kb"></span>';
    b.set = function (v) { b.setAttribute('aria-checked', v); b.style.setProperty('--p', v ? 1 : 0); };
    return b;
  }
  function row(btn, text) { var r = document.createElement('span'); r.className = 'lxsw-row'; r.appendChild(btn); r.appendChild(document.createTextNode(text)); return r; }

  function init() {
    var box = document.querySelector('.pv-v'), fr = document.getElementById('pv');
    if (!box || !fr) return;
    var st = document.createElement('style'); st.textContent = CSS; document.head.appendChild(st);

    /* BẢO VỆ VIDEO
       1. Che nút "mở cửa sổ mới" của Drive ở góc trên phải khung video (nút này lộ link gốc).
       2. Chặn chuột phải, kéo thả, bôi đen và phím tắt xem mã nguồn trong phòng học.
       3. Tự gắn lại các lớp chặn nếu tiện ích trình duyệt gỡ chúng đi. */
    var shield = document.createElement('div');
    shield.className = 'lx-shield'; shield.setAttribute('aria-hidden', 'true');
    box.appendChild(shield);
    var stop = function (e) { e.preventDefault(); e.stopImmediatePropagation(); return false; };
    var keyBlock = function (e) {
      var k = (e.key || '').toLowerCase(), c = e.ctrlKey || e.metaKey;
      if (k === 'f12' || (c && (k === 'u' || k === 's' || k === 'p')) || (c && e.shiftKey && (k === 'i' || k === 'j' || k === 'c'))) return stop(e);
    };
    function arm() {
      window.addEventListener('contextmenu', stop, true);
      document.addEventListener('contextmenu', stop, true);
      window.addEventListener('keydown', keyBlock, true);
      box.addEventListener('dragstart', stop, true);
      box.addEventListener('selectstart', stop, true);
      document.oncontextmenu = stop; document.body.oncontextmenu = stop; box.oncontextmenu = stop;
      if (!shield.isConnected) box.appendChild(shield);
      document.documentElement.classList.add('lx-guard');
    }
    arm();
    setInterval(arm, 1200);
    new MutationObserver(function () { if (!shield.isConnected) box.appendChild(shield); }).observe(box, { childList: true });
    var bar = document.createElement('div'); bar.className = 'lxsw-bar';
    box.insertAdjacentElement('afterend', bar);

    /* TOÀN MÀN HÌNH */
    var FSI = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/></svg>';
    var fsx = document.createElement('button'); fsx.type = 'button'; fsx.className = 'lx-fsx'; fsx.innerHTML = '✕ Thoát';
    box.appendChild(fsx);
    function inFs() { return document.documentElement.classList.contains('lx-fs') || document.fullscreenElement === box || document.webkitFullscreenElement === box; }
    function enterFs() {
      document.documentElement.classList.add('lx-fs');
      var rq = box.requestFullscreen || box.webkitRequestFullscreen;
      if (rq) { try { var pr = rq.call(box); if (pr && pr.then) pr.then(function () { try { screen.orientation.lock('landscape').catch(function () {}); } catch (e) {} }).catch(function () {}); } catch (e) {} }
      fsb.lastChild.textContent = 'Thu nhỏ';
    }
    function exitFs() {
      document.documentElement.classList.remove('lx-fs');
      try { if (screen.orientation && screen.orientation.unlock) screen.orientation.unlock(); } catch (e) {}
      var ex = document.exitFullscreen || document.webkitExitFullscreen;
      if ((document.fullscreenElement || document.webkitFullscreenElement) && ex) { try { ex.call(document); } catch (e) {} }
      fsb.lastChild.textContent = 'Toàn màn hình';
    }
    var fsb = document.createElement('button'); fsb.type = 'button'; fsb.className = 'lx-fsb'; fsb.innerHTML = FSI + '<span>Toàn màn hình</span>';
    fsb.addEventListener('click', function () { inFs() ? exitFs() : enterFs(); });
    fsx.addEventListener('click', exitFs);
    ['fullscreenchange', 'webkitfullscreenchange'].forEach(function (ev) {
      document.addEventListener(ev, function () { if (!(document.fullscreenElement || document.webkitFullscreenElement)) { document.documentElement.classList.remove('lx-fs'); fsb.lastChild.textContent = 'Toàn màn hình'; } });
    });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && inFs()) exitFs(); });

    /* Điện thoại: ảnh bìa, chạm để xem toàn màn hình */
    var mob = window.matchMedia('(max-width:820px)').matches && ('ontouchstart' in window || navigator.maxTouchPoints > 0);
    var pst = document.createElement('button'); pst.type = 'button'; pst.className = 'lx-pst'; pst.setAttribute('aria-label', 'Xem video');
    pst.innerHTML = '<i></i><span>CHẠM ĐỂ XEM</span>';
    box.appendChild(pst);
    function poster() {
      var m = String(fr.getAttribute('src') || '').match(/\/d\/([\w-]{20,})/);
      pst.style.backgroundImage = m ? 'url(https://drive.google.com/thumbnail?id=' + m[1] + '&sz=w1280)' : '';
    }
    if (mob) { box.classList.add('lx-mob'); poster(); new MutationObserver(poster).observe(fr, { attributes: true, attributeFilter: ['src'] }); }
    pst.addEventListener('click', function () { box.classList.add('lx-play'); });
    var fsi = document.createElement('button'); fsi.type = 'button'; fsi.className = 'lx-fsi'; fsi.setAttribute('aria-label', 'Phóng to toàn màn hình'); fsi.innerHTML = FSI;
    fsi.addEventListener('click', enterFs); box.appendChild(fsi);


    /* Tắt đèn: tối hết mọi thứ trừ video */
    var dim = document.createElement('div'); dim.className = 'lx-dim'; document.body.appendChild(dim);
    var lamp = sw('On', 'Off', 'Tắt đèn');
    function setDark(v) { lamp.set(v); document.documentElement.classList.toggle('lx-dark', v); try { localStorage.setItem('lx_dark', v ? '1' : '0'); } catch (e) {} }
    lamp.addEventListener('click', function () { setDark(lamp.getAttribute('aria-checked') !== 'true'); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && document.documentElement.classList.contains('lx-dark')) setDark(false); });
    bar.appendChild(row(lamp, 'Tắt đèn khi học'));
    bar.appendChild(fsb);
    try { if (localStorage.getItem('lx_dark') === '1') setDark(true); } catch (e) {}

    /* Đã học xong: công tắc thay cho nút cũ, vẫn dùng logic cũ của trang */
    var done = document.getElementById('done');
    if (done) {
      var ds = sw('Xong', 'Chưa', 'Đã học xong bài này');
      var sync = function () { ds.set(/\bon\b/.test(done.className)); };
      ds.addEventListener('click', function () { done.click(); });
      new MutationObserver(sync).observe(done, { attributes: true, attributeFilter: ['class'] });
      done.style.display = 'none'; sync();
      bar.appendChild(row(ds, 'Đã học xong bài này'));
    }

    /* Chuyển bài: video mờ đi rồi hiện lại mượt */
    var t;
    new MutationObserver(function () {
      box.classList.add('swap'); clearTimeout(t);
      var end = function () { box.classList.remove('swap'); };
      fr.addEventListener('load', end, { once: true }); t = setTimeout(end, 900);
    }).observe(fr, { attributes: true, attributeFilter: ['src'] });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();

/* ---- Thanh tim kiem: bam kinh lup, thanh dai ra, go la goi y, Enter la di ---- */
(function () {
  if (window.__lxs) return; window.__lxs = 1;
  var SPR = 'linear(0,0.009,0.035 2.1%,0.141,0.281 6.7%,0.723 12.9%,0.938 16.7%,1.017,1.077,1.121,1.149 24.3%,1.159,1.163,1.161,1.154 29.9%,1.129 32.8%,1.051 39.6%,1.017 43.1%,0.991,0.977 51%,0.974 53.8%,0.975 57.1%,0.997 69.8%,1.003 76.9%,1.004 83.8%,1)';
  var GL = 'background:linear-gradient(135deg,rgba(255,255,255,.16),rgba(255,255,255,.04) 45%,rgba(255,255,255,.08));backdrop-filter:blur(22px) saturate(180%);-webkit-backdrop-filter:blur(22px) saturate(180%);border:1px solid rgba(255,255,255,.22);box-shadow:inset 0 1px 0 rgba(255,255,255,.35),inset 0 -1px 0 rgba(255,255,255,.08),0 18px 50px rgba(0,0,0,.5);';
  var CSS = '.lxs{position:relative;display:flex;align-items:center;margin-right:10px;--spr:cubic-bezier(.34,1.56,.64,1);}' +
    '@supports (transition-timing-function:linear(0,1)){.lxs{--spr:' + SPR + ';}}' +
    '.lxs-b{position:relative;z-index:2;width:40px;height:40px;border-radius:999px;color:#fff;display:grid;place-items:center;cursor:pointer;' + GL + 'transition:transform .6s var(--spr),background .3s;}' +
    '.lxs-b:hover{transform:scale(1.08);}.lxs-b:active{transform:scale(.86);transition-duration:.12s;}' +
    '.lxs-b svg{width:18px;height:18px;transition:transform .6s var(--spr);}.lxs.on .lxs-b svg{transform:rotate(90deg);}' +
    '.lxs-f{position:absolute;right:0;top:50%;height:44px;width:44px;transform:translateY(-50%) scale(.6);border-radius:999px;' + GL + 'background-color:rgba(14,11,9,.66);opacity:0;pointer-events:none;overflow:hidden;transition:width .9s var(--spr),transform .9s var(--spr),opacity .25s;}' +
    '.lxs-f::before{content:"";position:absolute;inset:0;border-radius:inherit;background:radial-gradient(120% 80% at 20% 0%,rgba(255,255,255,.28),transparent 45%),linear-gradient(90deg,transparent 55%,rgba(255,122,26,.18));pointer-events:none;}' +
    '.lxs.on .lxs-f{width:min(440px,calc(100vw - 150px));transform:translateY(-50%) scale(1);opacity:1;pointer-events:auto;}' +
    '.lxs-i{position:relative;width:100%;height:100%;border:0;outline:0;background:transparent;color:#fff;font:500 14.5px "Google Sans","Be Vietnam Pro",system-ui,sans-serif;padding:0 52px 0 20px;opacity:0;transform:translateX(16px);transition:opacity .3s .25s,transform .7s .2s var(--spr);}' +
    '.lxs.on .lxs-i{opacity:1;transform:none;}' +
    '.lxs-i::placeholder{color:#b3aaa1;}.lxs-i::-webkit-search-cancel-button{display:none;}' +
    '.lxs-r{position:absolute;right:0;top:calc(100% + 14px);width:min(440px,calc(100vw - 32px));list-style:none;margin:0;padding:8px;border-radius:22px;' + GL + 'background-color:rgba(14,11,9,.84);opacity:0;visibility:hidden;transform:translateY(-10px) scale(.92);transform-origin:top right;transition:transform .7s var(--spr),opacity .2s,visibility 0s .2s;}' +
    '.lxs.on .lxs-r.has{opacity:1;visibility:visible;transform:none;transition:transform .7s var(--spr),opacity .25s;}' +
    '.lxs-r li{opacity:0;transform:translateY(10px) scale(.97);animation:lxsIn .6s var(--spr) forwards;}' +
    '@keyframes lxsIn{to{opacity:1;transform:none;}}' +
    '.lxs-r a{display:block;padding:10px 12px;border-radius:14px;color:#fff;text-decoration:none;font:600 14px/1.35 "Google Sans","Be Vietnam Pro",system-ui,sans-serif;transition:background .25s,transform .4s var(--spr);}' +
    '.lxs-r a small{display:block;margin-top:3px;font-weight:400;font-size:12px;color:#a59b92;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;}' +
    '.lxs-r a.sel,.lxs-r a:hover{background:rgba(255,122,26,.18);transform:translateX(4px);}' +
    '.lxs-r .nil{padding:12px;color:#a59b92;font:13px "Google Sans",system-ui,sans-serif;}' +
    '@media (max-width:760px){.lxs{position:static;margin-right:6px;}.lxs-f{position:fixed;left:12px;right:12px;top:76px;width:auto;transform:scaleX(.12) scaleY(.7);transform-origin:right center;}.lxs.on .lxs-f{width:auto;transform:none;}.lxs-r{position:fixed;left:12px;right:12px;top:130px;width:auto;}}' +
    '@media (prefers-reduced-motion:reduce){.lxs-f,.lxs-i,.lxs-r,.lxs-r li,.lxs-b,.lxs-b svg{transition:none;animation:none;}.lxs-r li{opacity:1;transform:none;}}';
  var ICS = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="11" cy="11" r="6.5"/><path d="M20 20l-4.2-4.2"/></svg>';
  var ICX = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>';
  function norm(s) { return (s || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/đ/g, 'd'); }
  function go(u) { location.href = u; }
  function init() {
    var acts = document.querySelector('.lxnav .lxnav-actions');
    if (!acts || acts.querySelector('.lxs')) return;
    var st = document.createElement('style'); st.textContent = CSS; document.head.appendChild(st);
    var w = document.createElement('div'); w.className = 'lxs';
    w.innerHTML = '<div class="lxs-f"><input class="lxs-i" type="search" placeholder="Tìm bài học, khoá học, học phí…" aria-label="Tìm trên LXAM Studio" autocomplete="off"></div><button class="lxs-b" type="button" aria-label="Tìm kiếm">' + ICS + '</button><ul class="lxs-r" role="listbox"></ul>';
    acts.insertBefore(w, acts.firstChild);
    var b = w.querySelector('.lxs-b'), i = w.querySelector('.lxs-i'), r = w.querySelector('.lxs-r'), data = null, hit = [], k = 0;
    function load() {
      if (data) return;
      data = [];
      fetch('assets/lx-search.json').then(function (x) { return x.json(); }).then(function (d) {
        data = d.map(function (o) { o.n = norm(o.t + ' ' + (o.k || '') + ' ' + (o.d || '')); o.nt = norm(o.t); return o; }); find();
      }).catch(function () {});
    }
    function find() {
      var q = norm(i.value).trim(), ws = q.split(/\s+/).filter(Boolean);
      if (!ws.length) { hit = data.filter(function (o) { return o.p; }).slice(0, 6); }
      else {
        hit = data.map(function (o) {
          var s = 0; for (var j = 0; j < ws.length; j++) { var a = o.n.indexOf(ws[j]); if (a < 0) return null; s += (o.nt.indexOf(ws[j]) >= 0 ? 3 : 1); }
          if (o.p) s += 1; if (o.nt.indexOf(q) >= 0) s += 10; else if (o.n.indexOf(q) >= 0) s += 4; return [s, o];
        }).filter(Boolean).sort(function (a, c) { return c[0] - a[0]; }).slice(0, 7).map(function (x) { return x[1]; });
      }
      k = 0; draw(ws.length);
    }
    function draw(typed) {
      r.innerHTML = hit.length ? hit.map(function (o, j) {
        return '<li style="animation-delay:' + (j * 35) + 'ms"><a href="' + o.u + '"' + (j === k ? ' class="sel"' : '') + '>' + o.t.replace(/</g, '&lt;') + (o.d ? '<small>' + o.d.replace(/</g, '&lt;') + '</small>' : '') + '</a></li>';
      }).join('') : (typed ? '<li class="nil">Chưa thấy. Thử từ khác, hoặc nhắn LXAM qua Zalo 0942 890 363.</li>' : '');
      r.classList.toggle('has', !!r.innerHTML);
    }
    function open() { w.classList.add('on'); b.innerHTML = ICX; b.setAttribute('aria-label', 'Đóng tìm kiếm'); load(); setTimeout(function () { i.focus(); }, 120); if (data && data.length) find(); }
    function close() { w.classList.remove('on'); b.innerHTML = ICS; b.setAttribute('aria-label', 'Tìm kiếm'); i.value = ''; r.classList.remove('has'); }
    b.addEventListener('click', function () { w.classList.contains('on') ? close() : open(); });
    i.addEventListener('input', find);
    i.addEventListener('keydown', function (e) {
      var a = r.querySelectorAll('a');
      if (e.key === 'Escape') { close(); b.focus(); }
      else if ((e.key === 'ArrowDown' || e.key === 'ArrowUp') && a.length) { e.preventDefault(); k = (k + (e.key === 'ArrowDown' ? 1 : a.length - 1)) % a.length; a.forEach(function (x, j) { x.classList.toggle('sel', j === k); }); }
      else if (e.key === 'Enter' && hit[k]) { e.preventDefault(); go(hit[k].u); }
    });
    document.addEventListener('click', function (e) { if (w.classList.contains('on') && e.target.isConnected && !w.contains(e.target)) close(); });
    document.addEventListener('keydown', function (e) { if ((e.key === '/' || (e.key === 'k' && (e.metaKey || e.ctrlKey))) && !/input|textarea/i.test((e.target.tagName || ''))) { e.preventDefault(); open(); } });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', function () { setTimeout(init, 0); }); else setTimeout(init, 0);
})();
