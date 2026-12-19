# -*- coding: utf-8 -*-
"""Tao assets/lx-search.json cho thanh tim kiem. Chay lai moi khi them trang."""
import glob, json, os, re, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP = re.compile(r'^(google|banner-demo|404|test)')
PIN = [  # loi tat hoc vien hay can, len dau: (tieu de, dong phu, link, tu khoa, icon)
    ("Vào học", "Nhập mã để vào phòng học", "vao-hoc.html", "vao hoc ma hoc vien classroom phong hoc code nhap ma", "course"),
    ("Học thử miễn phí", "Xem trọn một bài trước khi đăng ký", "hoc-thu.html", "hoc thu mien phi bai hoc trial demo", "play"),
    ("Học phí và thẻ hội viên", "Bronze tới Centurion, từ 5tr", "khoa-hoc.html#fxg", "hoc phi gia tien the hoi vien bronze silver gold diamond centurion membership bang gia", "path"),
    ("Đăng ký giữ chỗ", "Để lại số, tôi gọi tư vấn", "lo-trinh.html#dangky", "dang ky giu cho tu van form ghi danh", "pen"),
    ("Chứng nhận", "Mẫu chứng nhận có mã riêng", "khoa-hoc.html#chung-nhan", "chung nhan chung chi bang certificate", "star"),
    ("Giáo trình Blender cơ bản", "35 trang cho người mới, miễn phí", "giao-trinh-blender-co-ban.html", "giao trinh co ban basic nguoi moi nhap mon pdf mien phi sach phim tat lo trinh 6 tuan", "book"),
    ("Cẩm nang Blender", "Hơn 100 trang, tải miễn phí", "cam-nang.html", "cam nang ebook pdf tai mien phi handbook sach", "book"),
    ("Cấu hình máy học Blender", "CPU, GPU, RAM nên chọn", "blog-cau-hinh-may-hoc-blender.html", "cau hinh may tinh pc laptop gpu card", "bag"),
    ("Liên hệ", "Zalo 0942 890 363, email", "index.html#lienhe", "lien he zalo sdt dien thoai email contact nhan tin", "chat"),
]
out = [{"t": t, "d": d, "u": u, "k": k, "i": i, "p": 1} for t, d, u, k, i in PIN]
seen = {u for _, _, u, _, _ in PIN}
for f in sorted(glob.glob(os.path.join(ROOT, "*.html"))):
    n = os.path.basename(f)
    if SKIP.match(n) or n in seen: continue
    s = open(f, encoding="utf-8").read()
    if 'name="robots" content="noindex' in s: continue
    t = re.search(r"<title>(.*?)</title>", s, re.S)
    d = re.search(r'<meta name="description" content="([^"]*)"', s)
    t = html.unescape(re.sub(r"\s*[|·]\s*LXAM.*$", "", t.group(1).strip())) if t else n
    hs = " ".join(html.unescape(re.sub(r"<[^>]+>", " ", h)) for h in re.findall(r"<h[1-3][^>]*>(.*?)</h[1-3]>", s, re.S))
    hs = re.sub(r"\s+", " ", hs).strip()[:400]
    ic = "pen" if n.startswith("blog") else "image" if n.startswith("du-an") else "path" if n.startswith("lo-trinh") else "course"
    out.append({"t": t, "u": n, "d": html.unescape(d.group(1))[:140] if d else "", "h": hs, "i": ic})
json.dump(out, open(os.path.join(ROOT, "assets", "lx-search.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(len(out), "muc")
