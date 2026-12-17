# -*- coding: utf-8 -*-
"""Gom gon muc chung nhan tren khoa-hoc.html. Chay sau khoahoc_art.py."""
import os, re
F = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "khoa-hoc.html")

# --- Chung nhan: gom gon, ai can thi bam xem ---
s = open(F, encoding="utf-8").read()
if 'class="fx-more cn-more"' not in s:
    i = s.find('<section id="chung-nhan">'); j = s.find('</section>', i)
    sec = s[i:j]
    sec = re.sub(r'<div class="sh">.*?</h2></div>',
                 '<h2 class="fx-h" style="margin-top:0">Certificate</h2>', sec, count=1, flags=re.S)
    a = sec.find('<div class="cn-grid">'); e = sec.rfind('</div>')
    sec = (sec[:a] + '<details class="fx-more cn-more"><summary>Xem mẫu chứng nhận và trên đó có gì</summary>'
           + sec[a:e] + '</details>\n  ' + sec[e:])
    s = s[:i] + sec + s[j:]
    open(F, "w", encoding="utf-8").write(s)
    print("chung nhan ok")
