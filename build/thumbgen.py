# -*- coding: utf-8 -*-
"""Sinh thumbnail bai blog 1600x900 theo mau nhan dien LXAM.

Dung: python3 thumbgen.py <slug> --title "..." --hl "..." --tag "..."
      --read "..." --bg assets/ten-anh.webp [--kicker "..."]

Ket qua: assets/blog-thumb-<slug>.webp (1600x900, 16:9 dung voi .rel-c img
va anh hero trong bai, nen khong bi object-fit cat mat noi dung).

Tuyet doi khong ghi vao assets/thumb-*.webp (thumbnail bai hoc).
"""
import argparse, html, os, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(ROOT, "assets")
W, H = 1600, 900

TPL = """<!doctype html><html lang="vi"><head><meta charset="utf-8">
<link rel="stylesheet" href="file://{assets}/lx-fonts.css">
<style>
*{{margin:0;padding:0;box-sizing:border-box;}}
html,body{{width:{W}px;height:{H}px;overflow:hidden;background:#000;}}
.card{{position:relative;width:{W}px;height:{H}px;overflow:hidden;background:#070603;}}
.bg{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;
     filter:grayscale(.62) contrast(1.12) brightness(.74);}}
.veil{{position:absolute;inset:0;background:
  linear-gradient(90deg,rgba(5,4,3,.96) 0%,rgba(5,4,3,.88) 40%,rgba(5,4,3,.42) 68%,rgba(5,4,3,.18) 100%),
  linear-gradient(0deg,rgba(5,4,3,.8) 0%,rgba(5,4,3,0) 40%);}}
.hatch{{position:absolute;inset:0;opacity:.16;background-image:repeating-linear-gradient(
  -58deg,rgba(255,255,255,.55) 0 1px,rgba(255,255,255,0) 1px 13px);}}
.pad{{position:absolute;inset:0;padding:58px 64px 0;display:flex;flex-direction:column;}}
.top{{display:flex;align-items:center;justify-content:space-between;}}
.brand{{font-family:'Unbounded',sans-serif;font-weight:800;font-size:25px;letter-spacing:.5px;
  color:#fff;text-transform:uppercase;line-height:1;}}
.brand b{{color:var(--o);}}
.mark{{text-align:right;font-family:'Unbounded',sans-serif;color:#fff;line-height:1;}}
.mark i{{display:block;font-style:normal;font-weight:700;font-size:25px;letter-spacing:7px;}}
.mark s{{display:block;text-decoration:none;font-weight:400;font-size:11px;
  letter-spacing:7.5px;color:rgba(255,255,255,.62);margin-top:7px;}}
.pills{{display:flex;gap:13px;margin-top:40px;}}
.pill{{border:1.6px solid rgba(255,255,255,.5);border-radius:999px;padding:11px 25px;
  font-family:'Unbounded',sans-serif;font-weight:600;font-size:14.5px;letter-spacing:2.4px;
  color:#fff;text-transform:uppercase;line-height:1;}}
.pill.on{{background:var(--o);border-color:var(--o);color:#140c06;}}
.mid{{flex:1;display:flex;flex-direction:column;justify-content:center;padding-bottom:58px;}}
.headbox{{height:318px;display:flex;flex-direction:column;justify-content:flex-end;}}
h1{{font-family:'Unbounded',sans-serif;font-weight:800;text-transform:uppercase;
  color:#fff;line-height:1.12;letter-spacing:-.5px;max-width:1030px;}}
h1 em{{font-style:normal;display:inline-block;background:var(--o);color:#140c06;
  padding:.06em .22em .14em;margin-top:.1em;}}
.deck{{font-family:'Be Vietnam Pro',sans-serif;font-weight:400;font-size:26px;line-height:1.5;
  color:rgba(255,255,255,.86);max-width:1010px;margin-top:32px;}}
.foot{{position:absolute;left:0;right:0;bottom:0;height:92px;background:var(--o);
  border-top-left-radius:92px;margin-left:300px;display:flex;align-items:center;
  justify-content:flex-end;padding-right:64px;}}
.foot span{{font-family:'Unbounded',sans-serif;font-weight:600;font-size:16px;letter-spacing:4px;
  color:#140c06;text-transform:uppercase;}}
:root{{--o:#ff7a1a;}}
</style></head><body>
<div class="card">
  <img class="bg" src="file://{bg}">
  <div class="veil"></div><div class="hatch"></div>
  <div class="pad">
    <div class="top">
      <div class="brand">BLENDER <b>KHÔNG KHÓ</b></div>
      <div class="mark"><i>LXAM</i><s>ACADEMY</s></div>
    </div>
    <div class="pills"><span class="pill on">{tag}</span><span class="pill">{kicker}</span></div>
    <div class="mid">
      <div class="headbox"><h1 id="t">{head}</h1></div>
      {deck}
    </div>
  </div>
  <div class="foot"><span>LXAMSTUDIO.COM</span></div>
</div>
<script>
// Tu co chu cho vua khung, khong bao gio tran ra ngoai.
(function(){{
  var t=document.getElementById('t'), box=document.querySelector('.headbox');
  var s=104;
  t.style.fontSize=s+'px';
  while(s>38 && (t.scrollHeight>box.clientHeight || t.scrollWidth>t.clientWidth+1)){{
    s-=2; t.style.fontSize=s+'px';
  }}
  document.title='ready';
}})();
</script></body></html>"""


