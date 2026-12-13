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

/* Menu gọn: nút + kính cam mờ, bảng xổ ra có thanh sáng chạy theo chuột */
(function () {
  if (window.__lxmenu) return;
  window.__lxmenu = 1;
  var CSS = [
    '.lxm-fab{position:relative;width:44px;height:44px;border:0;border-radius:50%;cursor:pointer;flex:none;padding:0;',
    'background:rgba(255,122,26,.78);-webkit-backdrop-filter:blur(14px) saturate(1.4);backdrop-filter:blur(14px) saturate(1.4);',
    'box-shadow:inset 0 0 0 1px rgba(255,190,140,.45),inset 0 1px 0 rgba(255,225,200,.35),0 6px 18px -8px rgba(255,122,26,.55);',
    'transition:transform .35s cubic-bezier(.32,1.42,.5,1),background .25s;}',
    '.lxm-fab:hover{background:rgba(255,122,26,.9);transform:scale(1.05);}',
    '.lxm-fab:active{transform:scale(.94);}',
    '.lxm-fab:focus-visible{outline:2px solid #fff;outline-offset:4px;}',
    '.lxm-fab i,.lxm-fab i::after{position:absolute;left:50%;top:50%;width:16px;height:1.6px;margin:-.8px 0 0 -8px;background:#fff;border-radius:2px;content:"";}',
    '.lxm-fab i::after{transform:rotate(90deg);left:0;top:0;margin:0;}',
    '.lxm-fab i{transition:transform .5s cubic-bezier(.32,1.42,.5,1);}',
    '.lxm-open .lxm-fab{background:rgba(255,122,26,.62);}',
    '.lxm-open .lxm-fab i{transform:rotate(135deg);}',
    '.lxm-panel{position:absolute;top:calc(100% + 10px);right:var(--pad,24px);width:min(360px,calc(100vw - 24px));padding:10px;border-radius:28px;z-index:210;',
    'font-family:\'Google Sans\',\'Be Vietnam Pro\',system-ui,sans-serif;text-align:left;',
    'background:rgba(20,20,20,.95);-webkit-backdrop-filter:blur(26px) saturate(1.5);backdrop-filter:blur(26px) saturate(1.5);',
    'box-shadow:inset 0 0 0 1px rgba(255,255,255,.09),inset 0 1px 0 rgba(255,255,255,.14),0 40px 80px -24px rgba(0,0,0,.9);',
    'transform-origin:calc(100% - 30px) -10px;transform:scale(.6) translateY(-10px);opacity:0;visibility:hidden;',
    'clip-path:inset(0 0 100% 30% round 28px);max-height:calc(100vh - 110px);overflow:auto;',
    'transition:transform .45s cubic-bezier(.2,.8,.2,1),opacity .25s ease,clip-path .45s cubic-bezier(.2,.8,.2,1),visibility 0s .45s;}',
    '.lxm-open .lxm-panel{transform:none;opacity:1;visibility:visible;clip-path:inset(0 0 0 0 round 28px);',
    'transition:transform .6s cubic-bezier(.32,1.42,.5,1),opacity .2s ease,clip-path .5s cubic-bezier(.2,.8,.2,1),visibility 0s;}',
    '.lxm-grp{font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:#6f6862;padding:12px 16px 6px;}',
    '.lxm-list{position:relative;list-style:none;padding:0;margin:0;}',
    '.lxm-hl{position:absolute;left:0;right:0;top:0;height:52px;border-radius:18px;pointer-events:none;opacity:0;',
    'background:rgba(255,255,255,.075);box-shadow:inset 0 0 0 1px rgba(255,255,255,.05),inset 0 1px 0 rgba(255,255,255,.07);',
    'transition:transform .45s cubic-bezier(.32,1.42,.5,1),height .45s cubic-bezier(.32,1.42,.5,1),opacity .2s ease;}',
    '.lxm-item{position:relative;display:flex;align-items:center;gap:16px;height:52px;padding:0 16px;border-radius:18px;',
    'font-size:16px;font-weight:400;letter-spacing:0;color:#e7e0d9;text-decoration:none;outline:none;',
    'opacity:0;transform:translateY(8px);transition:opacity .3s ease,transform .45s cubic-bezier(.32,1.42,.5,1),color .2s;}',
    '.lxm-open .lxm-item{opacity:1;transform:none;transition-delay:calc(var(--i)*28ms + 80ms);}',
    '.lxm-item svg{width:24px;height:24px;flex:none;color:#8d8580;shape-rendering:crispEdges;transition:color .2s;}',
    '.lxm-item svg .a{fill:currentColor;transition:fill .2s;}',
    '.lxm-item.on{color:#fff;}.lxm-item.on svg{color:#e9e2db;}.lxm-item.on svg .a,.lxm-item.cur svg .a{fill:#ff7a1a;}',
    '.lxm-item.cur{color:#ffb77f;}',
    '.lxm-item small{margin-left:auto;font-size:12px;color:#6f6862;}',
    '.lxm-sep{height:1px;margin:8px 14px;background:rgba(255,255,255,.07);}',
    '@media (max-width:820px){.lxm-panel{right:12px;}}',
    '@media (prefers-reduced-motion:reduce){.lxm-panel,.lxm-item,.lxm-hl,.lxm-fab i{transition:none!important;}}'
  ].join('');

  var ICONS = {
    course:['............','....####....','..##....##..','##........##','..##....##..','#...####...#','#..........#','#.*......*.#','#..######..#','.##......##.','...######...','............'],
    path:['...........*','..........**','#.........*.','##.......#..','#.#.....#...','#..#...#....','....#.#.....','.....#......','............','..**........','..**........','............'],
    play:['############','#..........#','#....#.....#','#....##....#','#....#*#...#','#....##....#','#....#.....#','#..........#','############','....#..#....','...######...','............'],
    book:['............','.####..####.','#....##....#','#.**.##....#','#....##.**.#','#.**.##....#','#....##.**.#','#....##....#','.####..####.','......##....','............','............'],
    image:['############','#..........#','#.......**.#','#.......**.#','#..#.......#','#.###......#','#######..#.#','########.###','############','............','............','............'],
    star:['.....#......','....#*#.....','....#*#.....','#####*#####.','.#*******#..','..#*****#...','..#*****#...','.#**#.#**#..','.#.#...#.#..','#.#.....#.#.','............','............'],
    pen:['#########...','#.......#...','#.###...#...','#.......#..*','#.####..#.**','#......#.**.','#.###.#.**..','#.....#**...','#......#....','#########...','............','............'],
    user:['....####....','...#....#...','...#....#...','...#....#...','....####....','............','..########..','.#..*..*...#','#..........#','#..........#','############','............'],
    bag:['....####....','...#....#...','############','#..........#','#....**....#','############','#..........#','#..........#','#..........#','############','............','............'],
    chat:['.##########.','#..........#','#..*.*.*...#','#..........#','#..........#','.##########.','...#........','..#.........','.#..........','............','............','............']
  };
  function px(name) {
    var r = '';
    ICONS[name].forEach(function (row, y) {
      for (var x = 0; x < row.length; x++) {
        if (row[x] === '#') r += '<rect x="' + x + '" y="' + y + '" width="1" height="1" fill="currentColor"/>';
        if (row[x] === '*') r += '<rect class="a" x="' + x + '" y="' + y + '" width="1" height="1"/>';
      }
    });
    return '<svg viewBox="0 0 12 12" aria-hidden="true">' + r + '</svg>';
  }

  function mount() {
    var nav = document.querySelector('.lxnav'), acts = nav && nav.querySelector('.lxnav-actions');
    if (!nav || !acts || nav.querySelector('.lxm-fab')) return;
    var file = (location.pathname.split('/').pop() || 'index.html');
    var home = file === 'index.html' ? '' : 'index.html';
    var MENU = [
      ['Học', [['Khóa học','khoa-hoc.html','course'],['Lộ trình & học phí','lo-trinh.html','path'],['Khu học viên','hoc-vien.html','play','Vào học'],['Cẩm nang Blender','cam-nang.html','book']]],
      ['Studio', [['Portfolio',home + '#portfolio','image'],['Bài học viên','du-an-hoc-vien.html','star'],['Blog','blog.html','pen'],['Về chúng tôi','ve-chung-toi.html','user'],['Cơ hội nghề nghiệp','nghe-nghiep.html','bag'],['Liên hệ',home + '#lienhe','chat']]]
    ];
    var n = 0, html = '';
    MENU.forEach(function (g, gi) {
      if (gi) html += '<div class="lxm-sep"></div>';
      html += '<div class="lxm-grp">' + g[0] + '</div><ul class="lxm-list" role="none"><span class="lxm-hl"></span>';
      g[1].forEach(function (it) {
        var cur = it[1] === file || (file === 'vao-hoc.html' && it[1] === 'hoc-vien.html') || (file === 'hoc-thu.html' && it[1] === 'hoc-vien.html');
        html += '<li role="none"><a class="lxm-item' + (cur ? ' cur' : '') + '" role="menuitem" href="' + it[1] + '" style="--i:' + (n++) + '"' +
          (cur ? ' aria-current="page"' : '') + '>' + px(it[2]) + '<span>' + it[0] + '</span>' + (it[3] ? '<small>' + it[3] + '</small>' : '') + '</a></li>';
      });
      html += '</ul>';
    });

    var st = document.createElement('style'); st.textContent = CSS; document.head.appendChild(st);
    var fab = document.createElement('button');
    fab.type = 'button'; fab.className = 'lxm-fab';
    fab.setAttribute('aria-label', 'Mở menu'); fab.setAttribute('aria-expanded', 'false'); fab.setAttribute('aria-controls', 'lxm-panel');
    fab.innerHTML = '<i></i>';
    acts.appendChild(fab);
    var panel = document.createElement('div');
    panel.className = 'lxm-panel'; panel.id = 'lxm-panel'; panel.setAttribute('role', 'menu'); panel.setAttribute('aria-label', 'Menu');
    panel.innerHTML = html;
    nav.appendChild(panel);

    var items = [].slice.call(panel.querySelectorAll('.lxm-item')), lists = [].slice.call(panel.querySelectorAll('.lxm-list'));
    function focusItem(el) {
      items.forEach(function (i) { i.classList.toggle('on', i === el); });
      lists.forEach(function (l) {
        var hl = l.querySelector('.lxm-hl');
        if (el && l.contains(el)) {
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
      fab.setAttribute('aria-expanded', v); fab.setAttribute('aria-label', v ? 'Đóng menu' : 'Mở menu');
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
