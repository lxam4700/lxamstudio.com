# -*- coding: utf-8 -*-
"""Lam gon trang khoa-hoc.html: the hoi vien lat lan luot kieu mo the FIFA,
an chu day dac vao muc 'Xem them'. Chay SAU home.py. Chay lai nhieu lan khong sao."""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = os.path.join(ROOT, "khoa-hoc.html")
s = open(F, encoding="utf-8").read()
if 'id="fxg"' in s:
    print("da lam roi"); raise SystemExit

T = [("bronze", "Bronze", "1", "tháng", "5tr", "5tr mỗi tháng", "Làm quen Blender, kèm 1:1", ""),
     ("silver", "Silver", "2", "tháng", "9tr", "4,5tr mỗi tháng", "Trọn bài giảng một hệ", ""),
     ("gold", "Gold", "4", "tháng", "16tr", "4tr mỗi tháng", "Học tuỳ ý mọi hệ", "Phổ biến nhất"),
     ("diamond", "Diamond", "6", "tháng", "20tr", "3,3tr mỗi tháng", "Đi tới Master", ""),
     ("centurion", "Centurion", "∞", "trọn đời", "30tr", "đóng một lần", "Mở khoá vĩnh viễn mọi hệ", "Thẻ cao nhất")]
cards = "".join(
    '<a class="fx fx-%s" href="lo-trinh.html?the=%s#dangky" style="--i:%d" aria-label="Giữ chỗ thẻ %s">'
    '<span class="fx-in"><span class="fx-bk"><b>LXAM</b><i>ACADEMY</i></span>'
    '<span class="fx-fr"><img src="assets/art-%s.webp" alt="" aria-hidden="true" loading="lazy" decoding="async">'
    '%s<span class="fx-top"><b>%s</b><i>%s</i></span><span class="fx-nm">%s</span>'
    '<span class="fx-bt"><span class="fx-pr">%s</span><span class="fx-pm">%s</span>'
    '<span class="fx-one">%s</span><span class="fx-go">Giữ chỗ →</span></span></span></span></a>'
    % (k, k, n, nm, k, ('<span class="fx-rib">%s</span>' % rib) if rib else "", d, u, nm.upper(), p, pm, one, )
    for n, (k, nm, d, u, p, pm, one, rib) in enumerate(T))

