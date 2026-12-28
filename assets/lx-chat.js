/* LXAM Studio chat, khung chat kiểu Messenger theo nhận diện LXAM. */
(function () {
  'use strict';
  var ENDPOINT = 'https://script.google.com/macros/s/AKfycbyM6BKAxgfmuQnuYVQ8_OzUHZb2UC1MVrWGZ6Anc9Dll4ivmnqJwb-eWdIK89ufq2e2/exec';
  var DEMO = /[?&]chatdemo=1/.test(location.search);
  if (window.__lxChat || (!ENDPOINT && !DEMO)) return;
  window.__lxChat = 1;

  var LOGO = 'assets/logo-mark.png';
  var root = (document.querySelector('link[href*="assets/lx.css"]') || {}).href;
  if (root) LOGO = root.replace(/assets\/lx\.css.*$/, 'assets/logo-mark.png');
  var HOTLINE = '0942 890 363';
  var store = {
    get: function (k) { try { return JSON.parse(localStorage.getItem('lxchat_' + k)); } catch (e) { return null; } },
    set: function (k, v) { try { localStorage.setItem('lxchat_' + k, JSON.stringify(v)); } catch (e) {} },
    del: function (k) { try { localStorage.removeItem('lxchat_' + k); } catch (e) {} }
  };
  var mem = { token: store.get('token'), name: store.get('name'), msgs: store.get('msgs') || [] };

  var css = '' +
  '.lxc,.lxc *{box-sizing:border-box;margin:0;letter-spacing:normal;text-transform:none;font-family:"Google Sans","Be Vietnam Pro",system-ui,sans-serif}' +
  '.lxc-fab{position:fixed;right:22px;bottom:22px;z-index:9500;width:60px;height:60px;border-radius:50%;border:1px solid rgba(255,122,26,.55);' +
  'background:rgba(18,18,18,.72);backdrop-filter:blur(16px) saturate(140%);-webkit-backdrop-filter:blur(16px) saturate(140%);cursor:pointer;display:grid;place-items:center;' +
  'transition:transform .25s cubic-bezier(.2,.8,.2,1),border-color .25s;padding:0}' +
  '.lxc-fab:hover{transform:translateY(-2px);border-color:#ff7a1a}.lxc-fab:active{transform:scale(.96)}' +
  '.lxc-fab img{width:30px;height:30px;display:block}' +
  '.lxc-fab .lxc-x{display:none;color:#fff;font-size:22px;line-height:1}.lxc-open .lxc-fab img{display:none}.lxc-open .lxc-fab .lxc-x{display:block}' +
  '.lxc-dot{position:absolute;top:2px;right:2px;width:14px;height:14px;border-radius:50%;background:#ff7a1a;border:2px solid #000;display:none}' +
  '.lxc-unread .lxc-dot{display:block}' +
  '.lxc-teaser{position:fixed;right:22px;bottom:94px;z-index:9500;max-width:250px;padding:12px 14px;border-radius:16px 16px 4px 16px;' +
  'background:rgba(22,22,22,.88);backdrop-filter:blur(16px);-webkit-backdrop-filter:blur(16px);border:1px solid rgba(255,255,255,.1);color:#f2ebe4;font-size:13.5px;line-height:1.45;' +
  'cursor:pointer;opacity:0;transform:translateY(8px);transition:opacity .3s,transform .3s;pointer-events:none}' +
  '.lxc-teaser.on{opacity:1;transform:none;pointer-events:auto}.lxc-teaser b{color:#fff;font-weight:500}' +
  '.lxc-teaser button{position:absolute;top:-8px;left:-8px;width:22px;height:22px;border-radius:50%;border:1px solid rgba(255,255,255,.15);background:#1c1c1c;color:#bbb;font-size:12px;cursor:pointer;padding:0}' +
  '.lxc-panel{position:fixed;right:22px;bottom:94px;z-index:9501;width:380px;height:min(600px,calc(100vh - 120px));display:flex;flex-direction:column;border-radius:20px;overflow:hidden;' +
  'background:rgba(12,12,12,.86);backdrop-filter:blur(24px) saturate(140%);-webkit-backdrop-filter:blur(24px) saturate(140%);border:1px solid rgba(255,255,255,.09);' +
  'box-shadow:0 24px 70px rgba(0,0,0,.55);opacity:0;transform:translateY(14px) scale(.98);transform-origin:bottom right;pointer-events:none;transition:opacity .25s,transform .3s cubic-bezier(.2,.8,.2,1)}' +
  '.lxc-open .lxc-panel{opacity:1;transform:none;pointer-events:auto}' +
  '.lxc-head{display:flex;align-items:center;gap:11px;padding:14px 14px 13px 16px;border-bottom:1px solid rgba(255,255,255,.07);background:linear-gradient(180deg,rgba(255,122,26,.10),rgba(255,122,26,0))}' +
  '.lxc-av{position:relative;width:38px;height:38px;flex:none;border-radius:50%;background:#000;border:1px solid rgba(255,122,26,.5);display:grid;place-items:center}' +
  '.lxc-av img{width:21px;height:21px}.lxc-av:after{content:"";position:absolute;right:-1px;bottom:-1px;width:11px;height:11px;border-radius:50%;background:#31c75b;border:2px solid #111}' +
  '.lxc-ttl{flex:1;min-width:0}.lxc-ttl b{display:block;color:#fff;font-size:15px;font-weight:500;letter-spacing:.01em}.lxc-ttl span{display:block;color:#9a8f84;font-size:12px;margin-top:1px}' +
  '.lxc-hb{width:32px;height:32px;border-radius:50%;border:0;background:transparent;color:#bdb3a9;cursor:pointer;font-size:18px;line-height:1;padding:0}.lxc-hb:hover{background:rgba(255,255,255,.07);color:#fff}' +
  '.lxc-body{flex:1;overflow-y:auto;padding:16px 14px 8px;display:flex;flex-direction:column;gap:6px;scrollbar-width:thin;scrollbar-color:#333 transparent}' +
  '.lxc-row{display:flex;align-items:flex-end;gap:8px;max-width:100%}.lxc-row.me{justify-content:flex-end}' +
  '.lxc-mav{width:26px;height:26px;flex:none;border-radius:50%;background:#000;border:1px solid rgba(255,255,255,.12);display:grid;place-items:center}.lxc-mav img{width:14px;height:14px}' +
  '.lxc-mav.hide{visibility:hidden}' +
  '.lxc-b{max-width:78%;padding:9px 13px;border-radius:18px;font-size:14px;line-height:1.5;color:#f2ebe4;background:rgba(255,255,255,.075);border:1px solid rgba(255,255,255,.06);' +
  'white-space:pre-wrap;word-wrap:break-word;overflow-wrap:anywhere;animation:lxcIn .25s ease}' +
  '.lxc-b a{color:#ff9a4d;text-decoration:underline;text-underline-offset:2px}.lxc-b b{color:#fff;font-weight:500}' +
  '.me .lxc-b{background:linear-gradient(135deg,#ff8a2a,#e8420f);border-color:transparent;color:#fff}.me .lxc-b a{color:#fff}' +
  '.lxc-b.err{background:rgba(226,45,15,.12);border-color:rgba(226,45,15,.35)}' +
  '@keyframes lxcIn{from{opacity:0;transform:translateY(4px)}to{opacity:1;transform:none}}' +
  '.lxc-typing{display:inline-flex;gap:4px;padding:12px 14px}.lxc-typing i{width:7px;height:7px;border-radius:50%;background:#9a8f84;animation:lxcDot 1.2s infinite}' +
  '.lxc-typing i:nth-child(2){animation-delay:.15s}.lxc-typing i:nth-child(3){animation-delay:.3s}' +
  '@keyframes lxcDot{0%,60%,100%{opacity:.35;transform:none}30%{opacity:1;transform:translateY(-3px)}}' +
  '.lxc-chips{display:flex;flex-wrap:wrap;gap:6px;padding:4px 0 6px 34px}' +
  '.lxc-chip{border:1px solid rgba(255,122,26,.45);background:rgba(255,122,26,.07);color:#ffb27a;border-radius:999px;padding:7px 12px;font-size:13px;cursor:pointer;transition:background .2s}' +
  '.lxc-chip:hover{background:rgba(255,122,26,.18);color:#fff}' +
  '.lxc-foot{padding:10px 12px 8px;border-top:1px solid rgba(255,255,255,.07)}' +
  '.lxc-bar{display:flex;align-items:flex-end;gap:8px}' +
  '.lxc-in{flex:1;resize:none;max-height:110px;min-height:40px;padding:10px 14px;border-radius:20px;border:1px solid rgba(255,255,255,.1);background:rgba(255,255,255,.06);color:#fff;font-size:14px;line-height:1.4;outline:none}' +
  '.lxc-in:focus{border-color:rgba(255,122,26,.6)}.lxc-in::placeholder{color:#8b8178}' +
  '.lxc-send{width:40px;height:40px;flex:none;border-radius:50%;border:0;background:#ff7a1a;color:#111;cursor:pointer;display:grid;place-items:center;padding:0;transition:opacity .2s,transform .15s}' +
  '.lxc-send:disabled{opacity:.35;cursor:default}.lxc-send:not(:disabled):active{transform:scale(.94)}' +
  '.lxc-note{margin:7px 2px 0;font-size:11px;color:#8b8178;text-align:center;line-height:1.4}' +
  '.lxc-gate{padding:20px 18px;display:flex;flex-direction:column;gap:10px;overflow-y:auto;flex:1}' +
  '.lxc-gate h3{margin:4px 0 0;color:#fff;font-size:19px;font-weight:500;line-height:1.3}.lxc-gate p{margin:0 0 6px;color:#bdb3a9;font-size:13.5px;line-height:1.55}' +
  '.lxc-gate label{display:flex;flex-direction:column;gap:6px;color:#d6ccc2;font-size:12.5px}' +
  '.lxc-gate input{height:44px;padding:0 14px;border-radius:12px;border:1px solid rgba(255,255,255,.12);background:rgba(255,255,255,.06);color:#fff;font-size:14.5px;outline:none}' +
  '.lxc-gate input:focus{border-color:rgba(255,122,26,.7)}' +
  '.lxc-go{margin-top:6px;height:46px;border-radius:12px;border:1px solid rgba(255,122,26,.7);background:rgba(255,122,26,.88);color:#111;font-size:15px;font-weight:500;cursor:pointer}' +
  '.lxc-go:disabled{opacity:.5;cursor:default}.lxc-gerr{min-height:18px;color:#ff8a6a;font-size:12.5px}' +
  '.lxc-priv{font-size:11.5px;color:#8b8178;line-height:1.5}' +
  '@media (max-width:520px){.lxc-panel{right:0;bottom:0;width:100%;height:100%;height:100dvh;border-radius:0;border:0}' +
  '.lxc-open .lxc-fab{display:none}.lxc-fab{right:16px;bottom:16px}.lxc-teaser{right:16px;bottom:86px}.lxc-in{font-size:16px}}' +
  '@media (prefers-reduced-motion:reduce){.lxc-panel,.lxc-fab,.lxc-teaser,.lxc-b{transition:none;animation:none}}';

  var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);

  var wrap = document.createElement('div');
  wrap.className = 'lxc';
  wrap.innerHTML =
    '<div class="lxc-teaser" role="button" tabindex="0"><button type="button" aria-label="Ẩn">✕</button>Chào bạn, mình là trợ lý của <b>LXAM Studio</b>. Cần tư vấn khoá học hay dự án 3D cứ nhắn mình nhé.</div>' +
    '<div class="lxc-panel" role="dialog" aria-label="Chat với LXAM Studio" aria-hidden="true">' +
      '<div class="lxc-head"><div class="lxc-av"><img alt="" src="' + LOGO + '"></div>' +
      '<div class="lxc-ttl"><b>LXAM Studio</b><span>Thường trả lời ngay</span></div>' +
      '<button class="lxc-hb lxc-min" type="button" aria-label="Thu nhỏ">–</button></div>' +
      '<div class="lxc-main" style="display:flex;flex-direction:column;flex:1;min-height:0"></div>' +
    '</div>' +
    '<button class="lxc-fab" type="button" aria-label="Mở khung chat LXAM Studio"><img alt="" src="' + LOGO + '"><span class="lxc-x">✕</span><span class="lxc-dot"></span></button>';
  document.body.appendChild(wrap);

  var $ = function (s) { return wrap.querySelector(s); };
  var panel = $('.lxc-panel'), main = $('.lxc-main'), fab = $('.lxc-fab'), teaser = $('.lxc-teaser');
  var body, input, send, busy = false;

  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function fmt(s) {
    return esc(s)
      .replace(/\*\*(.+?)\*\*/g, '<b>$1</b>')
      .replace(/\[([^\]]+)\]\((https?:\/\/[^\s)]+)\)/g, '<a href="$2" target="_blank" rel="noopener">$1</a>')
      .replace(/(^|[^"=>])(https?:\/\/[^\s<)"]+[^\s<).,;:!?"])/g, '$1<a href="$2" target="_blank" rel="noopener">$2</a>')
  }

  function open() {
    wrap.classList.add('lxc-open'); wrap.classList.remove('lxc-unread');
    panel.setAttribute('aria-hidden', 'false'); teaser.classList.remove('on'); store.set('seen', 1);
    if (!main.firstChild) render();
    emit('open');
    setTimeout(function () { var f = main.querySelector('input,textarea'); if (f && window.innerWidth > 520) f.focus(); }, 260);
    scroll();
  }
  function close() { wrap.classList.remove('lxc-open'); panel.setAttribute('aria-hidden', 'true'); emit('close'); }
  function emit(type) { try { window.dispatchEvent(new CustomEvent('lxchat', { detail: { type: type } })); } catch (e) {} }
  window.LXChat = { open: open, close: close, toggle: function () { wrap.classList.contains('lxc-open') ? close() : open(); }, el: wrap };
  fab.addEventListener('click', function () { wrap.classList.contains('lxc-open') ? close() : open(); });
  $('.lxc-min').addEventListener('click', close);
  teaser.addEventListener('click', function (e) { if (e.target.tagName === 'BUTTON') { teaser.classList.remove('on'); store.set('seen', 1); e.stopPropagation(); return; } open(); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && wrap.classList.contains('lxc-open')) close(); });
  if (!store.get('seen')) setTimeout(function () { if (!wrap.classList.contains('lxc-open')) { teaser.classList.add('on'); wrap.classList.add('lxc-unread'); } }, 7000);

  function render() { mem.token ? renderChat() : renderGate(); }

  function renderGate() {
    main.innerHTML =
      '<form class="lxc-gate" novalidate>' +
        '<h3>Chào bạn 👋</h3>' +
        '<p>Để mình tư vấn sát với bạn hơn, cho mình xin tên và số điện thoại nhé. Khi cần, LXAM có thể gọi lại trao đổi kỹ hơn.</p>' +
        '<label>Tên của bạn<input name="name" autocomplete="name" maxlength="60" required></label>' +
        '<label>Số điện thoại / Zalo<input name="phone" type="tel" inputmode="tel" autocomplete="tel" maxlength="15" required></label>' +
        '<label>Email (không bắt buộc)<input name="email" type="email" autocomplete="email" maxlength="120"></label>' +
        '<div class="lxc-gerr" aria-live="polite"></div>' +
        '<button class="lxc-go" type="submit">Bắt đầu trò chuyện</button>' +
        '<div class="lxc-priv">Thông tin chỉ dùng để LXAM Studio tư vấn cho bạn, không chia sẻ cho bên nào khác.</div>' +
      '</form>';
    var f = main.querySelector('form'), err = f.querySelector('.lxc-gerr'), btn = f.querySelector('.lxc-go');
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var d = { name: f.name.value.trim(), phone: f.phone.value.trim(), email: f.email.value.trim() };
      if (d.name.length < 2) { err.textContent = 'Bạn cho mình xin tên nhé.'; f.name.focus(); return; }
      if (!/^(\+?84|0)\d{9,10}$/.test(d.phone.replace(/[^\d+]/g, ''))) { err.textContent = 'Số điện thoại chưa đúng, bạn kiểm tra lại giúp mình.'; f.phone.focus(); return; }
      err.textContent = ''; btn.disabled = true; btn.textContent = 'Đang kết nối…';
      api({ action: 'login', name: d.name, phone: d.phone, email: d.email, page: location.pathname }).then(function (r) {
        if (!r.ok) throw new Error(r.error);
        mem.token = r.token; mem.name = r.name; store.set('token', r.token); store.set('name', r.name);
        renderChat(); emit('login');
      }).catch(function (x) { err.textContent = x.message || 'Không kết nối được, bạn thử lại nhé.'; btn.disabled = false; btn.textContent = 'Bắt đầu trò chuyện'; });
    });
  }

  function renderChat() {
    main.innerHTML =
      '<div class="lxc-body" aria-live="polite"></div>' +
      '<div class="lxc-foot"><form class="lxc-bar"><textarea class="lxc-in" rows="1" placeholder="Nhắn cho LXAM…" maxlength="1500" aria-label="Tin nhắn"></textarea>' +
      '<button class="lxc-send" type="submit" aria-label="Gửi" disabled><svg width="18" height="18" viewBox="0 0 256 256" fill="currentColor"><path d="M231.4 44.34v0l-58.25 192a16 16 0 0 1-14.17 11.6c-.32 0-.63 0-.95 0a15.83 15.83 0 0 1-14.4-9.17l-37.23-78.6a4 4 0 0 1 .79-4.55l44.91-44.9a8 8 0 0 0-11.32-11.32l-44.91 44.9a4 4 0 0 1-4.55.79L12.71 107.4a16 16 0 0 1 2.48-29.89l192-58.25A16 16 0 0 1 231.4 44.34Z"/></svg></button></form>' +
      '<div class="lxc-note">Trợ lý AI của LXAM Studio, đôi khi có thể nhầm. Việc quan trọng bạn gọi ' + HOTLINE + ' nhé.</div></div>';
    body = main.querySelector('.lxc-body'); input = main.querySelector('.lxc-in'); send = main.querySelector('.lxc-send');
    var hi = 'Chào ' + (mem.name ? mem.name.split(' ').slice(-1)[0] : 'bạn') + ', mình là trợ lý của LXAM Studio. Bạn đang quan tâm khoá học Blender, hay cần studio làm hình 3D cho thương hiệu?';
    bubble('assistant', hi, true);
    mem.msgs.forEach(function (m) { bubble(m.role, m.content); });
    if (!mem.msgs.length) chips(['Tư vấn khoá học cho mình', 'Học phí các thẻ hội viên', 'Mình mới bắt đầu, học được không?', 'Thuê studio làm TVC 3D']);
    var lastType = 0;
    input.addEventListener('input', function () { var n = Date.now(); if (n - lastType > 1500) { lastType = n; emit('typing'); } input.style.height = 'auto'; input.style.height = Math.min(input.scrollHeight, 110) + 'px'; send.disabled = !input.value.trim() || busy; });
    input.addEventListener('keydown', function (e) { if (e.key === 'Enter' && !e.shiftKey && !e.isComposing) { e.preventDefault(); submit(); } });
    main.querySelector('form').addEventListener('submit', function (e) { e.preventDefault(); submit(); });
    scroll();
  }

  var lastRole = null;
  function bubble(role, text, intro) {
    var row = document.createElement('div');
    row.className = 'lxc-row' + (role === 'user' ? ' me' : '');
    var b = '<div class="lxc-b' + (role === 'error' ? ' err' : '') + '">' + fmt(text) + '</div>';
    if (role !== 'user') row.innerHTML = '<div class="lxc-mav"><img alt="" src="' + LOGO + '"></div>' + b; else row.innerHTML = b;
    if (role !== 'user' && lastRole !== null && lastRole !== 'user') { var prev = body.querySelectorAll('.lxc-row:not(.me) .lxc-mav'); if (prev.length) prev[prev.length - 1].classList.add('hide'); }
    body.appendChild(row); lastRole = role; scroll();
    return row;
  }
  function chips(list) {
    var c = document.createElement('div'); c.className = 'lxc-chips';
    list.forEach(function (t) { var b = document.createElement('button'); b.type = 'button'; b.className = 'lxc-chip'; b.textContent = t; b.onclick = function () { c.remove(); submit(t); }; c.appendChild(b); });
    body.appendChild(c); scroll();
  }
  function scroll() { if (body) requestAnimationFrame(function () { body.scrollTop = body.scrollHeight; }); }

  function submit(preset) {
    var text = (preset || input.value).trim();
    if (!text || busy) return;
    var ch = body.querySelector('.lxc-chips'); if (ch) ch.remove();
    input.value = ''; input.style.height = 'auto'; send.disabled = true; busy = true;
    bubble('user', text);
    mem.msgs.push({ role: 'user', content: text });
    var t = document.createElement('div'); t.className = 'lxc-row';
    t.innerHTML = '<div class="lxc-mav"><img alt="" src="' + LOGO + '"></div><div class="lxc-b lxc-typing"><i></i><i></i><i></i></div>';
    body.appendChild(t); scroll(); emit('busy');
    api({ action: 'chat', token: mem.token, messages: mem.msgs.slice(-14) }).then(function (r) {
      t.remove();
      if (r.relogin) { mem.token = null; store.del('token'); mem.msgs.pop(); bubble('error', r.error); setTimeout(renderGate, 1600); return; }
      if (!r.ok) { mem.msgs.pop(); bubble('error', r.error || 'Có lỗi, bạn thử lại nhé.'); emit('error'); return; }
      mem.msgs.push({ role: 'assistant', content: r.reply });
      mem.msgs = mem.msgs.slice(-30); store.set('msgs', mem.msgs);
      bubble('assistant', r.reply); emit('reply');
      if (!wrap.classList.contains('lxc-open')) wrap.classList.add('lxc-unread');
    }).catch(function () {
      t.remove(); mem.msgs.pop();
      bubble('error', 'Mạng đang chập chờn, tin chưa gửi được. Bạn thử lại hoặc gọi ' + HOTLINE + ' nhé.'); emit('error');
    }).then(function () { busy = false; if (input) { send.disabled = !input.value.trim(); } });
  }

  // trợ lý mascot 3D: nạp sau khi trang đã hiện, bỏ qua nếu máy không có WebGL hoặc đang tiết kiệm dữ liệu
  (function loadMascot() {
    if (/[?&]nomascot=1/.test(location.search)) return;
    var c = navigator.connection; if (c && c.saveData) return;
    try { var cv = document.createElement('canvas'); if (!(cv.getContext('webgl2') || cv.getContext('webgl'))) return; } catch (e) { return; }
    var base = root ? root.replace(/assets\/lx\.css.*$/, '') : new URL('./', location.href).href;
    var go = function () { import(base + 'assets/mascot/lx-mascot.js?v=2').catch(function () {}); };
    var later = function () { setTimeout(function () { (window.requestIdleCallback || setTimeout)(go); }, 1200); };
    if (document.readyState === 'complete') later(); else window.addEventListener('load', later);
  })();

  function api(payload) {
    if (!ENDPOINT) return demo(payload);
    var ctl = window.AbortController ? new AbortController() : null;
    var tm = ctl && setTimeout(function () { ctl.abort(); }, 40000);
    return fetch(ENDPOINT, { method: 'POST', headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify(payload), signal: ctl ? ctl.signal : undefined })
      .then(function (r) { clearTimeout(tm); return r.json(); }, function (e) { clearTimeout(tm); throw e; });
  }
  function demo(p) {
    return new Promise(function (res) {
      setTimeout(function () {
        if (p.action === 'login') return res({ ok: true, token: 'demo', name: p.name });
        res({ ok: true, reply: 'Đây là bản xem thử giao diện, trợ lý thật sẽ trả lời khi LXAM kích hoạt máy chủ.\n\nVí dụ: nếu bạn mới bắt đầu, **thẻ Silver 2 tháng** đi trọn bài giảng một hệ và kèm 1:1 trên file của bạn. Xem chi tiết ở https://lxamstudio.com/khoa-hoc.html' });
      }, 900);
    });
  }
})();