def build_head(title, hl):
    """Tach cum tu can boi mau cam ra khoi tieu de."""
    t = title.strip()
    if hl and hl.strip() and hl.strip().lower() in t.lower():
        i = t.lower().index(hl.strip().lower())
        n = len(hl.strip())
        before, mid, after = t[:i], t[i:i + n], t[i + n:]
        return (html.escape(before) + "<em>" + html.escape(mid) + "</em>"
                + html.escape(after))
    return html.escape(t)


def render(slug, title, hl, tag, kicker, bg, deck, out=None):
    bgp = bg if os.path.isabs(bg) else os.path.join(ROOT, bg)
    if not os.path.exists(bgp):
        sys.exit("khong thay anh nen: " + bgp)
    out = out or os.path.join(ASSETS, "blog-thumb-%s.webp" % slug)
    if os.path.basename(out).startswith("thumb-"):
        sys.exit("ten file trung vung thumbnail bai hoc, doi ten khac")
    deck_html = ('<p class="deck">%s</p>' % html.escape(deck)) if deck else ""
    page = TPL.format(assets=ASSETS, bg=bgp, W=W, H=H, tag=html.escape(tag.upper()),
                      kicker=html.escape(kicker.upper()), head=build_head(title, hl),
                      deck=deck_html, deckh=150 if deck else 10)
    with tempfile.TemporaryDirectory() as d:
        hp = os.path.join(d, "t.html")
        open(hp, "w", encoding="utf-8").write(page)
        png = os.path.join(d, "t.png")
        js = """
const {chromium}=require('/home/claude/.npm-global/lib/node_modules/playwright');
(async()=>{const b=await chromium.launch();
 const c=await b.newContext({viewport:{width:%d,height:%d},deviceScaleFactor:1});
 const p=await c.newPage(); await p.goto('file://%s',{waitUntil:'networkidle'});
 await p.waitForTimeout(700); await p.screenshot({path:'%s'}); await b.close();})();
""" % (W, H, hp, png)
        jp = os.path.join(d, "s.js")
        open(jp, "w").write(js)
        subprocess.run(["node", jp], check=True)
        from PIL import Image
        im = Image.open(png).convert("RGB")
        im.save(out, "WEBP", quality=86, method=6)
    print("da sinh", out, os.path.getsize(out) // 1024, "KB")
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("slug")
    ap.add_argument("--title", required=True)
    ap.add_argument("--hl", default="")
    ap.add_argument("--tag", required=True)
    ap.add_argument("--kicker", default="LXAM Blog")  # thuong truyen thoi luong doc
    ap.add_argument("--bg", required=True)
    ap.add_argument("--deck", default="")
    a = ap.parse_args()
    render(a.slug, a.title, a.hl, a.tag, a.kicker, a.bg, a.deck)
