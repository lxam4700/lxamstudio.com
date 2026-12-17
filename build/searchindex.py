# -*- coding: utf-8 -*-
"""Tao assets/lx-search.json cho thanh tim kiem. Chay lai moi khi them trang."""
import glob, json, os, re, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP = re.compile(r'^(google|banner-demo|404|test)')
PIN = [  # loi tat hoc vien hay can, len dau
    ("Vào học (nhập mã)", "vao-hoc.html", "vao hoc ma hoc vien classroom phong hoc code"),
    ("Học thử miễn phí một bài", "hoc-thu.html", "hoc thu mien phi bai hoc trial"),
    ("Học phí và thẻ hội viên", "khoa-hoc.html#fxg", "hoc phi gia the hoi vien bronze silver gold diamond centurion membership"),
    ("Đăng ký giữ chỗ", "lo-trinh.html#dangky", "dang ky giu cho tu van form"),
    ("Mẫu chứng nhận hoàn thành khoá", "khoa-hoc.html#chung-nhan", "chung nhan chung chi bang certificate"),
    ("Cẩm nang Blender miễn phí", "cam-nang.html", "cam nang ebook pdf tai mien phi handbook"),
    ("Cấu hình máy học Blender", "blog-cau-hinh-may-hoc-blender.html", "cau hinh may tinh pc laptop gpu"),
    ("Liên hệ, Zalo, điện thoại", "index.html#lienhe", "lien he zalo sdt dien thoai email contact"),
]
out = [{"t": t, "u": u, "k": k, "p": 1} for t, u, k in PIN]
seen = {u for _, u, _ in PIN}
for f in sorted(glob.glob(os.path.join(ROOT, "*.html"))):
    n = os.path.basename(f)
    if SKIP.match(n) or n in seen: continue
    s = open(f, encoding="utf-8").read()
    if 'name="robots" content="noindex' in s: continue
    t = re.search(r"<title>(.*?)</title>", s, re.S)
    d = re.search(r'<meta name="description" content="([^"]*)"', s)
    t = html.unescape(re.sub(r"\s*[|·]\s*LXAM.*$", "", t.group(1).strip())) if t else n
    out.append({"t": t, "u": n, "d": html.unescape(d.group(1))[:140] if d else ""})
json.dump(out, open(os.path.join(ROOT, "assets", "lx-search.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(len(out), "muc")
