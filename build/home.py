#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Trang chủ lxamstudio.com, bản tối giản.

Thay cho bundle x-dc cũ. Dùng chung assets/lx.css với các trang còn lại.
Thứ tự: Hero (hai cửa) · Về chúng tôi · Dự án · Showreel · Dịch vụ · Học viện · Liên hệ.
"""
import io, os, sys, json, datetime, html as H
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from studio_pk import studio_packages

SITE = "/home/claude/site"
YEAR = datetime.date.today().year
URL = "https://lxamstudio.com/"
esc = lambda t: H.escape(t, quote=True)

NAV_ITEMS = [
    ("ve-chung-toi.html", "Về chúng tôi"),
    ("#portfolio", "Portfolio"),
    ("blog.html", "Blog"),
    ("du-an-hoc-vien.html", "Bài học viên"),
    ("hoc-vien.html", "Khu học viên"),
    ("#lienhe", "Liên hệ"),
    ("khoa-hoc.html", "Khóa học"),
    ("nghe-nghiep.html", "Cơ hội nghề nghiệp"),
]
DRAWER = NAV_ITEMS[:2] + [("cam-nang.html", "Cẩm nang")] + NAV_ITEMS[2:] + [("lo-trinh.html", "Lộ trình &amp; học phí")]

TITLE = "Studio visual 3D & khoá học Blender | LXAM Studio"
DESC = ("LXAM Studio là studio visual 3D tại Việt Nam làm TVC, key visual, render sản phẩm và phối cảnh sự kiện "
        "bằng Blender, đồng thời đào tạo Blender 3D từ con số 0.")

# ------------------------------------------------------------------ DỮ LIỆU
WORK = [  # (lop, tieu de, the loai, anh, link)
    ("w-a", "Mercedes-AMG G63", "TVC 3D · VFX", "card-mercedes-g63.webp", "du-an-mercedes-g63-tvc.html"),
    ("w-b", "Chivas Regal 18 × Touliver", "Phối cảnh triển lãm", "card-chivas18.webp", "du-an-chivas-18.html"),
    ("w-b", "Volvo S90", "Bộ hình chiến dịch", "card-volvo-s90.webp", "du-an-volvo-s90.html"),
    ("w-c", "VPLAS", "TVC thiết bị plasma", "card-vplas.webp", "du-an-vplas.html"),
    ("w-c", "AXEHIBITION", "Triển lãm hương thơm", "card-axehibition.webp", "du-an-trien-lam-axe.html"),
    ("w-c", "Aston Martin DBX", "Key visual", "card-aston-martin-dbx.webp", "du-an-aston-martin-dbx.html"),
]
KHU = [("du-an-event.html", "Event &amp; kích hoạt"),
       ("du-an-automotive.html", "Automotive"),
       ("du-an-san-pham.html", "Sản phẩm &amp; kỹ thuật"),
       ("du-an-jewelry.html", "Jewelry Branding")]

TVC = [  # (video, poster, tieu de, ghi nhan)
    ("tvc2.mp4", "tvc2-poster.webp", "TVC VPLAS", "LXAM Studio · Phim thương mại"),
    ("tvc3b.mp4", "tvc3b-poster.webp", "TVC JHM Masonry Hanger", "LXAM Studio · Bài dự tuyển"),
    ("tvc1.mp4", "tvc1-poster.webp", "TVC Porsche GT3", "Học viên Hydran · Bài tốt nghiệp Masterclass"),
]

SERVICES = [
    ("TVC &amp; animation 3D",
     "Kịch bản hình, dựng cảnh, VFX và dựng phim. Làm được cả khi sản phẩm chưa có để quay."),
    ("Key visual &amp; render sản phẩm",
     "Hình cho catalogue, website, mạng xã hội và biển quảng cáo, xuất riêng cho từng tỉ lệ khung."),
    ("Phối cảnh sự kiện",
     "Dựng trước sân khấu, gian hàng và triển lãm để duyệt bố cục, luồng khách trước khi thi công."),
    ("Visual kỹ thuật",
     "Tách rời linh kiện, cắt lớp cấu tạo, mô phỏng vận hành, dựng từ file CAD của bạn."),
]
PROCESS = [
    ("Brief", "Đọc yêu cầu, hỏi lại chỗ còn thiếu: đăng ở đâu, khung nào, có chữ đè không."),
    ("Khối thô", "Dựng khối xám, chốt bố cục và góc máy trước khi làm chi tiết."),
    ("Render", "Ánh sáng, vật liệu, render tách lớp để sửa nhanh khi cần."),
    ("Bàn giao", "Hậu kỳ nhẹ tay, xuất đủ các tỉ lệ khung bạn dùng."),
]

PRINCIPLES = [
    ("I", "Không hạ chuẩn",
     "Khung hình chưa đạt thì chưa giao. Thị trường trả thấp không phải cái cớ để làm cho xong."),
    ("II", "Hình trước, phần mềm sau",
     "Blender chỉ là cái đục. Ánh sáng, bố cục, nhịp và sự tiết chế mới quyết định một shot."),
    ("III", "Dạy đúng nghề đang làm",
     "Mọi bài giảng rút ra từ một job đã giao, kèm cả phương án bị khách gạt và lý do."),
    ("IV", "Đi đường dài",
     "Không có khoá thần tốc. Chỉ có người ở lại bên cạnh bạn tới lúc bạn tự đứng được."),
]

COURSES = [
    {"no": "Hệ 01", "name": "3D Automotive", "len": "6 đến 9 tháng",
     "img": "lo-trinh-automotive-masterclass-900.webp",
     "alt": "Hệ 3D Automotive: lộ trình Blender tới TVC ô tô tại LXAM Academy",
     "line": "Từ thao tác đầu tiên trong Blender tới một TVC ô tô do chính bạn dựng.",
     "pts": ["Modeling, lighting, rendering, animation",
             "Hard-surface nâng cao, dựng xe Lamborghini Veneno",
             "Hợp người muốn nhận job dựng và render"],
     "href": "lo-trinh-3d-automotive.html"},
    {"no": "Hệ 02", "name": "3D × A.I", "len": "4 tháng",
     "img": "lo-trinh-ai-advance-900.webp",
     "alt": "Hệ 3D × A.I: khoá AI cho người làm hình ảnh tại LXAM Academy",
     "line": "Ba tháng 3D nền tảng, một tháng ghép AI vào quy trình làm hình.",
     "pts": ["Tư duy prompt, góc máy và ánh sáng với AI",
             "Nano Banana Pro, Seedance, Kling",
             "Hợp người làm marketing, thương mại điện tử, content"],
     "href": "lo-trinh-3d-ai.html"},
]

FAQ = [
    ("Chưa biết gì về 3D, học được không?",
     "Được. Hệ 3D Automotive bắt đầu từ con số 0, đi từ công cụ dựng hình cơ bản tới bản render sản phẩm "
     "đầu tiên. Mỗi tuần có người chữa bài, nên bạn không phải tự đoán mình đang sai ở đâu.", None),
    ("Hình thức học thế nào?",
     "Chọn thẻ hội viên theo thời gian bạn muốn được kèm: Bronze 1 tháng, Silver 2 tháng, "
     "Gold 4 tháng, Diamond 6 tháng và Centurion trọn đời. Thẻ nào cũng là kèm riêng 1 kèm 1, sửa trực tiếp trên file của bạn. "
     "Bronze và Silver đi một hệ bạn chọn. Từ Gold trở lên bạn học tuỳ ý các hệ trong hệ sinh thái LXAM Studio, "
     "khác nhau ở thời lượng được kèm. Centurion thêm coaching sâu hơn và có buổi gặp riêng.", None),
    ("Học xong có làm được việc không?",
     "Đầu ra của mỗi hệ là sản phẩm portfolio do bạn tự làm, theo đúng quy trình studio dùng để giao hàng cho "
     "khách. Nhận được việc hay không phụ thuộc vào chính portfolio đó, nên phần lớn thời gian sửa bài dồn vào "
     "nó. Các hướng nghề cụ thể có ở trang Cơ hội nghề nghiệp.", None),
    ("Cần máy cấu hình thế nào?",
     "Máy chạy Blender mượt ở mức cơ bản là đủ để bắt đầu. Khi lên phần render nặng, đây là cấu hình studio "
     "khuyên dùng:",
     [("CPU", "Intel i7-14700K hoặc i9-14900K"), ("GPU", "RTX 3090 24GB"), ("RAM", "64GB DDR5"),
      ("SSD", "NVMe Gen4 2TB"), ("Nguồn", "1000W Gold"), ("Tản nhiệt", "AIO 360mm")]),
]


MARK = ('<svg class="qt-mark" viewBox="0 0 100 62" aria-hidden="true">'
        '<polygon points="20,0 46,0 32,62 0,62"/><polygon points="72,0 98,0 84,62 52,62"/></svg>')

QUOTES = {
    "a": ("Hình đẹp thì nhiều. Hình <em>được nhớ</em> thì hiếm.", "Hình đẹp thì nhiều. Hình được nhớ thì hiếm."),
    "b": ("Đừng làm cho xong. Làm cho người ta phải <em>nhìn lại</em>.", "Đừng làm cho xong. Làm cho người ta phải nhìn lại."),
    "c": ("Tiêu chuẩn là thứ bạn giữ khi <em>không ai nhìn</em>.", "Tiêu chuẩn là thứ bạn giữ khi không ai nhìn."),
}
TN_QUOTES = [
    "Hình đẹp thì nhiều. Hình <em>được nhớ</em> thì hiếm.",
    "Đừng làm cho xong. Làm cho người ta phải <em>nhìn lại</em>.",
    "Tiêu chuẩn là thứ bạn giữ khi <em>không ai nhìn</em>.",
    "Chi tiết nhỏ là nơi người ta <em>tin</em> hay không tin.",
]
BIG_QUOTE = ("True creativity<br>begins where<br><em>limits end.</em>")

SLIDES = [  # ("p", tieu de, the loai, anh, link) hoac ("q", ma quote)
    ("p", "Chivas Regal 18", "Dựng chai XVIII", "slide-chivas18-chai.webp", "du-an-chivas-18-chai-xviii.html"),
    ("p", "Mercedes-AMG G63", "TVC 3D · VFX", "slide-mercedes-g63.webp", "du-an-mercedes-g63-tvc.html"),
    ("p", "Chivas 18 × Touliver", "Phối cảnh triển lãm", "slide-chivas18-trien-lam.webp", "du-an-chivas-18.html"),
    ("p", "Chivas Regal 15", "Vật phẩm trưng bày", "slide-chivas15.webp", "du-an-chivas-15-trung-bay.html"),
    ("p", "Volvo S90", "Bộ hình chiến dịch", "slide-volvo-s90.webp", "du-an-volvo-s90.html"),
    ("p", "Porsche 911", "Key visual pit lane", "slide-porsche-911.webp", "du-an-porsche-911.html"),
    ("p", "AXEHIBITION", "Triển lãm hương thơm", "slide-axehibition.webp", "du-an-trien-lam-axe.html"),
    ("p", "McLaren 765LT", "Key visual", "slide-mclaren.webp", "du-an-mclaren-765lt.html"),
    ("p", "Aston Martin DBX", "Key visual", "slide-aston.webp", "du-an-aston-martin-dbx.html"),
    ("p", "VPLAS", "TVC thiết bị plasma", "slide-vplas.webp", "du-an-vplas.html"),
    ("p", "JHM Masonry Hanger", "TVC kỹ thuật", "slide-jhm.webp", "du-an-jhm-masonry-hanger.html"),
    ("p", "Khoá cửa thông minh", "Render sản phẩm", "slide-khoa-cua.webp", "du-an-khoa-cua-thong-minh.html"),
]

# ------------------------------------------------------------------ CSS
CSS = """
<style>
  body{background:var(--bg);}
  main{padding-top:0;}
  section{padding:clamp(64px,9vw,128px) 0 0;}
  .skip{position:absolute;left:-9999px;top:10px;z-index:300;background:#fff;color:#000;padding:10px 16px;border-radius:4px;}
  .skip:focus{left:10px;}

  /* ---------- HERO ---------- */
  .hero{position:relative;min-height:min(100svh,980px);display:flex;flex-direction:column;justify-content:flex-end;
        overflow:hidden;background:#050505;}
  .hero-media{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;}
  .hero::after{content:"";position:absolute;inset:0;pointer-events:none;
    background:linear-gradient(180deg,rgba(0,0,0,.55) 0%,rgba(0,0,0,.15) 30%,rgba(0,0,0,.72) 68%,var(--bg) 100%);}
  .hero-in{position:relative;z-index:2;width:100%;max-width:var(--wrap);margin:0 auto;padding:140px var(--pad) 0;}
  .hero-k{font-size:11px;letter-spacing:2.6px;text-transform:uppercase;color:#fff;margin:0 0 22px;text-shadow:0 1px 12px rgba(0,0,0,.6);}
  .hero h1{font-size:clamp(27px,6vw,84px);line-height:1.14;letter-spacing:-.01em;max-width:none;margin:0 0 24px;}
  .hero-h{margin:0;max-width:none;}
  .hero-w{display:block;width:100%;height:auto;filter:drop-shadow(0 10px 40px rgba(0,0,0,.35));}
  .hero-s{display:flex;justify-content:space-between;gap:20px;margin-top:clamp(16px,2.2vw,28px);
    font-family:'Google Sans','Be Vietnam Pro',sans-serif;font-weight:500;font-size:clamp(12px,1.05vw,14px);letter-spacing:2.4px;
    text-transform:uppercase;color:#fff;}
  .hero-s b{font-weight:500;color:var(--ac);}
  .hero-l{font-size:clamp(16px,1.6vw,19px);line-height:1.7;color:#e2dad2;max-width:560px;margin:0 0 8px;}
  .hero-en{font-size:13px;letter-spacing:.3px;color:#8b8178;margin:0;}

  .doors{display:grid;grid-template-columns:1fr 1fr;margin-top:clamp(40px,6vw,76px);
         border-top:1px solid rgba(255,255,255,.2);}
  .door{display:block;padding:26px 0 34px;text-decoration:none;color:inherit;}
  .door + .door{border-left:1px solid rgba(255,255,255,.2);padding-left:clamp(20px,3.2vw,44px);}
  .door-k{font-size:11px;letter-spacing:2.4px;text-transform:uppercase;color:var(--muted);}
  .door-t{display:flex;align-items:center;justify-content:space-between;gap:16px;
          font-family:'Unbounded',sans-serif;font-weight:600;text-transform:uppercase;
          font-size:clamp(17px,2vw,26px);color:#fff;margin:12px 0 10px;padding-right:clamp(0px,3vw,44px);}
  .door-t i{font-style:normal;font-family:'Google Sans','Be Vietnam Pro',sans-serif;font-weight:400;transition:transform .25s ease;}
  .door:hover .door-t i{transform:translateX(8px);}
  .door:hover .door-t{color:var(--ac);}
  .door-d{font-size:14.5px;line-height:1.65;color:#b9b0a7;margin:0;max-width:42ch;}

  /* ---------- KHUNG TIEU DE KHU ---------- */
  .sh{display:grid;grid-template-columns:1fr auto;align-items:end;gap:20px 40px;
      border-top:1px solid var(--line);padding-top:18px;margin-bottom:clamp(30px,4.5vw,56px);}
  .sh-n{grid-column:1/-1;display:flex;justify-content:space-between;font-size:11px;letter-spacing:2.6px;
        text-transform:uppercase;color:var(--muted);margin-bottom:clamp(18px,3vw,34px);}
  .sh-n b{color:var(--ac);font-weight:600;}
  .sh h2{margin:0;font-size:clamp(26px,4.2vw,56px);line-height:1.14;}
  .sh-a{font-size:14px;color:#cfc6bd;text-decoration:none;white-space:nowrap;padding-bottom:6px;
        border-bottom:1px solid rgba(255,255,255,.25);}
  .sh-a:hover{color:#fff;border-color:var(--ac);}

  .lnk{color:#fff;text-decoration:none;border-bottom:1px solid rgba(255,255,255,.3);padding-bottom:3px;}
  .lnk:hover{border-color:var(--ac);color:var(--ac);}

  /* ---------- VE CHUNG TOI ---------- */
  .ab{display:grid;grid-template-columns:1.1fr .9fr;gap:clamp(30px,5vw,80px);align-items:start;}
  .ab-lead{font-family:'Unbounded',sans-serif;font-weight:600;font-size:clamp(17px,1.9vw,22px);
           line-height:1.6;color:#ece4db;margin:0 0 24px;}
  .pr{display:grid;grid-template-columns:44px 1fr;gap:16px;padding:20px 0;border-top:1px solid var(--line);}
  .pr:last-child{border-bottom:1px solid var(--line);}
  .pr-n{font-family:'Unbounded',sans-serif;font-size:12px;letter-spacing:2px;color:var(--ac);padding-top:3px;}
  .pr h3{font-size:14.5px;margin:0 0 6px;}
  .pr p{font-size:14px;line-height:1.7;color:#9a9088;margin:0;}
  .fd{display:grid;grid-template-columns:auto 1fr;gap:20px;align-items:center;margin-top:34px;}
  .fd img{width:84px;height:104px;object-fit:cover;object-position:center 30%;border-radius:4px;filter:grayscale(1);}
  .fd-n{font-family:'Unbounded',sans-serif;font-size:14px;font-weight:600;color:#fff;margin:0 0 4px;}
  .fd-r{font-size:13px;color:var(--muted);margin:0 0 10px;}

  /* ---------- DU AN ---------- */
  .work{display:grid;grid-template-columns:repeat(6,1fr);gap:clamp(14px,1.8vw,24px);}
  .wk{display:block;text-decoration:none;color:inherit;}
  .wk figure{margin:0;overflow:hidden;border-radius:4px;background:#0d0d0d;}
  .wk img{width:100%;height:100%;object-fit:cover;display:block;transition:transform .8s cubic-bezier(.2,.7,.2,1);}
  .wk:hover img{transform:scale(1.035);}
  .wk-m{display:flex;justify-content:space-between;gap:14px;padding-top:12px;font-size:13.5px;}
  .wk-t{color:#fff;font-weight:600;}
  .wk-c{color:var(--muted);text-align:right;}
  .w-a{grid-column:span 6;} .w-a figure{aspect-ratio:21/9;}
  .w-b{grid-column:span 3;} .w-b figure{aspect-ratio:16/10;}
  .w-c{grid-column:span 2;} .w-c figure{aspect-ratio:4/3;}
  .khu{display:flex;flex-wrap:wrap;gap:10px 28px;margin-top:clamp(28px,4vw,44px);
       padding-top:18px;border-top:1px solid var(--line);font-size:14px;color:var(--muted);}

  /* ---------- SHOWREEL ---------- */
  .vid{position:relative;display:block;width:100%;padding:0;border:0;cursor:pointer;background:#050505;
       border-radius:4px;overflow:hidden;aspect-ratio:16/9;}
  .vid img,.vid video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;}
  .vid .pl{position:absolute;left:50%;top:50%;width:76px;height:76px;margin:-38px 0 0 -38px;border-radius:50%;
           border:1px solid rgba(255,255,255,.7);display:flex;align-items:center;justify-content:center;
           background:rgba(10,7,5,.35);transition:transform .25s ease,border-color .25s ease;}
  .vid .pl::after{content:"";margin-left:5px;border-style:solid;border-width:10px 0 10px 16px;
                  border-color:transparent transparent transparent #fff;}
  .vid:hover .pl{transform:scale(1.06);border-color:var(--ac);}
  .vid-l{display:flex;justify-content:space-between;gap:14px;padding-top:12px;font-size:13.5px;}
  .tvc{display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(14px,1.8vw,24px);margin-top:clamp(20px,3vw,34px);}
  .tvc .pl{width:52px;height:52px;margin:-26px 0 0 -26px;}
  .tvc .pl::after{border-width:7px 0 7px 12px;margin-left:4px;}

  /* ---------- DICH VU ---------- */
  .sv{display:grid;grid-template-columns:repeat(4,1fr);gap:clamp(18px,2.4vw,34px);}
  .sv > div{border-top:1px solid var(--line);padding-top:18px;}
  .sv-n{font-size:11px;letter-spacing:2px;color:var(--ac);margin:0 0 14px;}
  .sv h3{font-size:15.5px;line-height:1.45;margin:0 0 10px;}
  .sv p{font-size:14px;line-height:1.7;color:#9a9088;margin:0;}
  .ps{display:grid;grid-template-columns:repeat(4,1fr);margin-top:clamp(40px,5vw,64px);
      border-top:1px solid var(--line);border-bottom:1px solid var(--line);}
  .ps > div{padding:20px 20px 22px 0;}
  .ps > div + div{padding-left:20px;border-left:1px solid var(--line);}
  .ps b{display:block;font-family:'Unbounded',sans-serif;font-size:12px;letter-spacing:1.6px;
        text-transform:uppercase;color:#fff;font-weight:600;margin-bottom:8px;}
  .ps span{font-size:13.5px;line-height:1.65;color:#9a9088;}
  .brief{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:baseline;gap:14px 30px;
         margin-top:clamp(26px,3.4vw,40px);font-size:15px;color:#c9c0b7;}

  /* ---------- HOC VIEN ---------- */
  .cs{display:grid;grid-template-columns:1fr 1fr;gap:clamp(18px,2.6vw,40px);}
  .co{display:block;text-decoration:none;color:inherit;}
  .co figure{margin:0 0 20px;aspect-ratio:4/3;overflow:hidden;border-radius:4px;background:#0d0d0d;}
  .co img{width:100%;height:100%;object-fit:cover;display:block;transition:transform .8s cubic-bezier(.2,.7,.2,1);}
  .co:hover img{transform:scale(1.035);}
  .co-k{display:flex;justify-content:space-between;font-size:11px;letter-spacing:2.2px;text-transform:uppercase;
        color:var(--muted);margin-bottom:10px;}
  .co h3{font-size:clamp(20px,2.4vw,30px);text-transform:uppercase;margin:0 0 10px;}
  .co > p{font-size:15px;color:#c9c0b7;margin:0 0 16px;}
  .co ul{list-style:none;padding:0;margin:0 0 20px;border-top:1px solid var(--line);}
  .co li{font-size:14px;line-height:1.6;color:#b9b0a7;padding:11px 0;border-bottom:1px solid var(--line);}
  .co-go{font-size:14px;color:#fff;border-bottom:1px solid rgba(255,255,255,.3);padding-bottom:3px;}
  .co:hover .co-go{border-color:var(--ac);color:var(--ac);}

  .faq{margin-top:clamp(48px,6vw,80px);display:grid;grid-template-columns:.8fr 1.2fr;gap:clamp(24px,4vw,60px);}
  .faq h3{font-size:clamp(17px,1.8vw,22px);text-transform:uppercase;}
  .faq details{border-top:1px solid var(--line);}
  .faq details:last-child{border-bottom:1px solid var(--line);}
  .faq summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;gap:20px;
               padding:18px 0;font-size:15.5px;font-weight:600;color:#fff;}
  .faq summary::-webkit-details-marker{display:none;}
  .faq summary::after{content:"+";color:var(--ac);font-weight:400;font-size:20px;line-height:1;}
  .faq details[open] summary::after{content:"−";}
  .faq details p{font-size:14.5px;color:#b9b0a7;margin:0 0 18px;max-width:62ch;}
  .spec{display:grid;grid-template-columns:max-content 1fr;gap:6px 22px;margin:0 0 20px;font-size:14px;}
  .spec dt{color:var(--muted);} .spec dd{margin:0;color:#e2dad2;}

  .lm{display:grid;grid-template-columns:1fr auto;gap:20px 40px;align-items:center;
      margin-top:clamp(40px,5vw,64px);padding:clamp(24px,3vw,36px) 0;
      border-top:1px solid var(--line);border-bottom:1px solid var(--line);}
  .lm h3{font-size:clamp(16px,1.7vw,20px);text-transform:uppercase;margin:0 0 6px;}
  .lm p{font-size:14px;color:#9a9088;margin:0;}

  /* ---------- LIEN HE ---------- */
  .ct{display:grid;grid-template-columns:1fr 1fr;border-top:1px solid var(--line);}
  .ct > div{padding:26px 0 30px;}
  .ct > div + div{border-left:1px solid var(--line);padding-left:clamp(20px,3.2vw,44px);}
  .ct-k{font-size:11px;letter-spacing:2.4px;text-transform:uppercase;color:var(--muted);margin:0 0 12px;}
  .ct h3{font-size:clamp(17px,2vw,24px);text-transform:uppercase;margin:0 0 12px;}
  .ct p{font-size:14.5px;color:#b9b0a7;margin:0 0 18px;max-width:40ch;}
  .ct-l{display:flex;flex-direction:column;align-items:flex-start;gap:10px;font-size:15px;}
  .soc{display:flex;flex-wrap:wrap;gap:10px 28px;padding:20px 0;border-top:1px solid var(--line);
       border-bottom:1px solid var(--line);font-size:14px;}
  .soc a{color:#cfc6bd;text-decoration:none;} .soc a:hover{color:#fff;}
  .last{padding-bottom:clamp(64px,9vw,120px);}


  /* ---------- SLIDER DU AN ---------- */
  .sl-lead{font-family:'Unbounded',sans-serif;font-weight:600;text-align:center;margin:clamp(10px,2vw,26px) auto clamp(34px,5vw,64px);
    max-width:24ch;font-size:clamp(24px,3.6vw,52px);line-height:1.18;letter-spacing:-.01em;color:#fff;text-transform:none;}
  .sl-lead b{font-weight:600;color:var(--ac);display:block;margin-top:.12em;}
  .slq{position:relative;max-width:1060px;margin:clamp(20px,3vw,40px) auto clamp(44px,6vw,80px);
    padding:clamp(52px,6vw,96px) clamp(26px,7vw,120px) clamp(40px,5vw,70px);text-align:center;}
  .slq .sl-lead{margin:0 auto;}
  .slq-m{position:absolute;width:clamp(46px,6.4vw,104px);height:auto;fill:var(--ac);}
  .slq-o{top:0;left:0;}
  .slq-c{right:0;bottom:clamp(30px,3.6vw,52px);transform:rotate(180deg);fill:#fff;opacity:.9;}
  .slq-by{margin-top:clamp(26px,3vw,40px);font-size:11px;letter-spacing:3px;text-transform:uppercase;color:var(--muted);}
  .slq-by::before{content:"";display:inline-block;width:34px;height:1px;background:var(--ac);vertical-align:middle;margin-right:14px;}
  .sl-lead span{color:rgba(255,255,255,.38);}
  .sl{position:relative;}
  .sl-track{display:flex;gap:clamp(12px,1.6vw,22px);overflow-x:auto;overscroll-behavior-x:contain;
    scroll-snap-type:x mandatory;scrollbar-width:none;-webkit-overflow-scrolling:touch;
    padding:clamp(12px,2vw,24px) calc(50vw - (min(58vw,780px) / 2));cursor:grab;}
  .sl-track::-webkit-scrollbar{display:none;}
  .sl-track.drag{cursor:grabbing;scroll-snap-type:none;}
  .sl-track.drag .sl-card{pointer-events:none;}
  .sl-card{flex:0 0 min(58vw,780px);aspect-ratio:16/10;scroll-snap-align:center;position:relative;
    display:block;border-radius:18px;overflow:hidden;text-decoration:none;color:#fff;
    border:3px solid rgba(255,255,255,var(--b,.78));
    transform:scale(var(--s,.86));opacity:var(--o,.55);transform-origin:center;
    will-change:transform,opacity;box-shadow:0 18px 50px rgba(0,0,0,.6);}
  .sl-card:not(.qt){background:#0a0a0a;}
  .sl-card img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block;
    filter:grayscale(var(--g,.35));transition:filter .4s ease;}
  .sl-card:not(.qt)::after{content:"";position:absolute;inset:0;pointer-events:none;
    background:linear-gradient(180deg,rgba(0,0,0,0) 45%,rgba(0,0,0,.78) 100%);}
  .sl-m{position:absolute;left:0;right:0;bottom:0;z-index:2;padding:clamp(16px,2vw,26px);}
  .sl-t{font-family:'Unbounded',sans-serif;font-weight:600;font-size:clamp(17px,1.9vw,26px);line-height:1.2;margin:0 0 6px;}
  .sl-c{font-size:12.5px;letter-spacing:.4px;color:rgba(255,255,255,.78);}
  .sl-go{display:inline-block;margin-top:14px;padding:8px 14px;border-radius:999px;background:#fff;color:#111;
    font-size:12px;font-weight:600;opacity:var(--o2,0);transform:translateY(calc((1 - var(--o2,0)) * 8px));}
  .sl-card.qt{display:flex;flex-direction:column;justify-content:space-between;padding:clamp(16px,2vw,26px);cursor:default;}
  .sl-card.qt .qt-q{font-size:clamp(19px,2.1vw,30px);}
  .sl-card.qt .qt-mark{width:clamp(40px,4.4vw,64px);}
  .sl-nav{display:flex;align-items:center;justify-content:center;gap:10px;margin-top:clamp(18px,2.6vw,30px);}
  .sl-btn{width:44px;height:44px;border-radius:6px;border:0;cursor:pointer;display:flex;align-items:center;
    justify-content:center;font-size:18px;line-height:1;transition:transform .2s ease,opacity .2s ease;}
  .sl-btn:hover{transform:translateY(-2px);}
  .sl-btn[disabled]{opacity:.35;cursor:default;transform:none;}
  .sl-prev{background:#fff;color:#111;}
  .sl-next{background:var(--ac);color:#140c06;}
  .sl-n{min-width:74px;text-align:center;font-size:12.5px;letter-spacing:1.4px;color:var(--muted);}
  .sl-n b{color:#fff;font-weight:600;}
  @media (max-width:700px){
    .sl-track{padding:12px calc(50vw - 43vw);}
    .sl-card{flex-basis:86vw;}
  }
  @media (prefers-reduced-motion:reduce){ .sl-card{transform:none !important;opacity:1 !important;} }

  /* ---------- TRICH DAN CA TRANG ---------- */
  .tn{margin-top:clamp(64px,9vw,128px);padding:0;}
  .tn-grid{display:grid;grid-template-columns:1fr 1fr;gap:1px;background:rgba(255,106,26,.22);}
  .tn-card{min-height:clamp(300px,34vw,480px);display:flex;flex-direction:column;justify-content:space-between;
    padding:clamp(22px,3vw,44px);}
  .tn-card .qt-q{font-size:clamp(22px,2.9vw,42px);max-width:16ch;}
  .tn-card .qt-mark{width:clamp(40px,4.4vw,70px);}
  @media (max-width:700px){ .tn-grid{grid-template-columns:1fr;} .tn-card{min-height:280px;} }
  :focus-visible{outline:2px solid var(--ac);outline-offset:3px;}

  /* ---------- BAN TOI GIAN ---------- */
  .abl{padding:clamp(56px,7vw,96px) 0 0;}
  .abl-a{display:flex;align-items:center;gap:clamp(16px,3vw,40px);padding:22px 0;text-decoration:none;color:#fff;
    border-top:1px solid rgba(255,255,255,.12);border-bottom:1px solid rgba(255,255,255,.12);}
  .abl-k{font-family:'Unbounded',sans-serif;font-weight:500;font-size:clamp(13px,1.1vw,15px);letter-spacing:3px;text-transform:uppercase;}
  .abl-t{flex:1;font-size:14px;color:var(--muted);}
  .abl-a i{font-style:normal;transition:transform .25s ease,color .2s;}
  .abl-a:hover .abl-k,.abl-a:hover i{color:var(--ac);}
  .abl-a:hover i{transform:translateX(6px);}
  .mn{padding:clamp(90px,12vw,170px) 0 0;}
  .mn-k{font-size:11px;letter-spacing:2.6px;text-transform:uppercase;color:var(--muted);margin:0 0 clamp(22px,3vw,36px);}
  .mn-k b{color:var(--ac);font-weight:600;}
  .mn-big{font-family:'Unbounded',sans-serif;font-weight:600;text-transform:none;letter-spacing:-.02em;
    font-size:clamp(34px,6.4vw,96px);line-height:1.04;margin:0;max-width:15ch;color:#fff;}
  .mn-big em{font-style:normal;color:var(--ac);}
  .mn-h{font-family:'Unbounded',sans-serif;font-weight:600;text-transform:none;font-size:clamp(28px,3.6vw,52px);line-height:1.08;margin:0;}
  .mn-more{display:inline-flex;align-items:center;gap:12px;margin-top:clamp(26px,3.4vw,44px);font-size:14px;letter-spacing:.3px;
    color:#fff;text-decoration:none;border-bottom:1px solid rgba(255,255,255,.35);padding-bottom:6px;transition:color .2s,border-color .2s;}
  .mn-more i{font-style:normal;transition:transform .25s ease;}
  .mn-more:hover{color:var(--ac);border-color:var(--ac);}
  .mn-more:hover i{transform:translateX(6px);}
  .mn-row{display:flex;justify-content:space-between;align-items:flex-end;gap:24px;flex-wrap:wrap;margin-bottom:clamp(28px,4vw,52px);}
  .mn-row .mn-more{margin-top:0;}
  .sg{display:grid;grid-template-columns:repeat(4,1fr);gap:1px;background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.1);}
  .sg-c{position:relative;display:flex;flex-direction:column;justify-content:space-between;min-height:clamp(200px,22vw,320px);
    padding:clamp(18px,2vw,28px);background:#000;color:#fff;text-decoration:none;overflow:hidden;isolation:isolate;}
  .sg-c{min-height:clamp(260px,30vw,440px);}
  .sg-i{position:absolute;inset:0;z-index:-2;width:100%;height:100%;object-fit:cover;opacity:.42;
    filter:grayscale(.55) contrast(1.05);transform:scale(1.04);transition:opacity .6s ease,filter .6s ease,transform 1.2s cubic-bezier(.2,.7,.2,1);}
  .sg-c::after{content:"";position:absolute;inset:0;z-index:-1;pointer-events:none;
    background:linear-gradient(180deg,rgba(0,0,0,.55) 0%,rgba(0,0,0,.05) 38%,rgba(0,0,0,.2) 62%,rgba(0,0,0,.92) 100%);}
  .sg-c::before{content:"";position:absolute;inset:0;z-index:-1;opacity:0;transition:opacity .5s ease;mix-blend-mode:screen;
    background:radial-gradient(90% 70% at 15% 110%,rgba(255,86,18,.7),rgba(200,42,6,.2) 45%,transparent 75%);}
  .sg-c:hover .sg-i,.sg-c:focus-visible .sg-i{opacity:.85;filter:grayscale(0) contrast(1.05);transform:scale(1.1);}
  .sg-c:hover::before{opacity:1;}
  .sg-n{font-family:'Unbounded',sans-serif;font-weight:300;font-size:clamp(40px,4.6vw,72px);line-height:1;color:var(--ac);}
  .sg-t{font-family:'Unbounded',sans-serif;font-weight:500;font-size:clamp(15px,1.3vw,19px);line-height:1.3;max-width:14ch;}
  .vid-big{border-radius:6px;overflow:hidden;}
  .ac{display:grid;grid-template-columns:1.4fr 1fr;gap:clamp(24px,4vw,60px);align-items:end;border-radius:6px;overflow:hidden;
    padding:clamp(28px,5vw,72px);color:#140c06;
    background:radial-gradient(80% 120% at 100% 0%,#ffb070 0%,transparent 55%),linear-gradient(135deg,#ff7a1a 0%,#e5400c 100%);}
  .ac{position:relative;isolation:isolate;}
  .ac-bg{position:absolute;z-index:-1;right:0;top:0;height:100%;width:62%;object-fit:cover;object-position:75% 30%;
    filter:grayscale(1) contrast(1.15) blur(.6px);mix-blend-mode:multiply;opacity:.9;
    -webkit-mask-image:linear-gradient(90deg,transparent 0%,#000 55%);mask-image:linear-gradient(90deg,transparent 0%,#000 55%);}
  .ac-in,.ac-go{position:relative;}
  @media (max-width:980px){ .ac-bg{width:100%;opacity:.45;-webkit-mask-image:linear-gradient(180deg,transparent 0%,#000 70%);mask-image:linear-gradient(180deg,transparent 0%,#000 70%);} }
  .ac-h{font-family:'Unbounded',sans-serif;font-weight:600;text-transform:none;font-size:clamp(28px,4.2vw,62px);line-height:1.06;
    margin:0;color:#140c06;letter-spacing:-.02em;}
  .ac-go{display:flex;flex-direction:column;align-items:flex-start;gap:16px;}
  .ac-b{display:inline-flex;align-items:center;gap:12px;padding:16px 26px;border-radius:999px;background:#000;color:#fff;
    text-decoration:none;font-weight:600;font-size:15px;transition:transform .2s ease;}
  .ac-b:hover{transform:translateY(-2px);}
  .ac-b i{font-style:normal;}
  .ac-l{color:#fff;font-size:14px;font-weight:500;text-decoration:none;border-bottom:1px solid rgba(255,255,255,.6);padding-bottom:4px;}
  .ct2{display:flex;flex-wrap:wrap;gap:clamp(14px,3vw,48px);margin-top:clamp(30px,4vw,54px);}
  .ct2 a{font-family:'Unbounded',sans-serif;font-weight:500;font-size:clamp(17px,2.2vw,30px);color:#fff;text-decoration:none;
    border-bottom:2px solid rgba(255,255,255,.25);padding-bottom:6px;transition:color .2s,border-color .2s;}
  .ct2 a:hover{color:var(--ac);border-color:var(--ac);}
  .bandw{margin-top:clamp(80px,10vw,140px);padding:clamp(20px,3vw,40px) var(--pad);
    background:linear-gradient(90deg,#ff7a1a 0%,#e5400c 55%,#6d1a04 100%);}
  .bandw img{display:block;width:100%;max-width:var(--wrap);height:auto;margin:0 auto;}
  #lienhe.last{padding-bottom:0;}
  .subh{padding:clamp(140px,16vw,220px) 0 clamp(20px,3vw,40px);}
  .subh .mn-big{max-width:16ch;}
  .subh-l{font-size:clamp(16px,1.5vw,19px);line-height:1.7;color:#cfc6bd;max-width:560px;margin:clamp(22px,3vw,34px) 0 0;}
  @media (max-width:980px){ .sg{grid-template-columns:1fr 1fr;} .ac{grid-template-columns:1fr;} }
  @media (prefers-reduced-motion:reduce){ *{transition:none !important;} }

  @media (max-width:700px){
    .hero-s{flex-direction:column;gap:6px;letter-spacing:1.8px;}
    .hero .doors{grid-template-columns:1fr 1fr;}
    .hero .door + .door{border-top:0;border-left:1px solid rgba(255,255,255,.2);padding-left:16px;}
    .hero .door{padding:20px 0 26px;}
    .hero .door-t{font-size:12.5px;padding-right:0;white-space:nowrap;gap:8px;}
  }
  @media (max-width:980px){
    .ab,.faq{grid-template-columns:1fr;}
    .sv{grid-template-columns:1fr 1fr;row-gap:30px;}
    .w-c{grid-column:span 3;}
  }
  @media (max-width:700px){
    .doors,.ct,.cs{grid-template-columns:1fr;}
    .door + .door,.ct > div + div{border-left:0;padding-left:0;border-top:1px solid rgba(255,255,255,.2);}
    .w-a,.w-b,.w-c{grid-column:span 6;}
    .w-a figure,.w-b figure,.w-c figure{aspect-ratio:4/3;}
    .tvc{grid-template-columns:1fr;}
    .sv{grid-template-columns:1fr;}
    .ps{grid-template-columns:1fr 1fr;}
    .ps > div:nth-child(3){padding-left:0;border-left:0;}
    .ps > div:nth-child(n+3){border-top:1px solid var(--line);}
    .sh{grid-template-columns:1fr;}
    .lm{grid-template-columns:1fr;}
    .hero-in{padding-top:120px;}
  }
</style>
"""

# ------------------------------------------------------------------ KHỐI HTML
def section_head(no, label, title, link=None):
    a = '<a class="sh-a" href="%s">%s →</a>' % link if link else ""
    return ('<div class="sh"><div class="sh-n"><span><b>%s</b> / %s</span><span>LXAM Studio</span></div>'
            '<h2>%s</h2>%s</div>' % (no, label, title, a))


def hero():
    return """
<header class="hero" id="hero">
  <video class="hero-media" id="hero-v" muted loop playsinline preload="none"
         poster="assets/hero-poster-1600.webp" aria-hidden="true"
         data-d="assets/hero-d.mp4" data-m="assets/hero-m.mp4"></video>
  <div class="hero-in">
    <h1 class="hero-h"><img class="hero-w" src="assets/lxam-studio-wordmark.webp" alt="LXAM Studio" width="1800" height="502" fetchpriority="high"><span class="hero-s"><span>Studio visual 3D <b>&amp; khoá học Blender</b></span><span>Việt Nam</span></span></h1>
    <nav class="doors" aria-label="Chọn lối vào">
      <a class="door" href="dich-vu.html#goi">
        <span class="door-k">Cho doanh nghiệp</span>
        <span class="door-t">Thuê studio <i>→</i></span>
      </a>
      <a class="door" href="#khoahoc">
        <span class="door-k">Cho học viên</span>
        <span class="door-t">Học Blender 3D <i>→</i></span>
      </a>
    </nav>
  </div>
</header>"""


def about():
    pr = "".join('<div class="pr"><span class="pr-n">%s</span><div><h3>%s</h3><p>%s</p></div></div>' % x
                 for x in PRINCIPLES)
    return """
<section id="ve-chung-toi">
  <div class="wrap">
    %s
    <div class="ab">
      <div>
        <p class="ab-lead">Việt Nam không thiếu người có mắt. Thiếu là một chỗ để luyện con mắt đó thành nghề, và đủ lì để không hạ chuẩn khi thị trường trả giá thấp.</p>
        <p>LXAM Studio bắt đầu từ một cái máy vừa đủ chạy Blender và một quyết định nhỏ: không nhận việc mà mình không dám ký tên. Chúng tôi gọi việc mình làm là nghệ thuật thị giác, không phải “làm 3D”. Phần mềm chỉ là phương tiện; thứ quyết định một khung hình đứng được là ánh sáng, nhịp, khoảng lặng, và biết dừng lại đúng lúc.</p>
        <p>Mục tiêu dài hạn chỉ có một: một ngày nào đó có người ở Paris, Tokyo hay New York mở một shot lên và hỏi ai làm cái này, câu trả lời sẽ là một cái tên Việt Nam.</p>
        <div class="fd">
          <img src="assets/703f67b4.webp" alt="Lê Xuân Anh Minh, người sáng lập LXAM Studio" width="900" height="1125" loading="lazy" decoding="async">
          <div>
            <p class="fd-n">Lê Xuân Anh Minh</p>
            <p class="fd-r">Người sáng lập · Multimedia Director · 10 năm làm 3D</p>
            <a class="lnk" href="ve-chung-toi.html">Câu chuyện đầy đủ →</a>
          </div>
        </div>
      </div>
      <div>%s</div>
    </div>
  </div>
</section>""" % (section_head("01", "Về chúng tôi", "Đưa Việt Nam lên bản đồ<br>3D motion art thế giới"), pr)


def work():
    items = "".join(
        '<a class="wk %s" href="%s"><figure><img src="assets/%s" alt="%s, dự án 3D của LXAM Studio" '
        'width="1600" height="1000" loading="lazy" decoding="async"></figure>'
        '<div class="wk-m"><span class="wk-t">%s</span><span class="wk-c">%s</span></div></a>'
        % (c, href, img, esc(t), t, tag) for c, t, tag, img, href in WORK)
    khu = " ".join('<a class="lnk" href="%s">%s</a>' % k for k in KHU)
    return """
<section id="portfolio">
  <div class="wrap">
    %s
    <div class="work">%s</div>
    <div class="khu"><span>Xem theo khu</span>%s</div>
  </div>
</section>""" % (section_head("02", "Dự án", "Dự án chọn lọc", ("du-an-automotive.html", "Tất cả dự án")), items, khu)



def scroll_banner():
    return """
<style>
  /* Font sport chi dung cho chu tieng Anh. Moi chu tieng Viet van chay font co dau. */
  @font-face{font-family:'BrownSport';src:url("assets/brown-italic.woff2") format('woff2');
             font-style:italic;font-weight:400;font-display:swap;}
  @font-face{font-family:'BrownSport';src:url("assets/brown.woff2") format('woff2');
             font-style:normal;font-weight:400;font-display:swap;}
  .en{font-family:'BrownSport',sans-serif;}
  .vi{font-family:'Google Sans','Be Vietnam Pro',system-ui,sans-serif;}

  .vsc{position:relative;height:430svh;background:#000;padding:0;margin:0;}
  .vsc-stick{position:sticky;top:0;height:100svh;overflow:hidden;background:#000;}
  .vsc-cv{position:absolute;inset:0;width:100%;height:100%;display:block;}

  .vsc-sh{position:absolute;inset:0;pointer-events:none;
    background:linear-gradient(180deg,rgba(0,0,0,.52) 0%,rgba(0,0,0,0) 26%,rgba(0,0,0,0) 48%,rgba(0,0,0,.72) 82%,#000 100%);}

  .vsc-in{position:absolute;inset:0;z-index:3;display:flex;flex-direction:column;justify-content:flex-end;
          padding:0 var(--pad) clamp(56px,9vh,104px);pointer-events:none;will-change:opacity,transform;}
  .vsc-k{font-size:clamp(10px,1.1vw,12px);letter-spacing:4px;text-transform:uppercase;
         color:#fff;opacity:.72;margin:0 0 14px;}
  .vsc-h{font-style:italic;font-weight:400;
         font-size:clamp(36px,8.8vw,126px);line-height:.95;letter-spacing:-.005em;
         text-transform:uppercase;margin:0 0 20px;color:#fff;text-shadow:0 4px 42px rgba(0,0,0,.5);}
  /* Moi dong nam trong mot o cat. Vi tri chu do chinh vi tri cuon quyet dinh,
     khong co animation tu chay. Cuon toi thi chu vao, cuon lui thi chu ra. */
  .vsc-h .ln{display:block;overflow:hidden;padding:.06em .16em .06em 0;margin:-.06em 0;}
  .vsc-h .ln i{display:block;font-style:italic;transform:translate3d(-104%,0,0);
               will-change:transform;}
  .vsc-k,.vsc-p{opacity:0;transform:translate3d(0,16px,0);will-change:transform,opacity;}
  .vsc-p{font-size:clamp(14px,1.5vw,18px);line-height:1.68;color:#d9cfc5;max-width:520px;margin:0;}

  .vsc-hint{position:absolute;z-index:4;right:var(--pad);bottom:34px;
            font-size:11px;letter-spacing:3.4px;text-transform:uppercase;color:#9a9087;
            will-change:opacity;}
  .vsc-bar{position:absolute;left:var(--pad);right:var(--pad);bottom:18px;z-index:4;height:2px;
           background:rgba(255,255,255,.12);overflow:hidden;}
  .vsc-bar i{display:block;height:100%;width:100%;background:var(--ac);
             transform:scaleX(0);transform-origin:0 50%;}
  .vsc-load{position:absolute;z-index:5;left:var(--pad);bottom:34px;
            font-size:11px;letter-spacing:3.4px;text-transform:uppercase;color:#6e665e;
            transition:opacity .4s;}

  @media (max-width:760px){ .vsc-p{font-size:14px;max-width:none;} .vsc-hint{display:none;}
    .vsc-in{padding-bottom:calc(104px + env(safe-area-inset-bottom));} .vsc-bar{bottom:84px;} }
  @media (prefers-reduced-motion:reduce){
    .vsc{height:100svh;}
    .vsc-h .ln i,.vsc-k,.vsc-p{transform:none !important;opacity:1 !important;}
  }
</style>
<section class="vsc" id="vsc">
  <div class="vsc-stick">
    <canvas class="vsc-cv" id="vscCv" aria-label="Volvo S90 dựng 3D trong phim trường, máy quay tiến dần vào xe" role="img"></canvas>
    <div class="vsc-sh"></div>
    <div class="vsc-in" id="vscIn">
      <p class="vsc-k en">LXAM Studio</p>
      <div class="vsc-h en"><span class="ln ln1"><i>Beyond light</i></span><span class="ln ln2"><i>and color</i></span></div>
      <p class="vsc-p vi">Nghệ thuật không chỉ là ánh sáng và màu sắc. Đó là tổng hoà của mọi điều ta cất giữ trong ngôi đền tâm trí.</p>
    </div>
    <p class="vsc-hint en" id="vscHint">Scroll to explore</p>
    <p class="vsc-load en" id="vscLoad">Loading</p>
    <div class="vsc-bar"><i id="vscBar"></i></div>
  </div>
</section>
<script>
(function(){
  var sec = document.getElementById('vsc');
  var stick = sec ? sec.querySelector('.vsc-stick') : null;
  var cv  = document.getElementById('vscCv');
  var bar = document.getElementById('vscBar');
  var barw= sec ? sec.querySelector('.vsc-bar') : null;
  var inn = document.getElementById('vscIn');
  var hint= document.getElementById('vscHint');
  var load= document.getElementById('vscLoad');
  if(!sec || !cv) return;

  var ctx = cv.getContext('2d', {alpha:false});
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  var SPLIT   = 0.62;   // phan quang duong dung de tua phim
  var ZTOTAL  = 0.34;   // tong do tien vao, trai deu tren ca quang cuon
  var FOCUS_X = 0.545;  // tam chiec xe trong khung cuoi
  var FOCUS_Y = 0.525;
  var MAXCROP = 1.95;   // gioi han cat ngang, de man doc khong bi can qua sat

  function cfg(){
    return window.innerWidth < 760
      ? {pre:'assets/vm', sheets:11, cols:4, rows:2, cw:600,  ch:1240, n:88,
         zoom:'assets/vmzoom.webp', fx:0.5,   fy:0.47,  tall:true, z:0.10,
         // Bo khung mobile co khoi den phim truong bi cat cut o hai mep, con lai
         // mot soc sang mong trong nhu loi. Cat san hai ben cho no ra ngoai khung.
         zb:1.20}
      : {pre:'assets/vd', sheets:22, cols:2, rows:3, cw:1760, ch:742,  n:132,
         zoom:'assets/vzoom.webp',  fx:0.545, fy:0.525, tall:false, z:0.34};
  }

  var C = null, sheets = [], ready = [], zoomImg = null, loaded = 0;

  function loadSheets(){
    var c = C, i = 0;
    function next(){
      if(i >= c.sheets) return;
      var k = i++;
      var im = new Image();
      im.decoding = 'async';
      im.onload = function(){
        sheets[k] = im; ready[k] = true; loaded++;
        if(load){
          if(loaded >= c.sheets){ load.style.opacity = 0; }
          else load.textContent = 'Loading ' + Math.round(loaded / c.sheets * 100) + '%';
        }
        draw(true);
        next();
      };
      im.onerror = next;
      im.src = c.pre + k + '.webp';
    }
    // keo bon tam dau song song cho nhanh co hinh, roi tai tiep tuan tu
    next(); next(); next(); next();

    zoomImg = new Image();
    zoomImg.decoding = 'async';
    zoomImg.onload = function(){ draw(true); };
    zoomImg.src = c.zoom;
  }

  var W = 0, H = 0, dpr = 1;

  function size(){
    W = sec.clientWidth;
    H = stick.clientHeight || window.innerHeight;
    dpr = Math.min(window.devicePixelRatio || 1, 1.5);
    cv.style.width = W + 'px';
    cv.style.height = H + 'px';
    cv.width  = Math.round(W * dpr);
    cv.height = Math.round(H * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.imageSmoothingEnabled = true;
    ctx.imageSmoothingQuality = 'high';
  }

  // Mot duong tien vao duy nhat chay suot ca quang cuon. Tuyen tinh nen toc do
  // khong doi, khong co cho nao nhay len dot ngot.
  function srcRect(iw, ih, q){
    var kk = (C.zb || 1) + C.z * q;
    var sw = iw / kk, sh = ih / kk;
    var fx = 0.5 + (C.fx - 0.5) * q;
    var fy = 0.5 + (C.fy - 0.5) * q;
    return [Math.max(0, Math.min(iw - sw, fx * iw - sw / 2)),
            Math.max(0, Math.min(ih - sh, fy * ih - sh / 2)), sw, sh];
  }

  // ve mot vung nguon vao canvas: phu kin khi man ngang, chen vien khi man doc
  function paint(img, sx, sy, sw, sh, alpha, clear){
    var k = Math.min(Math.max(W / sw, H / sh), (W / sw) * MAXCROP);
    var dw = sw * k, dh = sh * k;
    // man ngang thi dat giua, man doc thi keo khung len de chua cho cho chu
    var ay = (C.tall || (W / H) >= 1) ? 0.5 : 0.24;
    if(clear){ ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H); }
    if(alpha < 1) ctx.globalAlpha = alpha;
    ctx.drawImage(img, sx, sy, sw, sh, (W - dw) / 2, (H - dh) * ay, dw, dh);
    if(alpha < 1) ctx.globalAlpha = 1;
  }

  function nearestSheet(s){
    for(var i = s; i >= 0; i--) if(ready[i]) return i;
    for(var j = s + 1; j < C.sheets; j++) if(ready[j]) return j;
    return -1;
  }

  // ve dung mot khung. Khong hoa tron hai khung ke nhau vi xe dang chay,
  // tron vao se thanh bong chong hinh.
  function drawFrame(f, q){
    var per = C.cols * C.rows;
    var s = Math.floor(f / per);
    var use = ready[s] ? s : nearestSheet(s);
    if(use < 0) return false;
    if(use !== s) f = use * per;            // tam chua tai toi thi lay khung gan nhat
    var j = f - use * per;
    var r = srcRect(C.cw, C.ch, q);
    paint(sheets[use], (j % C.cols) * C.cw + r[0], ((j / C.cols) | 0) * C.ch + r[1],
          r[2], r[3], 1, true);
    return true;
  }

  function drawSeq(q){
    return drawFrame(Math.round(q / SPLIT * (C.n - 1)), q);
  }

  // doan cuoi: khung dung yen, dung anh do phan giai cao de tien vao cho net
  function drawZoom(q){
    var img = (zoomImg && zoomImg.complete && zoomImg.naturalWidth) ? zoomImg : null;
    if(!img) return drawFrame(C.n - 1, q);
    var r = srcRect(img.naturalWidth, img.naturalHeight, q);
    paint(img, r[0], r[1], r[2], r[3], 1, true);
    return true;
  }

  var p = -1, aim = 0, cur = 0, running = false;

  var el1 = document.querySelector('.vsc-h .ln1 i');
  var el2 = document.querySelector('.vsc-h .ln2 i');
  var elk = document.querySelector('.vsc-k');
  var elp = document.querySelector('.vsc-p');

  function seg(x, a, b){
    var t = (x - a) / (b - a);
    return t < 0 ? 0 : (t > 1 ? 1 : t);
  }
  function outCubic(t){ var u = 1 - t; return 1 - u * u * u; }

  // Chu chay vao theo dung vi tri cuon. Lan toi thi vao, lan lui thi ra.
  function text(q){
    var ek = outCubic(seg(q, 0.000, 0.040));   // LXAM STUDIO
    var e1 = outCubic(seg(q, 0.020, 0.110));   // dong tren vao truoc, xong han
    var e2 = outCubic(seg(q, 0.120, 0.210));   // dong duoi moi bat dau
    var ep = outCubic(seg(q, 0.220, 0.300));   // doan tieng Viet sau cung
    if(el1) el1.style.transform = 'translate3d(' + (-104 * (1 - e1)).toFixed(2) + '%,0,0)';
    if(el2) el2.style.transform = 'translate3d(' + (-104 * (1 - e2)).toFixed(2) + '%,0,0)';
    if(elk){ elk.style.opacity = ek.toFixed(3);
             elk.style.transform = 'translate3d(0,' + (16 * (1 - ek)).toFixed(1) + 'px,0)'; }
    if(elp){ elp.style.opacity = ep.toFixed(3);
             elp.style.transform = 'translate3d(0,' + (16 * (1 - ep)).toFixed(1) + 'px,0)'; }
  }

  function progress(){
    var span = sec.offsetHeight - H;
    if(span <= 0) return 0;
    var v = (-sec.getBoundingClientRect().top) / span;
    return v < 0 ? 0 : (v > 1 ? 1 : v);
  }

  function draw(force){
    var np = reduce ? 1 : cur;
    if(!force && Math.abs(np - p) < 0.0003) return;
    p = np;

    text(p);

    if(p <= SPLIT) drawSeq(p);
    else            drawZoom(p);

    // chu nhuong cho cho cu tien vao xe
    var fade = p < 0.72 ? 0 : Math.min(1, (p - 0.72) / 0.18);
    inn.style.opacity = (1 - fade).toFixed(3);
    inn.style.transform = 'translate3d(0,' + (-fade * 26).toFixed(1) + 'px,0)';
    if(hint) hint.style.opacity = (1 - Math.min(1, p / 0.12)).toFixed(3);
    if(bar) bar.style.transform = 'scaleX(' + p.toFixed(4) + ')';
    // Cuoi khoi, khung da toi hoan toan nen thanh tien do con lai thanh mot
    // vet mau noi tren nen den. Cho no mo dan theo, het khoi la het vet.
    if(barw){
      var bfade = p < 0.86 ? 0 : Math.min(1, (p - 0.86) / 0.14);
      barw.style.opacity = (1 - bfade).toFixed(3);
    }
  }

  // Con lan chuot nhay tung nac chung 100px, tuc moi nac vot qua may khung mot luc.
  // Vong nay keo hinh truot dan toi vi tri that nen mat thay lien mach.
  function tick(){
    var d = aim - cur;
    if(Math.abs(d) < 0.00025){ cur = aim; draw(false); running = false; return; }
    cur += d * 0.26;
    draw(false);
    requestAnimationFrame(tick);
  }

  function onScroll(){
    aim = progress();
    if(reduce){ cur = aim; draw(false); return; }
    if(!running){ running = true; requestAnimationFrame(tick); }
  }

  function build(reload){
    var c = cfg();
    var first = !C;
    if(reload || !C || C.pre !== c.pre){
      C = c; sheets = []; ready = []; loaded = 0;
      if(load){ load.style.opacity = 1; load.textContent = 'Loading'; }
      loadSheets();
    }
    size();
    if(first || reduce) aim = cur = reduce ? 1 : progress();
    else aim = progress();
    draw(true);
  }

  var rt = 0;
  function onResize(){
    clearTimeout(rt);
    rt = setTimeout(function(){
      var nw = sec.clientWidth, nh = stick.clientHeight;
      var changed = cfg().pre !== C.pre;
      if(!changed && nw === W && nh === H){ onScroll(); return; }  // chi la thanh dia chi co gian
      build(changed);
    }, 140);
  }

  build(true);
  if(reduce) text(1);
  window.addEventListener('scroll', onScroll, {passive:true});
  window.addEventListener('resize', onResize);
  window.addEventListener('orientationchange', onResize);
})();
</script>
"""


def slider():
    cards = []
    for sd in SLIDES:
        if sd[0] == "q":
            html_q, _ = QUOTES[sd[1]]
            cards.append('<div class="sl-card qt" role="group" aria-roledescription="slide">'
                         '<div class="qt-top"><span>Quan điểm</span><span>LXAM Studio</span></div>'
                         '<div>%s<p class="qt-q">%s</p></div>'
                         '<div class="qt-bot"><span>lxamstudio.com</span></div></div>' % (MARK, html_q))
        else:
            _, t, tag, img, href = sd
            cards.append('<a class="sl-card" href="%s" role="group" aria-roledescription="slide">'
                         '<img src="assets/%s" alt="%s, dự án 3D của LXAM Studio" width="1440" height="900" '
                         'loading="lazy" decoding="async" draggable="false">'
                         '<div class="sl-m"><p class="sl-t">%s</p><span class="sl-c">%s</span><br>'
                         '<span class="sl-go">Xem dự án →</span></div></a>' % (href, img, esc(t), t, tag))
    khu = " ".join('<a class="lnk" href="%s">%s</a>' % k for k in KHU)
    n = len(SLIDES)
    return """
<section id="portfolio">
  <div class="wrap"><div class="sh"><div class="sh-n"><span><b>01</b> / Dự án chọn lọc</span><span>LXAM Studio</span></div></div>
    <figure class="slq">
      <svg class="slq-m slq-o" viewBox="0 0 100 62" aria-hidden="true"><polygon points="20,0 46,0 32,62 0,62"/><polygon points="72,0 98,0 84,62 52,62"/></svg>
      <h2 class="sl-lead">Nghệ sĩ không thuộc về một thời đại.<b>Họ đi xuyên qua nó.</b></h2>
      <svg class="slq-m slq-c" viewBox="0 0 100 62" aria-hidden="true"><polygon points="20,0 46,0 32,62 0,62"/><polygon points="72,0 98,0 84,62 52,62"/></svg>
      <figcaption class="slq-by">LXAM Studio</figcaption>
    </figure>
  </div>
  <div class="sl" aria-roledescription="carousel" aria-label="Dự án của LXAM Studio">
    <div class="sl-track" id="sl-track" tabindex="0">%s</div>
    <div class="sl-nav">
      <button class="sl-btn sl-prev" type="button" aria-label="Dự án trước">‹</button>
      <span class="sl-n" aria-live="polite"><b id="sl-i">01</b> / %02d</span>
      <button class="sl-btn sl-next" type="button" aria-label="Dự án tiếp theo">›</button>
    </div>
  </div>
  <div class="wrap"><div class="khu"><span>Xem theo khu</span>%s<a class="lnk" href="du-an-automotive.html">Tất cả dự án →</a></div></div>
</section>""" % ("".join(cards), n, khu)


def quote_band():
    tiles = "".join(
        '<article class="qt tn-card"><div class="qt-top"><span>%02d</span><span>LXAM Studio</span></div>'
        '<div>%s<p class="qt-q">%s</p></div></article>' % (i + 2, MARK, q)
        for i, q in enumerate(TN_QUOTES))
    return """
<style>
  /* Cau tuyen ngon tieng Anh: dung font sport BrownSport */
  #tuyen-ngon .qt-band .qt-q{font-family:'BrownSport',sans-serif;font-style:italic;font-weight:400;letter-spacing:0;line-height:.98;
                             font-size:clamp(40px,7.4vw,112px);}
  #tuyen-ngon .qt-band .qt-q em{font-style:italic;}
</style>
<section id="tuyen-ngon" class="tn" aria-label="Tuyên ngôn LXAM Studio">
  <div class="qt qt-band">
    <div class="qt-top"><span>Tuyên ngôn</span><span></span></div>
    <div class="qt-in">%s<p class="qt-q">%s</p></div>
    <div class="qt-bot"><span>LXAM Studio</span><span>3D Visual Studio</span></div>
  </div>
</section>""" % (MARK, BIG_QUOTE)


def showreel():
    tv = "".join(
        '<div><button class="vid" type="button" data-src="assets/%s" aria-label="Phát %s">'
        '<img src="assets/%s" alt="Khung hình mở đầu %s, dựng và render 3D bằng Blender" width="1280" height="720" loading="lazy" decoding="async"><span class="pl"></span></button>'
        '<div class="vid-l"><span class="wk-t">%s</span><span class="wk-c">%s</span></div></div>'
        % (v, esc(t), p, esc(t), t, c) for v, p, t, c in TVC)
    return """
<section id="showreel">
  <div class="wrap">
    %s
    <button class="vid" type="button" data-src="assets/reel.mp4" aria-label="Phát showreel LXAM Studio">
      <img src="assets/reel-poster.webp" alt="" aria-hidden="true" width="1280" height="541" loading="lazy" decoding="async">
      <span class="pl"></span>
    </button>
    <div class="vid-l"><span class="wk-t">Showreel</span><span class="wk-c">2 phút 08 giây</span></div>
    <div class="tvc">%s</div>
  </div>
</section>""" % (section_head("03", "Showreel", "Hình động"), tv)


def services():
    sv = "".join('<div id="dv-%d"><p class="sv-n">0%d</p><h3>%s</h3><p>%s</p></div>' % (i + 1, i + 1, t, d)
                 for i, (t, d) in enumerate(SERVICES))
    ps = "".join('<div><b>%s</b><span>%s</span></div>' % x for x in PROCESS)
    return """
<section id="dv">
  <div class="wrap">
    %s
    <div class="sv">%s</div>
    <div class="ps">%s</div>
    <div class="brief">
      <span>Gửi brief hoặc bản vẽ, chúng tôi báo lại thời gian và chi phí trong 24 giờ.</span>
      <a class="lnk" href="mailto:anhminhlexuan@gmail.com?subject=Brief%%20du%%20an%%203D">anhminhlexuan@gmail.com →</a>
    </div>
    <p style="margin:10px 0 0;font-size:14px;color:var(--muted);">Muốn biết trước một shot đi qua những bước nào và duyệt ở đâu, đọc bài <a class="lnk" href="blog-quy-trinh-mot-shot-tvc.html">quy trình dựng TVC 3D một shot sản phẩm</a>. Đang so nhiều nơi làm hình, xem cách đọc portfolio và các câu cần hỏi trong bài <a class="lnk" href="blog-studio-3d-chon-the-nao.html">studio 3D là gì và chọn thế nào</a>, và phần đầu vào cần gửi kèm báo giá trong bài <a class="lnk" href="blog-dich-vu-render-3d-san-pham.html">dịch vụ render 3D sản phẩm</a>.</p>
  </div>
</section>""" % (section_head("01", "Dịch vụ", "Bốn mảng chính"), sv, ps)


def academy():
    cs = ""
    for c in COURSES:
        li = "".join("<li>%s</li>" % p for p in c["pts"])
        cs += ('<a class="co" href="%s"><figure><img src="assets/%s" alt="%s" width="900" height="900" '
               'loading="lazy" decoding="async"></figure>'
               '<div class="co-k"><span>%s</span><span>%s</span></div><h3>%s</h3><p>%s</p><ul>%s</ul>'
               '<span class="co-go">Nội dung và học phí →</span></a>'
               % (c["href"], c["img"], esc(c["alt"]), c["no"], c["len"], c["name"], c["line"], li))
    fq = ""
    for q, a, spec in FAQ:
        sp = ""
        if spec:
            sp = '<dl class="spec">%s</dl>' % "".join("<dt>%s</dt><dd>%s</dd>" % x for x in spec)
        fq += "<details><summary>%s</summary><p>%s</p>%s</details>" % (q, a, sp)
    return """
<section id="kh">
  <div class="wrap">
    %s
    <div class="faq" style="margin-top:clamp(56px,7vw,96px);">
      <div><h3>Câu hỏi thường gặp</h3><p class="muted" style="font-size:14px;">Chưa chắc nên vào hệ nào? <a class="lnk" href="lo-trinh.html#dangky">Để lại thông tin</a>, tôi gọi tư vấn trước khi bạn đóng bất kỳ khoản nào.</p></div>
      <div>%s</div>
    </div>
    <div class="lm" id="camnang">
      <div>
        <h3>Cẩm nang Blender 3D, miễn phí</h3>
        <p>Hơn 100 trang tiếng Việt, bảy kỹ năng theo đúng thứ tự nên học. Điền tên, email và số điện thoại để nhận link.</p>
      </div>
      <a class="lnk" href="cam-nang.html">Nhận cẩm nang →</a>
    </div>
    <p style="margin:22px 0 0;font-size:14px;color:var(--muted);">Học xong làm nghề gì? Xem <a class="lnk" href="nghe-nghiep.html">Cơ hội nghề nghiệp</a>.</p>
    <p style="margin:10px 0 0;font-size:14px;color:var(--muted);">Trước khi đóng học phí, đọc <a class="lnk" href="dieu-khoan.html">điều khoản học phí, bảo lưu và bảo hành</a>: bảo hành kiến thức trọn đời và takecare trọn đời, quy định bảo lưu, và mốc xoá ưu đãi khi ngừng đóng phí.</p>
    <p style="margin:10px 0 0;font-size:14px;color:var(--muted);">Đang so nhiều nơi? Bắt đầu từ trang tổng hợp <a class="lnk" href="blog-chon-khoa-hoc-3d-blender.html">chọn khoá học 3D Blender</a>, trong đó có bốn trục so sánh và bản đồ tám bài. Sau đó đọc <a class="lnk" href="blog-khoa-hoc-3d-blender.html">khoá học 3D Blender</a> gồm những gì, rồi đọc sâu về <a class="lnk" href="blog-khoa-hoc-blender-3d-o-viet-nam.html">khoá học Blender 3D ở Việt Nam</a>, <a class="lnk" href="blog-khoa-hoc-blender-3d-cho-nguoi-moi.html">khoá học Blender 3D cho người mới</a> <a class="lnk" href="blog-khoa-hoc-render.html">khoá học render</a> và <a class="lnk" href="blog-hoc-blender-kem-1-1.html">học kèm 1 kèm 1 Blender</a>. Ở Sài Gòn thì so thêm giữa lớp trực tiếp và lớp từ xa trong bài <a class="lnk" href="blog-khoa-hoc-3d-tai-tphcm.html">khoá học 3D tại TPHCM</a>, hoặc xem cách theo một <a class="lnk" href="blog-khoa-hoc-3d-online.html">khoá học 3D online</a> tới cùng. Nhắm hẳn mảng xe thì đọc <a class="lnk" href="blog-khoa-hoc-3d-automotive.html">khoá học 3D automotive</a>, trong đó có bảng hai chặng và phép thử một tuần trước khi đăng ký. Đang đi làm toàn thời gian thì đọc <a class="lnk" href="blog-khoa-hoc-3d-blender-cho-nguoi-di-lam.html">khoá học 3D Blender cho người đi làm</a>, trong đó có bảng quy đổi số giờ mỗi tuần ra tiến độ và danh sách chín câu nên hỏi trước khi đóng tiền. Trước khi chuyển khoản ở bất cứ đâu, xem cách tính trong bài <a class="lnk" href="blog-hoc-phi-khoa-hoc-blender.html">học phí khoá học Blender</a>. Còn đang cân nhắc có nên trả tiền học hay không, đọc <a class="lnk" href="blog-tu-hoc-blender-hay-hoc-kem.html">tự học Blender hay học kèm</a>. Đã chốt là cần người kèm thì bắt đầu ở trang tổng hợp <a class="lnk" href="blog-hoc-kem-3d-blender.html">học kèm 3D Blender</a>, trong đó có năm tiêu chí chọn người kèm và bản đồ sáu bài, rồi đọc <a class="lnk" href="blog-hoc-kem-3d.html">học kèm 3D</a> để so năm hình thức kèm, có bảng so sánh và danh sách kiểm tra trước khi đóng tiền buổi đầu. Muốn biết mình mất bao lâu mới ra nghề, bài <a class="lnk" href="blog-hoc-blender-3d-bao-lau.html">học Blender 3D bao lâu</a> chia mốc thời gian theo số giờ học mỗi tuần. Ai học xong muốn tự nhận job thay vì xin vào studio thì xem tiếp bài <a class="lnk" href="blog-hoc-blender-de-lam-freelancer.html">học Blender để làm freelancer</a>, trong đó có danh sách thứ cần chuẩn bị trước khi báo giá buổi đầu.</p>
  </div>
</section>""" % (course_picker(), fq)


def contact():
    return """
<section id="lienhe" class="last">
  <div class="wrap">
    %s
    <div class="ct">
      <div>
        <p class="ct-k">Doanh nghiệp</p>
        <h3>Gửi brief</h3>
        <p>Mô tả sản phẩm, nơi hình sẽ được dùng và thời hạn. Có file CAD hoặc ảnh mẫu thì gửi kèm.</p>
        <div class="ct-l">
          <a class="lnk" href="mailto:anhminhlexuan@gmail.com">anhminhlexuan@gmail.com</a>
          <a class="lnk" href="tel:0942890363">0942 890 363</a>
        </div>
      </div>
      <div>
        <p class="ct-k">Học viên</p>
        <h3>Tư vấn chọn hệ</h3>
        <p>Nói cho chúng tôi biết bạn đang ở đâu, chúng tôi nói thẳng nên bắt đầu từ đâu, kể cả khi câu trả lời là chưa cần học vội.</p>
        <div class="ct-l">
          <a class="lnk" href="lo-trinh.html#dangky">Đăng ký tư vấn →</a>
          <a class="lnk" href="tel:0942890363">0942 890 363</a>
        </div>
      </div>
    </div>
    <div class="soc">
      <a href="https://www.facebook.com/lxamstudio/" target="_blank" rel="noopener">Facebook ↗</a>
      <a href="https://www.instagram.com/lxamstudio/" target="_blank" rel="noopener">Instagram ↗</a>
      <a href="https://www.youtube.com/@LXAMStudios" target="_blank" rel="noopener">YouTube ↗</a>
    </div>
  </div>
</section>""" % section_head("06", "Liên hệ", "Bắt đầu một dự án")


# ------------------------------------------------------------------ BAN TOI GIAN
def about_line():
    return """
<section id="ve-chung-toi" class="abl">
  <div class="wrap">
    <a class="abl-a" href="ve-chung-toi.html">
      <span class="abl-k">About Us</span>
      <span class="abl-t">Chuyện của người đứng sau LXAM</span>
      <i>→</i>
    </a>
  </div>
</section>"""


def about_min():
    return """
<section id="ve-chung-toi" class="mn">
  <div class="wrap">
    <p class="mn-k"><b>01</b> / Về chúng tôi</p>
    <h2 class="mn-big">Đưa Việt Nam lên bản đồ <em>3D motion art</em> thế giới.</h2>
    <a class="mn-more" href="ve-chung-toi.html">Câu chuyện của chúng tôi <i>→</i></a>
  </div>
</section>"""


def services_min():
    imgs = ["svc-mercedes-g63.webp", "svc-chivas18-chai.webp", "svc-chivas18-trien-lam.webp", "svc-jhm.webp"]
    tiles = "".join(
        '<a class="sg-c" href="dich-vu.html#dv-%d"><img class="sg-i" src="assets/%s" alt="Hình 3D dự án LXAM Studio minh hoạ dịch vụ %s" width="900" height="1125" '
        'loading="lazy" decoding="async"><span class="sg-n">%d</span><span class="sg-t">%s</span></a>'
        % (i + 1, imgs[i], esc(t), i + 1, t) for i, (t, d) in enumerate(SERVICES))
    return """
<section id="dich-vu" class="mn">
  <div class="wrap">
    <div class="mn-row">
      <div>
        <p class="mn-k"><b>02</b> / Dịch vụ</p>
        <h2 class="mn-h">Studio nhận làm</h2>
      </div>
      <a class="mn-more" href="dich-vu.html">Chi tiết và quy trình <i>→</i></a>
    </div>
    <div class="sg">%s</div>
  </div>
</section>""" % tiles


def showreel_min():
    return """
<style>
  /* Showreel tu chay: tat tieng, lap lai, chi tai khi cuon toi gan.
     Chu tieng Anh dung BrownSport, chu tieng Viet dung Be Vietnam Pro. */
  .sr{padding:clamp(90px,12vw,170px) 0 0;}
  .sr-top{display:flex;justify-content:space-between;align-items:flex-end;gap:24px;margin:0 0 clamp(18px,2.4vw,28px);}
  .sr-h{font-family:'BrownSport',sans-serif;font-style:italic;font-weight:400;text-transform:uppercase;
        font-size:clamp(34px,5.2vw,74px);line-height:.98;letter-spacing:-.005em;color:#fff;margin:0;}
  .sr-h span{display:block;}
  .sr-h mark{background:var(--ac);color:#000;padding:0 .12em;margin-left:-.02em;
             -webkit-box-decoration-break:clone;box-decoration-break:clone;}
  .sr-tb{flex:0 0 auto;text-align:right;}
  .sr-sq{display:flex;justify-content:flex-end;gap:4px;margin:0 0 14px;}
  .sr-sq i{width:30px;height:54px;border-radius:4px;background:var(--ac);opacity:.22;}
  .sr-sq i:nth-child(2){opacity:.45;}
  .sr-sq b{min-width:56px;height:54px;padding:0 10px;border-radius:6px;background:var(--ac);color:#000;
           display:flex;align-items:center;justify-content:center;
           font-family:'BrownSport',sans-serif;font-style:italic;font-weight:400;font-size:22px;}
  .sr-tb p{font-family:'BrownSport',sans-serif;font-size:13px;letter-spacing:1.6px;text-transform:uppercase;
           line-height:1.5;color:var(--ink);margin:0;}

  .sr-box{position:relative;border-radius:22px;overflow:hidden;background:#0a0a0a;aspect-ratio:1280/540;
          isolation:isolate;transform:translateZ(0);-webkit-mask-image:-webkit-radial-gradient(white,black);}
  /* Safari iPhone de lo 1px mep video trong khung bo goc: phong nhe de mep nam ngoai khung */
  .sr-box video,.sr-box img{position:absolute;inset:-2px;width:calc(100% + 4px);height:calc(100% + 4px);max-width:none;
          object-fit:cover;display:block;transform:scale(1.02);transform-origin:50% 50%;}
  .sr-box video{opacity:0;transition:opacity .8s ease;}
  .sr-box.on video{opacity:1;}
  /* Khoet goc duoi phai cho nut mui ten, giong khung mau */
  .sr-go{position:absolute;right:0;bottom:0;z-index:2;width:clamp(78px,9vw,122px);height:clamp(78px,9vw,122px);
         padding:14px 0 0 14px;background:var(--bg);border-top-left-radius:26px;box-sizing:content-box;}
  .sr-go::before,.sr-go::after{content:"";position:absolute;width:22px;height:22px;
         background:radial-gradient(circle at 0 0,transparent 21.5px,var(--bg) 22px);}
  .sr-go::before{right:0;top:-22px;}
  .sr-go::after{left:-22px;bottom:0;}
  .sr-go a{display:flex;align-items:center;justify-content:center;width:100%;height:100%;border-radius:20px;
           background:var(--ac);color:#000;transition:transform .35s cubic-bezier(.2,.7,.2,1),background .3s;}
  .sr-go a:hover{transform:translateY(3px);background:#ff9447;}
  .sr-go svg{width:38%;height:38%;}

  .sr-ft{display:grid;grid-template-columns:1fr 1fr 2fr;gap:clamp(20px,4vw,60px);align-items:end;
         padding:clamp(34px,4.6vw,64px) 0 0;}
  .sr-n{font-family:'BrownSport',sans-serif;font-style:italic;font-weight:400;font-size:clamp(34px,3.6vw,52px);
        line-height:1;color:#fff;margin:0 0 8px;}
  .sr-l{font-family:'Google Sans','Be Vietnam Pro',system-ui,sans-serif;font-size:14px;color:var(--muted);margin:0;}
  .sr-p{font-family:'Google Sans','Be Vietnam Pro',system-ui,sans-serif;font-size:clamp(18px,1.9vw,26px);line-height:1.45;font-weight:300;letter-spacing:-.005em;
        color:var(--ink);margin:0;}
  .sr-p b{color:var(--ac);font-weight:600;}

  @media (max-width:860px){
    .sr-top{flex-direction:column;align-items:flex-start;}
    .sr-tb{display:flex;align-items:center;gap:14px;text-align:left;}
    .sr-sq{margin:0;}
    .sr-box{aspect-ratio:4/5;border-radius:16px;}
    .sr-ft{grid-template-columns:1fr 1fr;}
    .sr-p{grid-column:1 / -1;}
  }
  @media (prefers-reduced-motion:reduce){ .sr-box video{display:none;} }
</style>
<section id="showreel" class="sr">
  <div class="wrap">
    <p class="mn-k"><b>03</b> / Showreel</p>
    <div class="sr-top">
      <h2 class="sr-h"><span>Putting Vietnam on</span><span>the <mark>3D motion</mark> map</span></h2>
      <div class="sr-tb">
        <div class="sr-sq" aria-hidden="true"><i></i><i></i><b>10+</b></div>
        <p>Trusted by<br>10+ brands</p>
      </div>
    </div>
    <div class="sr-box" id="srBox">
      <img src="assets/reel-poster.webp" alt="" aria-hidden="true" width="1280" height="541" loading="lazy" decoding="async">
      <video id="srV" muted loop playsinline preload="none" aria-label="Showreel LXAM Studio"
             data-src="assets/reel.mp4" poster="assets/reel-poster.webp"></video>
      <div class="sr-go"><a href="#tuyen-ngon" aria-label="Cuộn xuống">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 4v16M5 13l7 7 7-7"/></svg>
      </a></div>
    </div>
    <div class="sr-ft">
      <div><p class="sr-n">10+</p><p class="sr-l">Năm làm 3D &amp; multimedia</p></div>
      <div><p class="sr-n">14</p><p class="sr-l">Dự án thương mại tiêu biểu</p></div>
      <p class="sr-p">THE PURSUIT OF EXCELLENCE <b>HAS NO FINISH LINE.</b><br><span style="display:inline-block;margin-top:14px;font-size:.55em;letter-spacing:.2em;opacity:.6">LXAM STUDIO · BRAND PHILOSOPHY</span></p>
    </div>
  </div>
</section>
<script>
(function(){
  var box=document.getElementById('srBox'), v=document.getElementById('srV');
  if(!box||!v) return;
  if(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  v.muted=true; v.defaultMuted=true;
  v.addEventListener('playing',function(){ box.classList.add('on'); });
  function go(){ if(!v.src){ v.src=v.dataset.src; } var p=v.play(); if(p&&p.catch) p.catch(function(){}); }
  if(!('IntersectionObserver' in window)){ go(); return; }
  new IntersectionObserver(function(es){
    es.forEach(function(e){ if(e.isIntersecting) go(); else if(v.src) v.pause(); });
  },{rootMargin:'300px 0px'}).observe(box);
})();
</script>"""



def course_picker():
    """Khoi chon khoa 2 buoc, dung trong trang khoa-hoc.html."""
    return """

<style>
  @font-face{font-family:'BrownSport';src:url("assets/brown-italic.woff2") format('woff2');font-style:italic;font-weight:400;font-display:swap;}
  @font-face{font-family:'BrownSport';src:url("assets/brown.woff2") format('woff2');font-style:normal;font-weight:400;font-display:swap;}
  /* Khu chot sale khoa hoc: 2 buoc, chon dich den roi chon cach hoc. */
  .ak-sub{margin:22px 0 0;font-size:clamp(15px,1.3vw,17px);line-height:1.55;font-weight:500;color:#140c06;max-width:42ch;}
  .ak-ds{display:grid;grid-template-columns:1fr 1fr;gap:clamp(12px,1.6vw,20px);margin:clamp(12px,1.6vw,20px) 0 0;}
  .ak-c{position:relative;display:flex;flex-direction:column;overflow:hidden;border-radius:6px;
        background:#0d0d0d;border:1px solid var(--line);color:var(--ink);text-decoration:none;
        transition:border-color .3s,background .3s,box-shadow .4s;}
  .ak-c:hover{border-color:var(--ac);background:#111;box-shadow:0 18px 40px -20px rgba(255,122,26,.35);}
  .ak-cv{position:relative;aspect-ratio:16/10;overflow:hidden;background:#000;}
  .ak-cv img{width:100%;height:100%;object-fit:cover;display:block;transition:transform 1.2s cubic-bezier(.2,.7,.2,1);}
  .ak-c:hover .ak-cv img{transform:scale(1.04);}
  .ak-cv::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(13,13,13,0) 55%,#0d0d0d 100%);}
  .ak-c:hover .ak-cv::after{background:linear-gradient(180deg,rgba(17,17,17,0) 55%,#111 100%);}
  .ak-cv .ak-no{position:absolute;z-index:1;left:clamp(24px,3vw,40px);bottom:6px;text-shadow:0 2px 18px rgba(0,0,0,.6);}
  .ak-bd{display:flex;flex-direction:column;gap:18px;flex:1;padding:clamp(18px,2vw,26px) clamp(24px,3vw,40px) clamp(24px,3vw,40px);}
  .ak-top{display:flex;justify-content:space-between;align-items:baseline;gap:12px;}
  .ak-no{font-family:'BrownSport',sans-serif;font-style:italic;font-size:clamp(34px,3.4vw,48px);line-height:1;color:var(--ac);}
  .ak-tm{white-space:nowrap;font-size:12px;letter-spacing:2px;text-transform:uppercase;color:var(--muted);}
  .ak-nm{font-family:'Unbounded',sans-serif;font-weight:600;font-size:clamp(22px,2.2vw,30px);line-height:1.15;margin:0;letter-spacing:-.01em;}
  .ak-ds .ak-q{font-size:clamp(15px,1.3vw,17px);line-height:1.55;color:#d9cfc5;margin:0;}
  .ak-ul{list-style:none;margin:0;padding:0;display:grid;gap:9px;font-size:14.5px;color:var(--muted);}
  .ak-ul li{display:flex;gap:10px;line-height:1.45;}
  .ak-ul li::before{content:"";flex:0 0 6px;height:6px;margin-top:.55em;border-radius:50%;background:var(--ac);}
  .ak-ft{margin-top:auto;padding-top:18px;border-top:1px solid var(--line);display:flex;justify-content:space-between;align-items:center;gap:12px;}
  .ak-pr{font-size:14px;color:var(--muted);}
  .ak-pr b{font-family:'Unbounded',sans-serif;font-weight:600;font-size:20px;color:#fff;margin-left:4px;}
  .ak-go{font-size:14px;font-weight:600;color:var(--ac);white-space:nowrap;}
  .ak-c:hover .ak-go i{transform:translateX(4px);}
  .ak-go i{display:inline-block;font-style:normal;transition:transform .3s;}

  .ak-st{display:flex;align-items:center;gap:14px;margin:clamp(40px,5vw,64px) 0 0;}
  .ak-st span{font-family:'BrownSport',sans-serif;font-size:12px;letter-spacing:2px;text-transform:uppercase;color:var(--ac);}
  .ak-st h3{font-family:'Unbounded',sans-serif;font-weight:500;font-size:clamp(17px,1.6vw,21px);margin:0;color:#fff;}
  .ak-ws{display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(12px,1.6vw,20px);margin:clamp(16px,2vw,24px) 0 0;}
  .ak-w{position:relative;padding:22px 22px 24px;border-radius:6px;border:1px solid var(--line);background:#0a0a0a;}
  .ak-w.hot{border-color:rgba(255,122,26,.55);background:linear-gradient(180deg,rgba(255,122,26,.10),rgba(255,122,26,0) 70%),#0a0a0a;}
  .ak-tag{position:absolute;top:-11px;left:18px;padding:3px 10px;border-radius:999px;background:var(--ac);color:#000;
          font-size:11px;font-weight:700;letter-spacing:.3px;}
  .ak-w h4{font-family:'Unbounded',sans-serif;font-weight:600;font-size:17px;margin:0 0 8px;color:#fff;}
  .ak-w p{font-size:14px;line-height:1.55;color:var(--muted);margin:0;}

  .ak-cta{display:flex;justify-content:space-between;align-items:center;gap:24px;flex-wrap:wrap;
          margin:clamp(28px,3.6vw,44px) 0 0;padding:clamp(22px,2.6vw,32px) clamp(22px,3vw,40px);border-radius:6px;background:#111;}
  .ak-tr{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:10px 26px;font-size:14px;color:#d9cfc5;}
  .ak-tr li::before{content:"✓";color:var(--ac);font-weight:700;margin-right:8px;}
  .ak-bt{display:flex;align-items:center;gap:18px;flex-wrap:wrap;}
  .ak-b{display:inline-flex;align-items:center;gap:12px;padding:17px 28px;border-radius:999px;background:var(--ac);color:#000;
        text-decoration:none;font-weight:700;font-size:15px;transition:transform .25s,background .25s;}
  .ak-b:hover{transform:translateY(-2px);background:#ff9447;}
  .ak-b i{font-style:normal;}
  .ak-l{color:#fff;font-size:14px;font-weight:500;text-decoration:none;border-bottom:1px solid rgba(255,255,255,.45);padding-bottom:3px;}
  .ak-l:hover{border-color:var(--ac);color:var(--ac);}

  /* ---- The hoi vien: the phu kin gradient kim loai, moi bac mot mau ---- */
  .mb-sub{margin:10px 0 0;max-width:66ch;font-size:14.5px;line-height:1.6;color:var(--muted);}
  .mb-g{display:grid;grid-template-columns:repeat(4,1fr);gap:clamp(14px,1.6vw,22px);
        margin:clamp(26px,3vw,40px) 0 0;align-items:stretch;}
  .mb-c{position:relative;display:flex;flex-direction:column;gap:13px;overflow:hidden;
        padding:clamp(22px,2vw,28px) clamp(18px,1.7vw,24px) clamp(20px,1.8vw,24px);
        border-radius:16px;background:var(--mbg);color:#2a1a08;
        box-shadow:0 22px 44px -26px rgba(0,0,0,.85);
        transition:transform .35s cubic-bezier(.2,.7,.2,1),box-shadow .35s;}
  .mb-c::after{content:"";position:absolute;inset:0;pointer-events:none;
        background:linear-gradient(118deg,rgba(255,255,255,0) 38%,rgba(255,255,255,.4) 48%,rgba(255,255,255,0) 58%);}
  .mb-c>*:not(.mb-art):not(.mb-rib){position:relative;z-index:2;}
  .mb-c:hover{transform:translateY(-6px);box-shadow:0 30px 56px -24px rgba(0,0,0,.9);}
  .mb-c.hot{transform:translateY(-14px);}
  .mb-c.hot:hover{transform:translateY(-20px);}

  .mb-rib{position:absolute;top:0;left:0;z-index:4;width:210px;padding:6px 0;text-align:center;
        transform:translate(-62px,32px) rotate(-45deg);background:#141414;color:#fff;
        font-size:10px;font-weight:700;letter-spacing:.09em;text-transform:uppercase;
        box-shadow:0 4px 14px rgba(0,0,0,.45);}

  .mb-n{font-family:'Unbounded',sans-serif;font-weight:700;font-size:clamp(17px,1.6vw,21px);
        letter-spacing:.11em;margin:0;text-align:center;color:#1d1204;
        text-shadow:0 1px 0 rgba(255,255,255,.5);}
  .mb-tm{display:block;text-align:center;margin:5px 0 0;font-size:11px;letter-spacing:1.9px;
        text-transform:uppercase;color:rgba(42,26,8,.64);}
  .mb-hr{height:1px;margin:3px 0 1px;background:linear-gradient(90deg,transparent,rgba(42,26,8,.32),transparent);}

  .mb-u{list-style:none;margin:0;padding:0;display:grid;gap:10px;font-size:13.5px;line-height:1.5;
        color:rgba(42,26,8,.92);}
  .mb-u li{display:flex;gap:9px;}
  .mb-u li::before{content:"✓";font-weight:700;color:#1d1204;flex:0 0 auto;}
  .mb-u li.mb-key{font-weight:700;color:#140c02;}

  .mb-ft{margin-top:auto;padding-top:16px;display:flex;flex-direction:column;gap:9px;align-items:center;}
  .mb-p{font-family:'Unbounded',sans-serif;font-weight:700;font-size:clamp(30px,3vw,38px);line-height:1;
        color:#16100a;text-shadow:0 1px 0 rgba(255,255,255,.45);}
  .mb-pm{font-size:12.5px;color:rgba(42,26,8,.72);}
  .mb-sv{padding:3px 11px;border-radius:999px;font-size:11px;font-weight:700;
        background:rgba(26,16,6,.14);color:#1d1204;border:1px solid rgba(26,16,6,.24);}
  .mb-b{display:block;width:100%;margin-top:4px;padding:13px 18px;border-radius:999px;text-align:center;
        background:#17100a;color:#f6e9d8;text-decoration:none;font-weight:700;font-size:13.5px;
        transition:background .25s,transform .25s;}
  .mb-b:hover{background:#000;transform:translateY(-2px);}

  .mb-art{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:0;
        opacity:var(--arto,.3);mix-blend-mode:var(--artbl,normal);
        filter:grayscale(.45) contrast(1.04);pointer-events:none;
        -webkit-mask-image:linear-gradient(180deg,transparent 0%,rgba(0,0,0,.22) 26%,rgba(0,0,0,.6) 56%,#000 100%);
        mask-image:linear-gradient(180deg,transparent 0%,rgba(0,0,0,.22) 26%,rgba(0,0,0,.6) 56%,#000 100%);}

  /* The nen toi: Diamond */
  .mb-c.mb-dark{color:#eceaf8;}
  .mb-c.mb-dark .mb-n{color:#f3f0ff;text-shadow:0 1px 10px rgba(0,0,0,.5);}
  .mb-c.mb-dark .mb-tm{color:rgba(236,234,248,.66);}
  .mb-c.mb-dark .mb-hr{background:linear-gradient(90deg,transparent,rgba(190,180,255,.45),transparent);}
  .mb-c.mb-dark .mb-u{color:rgba(236,234,248,.9);}
  .mb-c.mb-dark .mb-u li::before{color:#a9c4ff;}
  .mb-c.mb-dark .mb-u li.mb-key{color:#fff;}
  .mb-c.mb-dark .mb-p{color:#fff;text-shadow:0 2px 14px rgba(0,0,0,.45);}
  .mb-c.mb-dark .mb-pm{color:rgba(236,234,248,.72);}
  .mb-c.mb-dark .mb-sv{background:rgba(255,255,255,.14);color:#e9e5ff;border-color:rgba(255,255,255,.26);}
  .mb-c.mb-dark .mb-b{background:#f1eeff;color:#201a3a;}
  .mb-c.mb-dark .mb-b:hover{background:#fff;}

  .mb-bronze{--arto:.15;--mbg:linear-gradient(152deg,#f7e5d0 0%,#dfae7e 34%,#f2d9bd 52%,#c88d55 100%);}
  .mb-silver{--arto:.18;--mbg:linear-gradient(152deg,#fbfcfd 0%,#c3c9d1 34%,#eef0f3 52%,#9ba3ad 100%);}
  .mb-gold{--arto:.2;--mbg:linear-gradient(152deg,#fdf1cb 0%,#e6c468 34%,#fbeec4 52%,#c49a36 100%);}
  .mb-diamond{--arto:.26;--artbl:normal;color:#231e3f;
        --mbg:linear-gradient(152deg,rgba(250,249,255,.6) 0%,rgba(203,207,243,.46) 34%,
              rgba(243,242,255,.56) 54%,rgba(164,171,228,.54) 100%),
             url("assets/tex-diamond.webp") center/cover;}
  .mb-diamond .mb-n{color:#241a4d;text-shadow:0 1px 0 rgba(255,255,255,.65);}
  .mb-diamond .mb-tm{color:rgba(35,30,63,.62);}
  .mb-diamond .mb-hr{background:linear-gradient(90deg,transparent,rgba(60,52,120,.34),transparent);}
  .mb-diamond .mb-u{color:rgba(35,30,63,.92);}
  .mb-diamond .mb-u li::before{color:#3b3184;}
  .mb-diamond .mb-u li.mb-key{color:#191338;}
  .mb-diamond .mb-p{color:#161038;text-shadow:0 1px 0 rgba(255,255,255,.6);}
  .mb-diamond .mb-pm{color:rgba(35,30,63,.72);}
  .mb-diamond .mb-sv{background:rgba(40,32,100,.13);color:#241a4d;border-color:rgba(40,32,100,.24);}
  .mb-diamond .mb-b{background:#1b1640;color:#efecff;}
  .mb-diamond .mb-b:hover{background:#0f0c2b;}

  .mb-silver .mb-art{object-position:52% 46%;}
  .mb-bronze .mb-art{object-position:50% 58%;}
  .mb-gold .mb-art{object-position:62% 45%;}
  .mb-diamond .mb-art{object-position:50% 62%;}

  .mb-cen{position:relative;overflow:hidden;margin:clamp(22px,2.4vw,32px) 0 0;border-radius:16px;
        padding:clamp(30px,3.2vw,44px) clamp(28px,3.2vw,46px);
        border:1.5px solid transparent;
        background:linear-gradient(#000,#000) padding-box,
                   linear-gradient(135deg,#7a5c25 0%,#d8b56a 22%,#fdf0c6 42%,#c99f45 58%,#8a6a2c 78%,#e3c27d 100%) border-box;
        box-shadow:0 30px 60px -28px rgba(0,0,0,1),0 0 0 1px rgba(0,0,0,.6) inset;
        display:grid;grid-template-columns:1.08fr .92fr;gap:clamp(20px,2.6vw,42px);align-items:center;}
  .mb-cen::before{content:"";position:absolute;inset:9px;border-radius:9px;pointer-events:none;z-index:1;
        border:1px solid rgba(216,181,106,.26);}
  .mb-cen::after{content:"";position:absolute;inset:0;pointer-events:none;z-index:1;
        background:linear-gradient(118deg,rgba(255,236,196,0) 41%,rgba(255,236,196,.055) 50%,rgba(255,236,196,0) 59%);}
  .mb-cen .mb-art{--arto:.3;--artbl:normal;object-position:58% 50%;object-position:30% 50%;
        -webkit-mask-image:linear-gradient(100deg,#000 0%,rgba(0,0,0,.6) 32%,rgba(0,0,0,.18) 56%,transparent 76%);
        mask-image:linear-gradient(100deg,#000 0%,rgba(0,0,0,.6) 32%,rgba(0,0,0,.18) 56%,transparent 76%);}
  .mb-cen>*:not(.mb-art){position:relative;z-index:2;}
  .mb-cl{font-size:11px;letter-spacing:2.4px;text-transform:uppercase;color:#d8b56a;margin:0 0 10px;}
  .mb-cn{font-family:'Unbounded',sans-serif;font-weight:700;font-size:clamp(22px,2.4vw,32px);
        letter-spacing:.12em;margin:0 0 12px;
        background:linear-gradient(100deg,#8a6a2c 0%,#d8b56a 34%,#fff6dc 50%,#d8b56a 66%,#8a6a2c 100%);
        -webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;color:#d8b56a;}
  .mb-cu{list-style:none;margin:0;padding:0;display:grid;gap:11px;font-size:14px;line-height:1.55;color:#ded7cb;}
  .mb-cu li{display:flex;gap:10px;}
  .mb-cu li::before{content:"✓";color:#d8b56a;font-weight:700;flex:0 0 auto;}
  .mb-cr{display:flex;flex-direction:column;gap:14px;align-items:flex-start;}
  .mb-cp{display:flex;align-items:baseline;gap:10px;flex-wrap:wrap;}
  .mb-cp b{font-family:'Unbounded',sans-serif;font-weight:700;font-size:clamp(36px,3.8vw,50px);line-height:1;color:#fff;}
  .mb-cp span{font-size:13.5px;color:var(--muted);}
  .mb-note{font-size:13px;line-height:1.6;color:var(--muted);margin:0;}
  .mb-note b{color:#f0dcae;font-weight:600;}
  .mb-cbt{display:inline-flex;align-items:center;gap:12px;padding:16px 30px;border-radius:999px;
        background:linear-gradient(135deg,#8a6a2c,#e3c27d 28%,#fff6dc 50%,#d8b56a 72%,#8a6a2c);
        color:#140f04;text-decoration:none;font-weight:800;font-size:15px;letter-spacing:.01em;
        box-shadow:0 12px 30px -14px rgba(216,181,106,.6);transition:transform .25s,filter .25s;}
  .mb-cbt:hover{transform:translateY(-2px);filter:brightness(1.08);}
  .mb-cbt i{font-style:normal;}

  .mb-all{margin:clamp(18px,2vw,26px) 0 0;padding:16px 20px;border-radius:8px;border:1px dashed var(--line);
        display:flex;flex-wrap:wrap;gap:9px 24px;font-size:13.5px;color:#d9cfc5;list-style:none;}
  .mb-all li::before{content:"✓";color:var(--ac);font-weight:700;margin-right:7px;}
  .mb-all .mb-h{width:100%;margin-bottom:2px;color:var(--muted);font-size:11px;letter-spacing:1.9px;text-transform:uppercase;}
  .mb-all .mb-h2{width:100%;margin-top:6px;padding-top:10px;border-top:1px solid var(--line);
        color:var(--muted);font-size:12.5px;line-height:1.5;}
  .mb-all .mb-h2::before{content:none;}
  .mb-all .mb-h::before{content:none;}

  @media (max-width:1080px){
    .mb-g{grid-template-columns:repeat(2,1fr);}
    .mb-c.hot{transform:none;}
    .mb-c.hot:hover{transform:translateY(-6px);}
  }
  @media (max-width:620px){
    .mb-g{grid-template-columns:1fr;gap:18px;}
    .mb-cen{grid-template-columns:1fr;}
  }

  @media (max-width:860px){
    .ak-ds,.ak-ws{grid-template-columns:1fr;}
    .ak-top{flex-direction:column-reverse;align-items:flex-start;gap:6px;}
    .ak-ws{gap:20px;}
    .ak-cta{flex-direction:column;align-items:stretch;}
    .ak-bt{flex-direction:column;align-items:stretch;text-align:center;}
    .ak-b{justify-content:center;}
    .ak-l{align-self:center;}
  }
</style>
    <div class="ak-st"><span>Step 01</span><h3>Bạn muốn làm được gì?</h3></div>
    <div class="ak-ds" id="lotrinh">
      <a class="ak-c" href="lo-trinh-3d-automotive.html">
        <div class="ak-cv"><img src="assets/cover-automotive.webp" alt="Mercedes G63 dựng 3D trong TVC của LXAM Studio" width="960" height="600" loading="lazy" decoding="async"><span class="ak-no">01</span></div>
        <div class="ak-bd">
        <div class="ak-top"><h3 class="ak-nm">3D Automotive</h3><span class="ak-tm">6 đến 9 tháng</span></div>
        <p class="ak-q">Tự tay dựng và render một TVC ô tô hoàn chỉnh.</p>
        <ul class="ak-ul">
          <li>Modeling, lighting, rendering, animation</li>
          <li>Dựng xe Lamborghini Veneno từ đầu</li>
          <li>Hợp người muốn nhận job 3D</li>
        </ul>
        <div class="ak-ft"><span class="ak-pr">Từ<b>5tr</b></span><span class="ak-go">Xem lộ trình <i>→</i></span></div>
        </div>
      </a>
      <a class="ak-c" href="lo-trinh-3d-ai.html">
        <div class="ak-cv"><img src="assets/cover-ai.webp" alt="Chân dung robot mặt người, hình minh hoạ hệ 3D × A.I" width="960" height="600" loading="lazy" decoding="async"><span class="ak-no">02</span></div>
        <div class="ak-bd">
        <div class="ak-top"><h3 class="ak-nm">3D × A.I</h3><span class="ak-tm">4 tháng</span></div>
        <p class="ak-q">Vững 3D trước, rồi để AI nhân sản lượng hình lên nhiều lần.</p>
        <ul class="ak-ul">
          <li>3 tháng 3D nền tảng, 1 tháng AI</li>
          <li>Nano Banana Pro, Seedance, Kling</li>
          <li>Hợp marketing, thương mại điện tử, content</li>
        </ul>
        <div class="ak-ft"><span class="ak-pr">Từ<b>5tr</b></span><span class="ak-go">Xem lộ trình <i>→</i></span></div>
        </div>
      </a>
    </div>

    <div class="ak-st"><span>Step 02</span><h3>Chọn thẻ hội viên</h3></div>
    <p class="mb-sub">Thẻ nào cũng là kèm riêng 1 kèm 1, sửa trực tiếp trên file của bạn. Bronze và Silver đi một hệ bạn chọn. Từ Gold trở lên, bạn học tuỳ ý các hệ đào tạo trong hệ sinh thái LXAM Studio, khác nhau ở thời lượng được kèm. Thẻ càng dài càng rẻ tính theo tháng.</p>

    <div class="mb-g">

      <div class="mb-c mb-bronze">
        <img class="mb-art" src="assets/art-bronze.webp" alt="" aria-hidden="true" loading="lazy" decoding="async" width="620" height="388">
        <div>
          <p class="mb-n">BRONZE</p>
          <span class="mb-tm">1 tháng</span>
        </div>
        <div class="mb-hr"></div>
        <ul class="mb-u">
          <li class="mb-key">Mở tài nguyên của phần đang học</li>
          <li>Kèm 1:1 đều trong một tháng</li>
          <li>Đi hết phần làm quen Blender và modeling cơ bản</li>
          <li>Lên bậc cao hơn được trừ nguyên phần đã đóng</li>
        </ul>
        <div class="mb-ft">
          <span class="mb-sv">Giá gốc</span>
          <span class="mb-p">5tr</span>
          <span class="mb-pm">5tr mỗi tháng</span>
          <a class="mb-b" href="lo-trinh.html?the=bronze#dangky">Giữ chỗ Bronze</a>
        </div>
      </div>

      <div class="mb-c mb-silver">
        <img class="mb-art" src="assets/art-silver.webp" alt="" aria-hidden="true" loading="lazy" decoding="async" width="620" height="388">
        <div>
          <p class="mb-n">SILVER</p>
          <span class="mb-tm">2 tháng</span>
        </div>
        <div class="mb-hr"></div>
        <ul class="mb-u">
          <li class="mb-key">Mở trọn bài giảng và file gốc của hệ bạn chọn</li>
          <li>Có Bronze, cộng toàn bộ bài giảng đã ghi</li>
          <li>Dựng xong một sản phẩm đúng form</li>
          <li>Đủ cho món đầu tiên bỏ vào portfolio</li>
        </ul>
        <div class="mb-ft">
          <span class="mb-sv">Rẻ hơn 10%</span>
          <span class="mb-p">9tr</span>
          <span class="mb-pm">4,5tr mỗi tháng</span>
          <a class="mb-b" href="lo-trinh.html?the=silver#dangky">Giữ chỗ Silver</a>
        </div>
      </div>

      <div class="mb-c mb-gold hot">
        <span class="mb-rib">Phổ biến nhất</span>
        <img class="mb-art" src="assets/art-gold.webp" alt="" aria-hidden="true" loading="lazy" decoding="async" width="620" height="388">
        <div>
          <p class="mb-n">GOLD</p>
          <span class="mb-tm">4 tháng</span>
        </div>
        <div class="mb-hr"></div>
        <ul class="mb-u">
          <li class="mb-key">Học tuỳ ý các hệ trong hệ sinh thái LXAM</li>
          <li>Không khoá vào một hướng, ghép nhiều hệ trong cùng một thẻ</li>
          <li>Có Silver, cộng trọn thư viện asset, HDRI và texture của xưởng</li>
          <li>Bốn tháng kèm đều, đủ đi hết một hệ từ đầu tới cuối</li>
        </ul>
        <div class="mb-ft">
          <span class="mb-sv">Rẻ hơn 20%</span>
          <span class="mb-p">16tr</span>
          <span class="mb-pm">4tr mỗi tháng</span>
          <a class="mb-b" href="lo-trinh.html?the=gold#dangky">Giữ chỗ Gold</a>
        </div>
      </div>

      <div class="mb-c mb-diamond">
        <img class="mb-art" src="assets/art-diamond.webp" alt="" aria-hidden="true" loading="lazy" decoding="async" width="620" height="388">
        <div>
          <p class="mb-n">DIAMOND</p>
          <span class="mb-tm">6 tháng</span>
        </div>
        <div class="mb-hr"></div>
        <ul class="mb-u">
          <li class="mb-key">Như Gold, nhưng sáu tháng kèm thay vì bốn</li>
          <li>Học tuỳ ý các hệ trong hệ sinh thái LXAM</li>
          <li>Có Gold, cộng file gốc các dự án thật của studio</li>
          <li>Đủ dài để đi sâu một hệ tới mức Master, hoặc đi hai hệ</li>
          <li class="mb-key">Bảo hành kiến thức trọn đời, takecare và bảo lưu</li>
        </ul>
        <div class="mb-ft">
          <span class="mb-sv">Rẻ hơn 33%</span>
          <span class="mb-p">20tr</span>
          <span class="mb-pm">3,3tr mỗi tháng</span>
          <a class="mb-b" href="lo-trinh.html?the=diamond#dangky">Giữ chỗ Diamond</a>
        </div>
      </div>

    </div>

    <div class="mb-cen">
      <img class="mb-art" src="assets/art-centurion.webp" alt="" aria-hidden="true" loading="lazy" decoding="async" width="620" height="349">
      <div>
        <p class="mb-cl">Thẻ cao nhất</p>
        <p class="mb-cn">CENTURION</p>
        <ul class="mb-cu">
          <li>Học tuỳ ý mọi hệ trong hệ sinh thái LXAM, gồm cả hệ mở ra sau này, không giới hạn thời gian</li>
          <li>Coaching sâu hơn mọi bậc dưới, có buổi gặp riêng chứ không chỉ kèm qua màn hình</li>
          <li>Mở khoá vĩnh viễn toàn bộ tài nguyên của studio</li>
          <li>Studio tài trợ tài nguyên suốt quá trình bạn làm nghề: asset, HDRI, texture, file gốc dự án thật</li>
          <li>Cần asset cho một job đang chạy thì nhắn, không phải mua ngoài</li>
          <li>Bảo hành kiến thức trọn đời, takecare trọn đời và bảo lưu không giới hạn</li>
        </ul>
      </div>
      <div class="mb-cr">
        <div class="mb-cp"><b>30tr</b><span>trọn đời, đóng một lần</span></div>
        <p class="mb-note">So với gia hạn Diamond ở mức 3,3tr mỗi tháng, thẻ này <b>hoà vốn ở tháng thứ chín</b>. Phần lớn người đi tới mức nhận được job đều học lâu hơn chín tháng, nên từ đó trở đi là phần lời, chưa tính tài nguyên được tài trợ về sau.</p>
        <p class="mb-note">Nói thẳng mặt bất lợi: nếu bạn chỉ định học cho biết rồi dừng, thẻ này đắt hơn Bronze hay Silver rất nhiều. Chỉ lấy khi đã xác định làm nghề.</p>
        <a class="mb-cbt" href="lo-trinh.html?the=centurion#dangky">Giữ chỗ Centurion <i>→</i></a>
      </div>
    </div>

    <ul class="mb-all">
      <li class="mb-h">Thẻ nào cũng có</li>
      <li>Giữ trọn đời phần tài nguyên đã mở</li>
      <li>Chứng nhận có mã riêng</li>
      <li>Tư vấn miễn phí trước khi đóng tiền</li>
      <li>Bấm giữ chỗ là form tự điền sẵn thẻ, bạn chỉ nhập tên và số điện thoại</li>
      <li class="mb-h2">Bảo hành kiến thức trọn đời, takecare và bảo lưu chỉ có ở Diamond và Centurion</li>
    </ul>

    <div class="ak-cta">
      <ul class="ak-tr">
        <li>Chưa rõ nên lấy thẻ nào, để chúng tôi tư vấn trước</li>
        <li>Không chốt qua tin nhắn, gọi điện rồi hãy quyết</li>
      </ul>
      <div class="ak-bt">
        <a class="ak-b" href="lo-trinh.html#dangky">Giữ chỗ, nhận tư vấn <i>→</i></a>
        <a class="ak-l" href="cam-nang.html">Hoặc nhận cẩm nang miễn phí</a>
        <a class="ak-l" href="hoc-thu.html">Hoặc học thử miễn phí một bài</a>
      </div>
    </div>
"""


def academy_min():
    return """
<section id="khoahoc" class="mn">
  <div class="wrap">
    <div class="ac">
      <img class="ac-bg" src="assets/ac-bg.webp" alt="" aria-hidden="true" width="1392" height="936" loading="lazy" decoding="async">
      <div class="ac-in">
        <p class="mn-k" style="color:#140c06;"><b style="color:#140c06;">04</b> / LXAM Academy</p>
        <h2 class="ac-h">Học Blender 3D<br>theo cách studio làm nghề.</h2>
      </div>
      <div class="ac-go">
        <a class="ac-b" href="khoa-hoc.html">Xem khoá học <i>→</i></a>
        <a class="ac-l" href="cam-nang.html">Nhận cẩm nang miễn phí</a>
      </div>
    </div>
  </div>
</section>"""


def contact_min(no="05", head="Bắt đầu một <em>dự án</em>.", mail_subject="Brief%20du%20an%203D"):
    return """
<section id="lienhe" class="mn last">
  <div class="wrap">
    <p class="mn-k"><b>%s</b> / Liên hệ</p>
    <h2 class="mn-big">%s</h2>
      <p style="color:#bdb3a8;max-width:560px;margin:0 0 26px;line-height:1.7;">Gửi mail hay gọi đều được. Tin nào tôi cũng tự đọc và tự trả lời, thường trong ngày.</p>
    <div class="ct2">
      <a href="mailto:anhminhlexuan@gmail.com?subject=%s">anhminhlexuan@gmail.com</a>
      <a href="tel:0942890363">0942 890 363</a>
    </div>
    <div class="soc">
      <a href="https://www.facebook.com/lxamstudio/" target="_blank" rel="noopener">Facebook ↗</a>
      <a href="https://www.instagram.com/lxamstudio/" target="_blank" rel="noopener">Instagram ↗</a>
      <a href="https://www.youtube.com/@LXAMStudios" target="_blank" rel="noopener">YouTube ↗</a>
    </div>
  </div>
  <div class="bandw"><img src="assets/lxam-studio-wordmark.webp" alt="LXAM Studio, studio visual 3D tại Việt Nam" width="1800" height="502" loading="lazy" decoding="async"></div>
</section>""" % (no, head, mail_subject)


KH_HERO_CSS = """
<style>
  @font-face{font-family:'BrownSport';src:url("assets/brown-italic.woff2") format('woff2');font-style:italic;font-weight:400;font-display:swap;}
  /* Tieu de tieng Anh trang Khoa hoc: font sport BrownSport */
  .subh .kh-en{display:block;font-family:'BrownSport',sans-serif;font-style:italic;font-weight:400;text-transform:uppercase;
               letter-spacing:0;line-height:.95;font-size:clamp(42px,8vw,120px);}
  .subh .kh-en em{font-style:italic;}
</style>
"""


def sub_hero(k, title, lead):
    return """
<header class="subh">
  <div class="wrap">
    <p class="mn-k">%s</p>
    <h1 class="mn-big">%s</h1>
    <p class="subh-l">%s</p>
  </div>
</header>""" % (k, title, lead)


def tvc_grid():
    tv = "".join(
        '<div><button class="vid" type="button" data-src="assets/%s" aria-label="Phát %s">'
        '<img src="assets/%s" alt="Khung hình mở đầu %s, dựng và render 3D bằng Blender" width="1280" height="720" loading="lazy" decoding="async"><span class="pl"></span></button>'
        '<div class="vid-l"><span class="wk-t">%s</span><span class="wk-c">%s</span></div></div>'
        % (v, esc(t), p, esc(t), t, c) for v, p, t, c in TVC)
    return """
<section id="tvc">
  <div class="wrap">
    %s
    <div class="tvc">%s</div>
  </div>
</section>""" % (section_head("02", "Phim", "TVC đã làm"), tv)



# ------------------------------------------------------------------ BÀI HỌC VIÊN
# Dữ liệu bài tốt nghiệp. Mỗi mục là một chặng của phim, đánh số theo kiểu toà soạn.
HV_CHANG = [
    ("01", "Mở bằng căn phòng, chưa mở bằng xe",
     "hydran-goc-phong-anh-tu-lieu.webp",
     "Góc phòng tối với tường dán ảnh tư liệu đua xe và một ngọn đèn bàn, khung mở đầu phim tốt nghiệp",
     "Phim không mở bằng chiếc xe. Nó mở bằng một căn phòng tối, tường dán ảnh tư liệu, một ngọn đèn "
     "hắt sáng vừa đủ. Cách mở này mua được thời gian cho người xem làm quen với không khí trước khi "
     "có bất kỳ chuyển động nào."),
    ("02", "Một vật kể chuyện thay lời thoại",
     "hydran-mu-bao-hiem-va-may-bang-tu.webp",
     "Mũ bảo hiểm đua đã sờn đặt cạnh máy ghi âm băng cối cổ, ánh sáng ấm hắt từ một phía",
     "Chiếc mũ sờn đặt cạnh máy băng cối. Vết xước trên mũ và lớp bụi trên máy là phần kể chuyện, "
     "không phải phần trang trí. Đây cũng là chỗ thấy rõ nhất công làm vật liệu: bề mặt cũ đi theo "
     "kiểu dùng nhiều, chứ không phải kiểu phủ một lớp bẩn cho đều."),
    ("03", "Chuyển sang trường đua bằng ánh sáng, không bằng cắt cảnh",
     "hydran-den-xuat-phat-duong-dua.webp",
     "Cụm đèn đỏ xuất phát trên giàn thép đầu đường đua, nhìn ngược từ dưới lên nền trời sáng",
     "Cụm đèn đỏ nhìn ngược từ dưới lên, nền trời sáng trắng. Nhiệt độ màu đảo hẳn so với hai chặng "
     "trước. Phim đổi không gian bằng cách đổi nguồn sáng, đây là thứ khó hơn nhiều so với việc cắt "
     "sang một cảnh mới."),
    ("04", "Khối chính, và chỗ bài thi lộ rõ tay nghề",
     "hydran-porsche-dan-dau-duong-dua.webp",
     "Xe đua Porsche 911 GT3 dẫn đầu nhóm xe trên đường đua lúc hoàng hôn, render 3D bằng Blender",
     "Chiếc 911 dẫn đầu nhóm xe lúc nắng xiên. Sơn, kính, decal và mặt đường phải cùng đứng được "
     "trong một khung. Đây là chặng ăn nhiều thời gian nhất của bài, và cũng là chặng mà người chấm "
     "nhìn vào đầu tiên."),
    ("05", "Đóng bằng một góc máy không ai nhìn thấy ngoài đời",
     "hydran-vach-dich-nhin-tu-tren.webp",
     "Góc nhìn thẳng từ trên xuống hai xe đua băng qua vạch đích kẻ ô vuông, bảng đèn báo kết thúc phía trên",
     "Góc thẳng từ trên xuống vạch đích. Một góc máy chỉ 3D mới dựng được, và được để dành tới cuối "
     "thay vì dùng sớm. Biết giữ góc mạnh nhất tới phút cuối là thứ khó dạy hơn kỹ thuật."),
]


def _imgwh(name):
    """Doc kich thuoc that cua anh trong assets, tra ve chuoi thuoc tinh width/height."""
    try:
        from PIL import Image as _I
        w, h = _I.open(os.path.join(SITE, "assets", name)).size
        return ' width="%d" height="%d"' % (w, h)
    except Exception:
        return ""


def hv_hero():
    return """
<header class="subh">
  <div class="wrap">
    <p class="mn-k">LXAM Academy / Bài học viên</p>
    <h1 class="mn-big">Bài <em>tốt nghiệp</em> của học viên</h1>
    <p class="subh-l">Đây là vài bài tiêu biểu, học viên tự dựng, tự chiếu sáng và tự kết xuất. Còn nhiều bài khác nữa, nhưng LXAM Studio chỉ đăng bài đã kiểm đầu ra, không đăng tràn lan. Muốn xem thêm thì nhắn chúng tôi, chúng tôi gửi cho xem.</p>
  </div>
</header>"""


def hv_phim():
    return """
<section id="hydran">
  <div class="wrap">
    %s
    <button class="vid vid-big" type="button" data-src="assets/hydran-tot-nghiep.mp4"
            aria-label="Phát phim tốt nghiệp của học viên Hydran">
      <img src="assets/hydran-poster.webp" alt="Khung mở đầu phim tốt nghiệp của học viên Hydran, căn phòng tối dán ảnh tư liệu đua xe"
           width="1600" height="675" loading="lazy" decoding="async">
      <span class="pl"></span>
    </button>
    <div class="vid-l"><span class="wk-t">Hydran · Phim tốt nghiệp hệ 3D Master Automotive</span><span class="wk-c">2 phút 20 giây</span></div>
    <div class="table-wrap" style="margin-top:34px;">
    <table>
      <tbody>
        <tr><td>Học viên</td><td>Hydran</td></tr>
        <tr><td>Chương trình</td><td><a href="lo-trinh-3d-automotive.html">Hệ 3D Automotive</a>, thời lượng một năm</td></tr>
        <tr><td>Phần mềm</td><td>Blender cho dựng hình, chiếu sáng và kết xuất; dựng phim và hậu kỳ ở ngoài</td></tr>
        <tr><td>Bản gốc</td><td>2560 × 1080, 30 hình trên giây. Bản trên trang này đã nén lại cho nhẹ</td></tr>
      </tbody>
    </table>
    </div>
  </div>
</section>""" % section_head("01", "Phim", "Hydran · bài tốt nghiệp")


def hv_quytrinh():
    rows = []
    for i, (no, tieu_de, anh, alt, van) in enumerate(HV_CHANG):
        ben = "hv-r" if i % 2 else "hv-l"
        rows.append(
            '<article class="hv-step %s">'
            '<figure><img src="assets/%s" alt="%s"%s loading="lazy" decoding="async"></figure>'
            '<div class="hv-tx"><span class="hv-no">%s</span><h3>%s</h3><p>%s</p></div>'
            '</article>' % (ben, anh, alt, _imgwh(anh), no, tieu_de, van))
    return """
<section id="quy-trinh">
  <div class="wrap">
    %s
    <p class="hv-lead">Năm chặng dưới đây là phần đọc lại mạch phim từ bản hoàn chỉnh, theo đúng thứ tự
    người xem gặp. Mục đích là để người đang cân nhắc học thấy một bài cuối khoá được xây theo lớp nào,
    chứ không phải một tập ảnh đẹp xếp cạnh nhau.</p>
    <div class="hv-steps">%s</div>
  </div>
</section>""" % (section_head("02", "Quy trình", "Đọc lại từng chặng"), "".join(rows))


def hv_thang_than():
    return """
<section id="noi-that">
  <div class="wrap">
    %s
    <div class="hv-note">
      <p>Bài này mạnh ở không khí và ở nhịp. Phần mở chậm, phần giữa dồn, phần đóng gọn. Vật liệu cũ
      làm có nghề, nhất là ở mũ bảo hiểm và mặt đường.</p>
      <p>Chỗ còn yếu cũng nên nói: một vài khung ở chặng giữa còn nhiễu hạt ở vùng tối, dấu hiệu của
      việc cắt số mẫu kết xuất để kịp hạn. Đám đông và hậu cảnh xa xử lý còn đơn giản. Đây là bài một
      người làm trong thời gian có hạn, không phải sản phẩm của một ê kíp.</p>
      <p>Chúng tôi đăng nguyên bản gồm cả những chỗ đó. Một bài tốt nghiệp được sửa cho hết lỗi trước
      khi đăng thì không còn phản ánh đúng thứ một người học được sau một năm.</p>
    </div>
    <div class="hv-cta">
      <a class="lxcta" href="khoa-hoc.html">Xem hai hệ đào tạo</a>
      <a class="lnk" href="lo-trinh-3d-automotive.html">Lộ trình hệ Automotive →</a>
      <a class="lnk" href="cam-nang.html">Tải cẩm nang Blender →</a>
    </div>
  </div>
</section>""" % section_head("03", "Nhận xét", "Nói thẳng chỗ được và chỗ chưa được")


AT_CHANG = [
    ("01", "Lưới trước, vật liệu tính sau",
     "anh-tuan-sian-luoi-goc-truoc.webp",
     "Lưới đa giác của một mẫu siêu xe hai cửa nhìn từ góc trước ba phần tư trong Blender, mỗi mảng vỏ một màu, các cạnh sắc đánh dấu màu xanh",
     "Góc trước ba phần tư là góc lộ lỗi nhanh nhất, nên bài được kiểm ở đây trước khi đụng tới vật liệu. "
     "Mỗi mảng vỏ là một vật thể riêng, đúng như cách xe thật được ghép, nhờ vậy khe hở giữa các mảng "
     "có thật chứ không phải vẽ lên bề mặt. Các cạnh đánh dấu sắc chạy dọc theo đường gân thân xe."),
    ("02", "Đuôi xe, chỗ nhiều mảng nhất",
     "anh-tuan-sian-luoi-goc-sau.webp",
     "Lưới đa giác của mẫu siêu xe nhìn từ góc sau cao xuống, thấy rõ nắp động cơ, cánh gió và các khe thoát gió",
     "Phần đuôi gom nhiều thứ vào một chỗ hẹp: nắp khoang động cơ, các khe thoát gió, cánh gió và cụm "
     "đèn. Đây là chỗ người mới hay làm lưới rối rồi phải dựng lại. Ở bài này các khe thoát giữ được "
     "khoảng cách đều và không làm vỡ lưới của mảng vỏ xung quanh."),
    ("03", "Toàn thân, kiểm tra tỉ lệ",
     "anh-tuan-sian-luoi-toan-than.webp",
     "Lưới đa giác của mẫu siêu xe nhìn ngang hơi chếch, thấy toàn bộ chiều dài thân xe và hai bánh",
     "Góc ngang để soi tỉ lệ: chiều cao nắp capo so với vòm bánh, độ dài phần đuôi, khoảng hở bánh xe. "
     "Dựng chi tiết trước khi chốt tỉ lệ là lỗi tốn thời gian nhất trong dựng hình xe, vì sửa tỉ lệ "
     "muộn thì kéo theo sửa lại gần hết các mảng đã bo cạnh."),
    ("04", "Vật liệu, ánh sáng và kết xuất trong cùng một file",
     "anh-tuan-sian-ban-lam-viec-blender.webp",
     "Giao diện Blender chia bốn khung: ảnh xe đỏ trong hầm đỗ sàn ướt, khung lưới ở chế độ chỉnh sửa, cây node vật liệu sơn xe và cây Geometry Nodes",
     "Bàn làm việc thật của bài: khung xem ảnh kết xuất, khung lưới, cây node cho vật liệu sơn và một "
     "cây Geometry Nodes. Cảnh đặt trong hầm đỗ, nguồn sáng chính là dải đèn dài trên trần, sàn ướt "
     "làm nhiệm vụ trả lại phản chiếu. Chọn bối cảnh có nguồn sáng dài và sàn phản chiếu là cách "
     "nhanh nhất để một khối xe đọc được hình, vì vệt sáng kéo dọc thân xe chỉ ra ngay chỗ nào cong "
     "chỗ nào gãy."),
    ("05", "Hiệu ứng tan rã bằng Geometry Nodes",
     "anh-tuan-sian-hieu-ung-tan-ra.webp",
     "Ảnh kết xuất chiếc xe màu đỏ trên mặt đường ướt, nửa đầu xe đang vỡ ra thành các mảnh nhỏ kéo thành vệt",
     "Phần mở rộng ngoài yêu cầu của bài: tách thân xe thành mảnh và cho tan dần bằng Geometry Nodes. "
     "Đây là chỗ học viên tự đi thêm, và cũng là chỗ còn thô nhất trong cả bài, nói kỹ hơn ở phần dưới."),
]


def hv_anh_tuan():
    rows = []
    for i, (no, tieu_de, anh, alt, van) in enumerate(AT_CHANG):
        ben = "hv-r" if i % 2 else "hv-l"
        rows.append(
            '<article class="hv-step %s">'
            '<figure><img src="assets/%s" alt="%s"%s loading="lazy" decoding="async"></figure>'
            '<div class="hv-tx"><span class="hv-no">%s</span><h3>%s</h3><p>%s</p></div>'
            '</article>' % (ben, anh, alt, _imgwh(anh), no, tieu_de, van))
    return """
<section id="anh-tuan">
  <div class="wrap">
    %s
    <p class="hv-lead">Bài thứ hai trên trang này là bài dựng hình của học viên Anh Tuấn, hệ
    <a class="lnk" href="lo-trinh-3d-automotive.html">3D Automotive</a> lớp Master Class. Khác bài phim ở trên,
    phần lớn công sức ở đây nằm trong lưới: tách mảng vỏ, bo cạnh và giữ cho các khe hở đều nhau.
    Ảnh đăng nguyên bản học viên nộp, kèm phần nói thẳng chỗ chưa được ở cuối.</p>
    <div class="table-wrap" style="margin:0 0 42px;">
    <table>
      <tbody>
        <tr><td>Học viên</td><td>Anh Tuấn</td></tr>
        <tr><td>Chương trình</td><td>Master Class, hệ <a href="lo-trinh-3d-automotive.html">3D Automotive</a></td></tr>
        <tr><td>Nội dung bài</td><td>Dựng lại một mẫu siêu xe có thật để luyện hard-surface, sau đó chiếu sáng và kết xuất</td></tr>
        <tr><td>Phần mềm</td><td>Blender: dựng hình, vật liệu, ánh sáng và kết xuất trong cùng một file. Hiệu ứng tan rã làm bằng Geometry Nodes</td></tr>
      </tbody>
    </table>
    </div>
    <div class="hv-steps">%s</div>
    <div class="hv-note" style="margin-top:56px;">
      <p>Chỗ được: lưới sạch và chạy đúng theo đường gân của thân xe, không có mảng nào bị kéo méo để
      lấp chỗ hở. Các mảng vỏ tách riêng nên khe hở là khe thật. Vành và lốp dựng riêng, đủ chi tiết
      để chịu được góc gần. Ở ảnh kết xuất, cách chọn hầm đỗ có dải đèn dài trên trần là lựa chọn đúng
      cho một khối xe: vệt sáng kéo dọc thân chỉ ra ngay chỗ nào cong đều, chỗ nào còn gãy.</p>
      <p>Chỗ chưa được: vài mảng có mật độ lưới dày hơn mức cần, làm file nặng mà hình không đẹp thêm.
      Hiệu ứng tan rã ở nửa đầu xe còn ra vệt kéo dài thô, chưa kiểm soát được hướng bay và kích thước
      mảnh vỡ, nên nhìn giống lỗi kết xuất hơn là một hiệu ứng có chủ đích. Hậu cảnh hầm đỗ còn trống,
      chưa có vật gì đặt ở lớp gần để tạo chiều sâu.</p>
      <p>Cần nói rõ một điều: đây là bài tập dựng lại một mẫu xe có thật, mục đích là luyện tay
      hard-surface và luyện đọc hình khối, không phải một thiết kế riêng của học viên. Kiểu bài này
      dùng để học và để chứng minh tay nghề, không dùng để bán hay để nhận việc thay cho thiết kế gốc.</p>
    </div>
    <div class="hv-cta">
      <a class="lxcta" href="khoa-hoc.html">Xem hai hệ đào tạo</a>
      <a class="lnk" href="lo-trinh-3d-automotive.html">Lộ trình hệ Automotive →</a>
      <a class="lnk" href="blog-hoc-kem-3d-blender.html">Học kèm 3D Blender →</a>
      <a class="lnk" href="blog-portfolio-3d-can-co-gi.html">Portfolio 3D cần có gì →</a>
    </div>
  </div>
</section>""" % (section_head("04", "Bài học viên", "Anh Tuấn · Master Class"), "".join(rows))


HV_CSS = """<style>
.hv-lead{max-width:60ch;color:#9a8f84;font-size:15px;line-height:1.75;margin:0 0 42px;}
.hv-steps{display:flex;flex-direction:column;gap:62px;}
.hv-step{display:grid;grid-template-columns:1.25fr 1fr;gap:34px;align-items:center;}
.hv-step.hv-r{direction:rtl;}
.hv-step.hv-r>*{direction:ltr;}
.hv-step figure{margin:0;}
.hv-step img{width:100%;height:auto;display:block;border:1px solid #1e1b19;}
.hv-no{display:block;font-size:11px;letter-spacing:4px;color:#8a6a45;margin-bottom:12px;}
.hv-tx h3{font-size:21px;line-height:1.3;margin:0 0 12px;color:#f2ece6;font-weight:600;}
.hv-tx p{margin:0;color:#9a8f84;font-size:14.5px;line-height:1.8;}
.hv-note{max-width:66ch;border-left:2px solid #2a2522;padding-left:22px;}
.hv-note p{color:#9a8f84;font-size:14.5px;line-height:1.85;margin:0 0 16px;}
.hv-cta{display:flex;flex-wrap:wrap;gap:16px;align-items:center;margin-top:38px;}
@media(max-width:760px){
  .hv-step{grid-template-columns:1fr;gap:18px;}
  .hv-step.hv-r{direction:ltr;}
  .hv-steps{gap:46px;}
}
</style>"""



def chung_nhan():
    return """
<section id="chung-nhan">
  <div class="wrap">
    %s
    <div class="cn-grid">
      <figure class="cn-main">
        <img src="assets/chung-nhan-lxam-master-automotive.webp"
             alt="Mẫu chứng nhận hoàn thành khoá học Blender 3D của LXAM Studio, các trường tên điểm và mã đã được ẩn"
             width="1600" height="1131" loading="lazy" decoding="async">
        <figcaption>Mẫu chứng nhận hệ 3D Master. Tên học viên, điểm tốt nghiệp và mã chứng chỉ
        trên bản mẫu này đã được ẩn.</figcaption>
      </figure>
      <div class="cn-tx">
        <p>Học viên hoàn thành chương trình nhận một chứng nhận có mã riêng, ghi rõ hệ đào tạo,
        thời lượng và kết quả tốt nghiệp. Mỗi mã gắn với một hồ sơ học viên, dùng để đối chiếu khi
        nhà tuyển dụng muốn xác minh.</p>
        <p class="cn-k">Trên chứng nhận có gì</p>
        <ul class="cn-ul">
          <li>Hệ đào tạo và thời lượng thực học</li>
          <li>Kết quả tốt nghiệp, chấm trên bài cuối khoá</li>
          <li>Mã chứng chỉ riêng và ngày cấp</li>
          <li>Chữ ký của giảng viên phụ trách</li>
        </ul>
        <p class="cn-note">Nói cho rõ: đây là chứng nhận của một studio tư nhân, không phải văn bằng
        do cơ quan giáo dục cấp. Thứ thuyết phục người tuyển dụng vẫn là bài trong hồ sơ năng lực.
        Chứng nhận chỉ là phần ghi lại bạn đã đi hết chương trình.
        Xem <a href="du-an-hoc-vien.html">bài tốt nghiệp của học viên</a> để biết mức bài cuối khoá, trong đó có <a href="du-an-hoc-vien.html#anh-tuan">bài dựng xe của học viên Anh Tuấn lớp Master Class</a> đăng kèm cả phần lưới.</p>
      </div>
    </div>
    <figure class="cn-wide">
      <img src="assets/chung-nhan-lxam-dong-khung.webp"
           alt="Chứng nhận LXAM Studio đóng khung gỗ đen đặt dựa tường bên cửa sổ"
           width="1600" height="1200" loading="lazy" decoding="async">
    </figure>
  </div>
</section>""" % section_head("02", "Chứng nhận", "Hoàn thành khoá, bạn cầm về gì")


CERT_CSS = """<style>
.cn-grid{display:grid;grid-template-columns:1.1fr 1fr;gap:38px;align-items:start;}
.cn-main{margin:0;}
.cn-main img{width:100%;height:auto;display:block;border:1px solid #1e1b19;}
.cn-main figcaption{margin-top:12px;font-size:12.5px;line-height:1.7;color:#7d736a;}
.cn-tx p{color:#9a8f84;font-size:14.5px;line-height:1.85;margin:0 0 18px;}
.cn-k{font-size:11px;letter-spacing:4px;color:#8a6a45;margin:0 0 12px !important;}
.cn-ul{margin:0 0 20px;padding-left:18px;color:#9a8f84;font-size:14.5px;line-height:1.9;}
.cn-note{border-left:2px solid #2a2522;padding-left:18px;font-size:13.5px !important;color:#7d736a !important;}
.cn-wide{margin:42px 0 0;}
.cn-wide img{width:100%;height:auto;display:block;border:1px solid #1e1b19;}
@media(max-width:860px){.cn-grid{grid-template-columns:1fr;gap:26px;}}
</style>"""



# ------------------------------------------------------------------ KHUNG TRANG
def jsonld(with_faq=False):
    blocks = json.load(io.open(os.path.join(os.path.dirname(__file__), "home_ld.json"), encoding="utf-8"))
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q,
         "acceptedAnswer": {"@type": "Answer",
                            "text": a + ((" " + "; ".join("%s: %s" % x for x in sp)) if sp else "")}}
        for q, a, sp in FAQ]}
    return "\n".join('<script type="application/ld+json">%s</script>' % json.dumps(b, ensure_ascii=False)
                     for b in (blocks + [faq] if with_faq else blocks))


def page(body_html, title=TITLE, desc=DESC, url=URL, faq=False, home=True):
    links = "".join('<a href="%s">%s</a>' % x for x in NAV_ITEMS)
    drawer = "".join('<a href="%s">%s</a>' % x for x in DRAWER)
    head = f"""<!DOCTYPE html>
<html lang="vi"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="theme-color" content="#000000">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="icon" type="image/png" sizes="16x16" href="/favicon-16.png">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="LXAM Studio">
<meta property="og:locale" content="vi_VN">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{URL}assets/card-mercedes-g63.webp">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" as="image" href="assets/hero-poster-1600.webp">
<link rel="stylesheet" href="assets/lx.css?v=h1">
{jsonld(faq)}
{CSS}
</head>
<body>
<a class="skip" href="#main">Bỏ qua tới nội dung</a>
<nav class="lxnav">
  <a class="lxlogo" href="index.html" aria-label="LXAM Studio">
    <img src="assets/logo-lxam.png" alt="LXAM" class="lxlogo-icon" width="256" height="256">
    <div class="lxwordmark"><div class="wm">LXAM</div><div class="wm-sub">3D ART STUDIO</div></div>
  </a>
  <div class="lxnav-links">{links}</div>
  <div class="lxnav-actions">
    <a class="lxcta" href="lo-trinh.html#dangky">Giữ chỗ</a>
    <button class="lxburger" id="lxburger" aria-label="Menu" aria-expanded="false">≡</button>
  </div>
</nav>
<div class="lxdrawer" id="lxdrawer">
  {drawer}
  <a class="lxcta" href="lo-trinh.html#dangky">Giữ chỗ →</a>
</div>
"""
    body = '<main id="main">' + body_html + "\n</main>\n"
    foot = f"""<footer class="lxfooter">
  <div class="lxfoot">
    <div>
      <a class="lxlogo" href="index.html" style="margin-bottom:18px;">
        <img src="assets/logo-lxam.png" alt="LXAM" width="40" height="40" style="width:40px;height:40px;">
        <div class="lxwordmark">
          <div class="wm" style="font-size:26px;letter-spacing:9px;">LXAM</div>
          <div class="wm-sub" style="font-size:9px;letter-spacing:4.3px;">3D ART STUDIO</div>
        </div>
      </a>
      <p>Studio visual 3D tại Việt Nam, làm TVC, render sản phẩm và animation kỹ thuật bằng Blender. Đồng thời đào tạo Blender 3D từ con số 0.</p>
    </div>
    <div>
      <div class="col-head">Điều hướng</div>
      <div class="links">
        <a href="ve-chung-toi.html">Về chúng tôi</a>
        <a href="index.html#portfolio">Portfolio</a>
        <a href="dich-vu.html">Dịch vụ</a>
        <a href="khoa-hoc.html">Khoá học</a>
        <a href="du-an-event.html">Dự án Event</a>
        <a href="du-an-automotive.html">Dự án Automotive</a>
        <a href="du-an-san-pham.html">Dự án sản phẩm</a>
        <a href="du-an-jewelry.html">Dự án Jewelry Branding</a>
        <a href="nghe-nghiep.html">Cơ hội nghề nghiệp</a>
        <a href="blog.html">Blog</a>
        <a href="lo-trinh.html">Lộ trình &amp; học phí</a>
      </div>
    </div>
    <div>
      <div class="col-head">Kết nối</div>
      <div class="links">
        <a href="https://www.facebook.com/lxamstudio/" target="_blank" rel="noopener">Fanpage Studio ↗</a>
        <a href="https://www.youtube.com/@LXAMStudios" target="_blank" rel="noopener">YouTube @LXAMStudios ↗</a>
        <a href="https://www.instagram.com/lxamstudio/" target="_blank" rel="noopener">Instagram ↗</a>
        <a href="tel:0942890363">Hotline 0942 890 363</a>
      </div>
    </div>
  </div>
  <div class="lxfoot-base">
    <span>&copy; {YEAR} LXAM Studio. All rights reserved.</span>
    <span>3D · Modeling · Lighting · Rendering · Animation · TVC</span>
  </div>
</footer>
<script>
(function(){{
  // menu di dong
  var b=document.getElementById('lxburger'), d=document.getElementById('lxdrawer');
  if(b&&d){{
    b.addEventListener('click',function(){{
      var o=d.classList.toggle('open'); b.setAttribute('aria-expanded',o?'true':'false');
      b.textContent=o?'\\u2715':'\\u2261'; document.body.style.overflow=o?'hidden':'';
    }});
    d.addEventListener('click',function(e){{ if(e.target.tagName==='A'){{ d.classList.remove('open'); b.textContent='\\u2261'; document.body.style.overflow=''; }} }});
  }}

  // video nen hero: chon mot nguon theo man hinh, chi tai mot lan
  var v=document.getElementById('hero-v');
  if(v){{
    var calm=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var save=navigator.connection&&navigator.connection.saveData;
    if(!calm&&!save){{
      v.src=(window.innerWidth<700)?v.dataset.m:v.dataset.d;
      v.play&&v.play().catch(function(){{}});
    }}
  }}


  // slider du an: cuon ngang bang scroll-snap, the giua phong to theo khoang cach
  var tr=document.getElementById('sl-track');
  if(tr){{
    var cards=[].slice.call(tr.querySelectorAll('.sl-card'));
    var idx=document.getElementById('sl-i');
    var prev=document.querySelector('.sl-prev'), next=document.querySelector('.sl-next');
    var calm=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var cur=0, raf=0;
    function paint(){{
      raf=0;
      var mid=tr.scrollLeft+tr.clientWidth/2, best=0, bd=1e9;
      cards.forEach(function(c,i){{
        var cm=c.offsetLeft+c.offsetWidth/2, d=Math.abs(cm-mid), k=Math.min(1,d/(c.offsetWidth*1.1));
        if(d<bd){{bd=d;best=i;}}
        if(!calm){{
          c.style.setProperty('--s',(1-.14*k).toFixed(4));
          c.style.setProperty('--o',(1-.2*k).toFixed(4));
          c.style.setProperty('--g',(.35*k).toFixed(3));
          c.style.setProperty('--b',(1-.22*k).toFixed(3));
          c.style.setProperty('--o2',Math.max(0,1-k*2.2).toFixed(3));
        }}
      }});
      if(best!==cur||idx.textContent===''){{cur=best;}}
      idx.textContent=(cur+1<10?'0':'')+(cur+1);
      prev.disabled=cur===0; next.disabled=cur===cards.length-1;
    }}
    function req(){{ if(!raf) raf=requestAnimationFrame(paint); }}
    function go(i){{
      i=Math.max(0,Math.min(cards.length-1,i)); var c=cards[i];
      tr.scrollTo({{left:c.offsetLeft+c.offsetWidth/2-tr.clientWidth/2,behavior:calm?'auto':'smooth'}});
    }}
    tr.addEventListener('scroll',req,{{passive:true}});
    window.addEventListener('resize',req);
    prev.addEventListener('click',function(){{go(cur-1);}});
    next.addEventListener('click',function(){{go(cur+1);}});
    tr.addEventListener('keydown',function(e){{
      if(e.key==='ArrowRight'){{e.preventDefault();go(cur+1);}}
      if(e.key==='ArrowLeft'){{e.preventDefault();go(cur-1);}}
    }});
    // bam vao the o ben canh thi keo no vao giua truoc
    cards.forEach(function(c,i){{
      c.addEventListener('click',function(e){{ if(i!==cur){{ e.preventDefault(); go(i); }} }});
    }});
    // keo bang chuot tren may tinh
    var down=false,sx=0,sl=0,moved=0;
    tr.addEventListener('pointerdown',function(e){{
      if(e.pointerType!=='mouse') return;
      down=true;moved=0;sx=e.clientX;sl=tr.scrollLeft;
    }});
    window.addEventListener('pointermove',function(e){{
      if(!down) return; var dx=e.clientX-sx;
      if(Math.abs(dx)>4&&!tr.classList.contains('drag')) tr.classList.add('drag');
      moved=Math.max(moved,Math.abs(dx)); tr.scrollLeft=sl-dx;
    }});
    window.addEventListener('pointerup',function(){{
      if(!down) return; down=false;
      if(tr.classList.contains('drag')){{
        tr.classList.remove('drag');
        var mid=tr.scrollLeft+tr.clientWidth/2,b=0,bd=1e9;
        cards.forEach(function(c,i){{var d=Math.abs(c.offsetLeft+c.offsetWidth/2-mid); if(d<bd){{bd=d;b=i;}}}});
        go(b);
      }}
    }});
    tr.addEventListener('click',function(e){{ if(moved>6){{ e.preventDefault(); e.stopPropagation(); moved=0; }} }},true);
    paint();
  }}
  // showreel va TVC: bam moi tai video
  document.querySelectorAll('.vid[data-src]').forEach(function(btn){{
    btn.addEventListener('click',function(){{
      if(btn.querySelector('video')) return;
      var x=document.createElement('video');
      x.src=btn.dataset.src; x.controls=true; x.playsInline=true; x.autoplay=true;
      btn.appendChild(x); var p=btn.querySelector('.pl'); if(p) p.remove();
      x.play&&x.play().catch(function(){{}});
    }});
  }});
}})();
</script>
<script src="assets/lx-ui.js?v=h1" defer></script>
<script src="assets/lx-band-scan.js?v=6" defer></script>
<script src="assets/lx-hero-letters.js?v=7" defer></script>
</body></html>
"""
    out = head + body + foot
    if not home:
        out = out.replace('href="#portfolio"', 'href="index.html#portfolio"').replace('href="#lienhe"', 'href="index.html#lienhe"')
        out = out.replace('<link rel="preload" as="image" href="assets/hero-poster-1600.webp">\n', '')
    return out


if __name__ == "__main__":
    pages = [
        ("index.html", page(hero() + about_line() + scroll_banner() + slider() + services_min() + showreel_min() + quote_band()
                            + academy_min() + contact_min())),
        ("dich-vu.html", page(sub_hero("LXAM Studio / Dịch vụ", "Dịch vụ <em>3D visual</em>",
                                       "TVC, key visual, phối cảnh sự kiện và visual kỹ thuật. Gửi brief, chúng tôi báo thời gian và chi phí trong 24 giờ.")
                              + studio_packages() + services() + tvc_grid() + contact_min("03"),
                              title="Dịch vụ 3D visual: TVC, key visual, phối cảnh | LXAM Studio",
                              desc="Dịch vụ của studio 3D tại Việt Nam: TVC và animation 3D, key visual và render sản phẩm, phối cảnh sự kiện dựng trước, visual kỹ thuật từ file CAD.",
                              url=URL + "dich-vu.html", home=False)),
        ("khoa-hoc.html", page(KH_HERO_CSS + sub_hero("LXAM Academy / Khoá học", '<span class="kh-en">Blender <em>Master Course</em></span>',
                                        "Khoá đào tạo coaching thực chiến 1 kèm 1. Từ con số 0 tới TVC hoàn chỉnh, theo đúng quy trình studio làm nghề.")
                               + academy() + chung_nhan() + CERT_CSS
                               + contact_min("03", "Chưa biết bắt đầu <em>từ đâu</em>?", "Tu%20van%20khoa%20hoc%20Blender"),
                               title="Khoá học Blender 3D online và tại TPHCM | LXAM Academy",
                               desc="Khoá học Blender 3D với hai hệ đi theo đúng quy trình studio, có người chữa bài hằng tuần, học online hoặc tại TPHCM. Xem nội dung và đầu ra từng hệ.",
                               url=URL + "khoa-hoc.html", faq=True, home=False)),
        ("du-an-hoc-vien.html", page(hv_hero() + hv_phim() + hv_quytrinh() + hv_thang_than() + hv_anh_tuan() + HV_CSS,
                               title="Bài tốt nghiệp của học viên | LXAM Academy",
                               desc="Phim tốt nghiệp của học viên khoá học Blender 3D tại LXAM Academy, đăng nguyên bản kèm phần đọc lại từng chặng dựng và nhận xét thẳng cả chỗ còn yếu.",
                               url=URL + "du-an-hoc-vien.html", home=False)),
    ]
    for fn, out in pages:
        io.open(os.path.join(SITE, fn), "w", encoding="utf-8").write(out)
        print("wrote", fn, len(out.encode("utf-8")), "bytes | gach ngang:", out.count("—") + out.count("–"))
