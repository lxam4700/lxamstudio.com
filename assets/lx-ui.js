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

/* ---- Thanh tim kiem liquid glass v2: hieu y dinh, sua go Telex/sai chinh ta, tim toi tung doan, chuyen dong FLIP ---- */
(function () {
  if (window.__lxs) return; window.__lxs = 1;
  var IP = {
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
  function svg(n) { return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="' + (IP[n] || IP.course) + '"/></svg>'; }
  var ICS = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="11" cy="11" r="6.5"/><path d="M20 20l-4.2-4.2"/></svg>';
  var ICX = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M7 7l10 10M17 7L7 17"/></svg>';
  var ICA = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>';
  var GL = 'background:linear-gradient(180deg,rgba(255,255,255,.17),rgba(255,255,255,.05) 55%,rgba(255,255,255,.08));-webkit-backdrop-filter:blur(26px) saturate(190%);backdrop-filter:blur(26px) saturate(190%);border:1px solid rgba(255,255,255,.22);box-shadow:inset 0 1px 0 rgba(255,255,255,.44),inset 0 -1px 0 rgba(255,255,255,.1),inset 0 0 22px rgba(255,255,255,.07),0 18px 44px rgba(0,0,0,.5);';
  IP.phone = 'M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z';
  IP.clock = 'M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18z M12 7v5l3 2';
  var EASE = 'cubic-bezier(.2,.9,.25,1)', SPR = 'cubic-bezier(.34,1.4,.64,1)';
  try { if (CSS.supports('transition-timing-function', 'linear(0,1)')) SPR = 'linear(0,.009,.035 2.1%,.141,.281 6.7%,.723 12.9%,.938 16.7%,1.017,1.077,1.121,1.149 24.3%,1.159,1.163,1.161,1.154 29.9%,1.129 32.8%,1.051 39.6%,1.017 43.1%,.991,.977 51%,.974 53.8%,.975 57.1%,.997 69.8%,1.003 76.9%,1.004 83.8%,1)'; } catch (e) {}
  var RM = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var FONT = '"Google Sans","Be Vietnam Pro",system-ui,sans-serif';
  var CSSX = '.lxs{--spr:' + SPR + ';position:relative;width:44px;height:44px;margin-right:10px;flex:0 0 auto;}' +
    '.lxs-bar{position:absolute;right:0;top:0;height:44px;width:44px;border-radius:999px;display:flex;align-items:center;overflow:hidden;cursor:pointer;z-index:3;' + GL + 'background-color:rgba(26,19,14,.8);transform-origin:right center;transition:width .95s var(--spr),transform .45s var(--spr),box-shadow .4s;}' +
    '.lxs-bar::after{content:"";position:absolute;inset:0;border-radius:inherit;background:radial-gradient(90% 120% at 18% -10%,rgba(255,255,255,.26),transparent 50%);pointer-events:none;}' +
    '.lxs-bar::before{content:"";position:absolute;top:0;bottom:0;left:-40%;width:40%;background:linear-gradient(100deg,transparent,rgba(255,255,255,.22),transparent);transform:translateX(0);opacity:0;pointer-events:none;}' +
    '.lxs.on .lxs-bar::before{animation:lxsSheen 1.1s .15s ease-out;}@keyframes lxsSheen{0%{opacity:1;transform:translateX(0)}100%{opacity:0;transform:translateX(1400%)}}' +
    '.lxs-bar:active{transform:scale(.9);}' +
    '.lxs.on .lxs-bar{width:min(460px,calc(100vw - 170px));cursor:text;box-shadow:inset 0 1px 0 rgba(255,255,255,.44),0 0 0 1px rgba(255,140,60,.28),0 0 34px rgba(255,122,26,.16),0 18px 44px rgba(0,0,0,.5);}' +
    '.lxs-ic{flex:0 0 44px;height:44px;display:grid;place-items:center;color:#fff;transition:transform .8s var(--spr);}.lxs-ic svg{width:19px;height:19px;}' +
    '.lxs.on .lxs-ic{transform:rotate(-12deg) scale(1.05);}' +
    '.lxs-i{flex:1;min-width:0;height:100%;border:0;outline:0;background:transparent;color:#fff;font:500 14.5px ' + FONT + ';padding:0 6px 0 0;opacity:0;transform:translateX(18px);transition:opacity .25s .2s,transform .8s .15s var(--spr);}' +
    '.lxs .lxs-i,.lxs .lxs-i:focus,.lxs .lxs-i:focus-visible{outline:none !important;box-shadow:none !important;border:0 !important;background:transparent !important;border-radius:0 !important;-webkit-appearance:none;appearance:none;}.lxs-bar:focus-visible{outline:2px solid rgba(255,122,26,.6);outline-offset:2px;}.lxs-i::placeholder{color:#c9bfb5;}.lxs-i::-webkit-search-cancel-button{display:none;}' +
    '.lxs.on .lxs-i{opacity:1;transform:none;}' +
    '.lxs-x{flex:0 0 30px;height:30px;margin-right:7px;border-radius:999px;border:0;display:grid;place-items:center;color:#fff;background:rgba(255,255,255,.12);cursor:pointer;opacity:0;transform:scale(.4) rotate(-90deg);transition:opacity .2s,transform .7s .25s var(--spr),background .2s;}.lxs-x svg{width:15px;height:15px;}.lxs-x:hover{background:rgba(255,255,255,.2);}' +
    '.lxs.on .lxs-x{opacity:1;transform:none;}' +
    '.lxs-pn{position:absolute;right:0;top:56px;width:min(460px,calc(100vw - 32px));border-radius:24px;padding:10px;z-index:3;' + GL + 'background-color:rgba(20,15,11,.93);opacity:0;visibility:hidden;' +
      'clip-path:inset(0 0 calc(100% - 44px) calc(100% - 44px) round 22px);transform:translateY(-12px);transition:clip-path .5s ' + EASE + ',transform .6s var(--spr),opacity .2s,visibility 0s .5s;}' +
    '.lxs.on .lxs-pn{opacity:1;visibility:visible;clip-path:inset(0 0 0 0 round 24px);transform:none;transition:clip-path .75s .05s ' + EASE + ',transform .8s .05s var(--spr),opacity .2s .05s;}' +
    '.lxs-gh{display:flex;align-items:center;gap:8px;font:500 11px ' + FONT + ';letter-spacing:.14em;text-transform:uppercase;color:#a59b92;padding:6px 10px 8px;min-height:16px;}' +
    '.lxs-gh em{font-style:normal;letter-spacing:0;text-transform:none;font-size:12px;color:#d8cfc6;}.lxs-gh em b{color:#ffb37a;font-weight:600;}' +
    '.lxs-sc{position:relative;max-height:min(62vh,460px);overflow:auto;scrollbar-width:none;overscroll-behavior:contain;}.lxs-sc::-webkit-scrollbar{display:none;}' +
    '.lxs-r{position:relative;}' +
    '.lxs-hl{position:absolute;left:0;right:0;top:0;height:52px;border-radius:16px;background:linear-gradient(180deg,rgba(255,122,26,.2),rgba(255,122,26,.12));box-shadow:inset 0 0 0 1px rgba(255,150,80,.28),inset 0 1px 0 rgba(255,210,170,.18);pointer-events:none;opacity:0;transition:transform .55s var(--spr),height .35s ' + EASE + ',opacity .25s;}' +
    '.lxs-g{position:relative;font:500 10.5px ' + FONT + ';letter-spacing:.16em;text-transform:uppercase;color:#8d837a;padding:12px 10px 5px;}' +
    '.lxs-g:first-child{padding-top:4px;}' +
    '.lxs-rw{position:relative;display:flex;align-items:center;gap:12px;padding:9px 10px;border-radius:16px;color:#fff;text-decoration:none;}' +
    '.lxs-t{flex:0 0 34px;height:34px;border-radius:11px;display:grid;place-items:center;color:#ffb37a;background:rgba(255,122,26,.12);border:1px solid rgba(255,122,26,.22);transition:transform .5s var(--spr),background .3s;}.lxs-t svg{width:17px;height:17px;}' +
    '.lxs-rw.sel .lxs-t{transform:scale(1.08) rotate(-4deg);background:rgba(255,122,26,.22);}' +
    '.lxs-tx{flex:1;min-width:0;font-family:' + FONT + ';}' +
    '.lxs-tx b{display:block;font-weight:600;font-size:14px;line-height:1.35;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;}' +
    '.lxs-tx mark{background:none;color:#ffb37a;}' +
    '.lxs-tx small{display:block;font-size:12px;line-height:1.45;color:#a59b92;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;}' +
    '.lxs-tx small i{font-style:normal;color:#d8cfc6;}' +
    '.lxs-ar{color:#ffb37a;opacity:0;transform:translateX(-8px);transition:opacity .3s,transform .5s var(--spr);}.lxs-ar svg{width:16px;height:16px;}' +
    '.lxs-rw.sel .lxs-ar{opacity:1;transform:none;}' +
    '.lxs-ch{display:flex;flex-wrap:wrap;gap:6px;padding:0 8px 6px;}' +
    '.lxs-c{all:unset;cursor:pointer;display:inline-flex;align-items:center;gap:6px;padding:6px 11px;border-radius:999px;font:500 12.5px ' + FONT + ';color:#e9e1d9;background:rgba(255,255,255,.07);box-shadow:inset 0 0 0 1px rgba(255,255,255,.12);transition:background .2s,transform .45s var(--spr);}' +
    '.lxs-c svg{width:13px;height:13px;opacity:.7;}.lxs-c:hover{background:rgba(255,122,26,.2);transform:translateY(-2px);}.lxs-c:focus-visible{outline:2px solid rgba(255,122,26,.6);}' +
    '.lxs-ans{display:flex;gap:8px;padding:2px 10px 10px 56px;}' +
    '.lxs-ab{display:inline-flex;align-items:center;gap:6px;padding:7px 13px;border-radius:999px;font:600 12.5px ' + FONT + ';color:#fff;text-decoration:none;background:rgba(255,255,255,.08);box-shadow:inset 0 0 0 1px rgba(255,255,255,.16);transition:background .2s,transform .45s var(--spr);}' +
    '.lxs-ab.pri{background:rgba(255,122,26,.85);box-shadow:inset 0 0 0 1px rgba(255,190,140,.5),inset 0 1px 0 rgba(255,225,200,.35);}.lxs-ab:hover{transform:translateY(-2px);}.lxs-ab svg{width:14px;height:14px;}' +
    '.lxs-em{padding:6px 10px 12px;font:13px/1.55 ' + FONT + ';color:#c9bfb5;}' +
    '.lxs-ft{display:flex;justify-content:space-between;padding:10px 10px 4px;margin-top:6px;border-top:1px solid rgba(255,255,255,.07);font:11px ' + FONT + ';color:#8d837a;}' +
    '.lxs-ft i{font-style:normal;padding:1px 6px;border-radius:6px;background:rgba(255,255,255,.08);color:#d8cfc6;margin:0 3px;}' +
    '@media (max-width:760px){.lxs{position:static;margin-right:6px;}.lxs-bar{top:auto;right:auto;position:relative;}.lxs.on .lxs-bar{position:fixed;left:12px;right:12px;top:72px;width:auto;}.lxs-pn{position:fixed;left:12px;right:12px;top:126px;width:auto;clip-path:inset(0 0 calc(100% - 44px) 0 round 22px);}.lxs-ft{display:none;}.lxs-ans{padding-left:10px;}}' +
    '@media (prefers-reduced-motion:reduce){.lxs-bar,.lxs-ic,.lxs-i,.lxs-x,.lxs-pn,.lxs-ar,.lxs-hl,.lxs-t,.lxs-c,.lxs-ab{transition:none !important;animation:none !important;}.lxs-pn{clip-path:none !important;}}';

  /* ===== Bo nao tim kiem ===== */
  function norm(s) { return (s || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/đ/g, 'd').replace(/[^a-z0-9]+/g, ' ').trim(); }
  // dong nghia: tu nguoi ta hay go -> tu co trong trang
  var SYN = { gia: 'hoc phi', tien: 'hoc phi', phi: 'hoc phi', price: 'hoc phi', 'bao nhieu': 'hoc phi', 'chi phi': 'hoc phi', bang: 'chung nhan', chungchi: 'chung nhan', certificate: 'chung nhan',
    may: 'cau hinh', pc: 'cau hinh', laptop: 'cau hinh', vga: 'gpu card', card: 'gpu', ma: 'vao hoc', code: 'vao hoc', login: 'vao hoc', 'dang nhap': 'vao hoc',
    xe: 'automotive oto', oto: 'automotive xe', car: 'automotive xe', ai: 'a i', anh: 'hinh', light: 'lighting anh sang', den: 'lighting anh sang', anhsang: 'lighting',
    material: 'vat lieu shading', vatlieu: 'shading material', model: 'modeling dung', dung: 'modeling', mohinh: 'modeling', freelance: 'freelancer', job: 'viec nghe nghiep', viec: 'nghe nghiep job',
    sach: 'cam nang giao trinh', ebook: 'cam nang', pdf: 'cam nang giao trinh', free: 'mien phi', 'mien phi': 'hoc thu cam nang', nguoi: 'nguoi moi', moi: 'nguoi moi co ban', beginner: 'nguoi moi co ban',
    zalo: 'lien he', sdt: 'lien he', hotline: 'lien he', phone: 'lien he', tuvan: 'tu van dang ky', 'tu van': 'dang ky', ghi: 'dang ky' };
  // y dinh: cau hoi quen thuoc -> dua dung loi tat len dau
  var INTENT = [
    { re: /\b(hoc phi|gia|bao nhieu|chi phi|tien|bang gia|price|goi hoc|the hoi vien|membership)\b/, u: 'khoa-hoc.html#fxg' },
    { re: /\b(ma|vao hoc|nhap ma|code|dang nhap|login|phong hoc|classroom)\b/, u: 'vao-hoc.html' },
    { re: /\b(dang ky|ghi danh|giu cho|tu van|dat lich)\b/, u: 'lo-trinh.html#dangky' },
    { re: /\b(hoc thu|thu|trial|demo)\b/, u: 'hoc-thu.html' },
    { re: /\b(cam nang|ebook|sach|pdf|tai lieu)\b/, u: 'cam-nang.html' },
    { re: /\b(chung nhan|chung chi|bang|certificate)\b/, u: 'khoa-hoc.html#chung-nhan' },
    { re: /\b(cau hinh|may tinh|laptop|pc|gpu|vga|ram)\b/, u: 'blog-cau-hinh-may-hoc-blender.html' }
  ];
  var CONTACT = /\b(zalo|sdt|so dien thoai|dien thoai|lien he|hotline|goi|phone|email|nhan tin|inbox|facebook|fanpage)\b/;
  var F = [['t', 3.2], ['k', 2.4], ['h', 1.2], ['d', 1]], docs = [], df = {}, N = 0, avg = {}, pavg = 1, vocab = [], vset = {};
  function words(s) { return norm(s).split(' ').filter(Boolean); }
  function prep(d) {
    N = d.length; var pl = 0, pc = 0;
    docs = d.map(function (o) {
      var x = { o: o, f: {}, p: [] };
      F.forEach(function (p) { var w = words(o[p[0]]); x.f[p[0]] = w; avg[p[0]] = (avg[p[0]] || 0) + w.length / N; });
      (o.x || []).forEach(function (q) { var hw = words(q[1]), xw = words(q[2]); x.p.push({ a: q[0], h: q[1], x: q[2], hw: hw, xw: xw }); pl += xw.length; pc++; });
      var all = [].concat(x.f.t, x.f.k, x.f.h, x.f.d); x.p.forEach(function (q) { all = all.concat(q.hw, q.xw); });
      var seen = {}; all.forEach(function (w) { if (!seen[w]) { seen[w] = 1; df[w] = (df[w] || 0) + 1; if (!vset[w]) { vset[w] = 1; vocab.push(w); } } });
      x.nt = norm(o.t); x.all = all.join(' ');
      var u = o.u; x.g = o.p ? 'Lối tắt' : /^du-an/.test(u) ? 'Dự án' : /^blog/.test(u) ? 'Bài viết' : /^(khoa-hoc|lo-trinh|hoc|giao-trinh|cam-nang|doc-thu|vao-hoc)/.test(u) ? 'Khoá học' : 'Trang';
      return x;
    });
    pavg = pc ? pl / pc : 1;
  }
  // khoang cach go phim (Damerau), dung som khi vuot nguong
  function dist(a, b, lim) {
    if (Math.abs(a.length - b.length) > lim) return lim + 1;
    var p2 = [], p = [], c = [], i, j;
    for (j = 0; j <= b.length; j++) p[j] = j;
    for (i = 1; i <= a.length; i++) {
      c = [i]; var mn = i;
      for (j = 1; j <= b.length; j++) {
        var v = Math.min(p[j] + 1, c[j - 1] + 1, p[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
        if (i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1]) v = Math.min(v, p2[j - 2] + 1);
        c[j] = v; if (v < mn) mn = v;
      }
      if (mn > lim) return lim + 1; p2 = p; p = c;
    }
    return p[b.length];
  }
  // go Telex khong bat bo go: "hocj phis" -> "hoc phi", "dduowngf" -> "duong"
  function telex(w) {
    var t = w.replace(/dd/g, 'd').replace(/aa|aw/g, 'a').replace(/ee/g, 'e').replace(/oo|ow/g, 'o').replace(/uw/g, 'u');
    if (t.length > 2 && /[sfrxj]$/.test(t)) t = t.slice(0, -1);
    t = t.replace(/([a-z])w/g, '$1');
    return t;
  }
  function hasPrefix(w) { for (var i = 0; i < vocab.length; i++) if (vocab[i].indexOf(w) === 0) return true; return false; }
  // giai nghia tung tu go: [tu, he so, la tu sua]
  function resolve(t, last) {
    if (vset[t] || (last && t.length >= 2 && hasPrefix(t))) return [[t, 1, 0]];
    var tx = telex(t); if (tx !== t && (vset[tx] || (last && hasPrefix(tx)))) return [[tx, 0.95, 1]];
    var lim = t.length >= 7 ? 2 : t.length >= 4 ? 1 : 0, best = [], bd = lim + 1;
    var cand = [];
    if (lim) for (var i = 0; i < vocab.length; i++) {
      var v = vocab[i], dd = lim + 1;
      if (Math.abs(v.length - t.length) <= lim) dd = dist(t, v, lim);
      // tu dang go do: so voi phan dau cua tu dai hon ("ligt" -> "lighting")
      if (last && v.length > t.length) dd = Math.min(dd, dist(t, v.slice(0, t.length), lim), dist(t, v.slice(0, t.length + 1), lim));
      if (dd <= lim) { var cp = 0; while (cp < t.length && t[cp] === v[cp]) cp++; cand.push([v, dd, cp]); }
    }
    if (cand.length) {
      cand.sort(function (a, b) { return a[1] - b[1] || b[2] - a[2] || (df[b[0]] || 0) - (df[a[0]] || 0); });
      return cand.slice(0, 2).map(function (c, k) { return [c[0], k ? 0.5 : 0.8, 1]; });
    }
    return [[t, 1, 0]];
  }
  function tf(ws, q, pre) {
    var s = 0;
    for (var i = 0; i < ws.length; i++) { var w = ws[i]; if (w === q) s += 1; else if (pre && w.indexOf(q) === 0) s += q.length > 2 ? 0.8 : 0.12; else if (q.length > 3 && w.indexOf(q) === 0) s += 0.6; }
    return s;
  }
  function bm(ws, q, pre, av) { var f = tf(ws, q, pre); return f ? (f * 2.2) / (f + 1.2 * (0.25 + 0.75 * ws.length / (av || 1))) : 0; }
  function snippet(text, ts) {
    // ban chuoi khong dau cung do dai voi chuoi goc de cat dung cho
    var plain = '';
    for (var c = 0; c < text.length; c++) { var b = text[c].toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/đ/g, 'd'); plain += (b[0] || ' '); }
    var pos = -1;
    for (var i = 0; i < ts.length && pos < 0; i++) { var m = new RegExp('(^|[^a-z0-9])' + ts[i].replace(/[^a-z0-9 ]/g, '').replace(/ /g, '[^a-z0-9]+')).exec(plain); if (m) pos = m.index + m[1].length; }
    if (pos < 0) return text.slice(0, 110);
    var st = Math.max(0, pos - 34);
    if (st > 0) { var sp = text.indexOf(' ', st); if (sp > 0 && sp < pos) st = sp + 1; }
    return (st > 0 ? '…' : '') + text.slice(st, st + 120);
  }
  function rank(raw) {
    var qs = norm(raw), info = { fix: '', intent: '', contact: false };
    if (!qs) return { list: docs.filter(function (x) { return x.o.p; }).slice(0, 6).map(function (x) { return { x: x, u: x.o.u, sn: '' }; }), info: info };
    var endsSpace = /\s$/.test(raw), base = qs.split(' '), terms = [], fixed = [];
    base.forEach(function (t, i) {
      var r = resolve(t, i === base.length - 1 && !endsSpace);
      r.forEach(function (z, k) { terms.push({ w: z[0], wt: z[1], must: k === 0, pre: i === base.length - 1 && !endsSpace }); });
      fixed.push(r[0][0]); if (r[0][2]) info.fix = 1;
    });
    var fq = fixed.join(' ');
    if (info.fix) info.fix = fq;
    // dong nghia ca cum 2 tu va tung tu
    var syn = {};
    for (var i = 0; i < fixed.length; i++) { var one = SYN[fixed[i]], two = fixed[i + 1] && SYN[fixed[i] + ' ' + fixed[i + 1]]; [one, two].forEach(function (z) { if (z) z.split(' ').forEach(function (w) { if (w.length > 2 && fixed.indexOf(w) < 0) syn[w] = 1; }); }); }
    Object.keys(syn).forEach(function (w) { terms.push({ w: w, wt: 0.45, must: false, pre: false }); });
    INTENT.forEach(function (it) { if (!info.intent && it.re.test(fq)) info.intent = it.u; });
    info.contact = CONTACT.test(fq);
    var need = terms.filter(function (t) { return t.must; }).length;
    function score(x, strict) {
      var fs = 0, hits = 0, best = 0, bp = null;
      var pscore = x.p.map(function () { return 0; });
      terms.forEach(function (t) {
        var idf = Math.max(Math.log(1 + (N - (df[t.w] || 0.5) + 0.5) / ((df[t.w] || 0.5) + 0.5)), 0.3), s = 0;
        F.forEach(function (p) { s += p[1] * bm(x.f[p[0]], t.w, t.pre, avg[p[0]]); });
        var ph = 0;
        x.p.forEach(function (q, j) { var v = 1.5 * bm(q.hw, t.w, t.pre, 6) + 0.9 * bm(q.xw, t.w, t.pre, pavg); pscore[j] += v * idf * t.wt; if (v) ph = 1; });
        if (s || ph) { fs += s * idf * t.wt; if (t.must) hits++; }
      });
      if (strict && hits < need) return null;
      pscore.forEach(function (v, j) { if (v > best) { best = v; bp = x.p[j]; } });
      var tot = fs + 0.8 * best;
      if (!tot) return null;
      tot *= 0.6 + 0.4 * (hits / (need || 1));
      if (x.nt.indexOf(fq) === 0) tot += 8; else if (x.nt.indexOf(fq) >= 0) tot += 5; else if (x.all.indexOf(fq) >= 0) tot += 2;
      if (x.o.p && fs > 1.2) tot += 3;
      if (info.intent && x.o.u === info.intent) tot += 30;
      var u = x.o.u;
      // nhay thang toi doan khop neu doan do manh hon phan dau trang
      if (bp && bp.a && u.indexOf('#') < 0 && best > fs * 0.6) u = u + '#' + bp.a;
      var ts = [fq].concat(terms.map(function (t) { return t.w; }));
      var sn = bp && best > 0.4 ? (bp.h && norm(bp.h) !== x.nt ? '<i>' + mark(bp.h, ts.join(' ')) + ':</i> ' : '') + mark(snippet(bp.x, ts), ts.join(' ')) : '';
      return { s: tot, x: x, u: u, sn: sn };
    }
    var out = docs.map(function (x) { return score(x, !(info.intent && x.o.u === info.intent)); }).filter(Boolean);
    if (info.intent && !out.some(function (r) { return r.x.o.u === info.intent; })) docs.forEach(function (x) { if (x.o.u === info.intent) out.push({ s: 30, x: x, u: x.o.u, sn: '' }); });
    if (out.length < 3) { var seenU = {}; out.forEach(function (r) { seenU[r.x.o.u] = 1; }); docs.forEach(function (x) { if (!seenU[x.o.u]) { var r = score(x, false); if (r) { r.s *= 0.5; out.push(r); } } }); }
    out.sort(function (a, b) { return b.s - a.s; });
    // gom nhom theo loai, nhom nao co ket qua manh nhat len truoc
    out = out.slice(0, info.contact && base.length < 3 ? 3 : 8); var order = [], by = {};
    out.forEach(function (r) { if (!by[r.x.g]) { by[r.x.g] = []; order.push(r.x.g); } by[r.x.g].push(r); });
    var list = []; order.forEach(function (g) { by[g].forEach(function (r, k) { r.grp = k === 0 ? g : ''; list.push(r); }); });
    return { list: list, info: info, ts: terms.map(function (t) { return t.w; }).join(' ') };
  }
  function esc(s) { return (s || '').replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function mark(t, raw) {
    var ws = norm(raw).split(' ').filter(function (w) { return w.length > 1; }); if (!ws.length) return esc(t);
    var nt = t.toLowerCase().normalize('NFD'), map = [], plain = '';
    for (var i = 0; i < nt.length; i++) { var c = nt[i]; if (/[\u0300-\u036f]/.test(c)) continue; plain += c === 'đ' ? 'd' : c; map.push(i); }
    var on = new Array(t.length).fill(0);
    ws.forEach(function (w) { var re = new RegExp('(^|[^a-z0-9])(' + w.replace(/[^a-z0-9]/g, '') + ')', 'g'), m; while ((m = re.exec(plain))) { var s0 = m.index + m[1].length; for (var j = s0; j < s0 + m[2].length; j++) on[j] = 1; } });
    var r = '', o = false, src = t.normalize('NFD'), k = 0, pi = 0;
    for (var q = 0; q < src.length; q++) { var ch = src[q]; if (!/[\u0300-\u036f]/.test(ch)) { var want = !!on[pi++]; if (want !== o) { r += want ? '<mark>' : '</mark>'; o = want; } } r += esc(ch); }
    return (o ? r + '</mark>' : r).normalize('NFC');
  }


  var store = { get: function (k) { try { return JSON.parse(localStorage.getItem(k) || 'null'); } catch (e) { return null; } }, set: function (k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} } };
  function remember(q) { q = (q || '').trim(); if (q.length < 2) return; var r = (store.get('lxs_recent') || []).filter(function (z) { return norm(z) !== norm(q); }); r.unshift(q); store.set('lxs_recent', r.slice(0, 5)); }

  function init() {
    var acts = document.querySelector('.lxnav .lxnav-actions');
    if (!acts || acts.querySelector('.lxs')) return;
    var st = document.createElement('style'); st.textContent = CSSX; document.head.appendChild(st);
    var w = document.createElement('div'); w.className = 'lxs';
    w.innerHTML = '<div class="lxs-bar" role="search"><span class="lxs-ic">' + ICS + '</span><input class="lxs-i" type="search" placeholder="Tìm gì cũng được: học phí, lighting, xe..." aria-label="Tìm trên LXAM Studio" autocomplete="off" spellcheck="false" tabindex="-1"><button class="lxs-x" type="button" aria-label="Đóng tìm kiếm" tabindex="-1">' + ICX + '</button></div>' +
      '<div class="lxs-pn"><div class="lxs-gh"></div><div class="lxs-ch"></div><div class="lxs-sc"><div class="lxs-r" role="listbox"><div class="lxs-hl"></div></div></div><div class="lxs-ft"><span><i>↑</i><i>↓</i> chọn</span><span><i>Enter</i> mở <i>Esc</i> đóng</span></div></div>';
    acts.insertBefore(w, acts.firstChild);
    var bar = w.querySelector('.lxs-bar'), inp = w.querySelector('.lxs-i'), x = w.querySelector('.lxs-x'), sc = w.querySelector('.lxs-sc'), r = w.querySelector('.lxs-r'), hl = w.querySelector('.lxs-hl'), gh = w.querySelector('.lxs-gh'), ch = w.querySelector('.lxs-ch');
    var ready = false, rows = [], k = 0, tm, pool = {};
    bar.setAttribute('tabindex', '0'); bar.setAttribute('aria-label', 'Tìm kiếm');
    function load() {
      if (ready) return; ready = 'loading';
      fetch('assets/lx-search.json?v=2').then(function (z) { return z.json(); }).then(function (d) { prep(d); ready = true; find(); }).catch(function () { ready = false; });
    }
    function moveHl(animate) {
      var a = rows[k]; if (!a) { hl.style.opacity = '0'; return; }
      if (!animate) hl.style.transition = 'none';
      hl.style.opacity = '1'; hl.style.height = a.offsetHeight + 'px'; hl.style.transform = 'translateY(' + a.parentNode.offsetTop + 'px)';
      if (!animate) { hl.offsetHeight; hl.style.transition = ''; }
      rows.forEach(function (y, j) { y.classList.toggle('sel', j === k); y.setAttribute('aria-selected', j === k ? 'true' : 'false'); });
    }
    function chips(list) {
      ch.innerHTML = list.map(function (q) { return '<button class="lxs-c" type="button" data-q="' + esc(q) + '">' + svg('clock') + esc(q) + '</button>'; }).join('');
      ch.style.display = list.length ? '' : 'none';
    }
    function render(res, raw) {
      var typed = !!norm(raw), info = res.info, list = res.list;
      // tieu de nhom va dong goi y sua chinh ta
      if (!typed) gh.innerHTML = (store.get('lxs_recent') || []).length ? 'Tìm gần đây' : 'Lối tắt';
      else if (!list.length) gh.innerHTML = 'Chưa thấy kết quả';
      else if (info.fix) gh.innerHTML = '<em>Hiện kết quả cho <b>' + esc(info.fix) + '</b></em>';
      else gh.innerHTML = '';
      gh.style.display = gh.innerHTML ? '' : 'none';
      chips(typed ? [] : (store.get('lxs_recent') || []));
      // FLIP: ghi vi tri cu
      var old = {}, h0 = sc.offsetHeight;
      Array.prototype.forEach.call(r.children, function (el) { if (el.dataset && el.dataset.key) old[el.dataset.key] = el.getBoundingClientRect().top; });
      var keep = {}, nodes = [];
      if (typed && info.contact) {
        nodes.push(row('ans:contact', '<a class="lxs-rw" href="https://zalo.me/0942890363" target="_blank" rel="noopener"><span class="lxs-t">' + svg('phone') + '</span><span class="lxs-tx"><b>Nói chuyện trực tiếp với LXAM</b><small>Zalo và hotline 0942 890 363</small></span><span class="lxs-ar">' + ICA + '</span></a>'));
        nodes.push(row('ans:btn', '<div class="lxs-ans"><a class="lxs-ab pri" href="https://zalo.me/0942890363" target="_blank" rel="noopener">' + svg('chat') + 'Nhắn Zalo</a><a class="lxs-ab" href="tel:0942890363">' + svg('phone') + 'Gọi ngay</a></div>'));
      }
      if (typed && !list.length) {
        nodes.push(row('empty', '<div class="lxs-em">Thử từ ngắn hơn, ví dụ “lighting”, “học phí”, “xe”. Cần gấp thì nhắn Zalo 0942 890 363, tôi trả lời trong ngày.</div>'));
      }
      if (!typed) nodes.push(row('g:Lối tắt', '<div class="lxs-g">Lối tắt</div>'));
      list.forEach(function (it) {
        if (typed && it.grp) nodes.push(row('g:' + it.grp, '<div class="lxs-g">' + esc(it.grp) + '</div>'));
        var o = it.x.o, sub = it.sn || esc(o.d || '');
        nodes.push(row('u:' + it.u, '<a class="lxs-rw" role="option" href="' + esc(it.u) + '"><span class="lxs-t">' + svg(o.i) + '</span><span class="lxs-tx"><b>' + mark(o.t, res.ts || raw) + '</b>' + (sub ? '<small>' + sub + '</small>' : '') + '</span><span class="lxs-ar">' + ICA + '</span></a>'));
      });
      function row(key, htmlStr) {
        var el = pool[key];
        if (!el) { el = document.createElement('div'); el.dataset.key = key; pool[key] = el; el._new = true; }
        if (el._h !== htmlStr) { el.innerHTML = htmlStr; el._h = htmlStr; }
        keep[key] = 1; return el;
      }
      // dung lai cay DOM theo thu tu moi, giu nguyen phan tu cu de truot muot
      Array.prototype.slice.call(r.children).forEach(function (el) { if (el !== hl && !keep[el.dataset.key]) r.removeChild(el); });
      nodes.forEach(function (el) { r.appendChild(el); });
      Object.keys(pool).forEach(function (key) { if (!keep[key]) delete pool[key]; });
      rows = Array.prototype.slice.call(r.querySelectorAll('a.lxs-rw[role=option]'));
      var ci = rows.length ? 0 : -1; k = Math.max(ci, 0);
      if (!RM) {
        var h1 = sc.offsetHeight;
        if (Math.abs(h1 - h0) > 2 && w.classList.contains('on')) sc.animate([{ height: h0 + 'px' }, { height: h1 + 'px' }], { duration: 480, easing: EASE });
        var nIdx = 0;
        nodes.forEach(function (el) {
          var key = el.dataset.key;
          if (el._new || old[key] == null) {
            el._new = false;
            el.animate([{ opacity: 0, transform: 'translateY(12px) scale(.98)', filter: 'blur(6px)' }, { opacity: 1, transform: 'none', filter: 'blur(0)' }], { duration: 560, delay: Math.min(nIdx++, 8) * 38, easing: SPR, fill: 'backwards' });
          } else {
            var dy = old[key] - el.getBoundingClientRect().top;
            if (Math.abs(dy) > 1) el.animate([{ transform: 'translateY(' + dy + 'px)' }, { transform: 'none' }], { duration: 560, easing: SPR });
          }
        });
      } else nodes.forEach(function (el) { el._new = false; });
      sc.scrollTop = 0;
      requestAnimationFrame(function () { moveHl(false); });
    }
    function find() { if (ready !== true) return; render(rank(inp.value), inp.value); }
    function go(a) { if (!a) return; remember(inp.value); location.href = a.getAttribute('href'); }
    function open() { if (w.classList.contains('on')) return; w.classList.add('on'); inp.tabIndex = 0; x.tabIndex = 0; load(); find(); setTimeout(function () { inp.focus(); }, 150); }
    function close() { w.classList.remove('on'); inp.value = ''; inp.tabIndex = -1; x.tabIndex = -1; inp.blur(); }
    bar.addEventListener('click', open);
    bar.addEventListener('keydown', function (e) { if ((e.key === 'Enter' || e.key === ' ') && e.target === bar) { e.preventDefault(); open(); } });
    x.addEventListener('click', function (e) { e.stopPropagation(); close(); bar.focus(); });
    inp.addEventListener('input', function () { clearTimeout(tm); tm = setTimeout(find, 35); });
    ch.addEventListener('click', function (e) { var b = e.target.closest('.lxs-c'); if (!b) return; inp.value = b.getAttribute('data-q'); find(); inp.focus(); });
    r.addEventListener('mousemove', function (e) { var a = e.target.closest('a.lxs-rw[role=option]'); if (!a) return; var j = rows.indexOf(a); if (j >= 0 && j !== k) { k = j; moveHl(true); } });
    r.addEventListener('click', function (e) { var a = e.target.closest('a.lxs-rw'); if (a && !a.target) remember(inp.value); });
    inp.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') { close(); bar.focus(); }
      else if ((e.key === 'ArrowDown' || e.key === 'ArrowUp') && rows.length) { e.preventDefault(); k = (k + (e.key === 'ArrowDown' ? 1 : rows.length - 1)) % rows.length; moveHl(true); rows[k].scrollIntoView({ block: 'nearest' }); }
      else if (e.key === 'Enter' && rows[k]) { e.preventDefault(); go(rows[k]); }
    });
    document.addEventListener('click', function (e) { if (w.classList.contains('on') && e.target.isConnected && !w.contains(e.target)) close(); });
    document.addEventListener('keydown', function (e) { if ((e.key === '/' || (e.key === 'k' && (e.metaKey || e.ctrlKey))) && !/input|textarea|select/i.test(e.target.tagName || '')) { e.preventDefault(); open(); } });
    bar.addEventListener('pointerenter', load, { once: true });
    if (window.ResizeObserver) new ResizeObserver(function () { moveHl(false); }).observe(r);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { moveHl(false); });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', function () { setTimeout(init, 0); }); else setTimeout(init, 0);
})();

/* LXAM chat loader */
(function () {
  if (window.__lxChatLoader) return; window.__lxChatLoader = 1;
  var link = document.querySelector('link[href*="assets/lx.css"]');
  var base = link ? link.href.replace(/assets\/lx\.css.*$/, '') : '/';
  function go() { var s = document.createElement('script'); s.src = base + 'assets/lx-chat.js?v=2'; s.defer = true; document.body.appendChild(s); }
  if (document.readyState === 'complete') setTimeout(go, 1200); else window.addEventListener('load', function () { setTimeout(go, 1200); });
})();
