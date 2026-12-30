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

  var BASE = root ? root.replace(/assets\/lx\.css.*$/, '') : '';
  var css = '' +
  '@font-face{font-family:"LXBason";font-display:swap;src:url(' + BASE + 'assets/bason.woff2) format("woff2")}' +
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
  '.lxc-body{flex:1;overflow-y:auto;padding:16px 14px 8px;display:flex;flex-direction:column;gap:6px;scrollbar-width:thin;scrollbar-color:#333 transparent;overscroll-behavior:contain;-webkit-overflow-scrolling:touch}' +
  '.lxc-row{display:flex;align-items:flex-end;gap:8px;max-width:100%}.lxc-row.me{justify-content:flex-end}' +
  '.lxc-tag{margin:6px 0 -2px 34px;font-size:11px;color:#ff9a4d;letter-spacing:.02em}' +
  '.lxc-vip{display:flex;align-items:center;gap:8px;width:100%;padding:9px 16px;border:0;border-bottom:1px solid rgba(255,122,26,.25);cursor:pointer;text-align:left;color:#fff;' +
  'background:linear-gradient(90deg,rgba(255,138,42,.20),rgba(232,66,15,.06));transition:background .2s}' +
  '.lxc-vip:hover{background:linear-gradient(90deg,rgba(255,138,42,.32),rgba(232,66,15,.12))}' +
  '.lxc .lxc-vip b,.lxc .lxc-mc h4{font-family:"LXBason","Google Sans",sans-serif;font-weight:400;letter-spacing:.06em}' +
  '.lxc-vip b{font-size:11.5px;white-space:nowrap}.lxc-vip i{flex:1;min-width:0;font-style:normal;font-size:12px;color:#ffb27a;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}' +
  '.lxc-vip em{font-style:normal;color:#ff9a4d;font-size:15px}.lxc-vip svg{width:14px;height:14px;color:#ff9a4d;flex:none}' +
  '.lxc-mc{margin:6px 0 4px 34px;padding:16px 16px 14px;border-radius:18px;border:1px solid rgba(255,122,26,.4);' +
  'background:radial-gradient(120% 140% at 100% 0%,rgba(255,122,26,.20),rgba(255,122,26,0) 60%),rgba(255,255,255,.04);animation:lxcIn .3s ease}' +
  '.lxc-mc small{display:block;color:#ff9a4d;font-size:12px;letter-spacing:.02em;margin-bottom:6px}' +
  '.lxc-mc h4{color:#fff;font-size:17px;line-height:1.15;margin:0 0 8px}' +
  '.lxc-mc p{color:#d6ccc2;font-size:13.5px;line-height:1.55;margin:0 0 12px}' +
  '.lxc-mc ul{list-style:none;padding:0;margin:0 0 14px;display:grid;gap:6px}.lxc-mc li{color:#bdb3a9;font-size:12.5px;line-height:1.45;padding-left:16px;position:relative}' +
  '.lxc-mc li:before{content:"";position:absolute;left:2px;top:7px;width:6px;height:6px;border-radius:50%;background:#ff7a1a}' +
  '.lxc-mc button{width:100%;height:42px;border-radius:12px;border:0;background:linear-gradient(135deg,#ff8a2a,#e8420f);color:#fff;font-size:14.5px;font-weight:500;cursor:pointer}' +
  '.lxc-mc button:disabled{opacity:.55;cursor:default}' +
  '.lxc-b.live{border-color:rgba(255,122,26,.35);background:rgba(255,122,26,.09)}' +
  '.lxc-note a{color:#ff9a4d;text-decoration:underline;text-underline-offset:2px;cursor:pointer}' +
  '.lxc-ttl span.on{color:#7ee0a0}.lxc-ttl b,.lxc-ttl span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}' +
  '.lxc-mav{width:26px;height:26px;flex:none;border-radius:50%;background:#000;border:1px solid rgba(255,255,255,.12);display:grid;place-items:center}.lxc-mav img{width:14px;height:14px}' +
  '.lxc-mav.hide{visibility:hidden}' +
  '.lxc-b{max-width:78%;padding:9px 13px;border-radius:18px;font-size:14px;line-height:1.5;color:#f2ebe4;background:rgba(255,255,255,.075);border:1px solid rgba(255,255,255,.06);' +
  'white-space:pre-wrap;word-wrap:break-word;overflow-wrap:anywhere;animation:lxcIn .25s ease}' +
  '.lxc-b a{color:#ff9a4d;text-decoration:underline;text-underline-offset:2px}.lxc-b b{color:#fff;font-weight:500}' +
  '.me .lxc-b{background:linear-gradient(135deg,#ff8a2a,#e8420f);border-color:transparent;color:#fff}.me .lxc-b a{color:#fff}' +
  '.lxc-b.err{background:rgba(226,45,15,.12);border-color:rgba(226,45,15,.35)}' +
  '@keyframes lxcIn{from{opacity:0;transform:translateY(8px) scale(.96)}to{opacity:1;transform:none}}' +
  '.lxc-b{transform-origin:bottom left}.me .lxc-b{transform-origin:bottom right}' +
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
  // ===== Bố cục kiểu widget hiện đại, tone đen cam LXAM =====
  '.lxc-panel{background:#141210;backdrop-filter:none;-webkit-backdrop-filter:none;border:1px solid #2a2622;box-shadow:0 20px 60px rgba(0,0,0,.55),0 0 0 1px rgba(255,122,26,.06);border-radius:22px}' +
  '.lxc-head{background:#171513;border-bottom:1px solid #26221e;padding:13px 12px 12px 14px}' +
  '.lxc-av{background:linear-gradient(135deg,#ff9a4f,#ff6a10);border:0;box-shadow:0 2px 10px rgba(255,122,26,.35)}.lxc-av:after{border-color:#171513}' +
  '.lxc-ttl b{color:#fff;font-weight:600}.lxc-ttl span{color:#9a8f84}.lxc-ttl span.on{color:#5fd68a}' +
  '.lxc-hb{color:#a89d92}.lxc-hb:hover{background:#24201c;color:#fff}' +
  '.lxc-body{background:#0f0e0d;scrollbar-color:#2e2a26 transparent;gap:7px}' +
  '.lxc-mav{background:linear-gradient(135deg,#ff9a4f,#ff6a10);border:0}' +
  '.lxc-b{color:#f2ebe4;background:#1e1b18;border:1px solid #2a2622;box-shadow:none;border-radius:18px;font-size:14.5px}' +
  '.lxc-b a{color:#ff9a4d}.lxc-b b{color:#fff;font-weight:600}' +
  '.me .lxc-b{background:linear-gradient(135deg,#ff9a4f,#ff6a10);border-color:transparent;color:#fff;box-shadow:0 3px 10px rgba(255,122,26,.22)}.me .lxc-b b{color:#fff}' +
  '.lxc-b.err{background:rgba(226,45,15,.12);border-color:rgba(226,45,15,.35);color:#ffb3a3}' +
  '.lxc-b.live{background:#24170e;border-color:rgba(255,122,26,.4)}' +
  '.lxc-tag{color:#ff9a4d;font-weight:500}' +
  '.lxc-typing i{background:#7a6f65}' +
  '.lxc-chip{border:1px solid rgba(255,122,26,.45);background:#1a1714;color:#ffb27a}.lxc-chip:hover{background:#2a1c11;color:#fff}' +
  '.lxc-vip{background:linear-gradient(90deg,#2a1a0e,#171513);border-bottom:1px solid #2e2218;color:#fff}.lxc-vip:hover{background:linear-gradient(90deg,#3a2210,#1c1814)}' +
  '.lxc-vip b{color:#ff9a4d}.lxc-vip i{color:#c9b8a8}.lxc-vip em,.lxc-vip svg{color:#ff7a1a}' +
  '.lxc-mc{background:radial-gradient(120% 140% at 100% 0%,rgba(255,122,26,.22),rgba(255,122,26,0) 60%),#1a1714;border:1px solid rgba(255,122,26,.4);box-shadow:0 8px 24px rgba(0,0,0,.35)}' +
  '.lxc-mc small{color:#ff9a4d}.lxc-mc h4{color:#fff}.lxc-mc p{color:#d6ccc2}.lxc-mc li{color:#b8ada2}' +
  '.lxc-mc button{background:linear-gradient(135deg,#ff9a4f,#ff6a10);box-shadow:0 4px 14px rgba(255,122,26,.3)}' +
  '.lxc-foot{background:#171513;border-top:1px solid #26221e;padding:10px 12px 10px}' +
  '.lxc-in{background:#1e1b18;border:1px solid #2e2a26;color:#fff;border-radius:22px;padding:10px 16px}.lxc-in::placeholder{color:#857a70}' +
  '.lxc-in:focus{border-color:rgba(255,122,26,.65);box-shadow:0 0 0 3px rgba(255,122,26,.14)}' +
  '.lxc-send{background:linear-gradient(135deg,#ff9a4f,#ff6a10);color:#fff;box-shadow:0 2px 10px rgba(255,122,26,.35)}.lxc-send:disabled{background:#25211d;color:#6f655c;box-shadow:none;opacity:1}' +
  '.lxc-note{margin:9px 4px 0;padding:7px 12px;border:1px solid #2a2622;border-radius:14px;background:#1a1714;color:#9a8f84;font-size:11.5px}' +
  '.lxc-note a{color:#ff9a4d;font-weight:500}' +
  '.lxc-gate{background:#141210}.lxc-gate h3{color:#fff;font-weight:600}.lxc-gate p{color:#bdb3a9}.lxc-gate label{color:#d6ccc2}' +
  '.lxc-gate input{background:#1e1b18;border:1px solid #34302b;color:#fff}.lxc-gate input:focus{border-color:rgba(255,122,26,.7);box-shadow:0 0 0 3px rgba(255,122,26,.14)}' +
  '.lxc-go{background:linear-gradient(135deg,#ff9a4f,#ff6a10);border:0;color:#fff;box-shadow:0 4px 14px rgba(255,122,26,.3)}' +
  '.lxc-gerr{color:#ff8a6a}.lxc-priv{color:#8b8178}' +
  '.lxc-teaser{background:#1a1714;color:#f2ebe4;border:1px solid #2e2a26;box-shadow:0 10px 30px rgba(0,0,0,.45);backdrop-filter:none;-webkit-backdrop-filter:none}' +
  '.lxc-teaser b{color:#ff9a4d;font-weight:600}.lxc-teaser button{background:#1a1714;border:1px solid #34302b;color:#a89d92}' +
  '.lxc-fab{background:linear-gradient(135deg,#ff9a4f,#ff6a10);border:0;box-shadow:0 8px 24px rgba(255,122,26,.35)}.lxc-fab .lxc-x{color:#fff}.lxc-dot{border-color:#141210}' +
  // điện thoại: thanh "Đăng ký" dưới đáy đang hiện thì đẩy nút chat, robot và lời chào lên trên nó, nút lên đầu trang dời sang trái
  '@media (max-width:520px){body:has(.lxui-bar.on) .lxc-fab{bottom:calc(76px + env(safe-area-inset-bottom,0px))}' +
  'body:has(.lxui-bar.on) .lxm{bottom:calc(60px + env(safe-area-inset-bottom,0px))}.lxm{transition:opacity .5s ease,transform .7s cubic-bezier(.22,.9,.24,1),bottom .35s ease}' +
  'body:has(.lxui-bar.on) .lxc-teaser{bottom:calc(178px + env(safe-area-inset-bottom,0px))!important}' +
  'body:has(.lxc) .lxui-top{right:auto!important;left:14px!important}}' +
  '@media (max-width:520px){' +
  // điện thoại: khung chat bám đúng phần màn hình còn thấy được (kể cả khi bàn phím bật), trượt lên như app nhắn tin
  '.lxc-panel{left:0;right:0;top:0;bottom:auto;width:100%;height:var(--lxc-vh,100dvh);border-radius:0;border:0;opacity:1;background:#141210;' +
  'backdrop-filter:none;-webkit-backdrop-filter:none;box-shadow:none;transform:translate3d(0,105%,0);transition:none;will-change:transform;contain:layout paint}' +
  '.lxc-open .lxc-panel{transform:translate3d(0,var(--lxc-vt,0px),0)}' +
  '.lxc-anim .lxc-panel{transition:transform .36s cubic-bezier(.32,.72,0,1)}' +
  '.lxc-head{padding-top:calc(12px + env(safe-area-inset-top))}' +
  '.lxc-foot{padding-bottom:calc(8px + env(safe-area-inset-bottom))}.lxc-kb .lxc-foot{padding-bottom:8px}.lxc-kb .lxc-note{display:none}' +
  '.lxc-b{font-size:15px}.lxc-in,.lxc-gate input{font-size:16px}' +
  '.lxc-open .lxc-fab{display:none}.lxc-fab{right:16px;bottom:16px}.lxc-teaser{right:16px;bottom:86px}}' +
  'html.lxc-lock,html.lxc-lock body{overflow:hidden;overscroll-behavior:none}' +
  '@media (prefers-reduced-motion:reduce){.lxc-panel,.lxc-fab,.lxc-teaser,.lxc-b{transition:none;animation:none}}';

  var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);

  var wrap = document.createElement('div');
  wrap.className = 'lxc';
  wrap.innerHTML =
    '<div class="lxc-teaser" role="button" tabindex="0"><button type="button" aria-label="Ẩn">✕</button>Hi b, mình là <b>LXAM</b> nè. Đang tính học 3D hay cần làm dự án thì cứ nhắn mình nha.</div>' +
    '<div class="lxc-panel" role="dialog" aria-label="Chat với LXAM Studio" aria-hidden="true">' +
      '<div class="lxc-head"><div class="lxc-av"><img alt="" src="' + LOGO + '"></div>' +
      '<div class="lxc-ttl"><b>LXAM Studio</b><span>Thường trả lời ngay</span></div>' +

      '<button class="lxc-hb lxc-min" type="button" aria-label="Thu nhỏ">–</button></div>' +
      '<button class="lxc-vip" type="button" aria-label="Kết nối Private Mentor 1:1 với LXAM"><svg viewBox="0 0 256 256" fill="currentColor"><path d="M234.29 114.85l-45 38.83L203 211.75a16.4 16.4 0 0 1-24.5 17.82L128 198.49l-50.53 31.08A16.4 16.4 0 0 1 53 211.75l13.76-58.07-45-38.83A16.46 16.46 0 0 1 31.08 86l59-4.76 22.76-55.08a16.36 16.36 0 0 1 30.27 0l22.75 55.08 59 4.76a16.46 16.46 0 0 1 9.37 28.86Z"/></svg><b>Private Mentor 1:1</b><i>Kết nối riêng với LXAM</i><em>→</em></button>' +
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

  var isM = function () { return window.innerWidth <= 520; };
  var lockY = 0, animT;
  function anim() { wrap.classList.add('lxc-anim'); clearTimeout(animT); animT = setTimeout(function () { wrap.classList.remove('lxc-anim'); }, 420); }
  function lock(on) {
    var b = document.body, h = document.documentElement;
    if (on) {
      lockY = window.scrollY || 0; h.classList.add('lxc-lock');
      b.style.position = 'fixed'; b.style.top = -lockY + 'px'; b.style.left = '0'; b.style.right = '0'; b.style.width = '100%';
    } else if (h.classList.contains('lxc-lock')) {
      h.classList.remove('lxc-lock'); b.style.position = b.style.top = b.style.left = b.style.right = b.style.width = '';
      window.scrollTo(0, lockY);
    }
  }
  var vvRaf = 0;
  function fitVV() {
    vvRaf = 0;
    var v = window.visualViewport;
    if (!isM() || !v || !wrap.classList.contains('lxc-open')) return;
    var nearBottom = body && body.scrollHeight - body.scrollTop - body.clientHeight < 80;
    panel.style.setProperty('--lxc-vh', Math.round(v.height) + 'px');
    panel.style.setProperty('--lxc-vt', Math.round(v.offsetTop) + 'px');
    wrap.classList.toggle('lxc-kb', v.height < window.innerHeight * 0.78);
    if (nearBottom) body.scrollTop = body.scrollHeight;
  }
  function onVV() { if (!vvRaf) vvRaf = requestAnimationFrame(fitVV); }
  if (window.visualViewport) { visualViewport.addEventListener('resize', onVV); visualViewport.addEventListener('scroll', onVV); }
  window.addEventListener('orientationchange', function () { setTimeout(onVV, 300); });

  function open() {
    if (isM()) { anim(); lock(true); }
    wrap.classList.add('lxc-open'); wrap.classList.remove('lxc-unread'); fitVV();
    panel.setAttribute('aria-hidden', 'false'); teaser.classList.remove('on'); store.set('seen', 1);
    if (!main.firstChild) render();
    emit('open'); poll(true);
    setTimeout(function () { var f = main.querySelector('input,textarea'); if (f && window.innerWidth > 520) f.focus(); }, 260);
    scroll(true);
  }
  function close() {
    if (isM()) { anim(); var f = document.activeElement; if (f && f.blur && panel.contains(f)) f.blur(); }
    wrap.classList.remove('lxc-open', 'lxc-kb'); panel.setAttribute('aria-hidden', 'true'); lock(false); emit('close');
  }
  function emit(type) { try { window.dispatchEvent(new CustomEvent('lxchat', { detail: { type: type } })); } catch (e) {} }
  window.LXChat = { open: open, close: close, toggle: function () { wrap.classList.contains('lxc-open') ? close() : open(); }, el: wrap };
  fab.addEventListener('click', function () { wrap.classList.contains('lxc-open') ? close() : open(); });
  $('.lxc-min').addEventListener('click', close);
  $('.lxc-vip').addEventListener('click', function () {
    if (!wrap.classList.contains('lxc-open')) open();
    if (!mem.token) { wantMentor = true; return; }
    mentorCard();
  });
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
        renderChat(); emit('login'); poll(true);
        if (wantMentor) { wantMentor = false; mentorCard(); }
      }).catch(function (x) { err.textContent = x.message || 'Không kết nối được, bạn thử lại nhé.'; btn.disabled = false; btn.textContent = 'Bắt đầu trò chuyện'; });
    });
  }

  function renderChat() {
    main.innerHTML =
      '<div class="lxc-body" aria-live="polite"></div>' +
      '<div class="lxc-foot"><form class="lxc-bar"><textarea class="lxc-in" rows="1" placeholder="Nhắn cho LXAM…" maxlength="1500" aria-label="Tin nhắn"></textarea>' +
      '<button class="lxc-send" type="submit" aria-label="Gửi" disabled><svg width="18" height="18" viewBox="0 0 256 256" fill="currentColor"><path d="M231.4 44.34v0l-58.25 192a16 16 0 0 1-14.17 11.6c-.32 0-.63 0-.95 0a15.83 15.83 0 0 1-14.4-9.17l-37.23-78.6a4 4 0 0 1 .79-4.55l44.91-44.9a8 8 0 0 0-11.32-11.32l-44.91 44.9a4 4 0 0 1-4.55.79L12.71 107.4a16 16 0 0 1 2.48-29.89l192-58.25A16 16 0 0 1 231.4 44.34Z"/></svg></button></form>' +
      '<div class="lxc-note">Trợ lý AI của LXAM Studio, đôi khi có thể nhầm. <a class="lxc-live">Kết nối Private Mentor 1:1</a></div></div>';
    body = main.querySelector('.lxc-body'); input = main.querySelector('.lxc-in'); send = main.querySelector('.lxc-send');
    var hi = 'Chào ' + (mem.name ? mem.name.split(' ').slice(-1)[0] : 'bạn') + ', mình là trợ lý của LXAM Studio. Bạn đang quan tâm khoá học Blender, hay cần studio làm hình 3D cho thương hiệu?';
    bubble('assistant', hi, true);
    mem.msgs.forEach(function (m) { bubble(m.admin ? 'admin' : m.role, m.content); });
    main.querySelector('.lxc-live').addEventListener('click', mentorCard);
    if (!mem.msgs.length) chips(['Tư vấn khoá học cho mình', 'Học phí các thẻ hội viên', 'Mình mới bắt đầu, học được không?', 'Thuê studio làm TVC 3D']);
    var lastType = 0;
    input.addEventListener('input', function () { var n = Date.now(); if (n - lastType > 1500) { lastType = n; emit('typing'); } input.style.height = 'auto'; input.style.height = Math.min(input.scrollHeight, 110) + 'px'; send.disabled = !input.value.trim() || busy; });
    input.addEventListener('keydown', function (e) { if (e.key === 'Enter' && !e.shiftKey && !e.isComposing) { e.preventDefault(); submit(); } });
    main.querySelector('form').addEventListener('submit', function (e) { e.preventDefault(); submit(); });
    ['mousedown', 'touchstart', 'pointerdown'].forEach(function (ev) { send.addEventListener(ev, function (e) { if (document.activeElement === input) e.preventDefault(); }, { passive: false }); });
    send.addEventListener('touchend', function (e) { if (!send.disabled) { e.preventDefault(); submit(); } }, { passive: false });
    scroll(true);
  }

  var lastRole = null;
  function bubble(role, text, intro) {
    if (role === 'admin' && lastRole !== 'admin') { var tg = document.createElement('div'); tg.className = 'lxc-tag'; tg.textContent = 'LXAM · Private Mentor'; body.appendChild(tg); lastRole = null; }
    var row = document.createElement('div');
    row.className = 'lxc-row' + (role === 'user' ? ' me' : '');
    var b = '<div class="lxc-b' + (role === 'error' ? ' err' : '') + (role === 'admin' ? ' live' : '') + '">' + fmt(text) + '</div>';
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
  function scroll(instant) {
    if (!body) return;
    requestAnimationFrame(function () {
      if (instant === true || !body.scrollTo) { body.scrollTop = body.scrollHeight; return; }
      body.scrollTo({ top: body.scrollHeight, behavior: 'smooth' });
    });
  }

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
      if (r.human) { setLive(true); store.set('msgs', mem.msgs); poll(true); return; }
      mem.msgs.push({ role: 'assistant', content: r.reply });
      mem.msgs = mem.msgs.slice(-30); store.set('msgs', mem.msgs);
      bubble('assistant', r.reply); emit('reply');
      if (!wrap.classList.contains('lxc-open')) wrap.classList.add('lxc-unread');
    }).catch(function () {
      t.remove(); mem.msgs.pop();
      bubble('error', 'Mạng đang chập chờn, tin chưa gửi được. Bạn thử lại hoặc gọi ' + HOTLINE + ' nhé.'); emit('error');
    }).then(function () { busy = false; if (input) { send.disabled = !input.value.trim(); } });
  }

  /* ---------- Nối trực tiếp: hỏi định kỳ xem LXAM có nhắn gì không ---------- */
  var live = false, pollT = 0, polling = false;
  function setLive(on) {
    live = on;
    var sp = panel.querySelector('.lxc-ttl span');
    if (sp) { sp.textContent = on ? 'Private Mentor · LXAM đang trực tiếp' : 'Thường trả lời ngay'; sp.classList.toggle('on', on); }
  }
  function poll(now) {
    clearTimeout(pollT);
    var opened = wrap.classList.contains('lxc-open');
    if (!mem.token || (!opened && !live)) return;
    pollT = setTimeout(function () {
      if (polling || document.hidden) return poll();
      polling = true;
      api({ action: 'poll', token: mem.token }).then(function (r) {
        if (!r || !r.ok) return;
        (r.msgs || []).forEach(function (m) {
          if (body) bubble('admin', m.text);
          mem.msgs.push({ role: 'assistant', content: m.text, admin: 1 });
        });
        if (r.msgs && r.msgs.length) {
          var ty = body && body.querySelector('.lxc-typing'); if (ty && !busy) ty.closest('.lxc-row').remove();
          mem.msgs = mem.msgs.slice(-30); store.set('msgs', mem.msgs); emit('reply');
          if (!wrap.classList.contains('lxc-open')) wrap.classList.add('lxc-unread');
        }
        setLive(!!r.human);
      }).catch(function () {}).then(function () { polling = false; poll(); });
    }, now ? 300 : (wrap.classList.contains('lxc-open') ? 3500 : 15000));
  }
  var wantMentor = false;
  function mentorCard() {
    if (!body) return;
    var old = body.querySelector('.lxc-mc'); if (old) { old.scrollIntoView({ behavior: 'smooth', block: 'center' }); return; }
    var ch = body.querySelector('.lxc-chips'); if (ch) ch.remove();
    var c = document.createElement('div'); c.className = 'lxc-mc';
    c.innerHTML = '<small>Riêng tư · 1 kèm 1</small><h4>Private Mentor</h4>' +
      '<p>Nói chuyện thẳng với LXAM, không qua trợ lý, không kịch bản. Mình sẽ nhìn vào đúng chỗ bạn đang đứng và chỉ bước tiếp theo nên đi.</p>' +
      '<ul><li>Xem nhanh bài hoặc portfolio bạn đang có</li><li>Vạch lộ trình riêng theo mục tiêu và thời gian của bạn</li><li>Trả lời thật lòng: hợp thì học, chưa hợp mình cũng nói thẳng</li></ul>' +
      '<button type="button">Kết nối với LXAM</button>';
    c.querySelector('button').onclick = function () { this.disabled = true; this.textContent = 'Đang kết nối…'; askHuman('mentor', c); };
    body.appendChild(c); scroll();
  }
  function askHuman(kind, card) {
    if (!mem.token || busy) return;
    var ch = body && body.querySelector('.lxc-chips'); if (ch) ch.remove();
    bubble('user', kind === 'mentor' ? 'Mình muốn kết nối Private Mentor 1:1 với LXAM' : 'Mình muốn nói chuyện trực tiếp với LXAM');
    busy = true;
    api({ action: 'human', kind: kind || '', token: mem.token }).then(function (r) {
      if (card) { var b = card.querySelector('button'); b.textContent = 'Đã gửi yêu cầu kết nối'; }
      if (r && r.reply) { bubble('assistant', r.reply); mem.msgs.push({ role: 'assistant', content: r.reply }); store.set('msgs', mem.msgs); }
      setLive(true); poll(true);
    }).catch(function () { bubble('error', 'Mạng đang chập chờn, bạn gọi ' + HOTLINE + ' giúp mình nhé.'); })
      .then(function () { busy = false; });
  }

  // trợ lý mascot 3D: nạp sau khi trang đã hiện, bỏ qua nếu máy không có WebGL hoặc đang tiết kiệm dữ liệu
  (function loadMascot() {
    if (/[?&]nomascot=1/.test(location.search)) return;
    var c = navigator.connection; if (c && c.saveData) return;
    try { var cv = document.createElement('canvas'); if (!(cv.getContext('webgl2') || cv.getContext('webgl'))) return; } catch (e) { return; }
    var base = root ? root.replace(/assets\/lx\.css.*$/, '') : new URL('./', location.href).href;
    var go = function () { import(base + 'assets/mascot/lx-mascot.js?v=3').catch(function () {}); };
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
