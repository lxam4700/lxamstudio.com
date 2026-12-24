#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chen anh vao giua cac khoi chu (Challenge / Approach / Solution) cua trang du an, de trang khong toan chu.
Anh lay tu chinh carousel dau trang. Chay lai bao nhieu lan cung duoc: khoi nam giua <!--bi--> va <!--/bi-->."""
import os, re, glob, html as H
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CSS = """<style id="bi-css">
  .bi{margin:0 0 clamp(8px,2vw,18px);}
  .bi img{width:100%;height:auto;display:block;border-radius:14px;background:#0a0a0a;}
  .bi.w img{aspect-ratio:16/9;object-fit:cover;}
  .bi.two{display:grid;grid-template-columns:1fr 1fr;gap:clamp(10px,1.6vw,18px);}
  .bi.two img{aspect-ratio:4/3;object-fit:cover;}
  @media (max-width:700px){ .bi.two{grid-template-columns:1fr;} }
</style>"""
def img(src, alt, wh):
    return '<img src="%s" alt="%s"%s loading="lazy" decoding="async">' % (src, alt, wh)
for f in sorted(glob.glob(os.path.join(ROOT, "du-an-*.html"))):
    s = open(f, encoding="utf-8").read()
    if 'class="sq-tr"' not in s: continue
    s = re.sub(r"<!--bi-->.*?<!--/bi-->", "", s, flags=re.S)
    s = re.sub(r'<style id="bi-css">.*?</style>\n?', "", s, flags=re.S)
    tr = s[s.index('class="sq-tr"'):]; tr = tr[:tr.index('</div>')]
    sl = re.findall(r'<img src="([^"]+)" alt="([^"]*)"((?: width="\d+" height="\d+")?)', tr)
    if len(sl) < 2: continue
    pick = lambda k: sl[k % len(sl)]
    adds = ['<!--bi--><figure class="bi w">%s</figure><!--/bi-->' % img(*pick(1)),
            '<!--bi--><div class="bi two">%s%s</div><!--/bi-->' % (img(*pick(2)), img(*pick(3))),
            '<!--bi--><figure class="bi w">%s</figure><!--/bi-->' % img(*pick(4))]
    parts = s.split('<div class="sq-b">')
    if len(parts) < 2: continue
    out = parts[0]
    for k, p in enumerate(parts[1:]):
        # p = noi dung khoi k + phan sau; chen anh ngay sau khi khoi dong lai (</div></div>)
        end = p.index('</div></div>') + len('</div></div>')
        out += '<div class="sq-b">' + p[:end] + (adds[k] if k < len(adds) else '') + p[end:]
    out = out.replace("</head>", CSS + "\n</head>", 1)
    open(f, "w", encoding="utf-8").write(out); print("ok", os.path.basename(f), len(sl))