CSS = """<style>
.fx-h{margin:clamp(70px,9vw,120px) 0 10px;font-family:'Unbounded',sans-serif;font-weight:800;font-size:clamp(34px,5.4vw,72px);line-height:1;letter-spacing:-.02em;text-transform:uppercase;color:#fff;}
.fx-h em{font-style:normal;color:var(--ac,#ff7a1a);}
.fx-s{color:#9a9087;font-size:15px;margin:0 0 40px;}
.fx-g{display:grid;grid-template-columns:repeat(5,1fr);gap:18px;perspective:1600px;}
.fx{display:block;text-decoration:none;color:#fff;aspect-ratio:5/7.4;}
.fx-in{position:relative;display:block;width:100%;height:100%;transform-style:preserve-3d;transform:rotateY(180deg) translateY(30px) scale(.92);opacity:0;transition:transform 1s cubic-bezier(.2,1.25,.3,1),opacity .4s ease;transition-delay:calc(var(--i)*.38s);}
.fx-g.open .fx-in{transform:none;opacity:1;}
.fx-bk,.fx-fr{position:absolute;inset:0;border-radius:18px;backface-visibility:hidden;-webkit-backface-visibility:hidden;overflow:hidden;}
.fx-bk{transform:rotateY(180deg);background:radial-gradient(circle at 50% 40%,#2a1a0e,#0b0907 70%);border:1px solid rgba(255,140,40,.35);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;}
.fx-bk b{font-family:'Unbounded',sans-serif;font-size:22px;letter-spacing:8px;}
.fx-bk i{font-style:normal;font-size:9px;letter-spacing:6px;color:#9a9087;}
.fx-fr{background:linear-gradient(160deg,var(--c1),var(--c2));color:var(--ink);padding:20px 18px;display:flex;flex-direction:column;box-shadow:0 20px 50px rgba(0,0,0,.45),inset 0 1px 0 rgba(255,255,255,.5);}
.fx-fr img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.35;mix-blend-mode:soft-light;pointer-events:none;}
.fx-fr::after{content:"";position:absolute;inset:-40%;background:linear-gradient(115deg,transparent 40%,rgba(255,255,255,.75) 50%,transparent 60%);transform:translateX(-120%);pointer-events:none;}
.fx-g.open .fx-fr::after{animation:fxShine 1.1s ease-out both;animation-delay:calc(var(--i)*.38s + .55s);}
@keyframes fxShine{to{transform:translateX(120%);}}
.fx-top,.fx-nm,.fx-bt,.fx-rib{position:relative;z-index:1;}
.fx-top b{display:block;font-family:'Unbounded',sans-serif;font-weight:800;font-size:44px;line-height:1;}
.fx-top i{display:block;font-style:normal;font-size:11px;letter-spacing:2px;text-transform:uppercase;opacity:.75;margin-top:4px;}
.fx-nm{margin-top:auto;font-family:'Unbounded',sans-serif;font-weight:800;font-size:clamp(15px,1.45vw,21px);letter-spacing:2px;}
.fx-bt{display:block;border-top:1px solid color-mix(in srgb,var(--ink) 25%,transparent);margin-top:12px;padding-top:12px;}
.fx-pr{display:block;font-family:'Unbounded',sans-serif;font-weight:800;font-size:30px;line-height:1;}
.fx-pm{display:block;font-size:11.5px;opacity:.7;margin-top:4px;}
.fx-one{display:block;font-size:13px;line-height:1.45;margin-top:10px;font-weight:600;min-height:2.9em;}
.fx-go{display:inline-block;margin-top:12px;font-size:12px;font-weight:700;padding:8px 14px;border-radius:999px;background:var(--ink);color:var(--c1);}
.fx-rib{position:absolute;top:16px;right:14px;font-size:9.5px;font-weight:800;letter-spacing:1px;text-transform:uppercase;padding:5px 9px;border-radius:999px;background:var(--ink);color:var(--c1);}
.fx:hover .fx-in{transform:translateY(-6px) rotateX(4deg);}
.fx-bronze{--c1:#e9b48a;--c2:#7a4526;--ink:#2a1508;}
.fx-silver{--c1:#f1f3f6;--c2:#8d949d;--ink:#1c1f23;}
.fx-gold{--c1:#ffe39a;--c2:#b07d22;--ink:#2a1c04;}
.fx-diamond{--c1:#dfe6ff;--c2:#6b70b8;--ink:#14163a;}
.fx-centurion{--c1:#2b2219;--c2:#070605;--ink:#e8c67f;}
.fx-centurion .fx-fr{color:#e8c67f;border:1px solid rgba(232,198,127,.55);}
.fx-centurion .fx-go,.fx-centurion .fx-rib{background:#e8c67f;color:#140e06;}
.fx-g.open .fx-centurion .fx-fr{animation:fxBurst 1.6s ease-out both;animation-delay:calc(4*.38s + .6s);}
@keyframes fxBurst{0%{box-shadow:0 0 0 rgba(232,198,127,0);}35%{box-shadow:0 0 70px 10px rgba(232,198,127,.55);}100%{box-shadow:0 20px 50px rgba(0,0,0,.45);}}
.fx-more{margin-top:34px;}
.fx-more>summary{cursor:pointer;list-style:none;display:inline-block;font-size:14px;color:#cfc6bd;border-bottom:1px solid #5a514a;padding-bottom:3px;}
.fx-more>summary::-webkit-details-marker{display:none;}
.fx-more[open]>summary{margin-bottom:30px;}
.ak-ul,.ak-tr{display:none !important;}
#kh .faq h3,#kh .lm h3{font-family:'Google Sans','Be Vietnam Pro',sans-serif;text-transform:none;letter-spacing:-.01em;}
@media (max-width:1100px){.fx-g{grid-template-columns:none;grid-auto-flow:column;grid-auto-columns:minmax(220px,62vw);overflow-x:auto;scroll-snap-type:x mandatory;padding:10px 2px 20px;scrollbar-width:none;}.fx{scroll-snap-align:center;}.fx-g::-webkit-scrollbar{display:none;}}
@media (prefers-reduced-motion:reduce){.fx-in{transition:none;transform:none;opacity:1;}.fx-g.open .fx-fr::after,.fx-g.open .fx-centurion .fx-fr{animation:none;}}
</style>"""
JS = """<script>(function(){var g=document.getElementById('fxg');if(!g)return;if(!('IntersectionObserver' in window)){g.classList.add('open');return;}var o=new IntersectionObserver(function(e){if(e[0].isIntersecting){g.classList.add('open');o.disconnect();}},{threshold:.25});o.observe(g);})();</script>"""

NEW = (CSS + '<h2 class="fx-h">Membership<br><em>Cards</em></h2>'
       '<p class="fx-s">Thẻ nào cũng kèm riêng 1 kèm 1, sửa thẳng trên file của bạn.</p>'
       '<div class="fx-g" id="fxg">' + cards + '</div>' + JS +
       '<details class="fx-more"><summary>Xem đầy đủ quyền lợi từng thẻ</summary>')

a = s.find('<p class="mb-sub">')
st = s.rfind('<div class="ak-st">', 0, a)          # "Step 02 Chon the hoi vien"
b = s.find('<div class="ak-cta">', a)
assert -1 not in (a, st, b)
s = s[:st] + NEW + s[a:b] + '</details>' + s[b:]

# Doan link SEO day dac: gom vao "Doc them"
m = re.search(r'(id="camnang">.*?</a>\s*</div>)(\s*)((?:<p style="margin:[^"]*">.*?</p>\s*)+)', s, re.S)
if m:
    s = s[:m.start(3)] + '<details class="fx-more"><summary>Đọc thêm trước khi chọn khoá</summary>' + m.group(3) + '</details>\n' + s[m.end(3):]
open(F, "w", encoding="utf-8").write(s)
print("ok")

