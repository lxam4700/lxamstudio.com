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
from bs4 import BeautifulSoup
def clean(t): return re.sub(r"\s+", " ", t).strip()
def passages(s):
    """Cat trang thanh tung doan theo h2/h3: [neo, tieu de doan, chu]. Neo la id gan nhat de nhay thang toi doan."""
    soup = BeautifulSoup(s, "html.parser")
    for bad in soup(["script", "style", "noscript", "svg", "nav", "footer", "header", "form", "dialog"]): bad.decompose()
    for bad in soup.select(".lxnav,.lxft,.lxs,.cn-sticky"): bad.decompose()
    main = soup.find("main") or soup.body or soup
    out, cur = [], ["", "", []]
    def push():
        x = clean(" ".join(cur[2]))
        if len(x) > 40: out.append([cur[0], cur[1], x[:240]])
    for el in main.find_all(["h1", "h2", "h3", "p", "li", "figcaption", "blockquote", "dd", "summary"]):
        if el.find_parent(["li"]) and el.name == "p": continue
        if el.name in ("h1", "h2", "h3"):
            push()
            anc = el.get("id") or ""
            if not anc:
                par = el.find_parent(id=True)
                anc = par.get("id") if par is not None and par.name not in ("body", "main", "html") else ""
            cur = [anc, clean(el.get_text(" "))[:90], []]
        else:
            t = clean(re.sub(r"\d{1,2}/\d{1,2}/\d{4}(\s*·\s*Cập nhật\s*\d{0,2}/?\d{0,2}/?\d{0,4})?(\s*·\s*\d+\s*phút đọc)?", " ", el.get_text(" ")))
            if t and t not in cur[2]: cur[2].append(t)
    push()
    # gop doan qua ngan, giu toi da 14 doan moi trang
    return out[:9]
for f in sorted(glob.glob(os.path.join(ROOT, "*.html"))):
    n = os.path.basename(f)
    if SKIP.match(n): continue
    s = open(f, encoding="utf-8").read()
    if 'name="robots" content="noindex' in s: continue
    ps = passages(s)
    if n in seen:
        for o in out:
            if o["u"].split("#")[0] == n and not o.get("x"): o["x"] = ps
        continue
    t = re.search(r"<title>(.*?)</title>", s, re.S)
    d = re.search(r'<meta name="description" content="([^"]*)"', s)
    t = html.unescape(re.sub(r"\s*[|·]\s*LXAM.*$", "", t.group(1).strip())) if t else n
    hs = " ".join(html.unescape(re.sub(r"<[^>]+>", " ", h)) for h in re.findall(r"<h[1-3][^>]*>(.*?)</h[1-3]>", s, re.S))
    hs = re.sub(r"\s+", " ", hs).strip()[:220]
    ic = "pen" if n.startswith("blog") else "image" if n.startswith("du-an") else "path" if n.startswith("lo-trinh") else "course"
    out.append({"t": t, "u": n, "d": html.unescape(d.group(1))[:140] if d else "", "h": hs, "i": ic, "x": ps})
json.dump(out, open(os.path.join(ROOT, "assets", "lx-search.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(len(out), "muc", sum(len(o.get("x", [])) for o in out), "doan")
