#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sinh các trang phụ của lxamstudio.com (Về chúng tôi, Blog, Khu học viên).
Chạy:  python3 /home/claude/build/build.py
Thêm bài blog mới: thêm 1 dict vào POSTS rồi chạy lại."""

import os, html, datetime, re, unicodedata

SITE = "/home/claude/site"
YEAR = datetime.date.today().year
ENDPOINT = "https://script.google.com/macros/s/AKfycbyxhiWlUEYx4x-grFV-DImPZyea2Ca1iz2JFl3XjcpLXY4abll4eW1Ht0Bn9CstVL3Oww/exec"

NAV_ITEMS = [
    ("ve-chung-toi.html", "Về chúng tôi", "about"),
    ("index.html#portfolio", "Portfolio", "portfolio"),
    ("blog.html", "Blog", "blog"),
    ("du-an-hoc-vien.html", "Bài học viên", "duanhocvien"),
    ("hoc-vien.html", "Khu học viên", "hocvien"),
    ("index.html#lienhe", "Liên hệ", "lienhe"),
    ("khoa-hoc.html", "Khoá học", "khoahoc"),
    ("nghe-nghiep.html", "Cơ hội nghề nghiệp", "nghenghiep"),
]


def head(title, desc, active, extra_css="", canonical="", og_image="", jsonld="", og_type="website", published=""):
    canonical_full = "https://lxamstudio.com/" + (canonical or "")
    og_image_full = "https://lxamstudio.com/" + (og_image or "assets/hero-p.jpg")
    pub_meta = ('\n<meta property="article:published_time" content="%s">' % published) if published else ""
    return f"""<!DOCTYPE html>
<html lang="vi"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="theme-color" content="#000000">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="icon" type="image/png" sizes="16x16" href="/favicon-16.png">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<meta property="og:type" content="{og_type}">{pub_meta}
<meta property="og:site_name" content="LXAM Studio">
<meta property="og:locale" content="vi_VN">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="{og_image_full}">
<meta property="og:url" content="{canonical_full}">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{canonical_full}">
<link rel="stylesheet" href="assets/lx.css?v=h1">
{jsonld}
{extra_css}
</head>
<body>
{nav(active)}
"""


def nav(active):
    ACT = ' class="is-active"'
    links = "".join(
        '<a href="%s"%s>%s</a>' % (h, ACT if k == active else "", html.escape(t))
        for h, t, k in NAV_ITEMS
    )
    drawer = "".join(
        f'<a href="{h}">{html.escape(t)}</a>' for h, t, k in NAV_ITEMS
    )
    return f"""<nav class="lxnav">
  <a class="lxlogo" href="index.html" aria-label="LXAM Studio">
    <img src="assets/logo-lxam.png" alt="LXAM" class="lxlogo-icon" width="256" height="256" decoding="async">
    <div class="lxwordmark">
      <div class="wm">LXAM</div>
      <div class="wm-sub">3D ART STUDIO</div>
    </div>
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


FOOTER = f"""<footer class="lxfooter">
  <div class="lxfoot">
    <div>
      <a class="lxlogo" href="index.html" style="margin-bottom:18px;">
        <img src="assets/logo-lxam.png" alt="LXAM" width="40" height="40" loading="lazy" decoding="async" style="width:40px;height:40px;">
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
        <a href="du-an-event.html">Dự án Event</a>
        <a href="du-an-automotive.html">Dự án Automotive</a>
        <a href="du-an-san-pham.html">Dự án sản phẩm</a>
        <a href="du-an-hoc-vien.html">Bài học viên</a>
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
    <span>© {YEAR} LXAM Studio. All rights reserved.</span>
    <span>3D · Modeling · Lighting · Rendering · Animation · TVC</span>
  </div>
</footer>
<script>
(function(){{
  var b=document.getElementById('lxburger'), d=document.getElementById('lxdrawer');
  if(!b||!d) return;
  b.addEventListener('click', function(){{
    var open=d.classList.toggle('open');
    b.setAttribute('aria-expanded', open?'true':'false');
    b.textContent = open ? '✕' : '≡';
    document.body.style.overflow = open ? 'hidden' : '';
  }});
  d.addEventListener('click', function(e){{
    if(e.target.tagName==='A'){{ d.classList.remove('open'); b.textContent='≡'; document.body.style.overflow=''; }}
  }});
}})();
</script>
<script src="assets/lx-ui.js?v=h1" defer></script>
</body></html>
"""


def write(name, content):
    path = os.path.join(SITE, name)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print("wrote", name, len(content), "bytes")


# ---------------------------------------------------------------- ABOUT
ABOUT_BODY = """
<main>
  <section class="ab-hero ab-hero2">
    <img class="ab-bg" src="assets/a26a7e39.jpg" alt="" aria-hidden="true" width="1920" height="1080" fetchpriority="high">
    <div class="ab-hud">
      <div class="hx-tl"><span>LXAM Studio</span><span>3D Visual Art</span></div>
      <div class="hx-tr"><span>10+ years</span><span>100+ projects</span></div>
      <h1 class="ab-art" aria-label="LXAM Studio, the art of visualization">ART</h1>
      <p class="hx-sub">Nghệ thuật vốn dĩ nằm ngay trong đời sống, chỉ là chúng ta có biết chậm lại để thưởng lãm nó hay không.</p>
    </div>
    <span class="ab-scroll" aria-hidden="true"></span>
  </section>

  <section class="lxbig" data-rv>
    <figure class="lxbig-art" aria-hidden="true"><img src="assets/porsche-911-tren-nen-asphalt-uot.webp" alt="" aria-hidden="true" loading="lazy" width="1800" height="1800" decoding="async"></figure>
    <div class="wrap">
      <div class="lxbig-s">
        <div class="lxbig-h"><span class="lxbig-p">+</span><p class="lxbig-l"><span>Năm</span><span>kinh nghiệm</span><span>3D &amp; Multimedia</span></p></div>
        <p class="lxbig-n">10</p>
        <p class="lxbig-sub"><b>Làm thật cho thương hiệu thật</b>, rồi đem đúng quy trình đó vào từng buổi học.</p>
      </div>
      <div class="lxbig-s">
        <div class="lxbig-h"><span class="lxbig-p">+</span><p class="lxbig-l"><span>Dự án</span><span>trong và</span><span>ngoài nước</span></p></div>
        <p class="lxbig-n">100</p>
        <p class="lxbig-sub"><b>TVC, key visual, sự kiện</b> cho các nhãn hàng trong nước và đối tác nước ngoài.</p>
      </div>
      <div class="grid2 lxbig-mini">
        <div class="card"><p class="stat grad">1:1</p><p class="stat-label">Kèm trực tiếp, không lớp đông</p></div>
        <div class="card"><p class="stat grad">12</p><p class="stat-label">Tháng đồng hành sau khoá</p></div>
      </div>
    </div>
  </section>

  <section class="ab-quote" data-rv>
    <img class="ab-bg" src="assets/card-mercedes-g63.webp" alt="" aria-hidden="true" width="1600" height="1000" loading="lazy">
    <div class="wrap">
      <h2 class="ab-en">Good eyes are everywhere.<br><em>Craft is what we train.</em></h2>
    </div>
  </section>

  <section class="ab-founder">
    <div class="wrap ab-fg">
      <figure class="ab-ph" data-rv><img class="founder-portrait" src="assets/founder-le-xuan-anh-minh.webp" alt="Chân dung Lê Xuân Anh Minh, founder LXAM Studio, ảnh đen trắng chụp nghiêng, đeo kính râm, mặc áo varsity, nền tối có dải sáng" width="1200" height="1500" loading="lazy" decoding="async"></figure>
      <div data-rv>
        <p class="eyebrow">Founder</p>
        <h2 class="founder-name" aria-label="Lê Xuân Anh Minh"><span>Lê Xuân</span> <span>Anh Minh</span></h2>
        <p class="ab-role">Founder &amp; Creative Director, LXAM Studio<br>Multimedia Director, tập đoàn trang sức KHP</p>
        <a class="lxcta-ghost" href="nha-sang-lap.html" style="display:inline-flex;margin:4px 0 18px">Xem hồ sơ nhà sáng lập →</a>
        <blockquote class="ab-say">Làm 3D là xây lại ngôi đền tâm trí của chính mình, từng khối một.</blockquote>
        <ol class="ab-tl">
          <li><b>Lớp 11</b><span>Hạng 40 trên 41</span></li>
          <li><b>2018</b><span>7 điểm Văn, đậu Kiến trúc</span></li>
          <li><b>2022</b><span>Nợ 50 triệu để học Blender</span></li>
          <li><b>Veneno</b><span>Chiếc xe đổi đời</span></li>
        </ol>
        <details class="ab-more">
          <summary>Đọc câu chuyện đầy đủ</summary>
          <p>Bạn đọc tới đây thì chắc bạn muốn biết tôi là ai, và vì sao 3D lại thành một phần cuộc sống của tôi. Muốn kể cho đúng thì phải quay lại thời cấp 3, lúc mọi thứ chống lại tôi một cách khủng khiếp.</p>
          <p>Tôi học lớp chọn, nghe thì oách. Nhưng ham chơi, nên hết lớp 11 tôi đứng thứ 40 trên 41. Cả năm đó tôi chỉ xách chiếc máy ảnh cơ mẹ mua cho đi chụp ảnh, làm phim cho mấy trường lớp nhỏ. Nghệ thuật ngấm vào máu tôi từ hồi đó.</p>
          <p>Lên lớp 12 tôi mới chợt nhận ra mình ôn sai khối. Tôi học Toán, Lý, Vẽ, trong khi phải thi Toán, Văn, Vẽ. Tới giờ tôi vẫn không hiểu sao mình sai được như vậy. Chắc vì quanh tôi hiếm ai học vẽ, chẳng có ai để hỏi. Mà Văn lại là môn tôi ghét nhất, dài, ướt át, đọc là buồn ngủ. Tôi có đúng 13 ngày để học nó. Vâng, 13 ngày để thi đại học, bạn không đọc nhầm đâu.</p>
          <p>Mười ba ngày đó tôi học trong một trạng thái tỉnh rất lạ. Sau này tôi mới biết đó là lúc đầu óc vào thiền, nạp được khối kiến thức khổng lồ trong thời gian rất ngắn. Năm 2018, một trong những năm đề thi khó nhất, tôi cook môn Văn với con 7 tròn trĩnh, trong khi chỉ mong được 5. Tôi đậu Kiến trúc như một giấc mơ.</p>
          <p>Từ đây tôi bén duyên với 3D. Không hẹn mà gặp, nhưng gặp rồi thì khó xa. Năm năm đại học tôi cày Rhinoceros, phần mềm trường mở lớp dạy, cày tới mức nó làm nên chỗ đứng của tôi trong lớp. Rồi tôi làm một việc điên nhất: bỏ chính cái phần mềm đó để chuyển qua Blender.</p>
          <p>Blender hồi đó giao diện rối và rườm rà tới mức tôi học rồi bỏ, học lại rồi bỏ tiếp, ba lần trong một năm. Năm 2022 tôi mới quyết học nghiêm túc. Lớp đầu tiên là một lớp Blender offline học phí 5 triệu, tôi vét sạch tiền trong túi. Thêm một quả nhắm mắt vay 50 triệu trả góp dàn máy, trong khi lương lúc đó 6 đến 7 triệu một tháng.</p>
          <p>Đời không như mơ. Học xong tôi vẫn không kiếm được việc đúng nghĩa. Một thằng chưa tốt nghiệp, đi làm part-time, ôm khoản nợ vượt quá sức sống sót của mình. Mất phương hướng, sợ, nhưng vẫn liều đi tiếp.</p>
          <p>Tôi tự lao đầu vào học và dựng chiếc xe đầu tiên của mình, một chiếc Lamborghini Veneno. Tôi còn nhớ như in lúc dựng xong, lưới thủng lỗ chỗ, render ra nhìn như xe giấy ọp ẹp, lỏ thật sự. Vậy mà giờ nhìn lại, đó là thứ tôi tự hào nhất, vì đã có một tôi hồi đó chịu cực và đi trong sương mù như vậy.</p>
          <p>Rồi tôi rải CV. Không hiểu kiểu gì, <strong style="color:#fff;">VICKINI, một công ty rất lớn, nhận tôi với mức lương gấp 5 đến 6 lần chỗ cũ, chỉ vì đúng chiếc xe đó.</strong> Tới đây thì bạn hiểu rồi chứ, kíp nổ đôi khi chỉ cách mình đúng một dự án. Từ một thằng nghèo, tôi lên được tầng trung lưu khá nhanh, gặp nhiều người giỏi, sắm máy tốt hơn và nâng cấp bản thân từ đó.</p>
          <p>Giờ tôi là <strong style="color:#fff;">Multimedia Director của KHP</strong>, tập đoàn trang sức phân phối trực tiếp cho PNJ và xuất khẩu ra thị trường quốc tế, song song chạy LXAM Studio nhận TVC và hình ảnh thương mại.</p>
          <p>Sáu năm trước, lúc tôi bắt đầu, người ta cũng nói 3D nát rồi, nghệ thuật nát rồi. Nhưng nếu bạn đủ bản lĩnh, đủ điên, thứ bạn nhận lại sẽ xứng với cái bạn đã bỏ ra. Câu chuyện đó là lý do tôi mở lớp. Làm được rồi thì tôi muốn chia lại cho những ai đang khao khát leo lên như tôi hồi đó.</p>
          <p>Tôi không dạy đại trà. Tôi chỉ nhận người hợp mindset và có đạo đức nghề. Dạy học không phải chỗ tôi kiếm tiền, nó là chỗ tôi trả nợ cho cái nghề đã nâng đỡ mình.</p>
          <p>Cảm ơn bạn đã đọc hết những dòng tôi tự tay viết. Nếu bạn thật sự muốn cháy hết mình với 3D thì Blender không làm bạn thất vọng đâu. <strong style="color:#fff;">Tôi làm được, bạn cũng sẽ làm được.</strong></p>
        </details>
      </div>
    </div>
  </section>

  <section class="ab-rules">
    <div class="wrap">
      <h2 data-rv>Vision &amp; Value</h2>
      <p data-rv style="color:#9a9087;margin:-6px 0 28px;font-size:15px;">Tầm nhìn và sứ mệnh</p>
      <style>.ab-r{position:relative}.ab-r h3{text-wrap:balance}.ab-r p{text-wrap:balance}@media (min-width:821px){.ab-rg{grid-template-columns:1fr 1fr}}@media (max-width:820px){.ab-rg{grid-template-columns:1fr}}@media (max-width:400px){.ab-r h3{font-size:.9em}}.ab-ic{position:absolute;top:26px;right:26px;width:44px;height:44px;color:#ff7a1a;fill:none;stroke:currentColor;stroke-width:1.4;stroke-linecap:round;stroke-linejoin:round;opacity:.92}</style>
      <div class="ab-rg">
        <div class="ab-r" data-rv><span>01</span><svg class="ab-ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.5l8.5 4.8v9.4L12 21.5l-8.5-4.8V7.3z"/><path d="M12 12l8.5-4.7M12 12v9.5M12 12L3.5 7.3"/></svg><h3>Phần mềm chỉ là công cụ</h3><p>Nghệ thuật thuần tuý mới chính là linh hồn của dự án.</p></div>
        <div class="ab-r" data-rv><span>02</span><svg class="ab-ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3c.6 4.6 3.4 7.4 8 8-4.6.6-7.4 3.4-8 8-.6-4.6-3.4-7.4-8-8 4.6-.6 7.4-3.4 8-8z"/></svg><h3>Sức mạnh của tâm trí</h3><p>Tĩnh tại, bạn sẽ thấy vẻ đẹp trong từng khoảnh khắc.</p></div>
        <div class="ab-r" data-rv><span>03</span><svg class="ab-ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 17l-1-9.5 5 4 4-7 4 7 5-4-1 9.5z"/><path d="M4 20.5h16"/></svg><h3>Không hạ chuẩn</h3><p>Nếu bạn đến chỉ vì giá rẻ thì chúng ta không cùng hệ giá trị.</p></div>
        <div class="ab-r" data-rv><span>04</span><svg class="ab-ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 20s-7.5-4.6-7.5-10.2A4.2 4.2 0 0 1 12 7.2a4.2 4.2 0 0 1 7.5 2.6C19.5 15.4 12 20 12 20z"/><path d="M7.5 12.5h2.6l1.4-2.4 2 4.2 1.3-1.8h1.7"/></svg><h3>Trao giá trị bằng cả trái tim</h3><p>Luôn đặt giá trị khách hàng lên trên tất cả.</p></div>
      </div>
    </div>
  </section>

  <section class="ab-studio">
    <div class="wrap ab-sg">
      <div data-rv>
        <h2>JOBS</h2>
        <p class="ab-lead">TVC, key visual, phối cảnh sự kiện. Học lighting là mổ xẻ đúng file của một shot đã lên sóng.</p>
        <a class="lxcta-ghost" href="index.html#portfolio">Xem portfolio studio →</a>
      </div>
      <div class="ab-pics">
        <figure data-rv><img src="assets/card-mercedes-g63.webp" alt="Render Mercedes G63, dự án LXAM Studio" width="1600" height="1000" loading="lazy" decoding="async"></figure>
        <figure data-rv><img src="assets/card-chivas18.webp" alt="Phối cảnh sự kiện Chivas Regal 18, dự án LXAM Studio" width="1600" height="1000" loading="lazy" decoding="async"></figure>
      </div>
    </div>
  </section>

  <section class="ab-end" data-rv>
    <div class="wrap">
      <h2>Mang nghệ thuật Việt Nam<br><em>ra bản đồ thế giới.</em></h2>
      <div class="ab-btn"><a class="lxcta" href="lo-trinh.html#dangky">Đăng ký tư vấn</a><a class="lxcta-ghost" href="nghe-nghiep.html">Học xong làm gì</a></div>
    </div>
  </section>

</main>
"""


ABOUT_CSS = """
<style>
/* Hai ô số nhỏ dưới About us: cùng font số với 10 và 100 phía trên */
.lxbig-mini .stat{font-family:'LXNum','Unbounded',sans-serif;font-weight:400;font-size:clamp(46px,5.4vw,72px);line-height:1;letter-spacing:-.02em;margin:0 0 14px;color:#ff7a1a}
.lxbig-mini .stat .lxr i,.lxbig-mini .stat .lxr-s{background:linear-gradient(100deg,#ffb06a 0%,#ff7a1a 50%,#d4540f 100%);-webkit-background-clip:text;background-clip:text;color:transparent}
.lxbig-mini .card{padding:clamp(24px,2.4vw,34px)}
</style>"""

ABOUT_LD = """<script type="application/ld+json">{"@context": "https://schema.org", "@graph": [{"@type": "AboutPage", "name": "Về LXAM Studio", "description": "Studio visual 3D và đào tạo Blender tại Việt Nam", "url": "https://lxamstudio.com/ve-chung-toi.html", "inLanguage": "vi-VN", "mainEntity": {"@id": "https://lxamstudio.com/ve-chung-toi.html#founder"}}, {"@type": "Person", "@id": "https://lxamstudio.com/ve-chung-toi.html#founder", "name": "Lê Xuân Anh Minh", "alternateName": "LXAM", "jobTitle": ["Founder & Creative Director", "Multimedia Director"], "description": "Founder LXAM Studio, studio visual 3D tại Việt Nam. Làm TVC, render sản phẩm, phối cảnh sự kiện và đào tạo Blender 1 kèm 1.", "knowsAbout": ["Blender", "3D modeling", "Lighting", "Rendering", "TVC 3D", "Phối cảnh sự kiện 3D"], "url": "https://lxamstudio.com/ve-chung-toi.html#founder", "worksFor": {"@type": "Organization", "name": "LXAM Studio", "url": "https://lxamstudio.com/"}}, {"@type": "Organization", "name": "LXAM Studio", "url": "https://lxamstudio.com/", "founder": {"@id": "https://lxamstudio.com/ve-chung-toi.html#founder"}}]}</script>"""


# ---------------------------------------------------------------- BLOG POSTS
POSTS = [
    {

    "slug": "giao-trinh-lighting-va-render-trong-blender",
    "title": "Giáo trình lighting và render trong Blender",
    "desc": "Giáo trình lighting và render trong Blender nên dạy theo thứ tự nào, bảng so sánh Cycles với Eevee và cách tự soát một bản render trước khi gửi đi.",
    "tag": "Tài liệu",
    "date": "2027-01-01",
    "date_vn": "01/01/2027",
    "read": "11 phút đọc",
    "thumb": "assets/blog-thumb-giao-trinh-lighting-va-render-trong-blender.webp",
    "faq": [
        ("Giáo trình lighting và render trong Blender nên học sau bước nào?",
         "Sau khi bạn dựng xong vài món đồ và đã làm được vật liệu cơ bản. Lộ trình trong cẩm nang của LXAM xếp ánh sáng và dựng cảnh vào phần năm, ngay sau shading và vật liệu. Lý do rất thực tế: đèn chỉ bộc lộ được bề mặt, nên nếu vật liệu còn sai thì thêm đèn chỉ làm cái sai sáng rõ hơn."),
        ("Học lighting mất bao lâu thì đủ dùng cho việc thật?",
         "Khoảng bốn tới sáu tuần nếu bạn ngồi đều mười tới mười lăm giờ mỗi tuần, theo lộ trình chín phần trong cẩm nang. Đây là mức tối thiểu của người có chỗ hỏi, không phải mức trung bình của người tự mò. Phần render và tối ưu đi sau đó thường gọn hơn nhiều, khoảng hai tuần."),
        ("Nên học Cycles hay Eevee trước?",
         "Cycles trước, vì nó tính ánh sáng gần với vật lý nên dạy bạn thói quen đặt đèn đúng. Eevee cho hình nhanh hơn nhưng phải bù bằng một loạt thiết lập tay, và người mới rất dễ tưởng mình đặt đèn sai trong khi thật ra chỉ là chưa bật đủ tuỳ chọn. Học Cycles xong chuyển sang Eevee thì dễ, ngược lại thì không."),
        ("Render xong thấy hình bị nhiễu hạt, lỗi nằm ở đâu?",
         "Ba chỗ hay gặp theo thứ tự. Một là nguồn sáng quá nhỏ so với cảnh, ánh sáng càng nhỏ thì bóng càng gắt và càng nhiều hạt. Hai là số mẫu quá thấp nhưng lại tắt khử nhiễu. Ba là cảnh có mặt kính hoặc kim loại phản chiếu lẫn nhau nhiều lần, lúc đó tăng mẫu không hiệu quả bằng việc giảm số lần phản chiếu trong phần Light Paths."),
        ("Giáo trình miễn phí của LXAM có dạy phần lighting không?",
         "Có, ở hai mức khác nhau. Cuốn cơ bản 35 trang có chương 13 về ánh sáng ba điểm, đủ để bạn chụp một món đồ trên bàn cho ra hồn. Cuốn nâng cao 112 trang dành hẳn phần năm cho ánh sáng và dựng cảnh, phần sáu cho render và tối ưu, kèm bài tập bắt buộc."),
    ],
    "body": """
<p class="lead">Một giáo trình lighting và render trong Blender làm đúng việc của nó sẽ dạy bạn ba đèn trước, HDRI sau, và chỉ bàn tới số mẫu render ở chương gần cuối. Phần lớn nội dung trôi nổi làm ngược: mở đầu bằng bảng thiết lập Cycles, trong khi thứ quyết định tấm hình của bạn là vị trí cây đèn chính. Bài này nói rõ thứ tự đó và cách tự soát một bản render trước khi gửi đi.</p>

<p>Ảnh trong bài lấy từ dự án thật của studio và từ hai cuốn tài liệu LXAM đang phát miễn phí, nên bạn nhìn được kết quả chứ không chỉ đọc lý thuyết. Nếu bạn còn đang ở bước dựng hình thì đọc trước bài <a href="blog-giao-trinh-modeling-trong-blender.html">giáo trình modeling trong Blender</a>.</p>

<h2>Giáo trình lighting và render trong Blender nên xếp theo thứ tự nào</h2>

<p>Ánh sáng và render là hai việc khác nhau, nhưng rất nhiều tài liệu gộp chung thành một chương gọi là render rồi dạy lẫn lộn. Tách ra thì thứ tự hợp lý nhìn rất rõ.</p>

<div class="table-wrap">
<table>
<thead><tr><th>Bước</th><th>Việc phải làm</th><th>Thời lượng hợp lý</th><th>Dấu hiệu được đi tiếp</th></tr></thead>
<tbody>
<tr><td>01. Một đèn</td><td>Đặt đúng một đèn chính, chỉnh góc và kích thước</td><td>Một tuần</td><td>Bóng đổ nhìn tự nhiên, không bẹt</td></tr>
<tr><td>02. Ba đèn</td><td>Thêm đèn phụ và đèn viền, cân tỉ lệ sáng</td><td>Một tuần</td><td>Vật tách khỏi nền mà không cháy</td></tr>
<tr><td>03. Môi trường</td><td>HDRI, ánh sáng cửa sổ, ánh sáng hắt từ mặt sàn</td><td>Một tới hai tuần</td><td>Cảnh có hướng sáng thống nhất</td></tr>
<tr><td>04. Vật phát sáng</td><td>Emission, đèn neon, màn LED trong cảnh</td><td>Một tuần</td><td>Chữ sáng không bị nhoè mất nét</td></tr>
<tr><td>05. Render</td><td>Chọn engine, số mẫu, khử nhiễu, xuất file</td><td>Hai tuần</td><td>Hình sạch hạt trong thời gian chấp nhận được</td></tr>
</tbody>
</table>
</div>

<p>Các mốc thời gian ở cột ba là ước lượng theo cách chúng tôi kèm học viên, không phải con số cố định. Điều đáng chú ý là render chỉ chiếm bước cuối, trong khi nó là thứ người mới tìm đọc đầu tiên.</p>

<figure>
  <img src="assets/cam-nang-trang-11.webp" alt="Trang lộ trình chín phần trong cẩm nang Blender của LXAM Studio, phần năm là ánh sáng và dựng cảnh, phần sáu là render và tối ưu" loading="lazy" width="1240" height="1754">
  <figcaption><strong>Ánh sáng nằm ở phần năm, render ở phần sáu trong lộ trình chín phần của cuốn nâng cao.</strong> Để ý chênh lệch thời lượng: bốn tới sáu tuần cho ánh sáng, chỉ hai tuần cho render. Người mới thường đảo ngược tỉ lệ này và đó là lý do hình vẫn xấu dù máy chạy cả đêm.</figcaption>
</figure>

<h2>Ba đèn học trước, HDRI học sau</h2>

<p>Công thức ba đèn cũ hơn máy tính, và nó vẫn là chương đầu tiên của mọi giáo trình lighting tử tế. Không phải vì nó đẹp nhất, mà vì nó là công thức duy nhất bạn kiểm soát được từng biến một.</p>

<p>HDRI thì ngược lại. Một file bầu trời cho ánh sáng đẹp ngay trong ba giây, nhưng tới lúc khách bảo đổi hướng sáng thì bạn chỉ biết xoay cả bầu trời và cầu may.</p>

<figure>
  <img src="assets/basic-trang-24.webp" alt="Chương 13 ánh sáng ba điểm trong giáo trình Blender cơ bản của LXAM, sơ đồ key light fill light rim light nhìn từ trên xuống" loading="lazy" width="1240" height="1754">
  <figcaption><strong>Chương 13 của cuốn cơ bản đặt sơ đồ ba đèn nhìn từ trên xuống ngay cạnh kết quả.</strong> Mẹo nằm ở khung cuối trang và hay bị bỏ qua: bật từng đèn một rồi render thử sau mỗi đèn, vì bật cả ba rồi mới chỉnh thì bạn không biết đèn nào đang gây ra vấn đề.</figcaption>
</figure>

<p>Cuốn <a href="giao-trinh-blender-co-ban.html">giáo trình Blender cơ bản</a> dừng ở mức ba đèn cho một món đồ, vừa đủ cho tháng đầu. Bạn xem trước mười trang ở <a href="doc-thu-giao-trinh-blender-co-ban.html">trang đọc thử</a>, nhận bản đầy đủ bằng cách nhắn chữ BASIC trên page.</p>

<h2>Đèn to cho bóng mềm, và bóng đổ cũng cần có hình</h2>

<p>Quy tắc dễ nhớ nhất trong lighting: nguồn sáng càng to so với vật thì bóng càng mềm. Đèn điểm cho bóng cắt như dao, một mảng sáng rộng cho bóng tan dần. Đây là thứ giáo trình nào cũng nói nhưng ít cuốn bắt bạn làm thử bằng đúng một cảnh với ba cỡ đèn khác nhau.</p>

<p>Thứ ít được dạy hơn là bóng đổ có hình. Một tán cây hay một khung cửa chớp đặt trước đèn sẽ in hình lên tường, làm cảnh có chiều sâu mà không cần thêm đồ đạc.</p>

<figure>
  <img src="assets/khoa-cua-thong-minh-render-blender.jpg" alt="Render khoá cửa thông minh của LXAM Studio, ánh sáng mềm qua rèm và bóng tán cây in trên mảng tường bên phải" loading="lazy" width="1600" height="900">
  <figcaption><strong>Cảnh khoá cửa thông minh này chỉ có một nguồn sáng chính là khung cửa sổ sau lớp rèm.</strong> Mảng bóng tán cây bên phải là thứ tốn ít công nhất trong cả cảnh nhưng cứu được mảng tường trắng, và người mới thường quên mất rằng tường trống cũng cần được chiếu sáng có chủ ý.</figcaption>
</figure>

<h2>Đèn ngược và khói, chỗ giáo trình hay bỏ qua</h2>

<p>Gần như mọi tài liệu cho người mới dừng ở ba đèn trong phòng chụp. Việc thật thì khác: phần lớn hình có sức nặng đều dùng đèn ngược, tức là nguồn sáng mạnh nhất nằm phía sau vật và hắt về phía máy quay.</p>

<p>Đèn ngược bắt buộc đi kèm một thứ để ánh sáng bám vào, thường là khói mỏng hoặc bụi. Thiếu nó thì nền chỉ cháy trắng, còn có nó thì cả khối không khí trong cảnh hiện ra.</p>

<figure>
  <img src="assets/mercedes-g63-canh-mo-trong-duong-ham.webp" alt="Cảnh Mercedes G63 trong nhà chứa máy bay do LXAM Studio dựng, ánh sáng ngược từ cửa hầm và lớp khói mỏng tạo vệt sáng" loading="lazy" width="1800" height="1013">
  <figcaption><strong>Toàn bộ cảnh này chỉ có một nguồn sáng thật là miệng hầm phía sau.</strong> Hai bóng người hai bên sống được là nhờ viền sáng, và lớp khói mỏng mới là thứ giữ cho nền không cháy thành một mảng trắng phẳng. Đây là bài tập nên để dành tới tuần thứ ba của phần ánh sáng.</figcaption>
</figure>

<p>Nếu bạn muốn xem những lỗi hay gặp nhất khi mới đặt đèn thì đọc bài <a href="blog-5-loi-lighting.html">năm lỗi lighting người mới hay mắc</a>, nó đi vào từng lỗi cụ thể kèm ảnh.</p>

<h2>Vật phát sáng không phải là đèn</h2>

<p>Chữ neon, màn LED, đèn hắt trong quầy trưng bày đều là vật có vật liệu Emission chứ không phải đối tượng đèn. Điểm khác biệt quan trọng: vật phát sáng xuất hiện trong khung hình, nên nó vừa chiếu sáng vừa phải đẹp khi nhìn thẳng.</p>

<blockquote><p>Đèn bạn không nhìn thấy thì chỉnh thế nào cũng được. Đèn nằm trong khung hình thì nó là một món đồ, và món đồ thì phải dựng cho tử tế.</p></blockquote>

<figure>
  <img src="assets/chivas15-glorifier-logo-anh-sang.webp" alt="Glorifier Chivas XV do LXAM Studio dựng, phần chữ và viền logo dùng vật liệu phát sáng làm nguồn sáng chính trong cảnh" loading="lazy" width="1800" height="1013">
  <figcaption><strong>Cả khối trưng bày này được chiếu sáng gần như hoàn toàn bằng chính phần chữ và viền phát sáng của nó.</strong> Chỗ người mới hay vấp là đẩy cường độ lên quá cao cho sáng, làm nét chữ nhoè mất, trong khi cách đúng là giữ cường độ vừa phải rồi bù bằng khâu hậu kỳ.</figcaption>
</figure>

<h2>Render: chọn Cycles hay Eevee</h2>

<p>Đây là câu hỏi được tìm nhiều nhất trong cụm render, và câu trả lời thành thật là tuỳ việc chứ không có engine nào thắng tuyệt đối.</p>

<div class="table-wrap">
<table>
<thead><tr><th>Tiêu chí</th><th>Cycles</th><th>Eevee</th></tr></thead>
<tbody>
<tr><td>Cách tính sáng</td><td>Dò tia, gần vật lý</td><td>Dựng hình thời gian thực, xấp xỉ</td></tr>
<tr><td>Thời gian một khung</td><td>Phút tới hàng chục phút</td><td>Thường dưới một phút</td></tr>
<tr><td>Kính và kim loại</td><td>Đúng gần như không cần can thiệp</td><td>Phải thiết lập tay, dễ sai</td></tr>
<tr><td>Hợp với</td><td>Hình tĩnh sản phẩm, hình gửi khách</td><td>Animation dài, bản duyệt nhanh</td></tr>
<tr><td>Học trước</td><td>Nên</td><td>Sau khi đã quen Cycles</td></tr>
</tbody>
</table>
</div>

<p>Một cách làm tiết kiệm mà studio hay dùng: duyệt bố cục và nhịp bằng Eevee cho nhanh, chốt bản cuối bằng Cycles. Bài <a href="blog-hoc-render-cycles-va-eevee.html">học render Cycles và Eevee</a> đi sâu hơn vào từng thiết lập.</p>

<figure>
  <img src="assets/basic-trang-29.webp" alt="Bảng phím tắt cuối giáo trình Blender cơ bản của LXAM, cột render và khác có phím F12 render ảnh" loading="lazy" width="1240" height="1754">
  <figcaption><strong>Bảng phím tắt cuối cuốn cơ bản gom cả cột render vào một trang in được.</strong> Hai phím đáng thuộc sớm nhất nằm ở cột phải: F12 để render và Ctrl Alt Numpad 0 để đặt camera đúng góc nhìn bạn đang thấy, thứ tự này tiết kiệm rất nhiều thao tác lặp.</figcaption>
</figure>

<h2>Danh sách kiểm tra trước khi gửi một bản render</h2>

<p>Chạy qua danh sách này mất khoảng năm phút và nó chặn được phần lớn lần phải làm lại.</p>

<ul>
<li>Nhìn hình ở cỡ nhỏ trên điện thoại, chủ thể còn tách khỏi nền hay không.</li>
<li>Vùng sáng nhất đã cháy trắng mất chi tiết chưa, vùng tối nhất có còn đọc được hình không.</li>
<li>Hướng sáng của vật và hướng sáng của nền có thống nhất không.</li>
<li>Bóng đổ có chạm đất không, vật bị bay lơ lửng là lỗi hay gặp nhất.</li>
<li>Phóng to một trăm phần trăm ở vùng tối, còn hạt nhiễu thì tăng mẫu hoặc bật khử nhiễu.</li>
<li>Xuất đúng độ phân giải và đúng hệ màu mà nơi nhận yêu cầu.</li>
</ul>

<h2>Chỗ một giáo trình lighting dừng lại</h2>

<p>Sách chỉ ra được nguyên lý và thứ tự. Thứ sách không làm được là mở file của bạn lên và nói cây đèn phụ đang mạnh quá một phần ba. Dấu hiệu bạn chạm trần của việc tự đọc rất rõ: render ra thấy không ổn, nhưng không gọi tên được là do hướng đèn, do cường độ hay do vật liệu.</p>

<p>Phần ánh sáng và dựng cảnh ở mức làm nghề nằm trong <a href="cam-nang.html">tài liệu học Blender tiếng Việt nâng cao</a>, nhận bằng cách nhắn chữ CẨM NANG trên page, hoặc xem trước mười một trang ở <a href="doc-thu-cam-nang-blender.html">trang đọc thử cẩm nang</a>. Muốn có người soi giúp một cảnh cụ thể thì <a href="hoc-thu.html">học thử một bài Blender miễn phí</a> là cách rẻ nhất, còn các hệ dài hơn nằm ở trang <a href="khoa-hoc.html">khoá học 3D Blender</a>.</p>

<p>Còn nếu bạn chưa render xong cảnh nào tới nơi tới chốn thì đừng vội tải cuốn giáo trình lighting thứ hai. Lấy đúng một món đồ trên bàn, đi hết năm bước ở bảng đầu bài. Một cảnh làm tới cùng dạy bạn nhiều hơn mười cảnh bỏ dở ở bước đặt đèn.</p>
""",
    },
    {
        "slug": "giao-trinh-modeling-trong-blender",
        "title": "Giáo trình modeling trong Blender: học thứ tự nào",
        "desc": "Giáo trình modeling trong Blender nên xếp theo thứ tự nào, năm lệnh đủ dùng cho tháng đầu và cách tự chấm một cái lưới trước khi đi tiếp sang bước mới.",
        "tag": "Tài liệu",
        "date": "2026-12-30",
        "date_vn": "30/12/2026",
        "read": "12 phút đọc",
        "thumb": "assets/blog-thumb-giao-trinh-modeling-trong-blender.webp",
        "faq": [
            ("Giáo trình modeling trong Blender nên học bao lâu là xong phần nền?",
             "Khoảng bốn tới sáu tuần nếu bạn ngồi đều mười tới mười lăm giờ mỗi tuần và làm đủ bài tập. Lộ trình trong cẩm nang của LXAM xếp modeling sản phẩm vào phần hai, đúng khoảng thời gian đó. Con số này là mức tối thiểu cho người có người chỉ lỗi, không phải mức trung bình của người tự mò hoàn toàn."),
            ("Học modeling nên bắt đầu bằng hard surface hay organic?",
             "Hard surface, tức là đồ vật có mặt phẳng và cạnh rõ như cốc, loa, khoá cửa. Lý do rất thực tế: bạn đo được nó, so sánh được với vật thật trên bàn, và biết ngay mình sai ở đâu. Organic như nhân vật hay sinh vật không có mốc để tự chấm, người mới làm xong thường chỉ thấy nó hơi kỳ mà không nói được kỳ ở chỗ nào."),
            ("Có cần học hết modifier trong Blender không?",
             "Không. Tháng đầu chỉ cần Mirror, Solidify, Bevel, Subdivision Surface và Boolean là đủ dựng phần lớn đồ dùng quanh nhà. Danh sách modifier trong Blender dài hơn bốn mươi mục, nhưng số modifier bạn dùng hằng ngày ở việc thật thường dừng ở khoảng bảy tám cái."),
            ("Lưới toàn tứ giác có bắt buộc không?",
             "Bắt buộc ở những chỗ bị biến dạng hoặc bị subdivision, không bắt buộc ở mặt phẳng. Một mặt bên phẳng lì thì tam giác hay ngũ giác nằm đó cũng không ai thấy. Vấn đề chỉ xuất hiện khi bạn bo mép hoặc chia nhỏ lưới, lúc đó mấy cạnh thừa sẽ kéo bề mặt thành vệt lõm. Người mới nên tập thói quen tứ giác trước, rồi tự nới ra khi đã biết chỗ nào được phép."),
            ("Dựng xong rồi mà nhìn vẫn giả, lỗi thường nằm ở đâu?",
             "Ba chỗ theo thứ tự hay gặp. Một là không có mép bo, cạnh sắc như lưỡi dao nên không bắt được vệt sáng, mà ngoài đời không vật nào có cạnh tuyệt đối sắc. Hai là sai tỉ lệ vì dựng không theo kích thước thật. Ba là thiếu chi tiết sản xuất như khe hở giữa hai mảnh vỏ, lỗ vít, đường ghép khuôn."),
        ],
        "body": """
<p class="lead">Giáo trình modeling trong Blender đáng đọc là cuốn xếp được thứ tự cho bạn: khối thô trước, chi tiết sau, bo mép gần cuối. Phần lớn người mới làm ngược lại, bật Subdivision ngay từ khối hộp đầu tiên rồi mắc kẹt với một cái lưới không sửa nổi. Bài này nói rõ thứ tự đó, năm lệnh đủ dùng cho tháng đầu, và cách tự chấm một cái lưới trước khi đi tiếp.</p>

<p>LXAM phát miễn phí hai cuốn tài liệu và cả hai đều có phần modeling, nên ảnh trong bài chụp thẳng từ file thật. Muốn xem trước cách chúng tôi chọn giữa các nguồn khác nhau thì đọc bài <a href="blog-tai-lieu-hoc-blender-pdf.html">tài liệu học Blender PDF</a>.</p>

<h2>Giáo trình modeling trong Blender nên xếp theo thứ tự nào</h2>

<p>Modeling không phải một kỹ năng, nó là năm giai đoạn nối nhau. Cuốn nào gộp cả năm vào một chương rồi dạy lệnh theo bảng chữ cái thì bạn sẽ học thuộc được lệnh mà vẫn không dựng nổi một món đồ hoàn chỉnh.</p>

<div class="table-wrap">
<table>
<thead><tr><th>Giai đoạn</th><th>Việc phải làm</th><th>Thời lượng hợp lý</th><th>Dấu hiệu được đi tiếp</th></tr></thead>
<tbody>
<tr><td>01. Khối thô</td><td>Dựng bằng hộp và trụ, chốt tỉ lệ tổng thể</td><td>10 tới 15 phần trăm thời gian</td><td>Nhìn bóng đen đã nhận ra món đồ</td></tr>
<tr><td>02. Khối chính</td><td>Chia mảng, tách vỏ, đặt đường ghép</td><td>30 phần trăm</td><td>Các mảng khớp nhau, không chồng lấn</td></tr>
<tr><td>03. Mép và chuyển tiếp</td><td>Bevel, kiểm soát vòng cạnh giữ dáng</td><td>25 phần trăm</td><td>Xoay quanh không thấy vệt bóng loang</td></tr>
<tr><td>04. Chi tiết nhỏ</td><td>Lỗ vít, khe thoát, nút bấm, logo chìm</td><td>20 phần trăm</td><td>Zoom gần vẫn còn thứ để nhìn</td></tr>
<tr><td>05. Dọn file</td><td>Chốt scale, đặt tên, kiểm tra pháp tuyến</td><td>10 phần trăm</td><td>Người khác mở file hiểu ngay</td></tr>
</tbody>
</table>
</div>

<p>Tỉ lệ thời gian ở cột ba là ước lượng từ cách chúng tôi làm dự án sản phẩm, không phải con số cố định. Điều đáng chú ý là giai đoạn 03 và 04 chiếm gần một nửa, trong khi phần lớn tutorial trên mạng dừng lại ngay sau giai đoạn 02.</p>

<figure>
  <img src="assets/cam-nang-trang-11.webp" alt="Trang lộ trình chín phần trong cẩm nang Blender của LXAM Studio, dòng phần hai là modeling sản phẩm kéo dài bốn tới sáu tuần" loading="lazy" width="1240" height="1754">
  <figcaption><strong>Modeling nằm ở phần hai trong lộ trình chín phần của cuốn nâng cao.</strong> Để ý cột cấp đạt: hết phần hai bạn mới lên cấp 2, nghĩa là bốn tới sáu tuần đó chưa bao gồm vật liệu và ánh sáng, nhiều người tính nhầm nên thấy mình chậm.</figcaption>
</figure>

<h2>Giai đoạn một là khối hộp, không phải chi tiết</h2>

<p>Ở studio, việc đầu tiên khi nhận một dự án là dựng khối thô để chốt bố cục và tỉ lệ với khách. Người ta gọi là blockout. Nó xấu, nó vuông, và nó tiết kiệm cho bạn hàng chục giờ sửa về sau.</p>

<p>Người mới bỏ qua bước này vì nó không cho cảm giác đang tiến bộ. Kết quả thường thấy: dựng xong cái tay cầm rất đẹp rồi mới phát hiện thân máy sai tỉ lệ, và sửa thân máy thì tay cầm hỏng theo.</p>

<figure>
  <img src="assets/basic-trang-09.webp" alt="Trang bài tập dựng góc bàn làm việc chỉ bằng khối hộp trong giáo trình Blender cơ bản của LXAM, kèm bảng tự chấm bốn mục" loading="lazy" width="1240" height="1754">
  <figcaption><strong>Bài tập đầu tiên của cuốn cơ bản cố tình không cho bạn dùng lệnh modeling nào.</strong> Chỉ thêm khối rồi sắp xếp, mục tiêu là luyện tay điều hướng, và bài này thường ngốn của người mới hai buổi chứ không phải một.</figcaption>
</figure>

<p>Bài tập đó nằm trong <a href="giao-trinh-blender-co-ban.html">giáo trình Blender cơ bản</a>, nhận file bằng cách nhắn chữ BASIC trên page. Chưa muốn nhắn thì xem mười trang ở <a href="doc-thu-giao-trinh-blender-co-ban.html">trang đọc thử giáo trình cơ bản</a>.</p>

<h2>Model theo kích thước thật là nguyên tắc không có ngoại lệ</h2>

<p>Đây là dòng đậm nhất trong chương một cuốn nâng cao, và cũng là lỗi khiến nhiều render trông như đồ nhựa đồ chơi mà người làm không hiểu vì sao.</p>

<figure>
  <img src="assets/cam-nang-trang-14.webp" alt="Trang cẩm nang Blender ghi nguyên tắc vàng model theo kích thước thật và phần giải thích view transform AgX" loading="lazy" width="1240" height="1754">
  <figcaption><strong>Khung cảnh báo ở đầu trang chỉ đúng một điểm tắc.</strong> Vật dựng quá to làm ánh sáng trải ra quá đều, mất hết tương phản vi mô, và đó là thứ mắt người dùng để nhận ra vật liệu thật hay giả.</figcaption>
</figure>

<p>Cách làm đơn giản tới mức dễ bị coi thường: trước khi dựng, đo món đồ thật bằng thước, hoặc tra kích thước trên trang bán hàng, rồi ghi hai ba con số ra giấy. Ở dự án thật chúng tôi vẽ hẳn bản kích thước và gửi khách duyệt trước khi dựng chi tiết.</p>

<figure>
  <img src="assets/vplas-ban-ve-kich-thuoc-3d.jpg" alt="Render bút plasma VPlas kèm chú thích kích thước thật 2,9 cm chiều ngang và 17,4 cm chiều cao, dự án LXAM Studio" loading="lazy" width="1600" height="900">
  <figcaption><strong>Bản kích thước của dự án VPlas, chốt trước khi dựng chi tiết.</strong> Hai con số này còn quyết định cả khâu sau: với vật dài 17 cm, ống kính 85 mm cho tỉ lệ đúng hơn hẳn ống 35 mm, vốn làm phình phần đầu bút.</figcaption>
</figure>

<h2>Năm lệnh đủ cho tháng đầu</h2>

<p>Blender có hàng trăm lệnh trong Edit Mode. Một cuốn giáo trình modeling tử tế không liệt kê hết, nó chọn ra nhóm nhỏ đủ để bạn dựng được thứ gì đó rồi mới mở rộng dần.</p>

<figure>
  <img src="assets/basic-trang-17.webp" alt="Trang bài tập dựng cốc cà phê trong giáo trình Blender cơ bản, liệt kê các bước dùng Solidify, Loop Cut, Inset, Extrude và Bridge" loading="lazy" width="1240" height="1754">
  <figcaption><strong>Bài tập cốc cà phê gom đúng nhóm lệnh nền vào một món đồ.</strong> Bước năm là chỗ người mới hay bỏ cuộc: nối tay cầm vào thân bằng Bridge, làm sai thì chỗ nối hiện ra một đường gân lạ khi bật Shade Smooth.</figcaption>
</figure>

<p>Nhóm lệnh đó, kèm thứ tự nên tập:</p>

<ul>
<li>Extrude để kéo mặt thành khối, lệnh dùng nhiều nhất trong mọi buổi làm.</li>
<li>Inset để thu một mặt vào trong, chuẩn bị chỗ cho nút bấm và khe hở.</li>
<li>Loop Cut để thêm vòng cạnh, dùng để giữ dáng chứ không phải để thêm cho nhiều.</li>
<li>Bevel để bo mép, bắt đầu bằng hai đoạn, đừng vội kéo lên năm sáu đoạn.</li>
<li>Subdivision Surface để làm mượt, bật sau cùng và luôn kiểm tra lại dáng khi bật.</li>
</ul>

<p>Danh sách kiểm tra trước khi coi một món là xong:</p>

<ul>
<li>Bấm Ctrl A chốt Scale, bảng N phải hiện scale bằng 1 ở cả ba trục.</li>
<li>Bật Face Orientation, toàn bộ bề mặt phải xanh, không có mảng đỏ.</li>
<li>Xoay đủ một vòng ở Shade Smooth, không có vệt bóng loang lổ.</li>
<li>Không mặt nào bị chồng lên nhau gây nhiễu khi render.</li>
<li>Đặt tên từng vật trong Outliner, đừng để Cube.001 tới Cube.047.</li>
</ul>

<h2>Đọc lưới của người khác, phần nhiều giáo trình bỏ qua</h2>

<p>Dựng được là một chuyện, nhìn ra lưới nào tốt lưới nào tệ là chuyện khác, và kỹ năng thứ hai mới quyết định bạn tiến nhanh hay chậm. Cách tập rẻ nhất là mở file của người khác, bật chế độ wireframe và đi theo từng dòng cạnh.</p>

<figure>
  <img src="assets/anh-tuan-sian-luoi-goc-truoc.webp" alt="Ảnh chụp viewport Blender hiện lưới tứ giác của mẫu xe Lamborghini Sián, bài tập của học viên LXAM Academy" loading="lazy" width="720" height="532">
  <figcaption><strong>Lưới của một bài học viên, nhìn từ góc trước ba phần tư.</strong> Chỗ đáng học không phải mật độ lưới mà là cách các vòng cạnh ôm theo đường gân thân xe, vì cạnh chạy đúng hướng thì vệt sáng mới liền một dải.</figcaption>
</figure>

<p>Ba câu hỏi tự đặt mỗi lần mở một cái lưới lạ: vòng cạnh có chạy theo hình dáng hay cắt ngang nó, chỗ nào có thêm cạnh thì vì lý do gì, và nếu bỏ đi một phần ba số cạnh thì dáng có đổi không.</p>

<blockquote><p>Lưới đẹp không phải lưới nhiều cạnh. Là lưới mà mỗi cạnh có một lý do để nằm ở đó.</p></blockquote>

<p>Thiếu người chỉ ra lý do đó thì việc đọc lưới rất dễ thành đoán mò. Muốn bắt đầu từ con số không theo đúng thứ tự thì đọc thêm bài <a href="blog-hoc-modeling-3d-tu-dau.html">học modeling từ đâu</a>.</p>

<h2>Món phức tạp thì chia cụm, đừng dựng một khối liền</h2>

<p>Người mới hay cố dựng cả món đồ bằng một mesh duy nhất vì nghĩ như vậy mới chuyên nghiệp. Thực tế ở hình sản phẩm thì ngược lại: vật thật được lắp từ nhiều mảnh, nên model cũng nên chia theo đúng các mảnh đó.</p>

<figure>
  <img src="assets/vplas-exploded-view-blender.jpg" alt="Cảnh tách rời các cụm chi tiết bút plasma VPlas gồm vỏ trên, bo mạch, pin và đầu kim, dựng bằng Blender" loading="lazy" width="1600" height="900">
  <figcaption><strong>Cảnh tách rời của VPlas, mỗi cụm là một object riêng.</strong> Chia như vậy còn có lợi ở khâu sau: đổi vật liệu từng cụm trong ba mươi giây, thay vì phải chọn lại mặt trong Edit Mode mỗi lần khách đổi ý.</figcaption>
</figure>

<p>Chia cụm cũng giúp bạn dựng được chi tiết sản xuất, thứ làm hình trông thật nhanh nhất: khe hở giữa hai mảnh vỏ, lỗ vít, đường ghép khuôn. Phần này được viết kỹ trong <a href="cam-nang.html">tài liệu học Blender tiếng Việt nâng cao</a>, nhận bằng cách nhắn chữ CẨM NANG trên page, hoặc xem trước mười một trang ở <a href="doc-thu-cam-nang-blender.html">trang đọc thử cẩm nang</a>.</p>

<h2>Chỗ một giáo trình modeling dừng lại</h2>

<p>Sách chỉ ra được thứ tự và tiêu chuẩn. Thứ sách không làm được là mở file của bạn lên và nói cạnh nào thừa. Dấu hiệu bạn chạm trần của việc tự đọc rất rõ: dựng xong, thấy không ổn, nhưng không chỉ ra được là do tỉ lệ, do lưới hay do mép bo.</p>

<p>Lúc đó cách rẻ nhất là <a href="hoc-thu.html">học thử một bài Blender miễn phí</a> để có người xem lưới giúp. Các hệ dài hơn nằm ở trang <a href="khoa-hoc.html">khoá học 3D Blender</a>, còn nếu bạn muốn so sánh các lựa chọn học modeling trước đã thì đọc bài <a href="blog-khoa-hoc-modeling-3d.html">khoá học modeling 3D</a>.</p>

<p>Dựng xong rồi thì bước kế tiếp là ánh sáng, xem bài <a href="blog-giao-trinh-lighting-va-render-trong-blender.html">giáo trình lighting và render trong Blender</a> để biết nên học đèn theo thứ tự nào.</p>

<p>Còn chưa dựng món nào xong thì đừng vội tìm cuốn giáo trình modeling trong Blender thứ hai. Lấy một cuốn, đi hết năm giai đoạn ở bảng trên với đúng một món đồ trên bàn bạn. Một món làm tới nơi dạy bạn nhiều hơn mười món bỏ dở.</p>
""",
    },
    {
        "slug": "bai-tap-blender-co-loi-giai",
        "title": "Bài tập Blender có lời giải: cách tự chấm",
        "desc": "Bài tập Blender có lời giải: vì sao file blend mẫu ít tác dụng, bốn bước tự chấm trong mười lăm phút và tiêu chí cho từng bài trong giáo trình LXAM.",
        "tag": "Tài liệu",
        "date": "2026-12-28",
        "date_vn": "28/12/2026",
        "read": "10 phút đọc",
        "thumb": "assets/blog-thumb-bai-tap-blender-co-loi-giai.webp",
        "faq": [
            ("Bài tập Blender có lời giải thì tải file blend mẫu ở đâu?",
             "Bạn tìm được khá nhiều file mẫu trên các nhóm, nhưng phần lớn lưu từ bản Blender cũ và mở ra sẽ lệch vật liệu. Quan trọng hơn, file mẫu chỉ cho bạn thấy đích, không cho biết người làm đã quyết định gì ở từng bước. Thứ dùng được hơn là bảng tiêu chí đi kèm đề bài, loại ghi rõ cái gì phải đạt thì mới được đi tiếp. Hai cuốn giáo trình LXAM phát miễn phí đều in sẵn khung tự chấm ngay dưới mỗi bài tập."),
            ("Tự chấm bài tập Blender mất bao lâu là hợp lý?",
             "Khoảng mười lăm phút cho một bài ở mức người mới. Hai phút đo lại kích thước, năm phút nhìn lưới, ba phút tắt vật liệu để xem dáng, năm phút đặt ảnh tham chiếu cạnh render ở cùng góc. Ngồi lâu hơn thường là đang sửa chứ không còn là chấm, mà sửa thì nên để sang buổi sau với đầu óc mới."),
            ("Làm bài tập Blender bao nhiêu lần là đủ?",
             "Một bài nên làm lại ít nhất hai lần, cách nhau vài ngày. Lần đầu bạn vừa làm vừa tra, lần hai mới biết mình thật sự nhớ được gì. Người học buổi tối thường cần ba tới bốn giờ cho lần đầu và dưới một tiếng cho lần hai. Nếu lần hai vẫn phải tra lại từng bước thì đó là tín hiệu nên chậm lại chứ không phải nên đổi bài khó hơn."),
            ("Không có ảnh tham chiếu thì chấm bài kiểu gì?",
             "Lấy vật thật trên bàn làm tham chiếu. Cái cốc, cái điều khiển, cái hộp bút đều có đủ mọi thứ cần kiểm tra: tỉ lệ, đường bo, cách bề mặt bắt sáng. Bạn xoay được nó trong tay, điều mà ảnh trên mạng không cho bạn. Chụp một tấm bằng điện thoại ở đúng góc camera trong Blender rồi đặt cạnh render, sai chỗ nào lộ ra ngay."),
            ("Tự chấm mãi vẫn thấy bài chưa ổn mà không biết vì sao thì làm gì?",
             "Đó là lúc bảng tự chấm hết tác dụng và bạn cần một người nhìn file. Dấu hiệu khá rõ: bạn đã qua hết các mục trong bảng, hình vẫn thấy sai ở đâu đó nhưng không gọi tên được. Rẻ nhất là học thử một bài để có người xem bài trực tiếp, sau đó mới tính tới chuyện đi một khoá dài."),
        ],
        "body": """
<p class="lead">Bài tập Blender có lời giải là thứ gần như ai tự học cũng đi tìm, thường là đi tìm một file blend mẫu để mở ra đối chiếu. Tin không vui là mở file mẫu ra bạn chỉ thấy kết quả, không thấy đường đi. Thứ sửa được bài của bạn là bộ tiêu chí chấm đi kèm đề bài, cộng bốn bước kiểm tra mất chừng mười lăm phút. Bài này đưa đủ cả hai, kèm lịch sáu tuần cho hai bài tập đầu tiên.</p>

<h2>Vì sao file lời giải ít tác dụng hơn bạn tưởng</h2>

<p>Một đề bài 3D gần như luôn có nhiều cách làm đúng. Cùng một chiếc cốc, người dùng Solidify, người dựng dày bằng tay, người đi bằng Subdivision, và cả ba file đều cho ra hình xem được. Nên khi bạn mở file mẫu và thấy lưới khác lưới của mình, bạn không biết mình sai hay chỉ là làm cách khác.</p>

<p>Thêm một chuyện thực tế: file mẫu không ghi lại thứ tự thao tác, trong khi phần lớn lỗi của người mới nằm đúng ở thứ tự, như bo mép trước khi chốt tỉ lệ hay gán vật liệu trước khi sửa lưới.</p>

<p>Thứ thay thế được file lời giải là một khung tiêu chí ngắn, viết dưới dạng câu hỏi có hoặc không. Hai cuốn giáo trình LXAM phát miễn phí đều in khung đó ngay dưới mỗi đề bài, gọi là mục Tự chấm.</p>

<figure>
  <img src="assets/basic-trang-09.webp" alt="Trang bài tập 01 trong giáo trình Blender cơ bản của LXAM, dựng góc bàn làm việc bằng khối hộp, có khung tự chấm bốn dòng" loading="lazy" width="1240" height="1754">
  <figcaption><strong>Bốn dòng dưới mục Tự chấm quan trọng hơn năm bước phía trên.</strong> Bước thì ai viết cũng giống nhau, còn tiêu chí mới là thứ cho bạn biết lúc nào được phép đi tiếp, thay vì ngồi sửa mãi một bài rồi chán.</figcaption>
</figure>

<h2>Bốn bước tự chấm thay cho một lời giải</h2>

<p>Bốn bước dưới đây dùng được cho mọi bài tập, từ cái cốc tới một món sản phẩm thương mại. Thứ tự quan trọng: đo trước, nhìn lưới sau, và chỉ xem màu ở bước cuối.</p>

<figure>
  <img src="assets/minh-hoa-bai-tap-blender-co-loi-giai-01.webp" alt="Bảng bốn bước tự chấm một bài tập Blender với phím bấm, tiêu chí đạt và lỗi hay gặp cho từng bước" loading="lazy" width="1600" height="900">
  <figcaption><strong>Dòng Hay sai ở mỗi thẻ là phần đáng đọc kỹ.</strong> Riêng chuyện quên bấm Ctrl A sau khi kéo scale đã gây ra phần lớn các ca bo mép ra kết quả méo, và người mới gần như không bao giờ nghĩ tới nó khi đi tìm nguyên nhân.</figcaption>
</figure>

<p>Bước đo lại hay bị bỏ qua nhất vì nó không vui, nhưng một vật sai kích thước làm hỏng mọi thứ phía sau: ánh sáng trải ra sai, và bạn ngồi chỉnh đèn hàng giờ cho một nguyên nhân nằm ở chỗ khác. Bước nhìn lưới thì làm ở chế độ Wireframe, xoay quanh vật một vòng, tìm chỗ tam giác dồn cục ở mép cong vì đó là nơi bóng sẽ loang lổ khi render.</p>

<h2>Hai bài tập trong giáo trình Blender cơ bản và tiêu chí của từng bài</h2>

<p>Cuốn <a href="giao-trinh-blender-co-ban.html">giáo trình Blender cơ bản</a> dày 35 trang và chỉ có hai bài tập. Ít, nhưng cố tình ít: hai bài đó gom đủ các thao tác của tháng đầu, và mỗi bài có tiêu chí riêng.</p>

<div class="table-wrap">
<table>
<thead><tr><th>Bài tập</th><th>Rèn kỹ năng gì</th><th>Tiêu chí tự chấm</th><th>Giờ máy ước lượng</th></tr></thead>
<tbody>
<tr><td>Bài 01, góc bàn làm việc bằng khối hộp</td><td>Điều hướng khung nhìn, di chuyển, xoay, phóng to thu nhỏ, đặt camera</td><td>Mọi vật đúng tỉ lệ đo bằng mét, không vật nào còn Scale khác 1, mỗi vật có tên riêng trong Outliner</td><td>3 tới 4 giờ</td></tr>
<tr><td>Bài 02, chiếc cốc cà phê</td><td>Extrude, Inset, Loop Cut, Bevel, Solidify, Subdivision và nối tay cầm bằng Bridge</td><td>Cốc cao 9 tới 10 cm, miệng cốc có đường bo, tay cầm liền thân, không vệt bóng loang khi xoay quanh</td><td>4 tới 6 giờ</td></tr>
</tbody>
</table>
</div>

<p>Để ý cách viết tiêu chí: không có chữ đẹp, không có chữ chuyên nghiệp, chỉ toàn thứ đo được hoặc nhìn thấy được. Một tiêu chí mà hai người chấm ra hai kết quả khác nhau thì không phải tiêu chí.</p>

<figure>
  <img src="assets/basic-trang-17.webp" alt="Trang bài tập 02 dựng chiếc cốc cà phê trong giáo trình Blender cơ bản, sáu bước thao tác và bốn tiêu chí tự chấm" loading="lazy" width="1240" height="1754">
  <figcaption><strong>Tiêu chí cốc cao 9 tới 10 cm có lý do của nó.</strong> Đó là cỡ cốc thật trên bàn bạn, và khi vật đúng cỡ thật thì ánh sáng trong Blender mới hành xử giống đời, đây là chỗ người tự học hay tắc mà không biết tại sao.</figcaption>
</figure>

<p>Mười trang đầu đăng sẵn ở <a href="doc-thu-giao-trinh-blender-co-ban.html">trang đọc thử giáo trình cơ bản</a>, xem thẳng trên web. Còn phân vân chọn tài liệu nào thì đọc bài <a href="blog-sach-hoc-blender-tieng-viet.html">sách học Blender tiếng Việt</a>.</p>

<h2>Ba chỗ người mới chấm sai nhất</h2>

<p>Chấm sai ở đây không phải là chấm nhẹ tay. Thường là chấm nhầm chỗ: ngồi sửa thứ không gây ra vấn đề.</p>

<p><strong style="color:#fff;">Một, chấm màu trước khi chấm dáng.</strong> Vật liệu đẹp che được rất nhiều lỗi hình khối, nên nếu bạn chỉ nhìn bản có màu thì sẽ bỏ qua chỗ sai thật. Luôn tắt vật liệu, về chế độ Solid, rồi mới kết luận.</p>

<p><strong style="color:#fff;">Hai, bỏ qua kích thước thật.</strong> Render trông như đồ nhựa đồ chơi gần như luôn là lỗi scale chứ không phải lỗi vật liệu.</p>

<figure>
  <img src="assets/cam-nang-trang-14.webp" alt="Trang cẩm nang Blender của LXAM nói về lỗi scale sai làm render trông như đồ nhựa và phần color management với AgX" loading="lazy" width="1240" height="1754">
  <figcaption><strong>Khung Điểm tắc màu cam đánh dấu chỗ đa số người tự học dừng lại.</strong> Trong cẩm nang, các khung này nằm rải trong cả 28 chương, và chúng đáng đọc trước cả phần nội dung chính khi bạn đang bí ở một bài tập.</figcaption>
</figure>

<p><strong style="color:#fff;">Ba, chấm ánh sáng khi chưa đủ ba đèn.</strong> Hình trông phẳng thường không phải do đèn yếu mà do thiếu đèn viền, nên vật dính vào nền. Bật từng đèn một và render thử sau mỗi đèn, bạn sẽ biết đèn nào đang gây ra vấn đề.</p>

<figure>
  <img src="assets/basic-trang-24.webp" alt="Trang chương ánh sáng ba điểm trong giáo trình cơ bản, sơ đồ nhìn từ trên xuống với đèn key, fill và rim" loading="lazy" width="1240" height="1754">
  <figcaption><strong>Sơ đồ nhìn từ trên xuống dễ chấm hơn mọi ảnh render.</strong> Vẽ lại sơ đồ đèn của chính bạn trong ba mươi giây, thiếu đèn nào lộ ra ngay, nhanh hơn nhiều so với ngồi kéo thông số từng đèn.</figcaption>
</figure>

<p>Năm lỗi ánh sáng hay gặp nhất, kèm cách sửa từng lỗi, nằm ở bài <a href="blog-5-loi-lighting.html">năm lỗi lighting</a>.</p>

<blockquote><p>Chấm bài không phải để cho điểm. Chấm bài là để gọi tên được chỗ sai. Gọi tên được rồi thì việc sửa thường chỉ còn là chuyện thời gian.</p></blockquote>

<h2>Mười bốn bài tập của cuốn nâng cao chấm theo chuẩn giao khách</h2>

<p>Khi hai bài cơ bản đã qua, tiêu chí cần đổi. Cuốn <a href="cam-nang.html">cẩm nang Blender từ cơ bản tới nâng cao</a> dày 112 trang, 28 chương, 14 bài tập bắt buộc, và tiêu chí của nó viết theo thứ mà một studio kiểm trước khi giao file cho khách: tên vật rõ ràng, scale đã chốt, UV không chồng, render ra đúng tỉ lệ khung đã thống nhất.</p>

<figure>
  <img src="assets/insta360-gimbal-hoc-vien-loc.jpg" alt="Bài của học viên Lộc, gimbal Insta360 dựng lại trong Blender, nửa trái là bản render nửa phải là lưới" loading="lazy" width="1600" height="900">
  <figcaption><strong>Bài của học viên Lộc, cắt đôi để tự chấm.</strong> Cách trình bày nửa render nửa lưới này nên thành thói quen khi bạn nộp bài: người xem chỉ ra được chỗ sai nhanh hơn nhiều, và bạn cũng tự thấy mật độ lưới của mình có đều hay không.</figcaption>
</figure>

<p>Mười một trang của cuốn này đăng ở <a href="doc-thu-cam-nang-blender.html">trang đọc thử cẩm nang</a>. So sánh giữa các định dạng tài liệu nằm ở bài <a href="blog-tai-lieu-hoc-blender-pdf.html">tài liệu học Blender PDF</a>, còn thứ tự học trước sau thì xem <a href="blog-lo-trinh-tu-hoc-blender.html">lộ trình tự học Blender</a>.</p>

<h2>Lịch sáu tuần cho hai bài tập đầu tiên</h2>

<p>Làm bài tập đều quan trọng hơn làm bài tập khó. Lịch dưới đây tính cho người đi làm, mỗi tuần ba tới bốn giờ ngồi máy, và mỗi tuần nộp cho chính mình một lần.</p>

<figure>
  <img src="assets/minh-hoa-bai-tap-blender-co-loi-giai-02.webp" alt="Bảng lịch sáu tuần làm hai bài tập Blender, mỗi tuần một việc, tiêu chí phải đạt và số giờ máy" loading="lazy" width="1600" height="900">
  <figcaption><strong>Tuần 2 và tuần 4 là hai tuần làm lại.</strong> Nghe như mất thời gian, nhưng lần làm lại mới cho biết bạn nhớ được bao nhiêu, và nó thường chỉ tốn một phần ba thời gian lần đầu.</figcaption>
</figure>

<p>Vài quy ước giúp lịch này chạy được:</p>

<ul>
<li>Hết giờ của tuần thì dừng, kể cả khi bài chưa ưng. Ghi chỗ chưa ưng vào một file riêng rồi đi tiếp.</li>
<li>Chấm xong mới được mở bài mới. Chấm trước khi quên, tốt nhất là ngay cuối buổi.</li>
<li>Lưu mỗi tuần một file riêng, đặt tên theo tuần, và giữ lại cả bản xấu. Ảnh trước và sau của cùng một bài nói được nhiều hơn bạn nghĩ.</li>
<li>Mỗi tuần chọn đúng một thứ để làm tốt hơn tuần trước, không sửa tất cả cùng lúc.</li>
</ul>

<p>Nếu bạn còn đang loay hoay ở bước dựng hình, bài <a href="blog-hoc-modeling-3d-tu-dau.html">học modeling 3D từ đâu</a> nói kỹ hơn về thứ tự kỹ năng trong giai đoạn này.</p>

<h2>Khi nào nên nhờ người chấm thay vì tự chấm</h2>

<p>Bảng tự chấm bắt được lỗi đo đếm được: tỉ lệ, scale, lưới, thiếu đèn. Nó không bắt được thứ thuộc về cảm nhận, như bố cục chưa thuyết phục hay chất liệu đúng thông số mà vẫn thấy giả. Dấu hiệu để chuyển sang nhờ người xem bài khá rõ: bạn đã qua hết mọi mục trong bảng, hình vẫn thấy sai ở đâu đó, và bạn không gọi tên được chỗ sai. Lúc đó thêm mười lần tự chấm nữa cũng không ra. Cách rẻ nhất là <a href="hoc-thu.html">học thử một bài Blender miễn phí</a> để có người mở file của bạn ra xem, còn các hệ học dài hơn nằm ở trang <a href="khoa-hoc.html">khoá học 3D Blender</a>.</p>

<p>Tóm lại, bài tập Blender có lời giải không nằm ở một file blend tải về, mà nằm ở bốn bước tự chấm và một bảng tiêu chí viết bằng những thứ đo được. Bắt đầu bằng hai bài trong <a href="giao-trinh-blender-co-ban.html">giáo trình Blender cơ bản</a>, đi đủ sáu tuần, rồi mới tính tới 14 bài trong cuốn nâng cao.</p>
""",
    },
    {
        "slug": "sach-hoc-blender-tieng-viet",
        "title": "Sách học Blender tiếng Việt: nhìn mục lục là biết",
        "desc": "Sách học Blender tiếng Việt nào dạy được bạn thật: cách đọc mục lục trong mười phút, bốn dấu hiệu của một cuốn nghiêm túc và lúc nào sách hết tác dụng.",
        "tag": "Tài liệu",
        "date": "2026-12-25",
        "date_vn": "25/12/2026",
        "read": "11 phút đọc",
        "thumb": "assets/blog-thumb-sach-hoc-blender-tieng-viet.webp",
        "faq": [
            ("Sách học Blender tiếng Việt có theo kịp phần mềm không?",
             "Phần nguyên lý thì có, phần giao diện thì không. Blender ra bản mới hai tới ba lần mỗi năm, nên bất kỳ cuốn sách nào cũng lệch ở phần vị trí nút bấm sau một thời gian. Cách kiểm tra nhanh là lật tới chương màu sắc và render: cuốn còn nói Filmic là mặc định thì nó viết cho bản 3.x trở về trước, cuốn ghi AgX là viết từ bản 4.0 trở đi."),
            ("Nên đọc sách tiếng Việt hay sách tiếng Anh?",
             "Tháng đầu đọc tiếng Việt, sau đó chuyển dần sang tiếng Anh. Lý do đơn giản: giao diện Blender là tiếng Anh, và gần như mọi lời giải cho lỗi bạn gặp đều viết bằng tiếng Anh. Một cuốn sách tiếng Việt tốt sẽ giữ nguyên thuật ngữ gốc trong ngoặc để bạn quen mặt chữ ngay từ đầu, thay vì dịch hết sang tiếng Việt rồi bạn không tra được gì."),
            ("Sách bao nhiêu trang thì đủ cho người mới?",
             "Số trang gần như không nói lên điều gì. Thứ cần đếm là số bài tập bắt buộc và số trang dành cho lộ trình. Cuốn cơ bản của LXAM có 35 trang với hai bài tập và một lộ trình sáu tuần, đủ dùng cho tháng đầu. Một cuốn hai trăm trang mà không có bài nào bắt bạn tự làm thì là sách tra cứu, không phải sách học."),
            ("Mua sách giấy về học Blender có hơn đọc file không?",
             "Hơn ở chỗ bạn không bị phân tâm, kém ở chỗ không tìm được theo chữ và không cập nhật được khi phần mềm đổi. Cách nhiều người dùng hợp lý nhất là giữ file trên máy để tra, và chỉ in ra giấy vài trang hay dùng nhất như bảng phím tắt hoặc trang lộ trình, dán cạnh màn hình."),
            ("Đọc hết một cuốn sách rồi vẫn không dựng được hình thì sao?",
             "Đó là chuyện bình thường và không phải lỗi của cuốn sách. Đọc cho bạn bản đồ, chỉ có giờ ngồi máy mới cho bạn tay nghề. Nếu bạn đã làm hết bài tập mà sản phẩm vẫn thấy sai ở đâu đó không gọi tên được, thì thứ bạn thiếu là người xem bài chứ không phải cuốn sách thứ hai."),
        ],
        "body": """
<p class="lead">Sách học Blender tiếng Việt bây giờ không hiếm, cái hiếm là cuốn đi được với bạn hết một tháng. Phần lớn người mới tải về vài cuốn, đọc chương một của cả vài cuốn, rồi thôi. Bài này đưa ra một cách lọc nhanh: mở mục lục ra đọc mười phút, và bạn gần như biết ngay cuốn đó có dạy được mình hay không, trước khi bỏ ra vài chục giờ.</p>

<p>LXAM tự viết và phát miễn phí hai cuốn tiếng Việt, nên bài có nhắc tới chúng và mọi ảnh chụp bên dưới lấy thẳng từ file thật. Phần tiêu chí thì dùng được cho bất kỳ cuốn nào bạn đang cân nhắc.</p>

<h2>Sách còn đáng đọc khi đã có đầy video không</h2>

<p>Video dạy thao tác tốt hơn sách, không cần tranh cãi chuyện đó. Nhưng video chạy theo nhịp của người quay, và mỗi clip là một mảnh rời. Sách giải quyết đúng hai thứ mà video làm kém: cho bạn biết mình đang đứng ở đâu trong cả quá trình, và cho bạn tra lại một chi tiết trong vài giây.</p>

<div class="table-wrap">
<table>
<thead><tr><th>Việc cần làm</th><th>Sách tiếng Việt</th><th>Video tutorial</th></tr></thead>
<tbody>
<tr><td>Biết học cái gì trước cái gì sau</td><td>Mục lục trả lời ngay</td><td>Phải tự ghép từ nhiều kênh</td></tr>
<tr><td>Nhìn một thao tác tay</td><td>Kém, chỉ có ảnh tĩnh</td><td>Mạnh nhất ở chỗ này</td></tr>
<tr><td>Tra lại một thông số</td><td>Tìm theo chữ, vài giây</td><td>Tua lại cả clip</td></tr>
<tr><td>Tự chấm bài mình vừa làm</td><td>Có tiêu chí viết sẵn nếu sách tốt</td><td>Hầu như không có</td></tr>
<tr><td>Theo kịp phiên bản mới</td><td>Chậm, lệch dần sau mỗi bản</td><td>Nhanh hơn</td></tr>
</tbody>
</table>
</div>

<p>Cách dùng hợp lý là lấy sách làm đường chính, lấy video làm chú thích. Gặp thao tác mà hình tĩnh không đủ hiểu thì mở video đúng chỗ đó rồi quay lại sách. Làm ngược lại, bạn xem hết tối này tới tối khác mà vẫn không biết tuần sau học gì.</p>

<h2>Nhìn mục lục mười phút là biết sách có dạy được bạn không</h2>

<p>Mục lục là chỗ người viết không giấu được gì. Một cuốn viết nghiêm túc sẽ xếp chương theo thứ tự kỹ năng cần có, mỗi phần nối vào phần sau. Một cuốn viết vội thì xếp chương theo menu của phần mềm, hết Mesh tới Modifier tới Shading, đọc xong vẫn không biết bắt đầu từ đâu.</p>

<figure>
  <img src="assets/cam-nang-trang-03.webp" alt="Trang mục lục đầu của cẩm nang Blender Từ Basic lên Master, liệt kê bốn phần đầu từ nền tảng tư duy 3D tới ánh sáng và dựng cảnh" loading="lazy" width="1240" height="1754">
  <figcaption><strong>Nửa đầu mục lục của cuốn nâng cao.</strong> Chú ý thứ tự: tư duy topology nằm ở chương 3, trước cả modeling. Cuốn nào đẩy topology xuống cuối thường là cuốn viết theo trình tự menu, và người học sẽ phải dựng lại từ đầu những gì đã làm trong hai tuần trước đó.</figcaption>
</figure>

<p>Thứ hai, nhìn vào nửa sau của mục lục. Rất nhiều sách dừng lại đúng lúc bạn bấm render. Phần khó nhất của nghề lại nằm sau đó: chọn shot nào để đưa vào portfolio, báo giá ra sao, giao file thế nào cho khách không phải hỏi lại.</p>

<figure>
  <img src="assets/cam-nang-trang-04.webp" alt="Trang mục lục thứ hai của cẩm nang Blender, gồm các phần render, hậu kỳ, chuyển động sản phẩm, portfolio, báo giá và lộ trình sáu tháng" loading="lazy" width="1240" height="1754">
  <figcaption><strong>Nửa sau mới là chỗ phân loại sách.</strong> Dòng tổng kết cuối trang đáng để bạn áp vào mọi cuốn khác: 28 chương nhưng 14 bài tập bắt buộc, tức là cứ hai chương lý thuyết thì có một lần bạn phải tự ngồi làm.</figcaption>
</figure>

<p>Nếu bạn đang phân vân giữa vài lựa chọn, bài <a href="blog-giao-trinh-blender-tieng-viet.html">giáo trình Blender tiếng Việt</a> đi sâu hơn vào việc so các nguồn đang có, còn bài này tập trung vào cách đọc một cuốn đã chọn.</p>

<h2>Bốn dấu hiệu của một cuốn sách học Blender tiếng Việt nghiêm túc</h2>

<p><strong style="color:#fff;">Một, có ký hiệu đánh dấu chỗ dễ tắc.</strong> Người viết đã dạy thật thì biết học viên hay chết ở đâu, và họ sẽ đánh dấu sẵn. Đây là chi tiết nhỏ nhưng nói rất nhiều về việc cuốn sách được viết từ kinh nghiệm hay chép lại từ tài liệu khác.</p>

<figure>
  <img src="assets/cam-nang-trang-08.webp" alt="Trang hướng dẫn cách dùng cẩm nang Blender của LXAM, giải thích bốn ký hiệu điểm tắc, chuẩn production, bài tập và tự chấm" loading="lazy" width="1240" height="1754">
  <figcaption><strong>Bốn ký hiệu dùng xuyên suốt cuốn nâng cao.</strong> Ký hiệu Chuẩn production là thứ ít sách có: nó tách cách người đi làm thật sự làm ra khỏi cách tutorial hay dạy, và hai thứ đó khác nhau nhiều hơn người mới tưởng.</figcaption>
</figure>

<p><strong style="color:#fff;">Hai, nguyên lý được vẽ ra chứ không chỉ tả bằng lời.</strong> Ba phép biến đổi, hệ trục toạ độ, bố cục ba đèn, quy trình UV. Những thứ này tả bằng câu chữ thì ai cũng gật đầu rồi quên, vẽ ra sơ đồ thì nhớ được.</p>

<figure>
  <img src="assets/basic-trang-08.webp" alt="Trang chương 4 giáo trình Blender cơ bản của LXAM vẽ ba trục toạ độ X Y Z và ba phím G R S kèm ví dụ cú pháp lệnh" loading="lazy" width="1240" height="1754">
  <figcaption><strong>Chương 4 của cuốn cơ bản, trang 8.</strong> Chi tiết đáng giá nhất nằm ở khung cảnh báo cuối trang: phóng to vật ở Object Mode mà quên chốt scale sẽ làm Bevel và Array chạy sai, và đây là lỗi người mới mất cả buổi mới tìm ra nguyên nhân.</figcaption>
</figure>

<p><strong style="color:#fff;">Ba, bài tập có tiêu chí chấm.</strong> Không tiêu chí thì đó chỉ là lời đề nghị làm thử, và bạn sẽ sửa mãi một bài rồi chán.</p>

<p><strong style="color:#fff;">Bốn, ảnh minh hoạ lấy từ dự án thật.</strong> Khối lập phương trên nền xám không cho bạn biết đích đến trông ra sao. Một cuốn dùng ảnh dự án đã giao cho khách thì ít nhất người viết có làm nghề.</p>

<h2>Kiểm tra sách viết cho phiên bản Blender nào</h2>

<p>Đây là bước nhiều người bỏ qua, và nó tốn của họ nhiều thời gian nhất. Blender ra bản mới hai tới ba lần mỗi năm: nguyên lý gần như không đổi, nhưng vị trí nút bấm và tên thông số thì đổi liên tục.</p>

<p>Mẹo nhanh: lật thẳng tới chương nói về màu và render, rồi tìm phần View Transform. Cuốn nào còn nói Filmic là mặc định thì nó viết cho bản 3.x trở về trước. Cuốn ghi AgX là viết từ bản 4.0 trở đi. Phần EEVEE cũng vậy, mọi thứ viết trước bản 4.2 đều đã lệch.</p>

<figure>
  <img src="assets/cam-nang-trang-14.webp" alt="Trang cẩm nang Blender giải thích Color Management và so sánh ba chế độ View Transform Standard, Filmic và AgX" loading="lazy" width="1240" height="1754">
  <figcaption><strong>Trang này vừa là nội dung vừa là mốc thời gian.</strong> Một cuốn sách nêu đủ cả ba chế độ và nói rõ AgX mặc định từ bản 4.0 thì bạn biết nó được viết lại gần đây, chứ không phải bản cũ đem đổi bìa.</figcaption>
</figure>

<blockquote><p>Nguyên lý thì sống lâu, nút bấm thì không. Đọc sách cũ để lấy tư duy, nhưng học thao tác thì phải theo bản mình đang cài.</p></blockquote>

<h2>Hai cuốn sách học Blender tiếng Việt LXAM đang phát miễn phí</h2>

<p>Cuốn cơ bản tên Basic Blender Course, 35 trang, 15 chương chia 5 phần, hai bài tập là góc bàn làm việc và cốc cà phê, kèm lộ trình sáu tuần, bảng phím tắt và bảng mười lỗi người mới hay gặp. Nhận bằng cách nhắn chữ BASIC trên page. Trang <a href="giao-trinh-blender-co-ban.html">giáo trình Blender cơ bản</a> mô tả đầy đủ, và bạn xem trước mười trang ở <a href="doc-thu-giao-trinh-blender-co-ban.html">trang đọc thử</a> mà không cần để lại thông tin.</p>

<p>Cuốn nâng cao tên Từ Basic lên Master, 112 trang, 28 chương chia 9 phần, 14 bài tập bắt buộc, lộ trình sáu tháng. Cuốn này nặng về hình sản phẩm thương mại, không dạy nhân vật và không dạy game asset. Nhận bằng cách nhắn chữ CẨM NANG trên page. Chi tiết ở trang <a href="cam-nang.html">cẩm nang Blender từ cơ bản tới nâng cao</a>, đọc thử mười một trang ở <a href="doc-thu-cam-nang-blender.html">trang đọc thử cẩm nang</a>.</p>

<figure>
  <img src="assets/cam-nang-trang-12.webp" alt="Trang mở đầu phần 01 của cẩm nang Blender, ghi thời lượng hai tới ba tuần và liệt kê ba chương bên trong" loading="lazy" width="1240" height="1754">
  <figcaption><strong>Mỗi phần có ghi sẵn thời lượng dự kiến.</strong> Hai tới ba tuần cho riêng phần nền tảng nghe lâu, nhưng đó là con số thật với người học buổi tối; ai hứa cho bạn thành thạo trong một tuần thì nên xem lại.</figcaption>
</figure>

<h2>Đọc thế nào để không bỏ giữa chừng</h2>

<p>Chọn được sách mới xong một nửa. Phần còn lại là nhịp đọc, chỗ phần lớn người tự học hỏng.</p>

<ul>
<li>Chọn một cuốn làm đường chính. Đọc song song ba cuốn thì bạn luôn thấy mình đang thiếu thứ gì đó.</li>
<li>Không đọc quá một chương trước khi mở phần mềm. Đọc hết 112 trang trong hai tối cho cảm giác đã học rất nhiều, tuần sau mở máy ra thì trống rỗng.</li>
<li>Làm bài tập bằng vật thật trước mặt bạn. Cái cốc trên bàn tốt hơn mọi ảnh tham chiếu trên mạng, vì bạn xoay được nó. Chấm xong theo bốn bước trong bài <a href="blog-bai-tap-blender-co-loi-giai.html">bài tập Blender có lời giải</a> rồi mới sang bài kế.</li>
<li>Chốt thời gian cho mỗi phần và chấp nhận bài chưa đẹp. Hết hạn thì đi tiếp, quay lại sửa sau.</li>
<li>Ghi lại chỗ mình tắc vào một file riêng. Sau một tháng, danh sách đó chính là chương trình học cá nhân của bạn.</li>
</ul>

<p>Nếu mốc một tháng trôi qua mà bạn vẫn ngồi được vào máy đều đặn, đó là tín hiệu tốt hơn mọi bài kiểm tra. Lúc đó mới nên tính tới chuyện có người xem bài. Rẻ nhất là <a href="hoc-thu.html">học thử một bài Blender miễn phí</a>, còn các hệ dài hơn nằm ở trang <a href="khoa-hoc.html">khoá học 3D Blender</a>.</p>

<h2>Khi nào sách hết tác dụng</h2>

<p>Ranh giới khá rõ: khi bạn dựng xong một món, thấy nó chưa ổn, nhưng không gọi tên được là hỏng ở tỉ lệ, ở lưới, ở vật liệu hay ở ánh sáng, thì cuốn sách đã làm xong phần việc của nó. Sách cho bạn bản đồ, nó không mở được file của riêng bạn.</p>

<p>Tóm lại, một cuốn sách học Blender tiếng Việt đáng giữ là cuốn có mục lục theo thứ tự kỹ năng, có bài tập kèm tiêu chí chấm, có đánh dấu chỗ dễ tắc và viết cho bản 4.x. Đọc kỹ mục lục mười phút rẻ hơn rất nhiều so với việc đọc nhầm ba tuần. Nếu muốn so thêm các định dạng khác, bài <a href="blog-tai-lieu-hoc-blender-pdf.html">tài liệu học Blender PDF</a> nói kỹ về cách đọc file song song với phần mềm.</p>
""",
    },
    {
        "slug": "tai-giao-trinh-blender-mien-phi",
        "title": "Tải giáo trình Blender miễn phí: lấy ở đâu cho đúng",
        "desc": "Tải giáo trình Blender miễn phí mà không rước về file lỗi thời: nguồn nào đáng tải, nhận hai cuốn tiếng Việt của LXAM ra sao và cần kiểm tra gì sau khi tải.",
        "tag": "Tài liệu",
        "date": "2026-12-23",
        "date_vn": "23/12/2026",
        "read": "10 phút đọc",
        "thumb": "assets/blog-thumb-tai-giao-trinh-blender-mien-phi.webp",
        "faq": [
            ("Tải giáo trình Blender miễn phí có vi phạm bản quyền không?",
             "Không, nếu bạn tải từ nơi chính người viết công bố. Sổ tay chính chủ của Blender, tài liệu do studio hay người dạy phát ra đều thuộc nhóm này. Ngược lại, bản PDF của một cuốn sách đang bán bị chia lại trong nhóm chat thì không, và chúng thường mất hình, thiếu chương và không ai sửa khi nội dung sai."),
            ("Nhận hai cuốn của LXAM bằng cách nào?",
             "Nhắn chữ BASIC trên page để nhận cuốn cơ bản Basic Blender Course, nhắn chữ CẨM NANG để nhận cuốn nâng cao Từ Basic lên Master. Chưa muốn nhắn tin thì hai trang đọc thử trên web cho bạn xem trước mười trang của cuốn cơ bản và mười một trang của cuốn nâng cao."),
            ("Giáo trình miễn phí có kém hơn giáo trình trả tiền không?",
             "Không hẳn. Thứ quyết định là cuốn đó có lộ trình và bài tập hay không, và có viết cho bản Blender bạn đang dùng hay không. Rất nhiều khoá trả phí chỉ là một chồng video, còn một cuốn miễn phí có bài tập bắt buộc lại ép bạn phải tự làm."),
            ("Một lúc tải nhiều giáo trình về để đối chiếu có tốt không?",
             "Không tốt cho tháng đầu. Mỗi cuốn có một thứ tự dạy khác nhau, đọc song song ba cuốn thì bạn luôn thấy mình đang thiếu thứ gì đó và không đi hết được cuốn nào. Chọn một cuốn làm đường chính, các cuốn còn lại để tra cứu khi kẹt."),
            ("Tải về rồi mà không biết mình đang ở đâu thì làm sao?",
             "Đó là dấu hiệu bạn cần một lộ trình chứ không phải thêm một cuốn sách nữa. Lấy lộ trình sáu tuần in cuối cuốn cơ bản làm khung, mỗi tuần nộp cho chính mình một bài. Hết sáu tuần mà vẫn mờ thì lúc đó mới tính tới việc có người xem bài."),
        ],
        "body": """
<p class="lead">Tải giáo trình Blender miễn phí là việc của năm phút. Giữ lại được một cuốn để đi hết một tháng mới là việc khó. Phần lớn người mới tải về năm sáu file trong một tối, mở ra thì hình trong sách một đằng giao diện máy mình một nẻo, thế là bỏ cả đống. Bài này chỉ ra nguồn nào đáng tải, cách nhận hai cuốn tiếng Việt LXAM đang phát miễn phí, và bốn thứ phải kiểm tra trước khi bạn giao một tháng của mình cho một cuốn sách.</p>

<p>Mọi con số về hai cuốn của LXAM trong bài lấy từ file thật, ảnh chụp bên dưới cũng vậy. Phần tiêu chí dùng được cho bất kỳ tài liệu nào bạn tải về. Tải xong rồi thì xem thêm cách chấm một cuốn <a href="blog-sach-hoc-blender-tieng-viet.html">sách học Blender tiếng Việt</a> trước khi dành cả tháng cho nó.</p>

<h2>Tải giáo trình Blender miễn phí ở đâu cho an toàn</h2>

<p>Có bốn nguồn thường gặp. Ba nguồn đầu dùng được, nguồn cuối là nơi người mới mất thời gian nhiều nhất.</p>

<div class="table-wrap">
<table>
<thead><tr><th>Nguồn tải</th><th>Điểm mạnh</th><th>Điểm yếu</th><th>Hợp với ai</th></tr></thead>
<tbody>
<tr><td>Sổ tay chính chủ của Blender</td><td>Luôn đúng phiên bản, đầy đủ nhất, miễn phí vĩnh viễn</td><td>Tiếng Anh, viết kiểu từ điển, không có lộ trình</td><td>Người đã biết mình cần tra gì</td></tr>
<tr><td>Giáo trình của studio hay người dạy</td><td>Có lộ trình, có bài tập, ghi rõ ai viết</td><td>Số lượng ít, mỗi cuốn theo góc nghề của người viết</td><td>Người mới cần thứ tự học</td></tr>
<tr><td>Sách thương mại có chương đọc thử</td><td>Biên tập kỹ, hình minh hoạ chỉn chu</td><td>Phần cho không thường chỉ một hai chương đầu</td><td>Người muốn thử trước khi mua</td></tr>
<tr><td>File PDF trôi nổi trong nhóm chat</td><td>Tải nhanh, không cần đăng ký gì</td><td>Hay mất hình, thiếu chương, không biết của ai và viết năm nào</td><td>Không hợp với ai cả</td></tr>
</tbody>
</table>
</div>

<p>Nguyên tắc gọn nhất: chỉ giữ file mà bạn biết ai viết và viết cho bản Blender nào. Thiếu một trong hai thì xoá, vì bạn sẽ không bao giờ biết chỗ nào trong đó đã sai.</p>

<h2>Hai cuốn giáo trình Blender tiếng Việt LXAM đang phát miễn phí</h2>

<p>Chúng tôi tách làm hai cuốn theo trình độ, vì nhồi cả hai vào một file là cách chắc chắn nhất để người mới bỏ cuộc ở chương bốn.</p>

<p>Cuốn thứ nhất tên Basic Blender Course, dày 35 trang, 15 chương chia thành 5 phần, kèm hai bài tập là góc bàn làm việc và cốc cà phê, cộng lộ trình sáu tuần, bảng phím tắt và bảng mười lỗi người mới hay gặp. Trang khu vực là <a href="giao-trinh-blender-co-ban.html">giáo trình Blender cơ bản</a>, nhận file bằng cách nhắn chữ BASIC trên page. Muốn xem trước thì vào <a href="doc-thu-giao-trinh-blender-co-ban.html">đọc thử giáo trình Blender cơ bản</a>, mười trang trích thẳng từ bản đầy đủ.</p>

<p>Cuốn thứ hai là cẩm nang Từ Basic lên Master, dày 112 trang, 9 phần, 28 chương và 14 bài tập, dành cho người đã qua phần nền. Trang khu vực là <a href="cam-nang.html">tài liệu học Blender tiếng Việt nâng cao</a>, nhận bằng cách nhắn chữ CẨM NANG trên page, hoặc xem trước mười một trang ở <a href="doc-thu-cam-nang-blender.html">trang đọc thử cẩm nang Blender</a>.</p>

<figure>
  <img src="assets/cam-nang-bia-sach.webp" alt="Bìa cẩm nang Master Blender Course của LXAM Studio với ảnh render Mercedes G63 và các nhãn Product Viz, Blender 4.X, Tiếng Việt" loading="lazy" width="1240" height="1755">
  <figcaption><strong>Ba cái nhãn ở đáy bìa mới là thứ đáng nhìn nhất.</strong> Chúng trả lời ba câu hỏi trước khi bạn tải: sách đi nhánh nào, viết cho bản Blender nào, và bằng tiếng gì. Một cuốn không dám ghi ba thứ đó ra bìa thường vì nó đã cũ.</figcaption>
</figure>

<p>Nếu bạn còn đang cân nhắc giữa nhiều nguồn khác nhau, tiêu chí so sánh nằm ở bài <a href="blog-giao-trinh-blender-tieng-viet.html">giáo trình Blender tiếng Việt</a>.</p>

<h2>Kiểm tra bốn thứ ngay sau khi tải về</h2>

<p>Loạt kiểm tra này mất chưa tới năm phút và cứu bạn khỏi việc đi theo một cuốn sai trong ba tuần.</p>

<ul>
<li>Mở mục lục trước. Không có mục lục thì đó là tập ghi chép, không phải giáo trình.</li>
<li>Tìm chữ bài tập. Không có bài nào bắt bạn tự làm thì sách chỉ để đọc cho vui.</li>
<li>Xem sách ghi viết cho bản Blender nào, rồi đối chiếu với bản bạn đang cài.</li>
<li>Lướt nhanh mười trang giữa sách xem hình còn đủ hay đã vỡ khi nén file.</li>
<li>Đặt tên file theo kiểu bl-ten-sach-phien-ban rồi cất vào một thư mục duy nhất, đừng để rải trong Downloads.</li>
</ul>

<figure>
  <img src="assets/basic-trang-03.webp" alt="Trang mục lục giáo trình Blender cơ bản của LXAM chia năm phần từ làm quen tới render, có số trang và hai bài tập" loading="lazy" width="1240" height="1754">
  <figcaption><strong>Mục lục của cuốn cơ bản, trang 3.</strong> Chú ý hai dòng Bài tập 01 và Bài tập 02 nằm xen giữa các chương chứ không dồn vào cuối sách. Đó là dấu hiệu nhanh nhất để biết một cuốn được viết để làm theo chứ không phải để đọc hết.</figcaption>
</figure>

<h2>Tải về rồi mới thấy sách viết cho bản Blender cũ</h2>

<p>Đây là lý do lớn nhất khiến một cuốn tải về thành vô dụng. Phần nguyên lý như topology, bố cục ánh sáng hay quy trình làm việc gần như không đổi theo năm tháng. Phần hỏng là vị trí nút bấm, bảng thông số Principled BSDF sau bản 4.0 và toàn bộ phần EEVEE sau bản 4.2.</p>

<figure>
  <img src="assets/basic-trang-19.webp" alt="Trang chương 09 giáo trình Blender cơ bản về node Principled BSDF, kèm hình sáu quả cầu vật liệu và bảng sáu thông số" loading="lazy" width="1240" height="1754">
  <figcaption><strong>Bảng thông số Principled BSDF ở chương 09, trang 19.</strong> Mở đúng trang này trong cuốn bạn vừa tải rồi so với node thật trong máy. Sai một dòng là sách viết trước bản 4.0, và bạn sẽ phải tự dịch cả phần vật liệu về sau.</figcaption>
</figure>

<p>Tài liệu cũ không phải bỏ đi. Hãy xem nó là sách đọc thêm về nguyên lý, và đừng lấy nó làm đường chính. Cách đọc song song nhiều nguồn mà không loạn nằm ở bài <a href="blog-tai-lieu-hoc-blender-pdf.html">tài liệu học Blender PDF</a>.</p>

<h2>Việc đầu tiên nên làm sau khi tải, trước khi đọc chương một</h2>

<p>Hầu như ai cũng lật thẳng tới chương mình thích. Việc nên làm trước là đọc hết trang hướng dẫn cách dùng sách, vì mỗi cuốn có một bộ ký hiệu riêng cho phím tắt, mẹo nghề và lỗi thường gặp.</p>

<figure>
  <img src="assets/basic-trang-02.webp" alt="Trang lời mở đầu giáo trình Blender cơ bản với ba thẻ cách dùng sách và khung giải thích ký hiệu trong sách" loading="lazy" width="1240" height="1754">
  <figcaption><strong>Trang 2 của cuốn cơ bản, phần cách dùng sách.</strong> Khung ký hiệu cuối trang tiết kiệm nhiều thời gian nhất: khung xanh là mẹo nghề, khung đỏ là lỗi người mới hay gặp. Biết trước hai màu này thì bạn đọc nhanh hơn hẳn từ chương ba trở đi.</figcaption>
</figure>

<blockquote><p>Một cuốn giáo trình chỉ bắt đầu có giá trị từ lần bạn mở nó ra lần thứ hai. Lần đầu ai cũng mở.</p></blockquote>

<h2>Miễn phí không phải chỗ nghẽn của người tự học</h2>

<p>Blender miễn phí, tài liệu miễn phí, video cũng miễn phí. Thế nhưng rất nhiều người cày hai năm vẫn chưa nhận được đồng nào từ 3D. Phần mở đầu cuốn nâng cao nói thẳng chuyện đó ngay từ trang đầu.</p>

<figure>
  <img src="assets/cam-nang-trang-05.webp" alt="Trang lời mở đầu cẩm nang Blender của LXAM nói về ba lý do người tự học không tiến, kèm ảnh Mercedes G63 phía trên" loading="lazy" width="1240" height="1754">
  <figcaption><strong>Ba lý do người tự học dẫm chân, trang 5 cuốn nâng cao.</strong> Lý do thứ ba là cái đắt nhất: bạn thấy hình mình hơi kỳ nhưng không chỉ ra được kỳ ở đâu, rồi sửa mò ba tuần và bỏ file.</figcaption>
</figure>

<p>Một cuốn sách tốt xử lý được hai lý do đầu, vì nó cho bạn nguyên lý và cho bạn đoạn giữa mà tutorial bỏ trống. Lý do thứ ba thì không cuốn nào làm được, vì nó cần một người mở file của bạn ra xem.</p>

<figure>
  <img src="assets/cam-nang-trang-06.webp" alt="Trang cẩm nang Blender giải thích vì sao chọn nhánh 3D sản phẩm và quảng cáo, kèm hai con số 300 giờ tutorial và 0 job trả tiền" loading="lazy" width="1240" height="1754">
  <figcaption><strong>Trang 6 nói rõ cuốn nâng cao chỉ đi một nhánh.</strong> Đây là phần bạn nên đọc trước khi tải: sách làm 3D sản phẩm và quảng cáo, không dạy nhân vật, không dạy game asset. Đi hướng nhân vật thì đây không phải tài liệu cho bạn.</figcaption>
</figure>

<p>Nói cho sòng phẳng: tải giáo trình Blender miễn phí giải quyết được phần kiến thức và thứ tự học, không giải quyết được phần chữa bài. Cách rẻ nhất để thử có người xem bài là <a href="hoc-thu.html">học thử một bài Blender miễn phí</a>. Các hệ dài hơn nằm ở trang <a href="khoa-hoc.html">khoá học 3D Blender</a>.</p>

<p>Còn nếu bạn chưa mở Blender lần nào, đừng vội tính tới học phí. Tải cuốn cơ bản về, đi hết sáu tuần trong lộ trình, rồi nhìn lại hai tấm hình đầu tiên của mình. Một tháng đó trả lời câu hỏi quan trọng hơn mọi lựa chọn tài liệu: bạn có chịu được việc ngồi hàng giờ chỉnh một khung hình hay không.</p>
""",
    },
    {
        "slug": "tai-lieu-hoc-blender-pdf",
        "title": "Tài liệu học Blender PDF: chọn và đọc sao cho đúng",
        "desc": "Tài liệu học Blender PDF nào đáng giữ, bên trong một cuốn tốt có gì, và cách đọc file PDF song song với Blender để kiến thức không trôi sau một tuần.",
        "tag": "Tài liệu",
        "date": "2026-12-21",
        "date_vn": "21/12/2026",
        "read": "11 phút đọc",
        "thumb": "assets/blog-thumb-tai-lieu-hoc-blender-pdf.webp",
        "faq": [
            ("Tài liệu học Blender PDF tiếng Việt tải ở đâu cho an toàn?",
             "Ưu tiên nơi công bố file có tên người viết và ghi rõ viết cho phiên bản Blender nào. Tránh các bản PDF trôi nổi trong nhóm chat vì chúng thường bị mất hình, thiếu chương và không ai sửa khi nội dung sai. Hai cuốn của LXAM nhận trực tiếp qua page, và cả hai đều có trang đọc thử đăng công khai trên web để bạn xem trước khi quyết định."),
            ("Nên bắt đầu bằng file PDF hay bằng video tutorial?",
             "Bắt đầu bằng PDF để lấy thứ tự học, rồi dùng video cho những thao tác cần nhìn tay. Người mới xem video trước thường rơi vào trạng thái làm theo được từng bước nhưng không biết mình đang ở đâu trong cả quá trình, vì mỗi video là một mảnh rời. Một cuốn sách có mục lục giải quyết đúng chỗ đó."),
            ("Đọc file PDF trên điện thoại có học được không?",
             "Đọc hiểu thì được, học thì không. Phần lớn nội dung trong tài liệu học Blender PDF là để bạn vừa đọc vừa làm, mà bạn không dựng hình trên điện thoại. Cách dùng hợp lý là đọc trước trên điện thoại lúc di chuyển, rồi khi ngồi vào máy thì mở lại đúng chương đó và làm bài tập."),
            ("Một cuốn tài liệu Blender PDF bao nhiêu trang là đủ?",
             "Số trang không nói lên gì nhiều, tỉ lệ bài tập mới quan trọng. Cuốn cơ bản của LXAM dày 35 trang nhưng có hai bài tập bắt buộc và một lộ trình sáu tuần, đủ cho tháng đầu. Cuốn nâng cao dày 112 trang với 14 bài tập. Nếu một cuốn dày hai trăm trang mà không có bài nào bắt bạn tự làm, nó là sách tra cứu chứ không phải giáo trình."),
            ("Tài liệu viết cho Blender bản cũ còn tải về được không?",
             "Được, nhưng hãy xem nó là tài liệu đọc thêm. Phần nguyên lý về topology, bố cục ánh sáng và quy trình làm việc gần như không đổi. Phần hỏng là vị trí nút bấm trong giao diện, bảng thông số Principled BSDF sau bản 4.0 và toàn bộ phần EEVEE sau bản 4.2. Người mới đi theo tài liệu cũ sẽ mất phần lớn thời gian chỉ để tìm lại nút."),
        ],
        "body": """
<p class="lead">Tài liệu học Blender PDF nên có trên máy trước khi bạn trả tiền cho bất kỳ khoá học nào, vì một cuốn tử tế cho bạn hai thứ mà người tự học thiếu nhất: thứ tự học và tiêu chuẩn để tự chấm bài. Vấn đề là phần lớn người tải về mười cuốn rồi không đọc hết cuốn nào. Bài này nói rõ loại file PDF nào đáng giữ, bên trong một cuốn tốt có những gì, và cách đọc song song với Blender để kiến thức không trôi mất sau một tuần.</p>

<p>LXAM tự viết và phát miễn phí hai cuốn, nên bài có nhắc tới chúng, ảnh chụp bên dưới lấy thẳng từ file thật. Phần tiêu chí dùng được cho mọi tài liệu. Muốn lọc nhanh trước khi đọc thì xem bài <a href="blog-sach-hoc-blender-tieng-viet.html">sách học Blender tiếng Việt</a>, nói kỹ cách đọc mục lục trong mười phút.</p>

<h2>Tài liệu học Blender PDF khác video ở chỗ nào</h2>

<p>Video dễ vào hơn, nhưng nó chạy theo nhịp của người quay. Một file PDF cho bạn quyền dừng đúng dòng mình chưa hiểu, lật lại trang trước trong hai giây, và quan trọng nhất là in ra được để dán cạnh màn hình.</p>

<div class="table-wrap">
<table>
<thead><tr><th>Tiêu chí</th><th>Tài liệu PDF</th><th>Video tutorial</th><th>Lớp có người kèm</th></tr></thead>
<tbody>
<tr><td>Thứ tự học</td><td>Có mục lục, biết mình đang ở đâu</td><td>Mỗi video một mảnh rời</td><td>Có, và được điều chỉnh theo bạn</td></tr>
<tr><td>Tra lại một chi tiết</td><td>Nhanh nhất, tìm theo chữ</td><td>Phải tua, mất kiên nhẫn</td><td>Phải hỏi lại người dạy</td></tr>
<tr><td>Nhìn thao tác tay</td><td>Yếu, chỉ có ảnh tĩnh</td><td>Mạnh nhất</td><td>Mạnh, lại hỏi được ngay</td></tr>
<tr><td>Sửa bài của bạn</td><td>Không làm được</td><td>Không làm được</td><td>Đây là lý do tồn tại</td></tr>
<tr><td>Chi phí</td><td>Thường miễn phí</td><td>Miễn phí tới trung bình</td><td>Cao nhất</td></tr>
</tbody>
</table>
</div>

<p>Người học nhanh nhất dùng cả hai đúng việc: lấy sách làm bản đồ, lấy video làm kính lúp cho vài thao tác khó.</p>

<figure>
  <img src="assets/basic-trang-29.webp" alt="Trang phụ lục bảng phím tắt Blender trong giáo trình cơ bản của LXAM Studio, chia theo nhóm điều hướng, biến đổi, chọn và modeling" loading="lazy" width="1240" height="1754">
  <figcaption><strong>Phụ lục phím tắt ở trang 29 của cuốn cơ bản.</strong> Đây là trang duy nhất nên in ra giấy ngay hôm đầu, vì hai tuần đầu bạn mất nhiều thời gian cho việc nhớ phím hơn là cho việc dựng hình.</figcaption>
</figure>

<h2>Hai file PDF tiếng Việt LXAM đang phát miễn phí</h2>

<p>Chúng tôi chia theo trình độ, vì nhồi cả hai vào một cuốn là cách chắc chắn nhất để người mới bỏ cuộc ở chương bốn.</p>

<p>Cuốn thứ nhất tên Basic Blender Course, dày 35 trang, 15 chương chia thành 5 phần, đủ để bạn tự dựng, tự lên vật liệu, tự đánh đèn và render ra tấm hình đầu tiên. Kèm theo là hai bài tập bắt buộc, một góc bàn làm việc và một cốc cà phê, cộng lộ trình sáu tuần, bảng phím tắt và bảng mười lỗi người mới hay gặp. Trang khu vực là <a href="giao-trinh-blender-co-ban.html">giáo trình Blender cơ bản</a>, nhận file bằng cách nhắn chữ BASIC trên page.</p>

<figure>
  <img src="assets/basic-bia-sach.webp" alt="Bìa cuốn Basic Blender Course của LXAM Studio với ảnh render Aston Martin DBX màu xanh ngọc" loading="lazy" width="1240" height="1754">
  <figcaption><strong>Bìa cuốn cơ bản, bản dành cho người chưa từng mở Blender.</strong> Ảnh bìa là một dự án automotive đã giao cho khách, đặt ở đó có chủ ý: để bạn thấy đích đến trông ra sao trước khi đọc trang đầu tiên.</figcaption>
</figure>

<p>Chưa muốn làm các bước nhận file thì vào <a href="doc-thu-giao-trinh-blender-co-ban.html">đọc thử giáo trình Blender cơ bản</a>, mười trang trích thẳng từ bản đầy đủ, xem ngay trên web.</p>

<p>Cuốn thứ hai là cẩm nang Từ Basic lên Master, dày 112 trang, 9 phần, 28 chương và 14 bài tập bắt buộc, dành cho người đã qua phần nền: modeling sản phẩm, UV, texturing, ánh sáng, render, hậu kỳ và phần chuyển từ biết dùng phần mềm sang nhận được việc. Trang khu vực là <a href="cam-nang.html">tài liệu học Blender tiếng Việt nâng cao</a>, nhận file bằng cách nhắn chữ CẨM NANG trên page, hoặc xem trước mười một trang ở <a href="doc-thu-cam-nang-blender.html">trang đọc thử cẩm nang Blender</a>.</p>

<figure>
  <img src="assets/cam-nang-bia-sach-v2.webp" alt="Bìa cẩm nang Blender Từ Basic lên Master của LXAM Studio" loading="lazy" width="1240" height="1755">
  <figcaption><strong>Bìa cuốn nâng cao, 112 trang.</strong> Cuốn này nặng về mảng sản phẩm và hình thương mại, không dạy nhân vật và không dạy game asset, nên nếu bạn đi hướng nhân vật thì đây không phải tài liệu cho bạn.</figcaption>
</figure>

<h2>Bên trong một tài liệu học Blender PDF đáng giữ</h2>

<p>Bỏ qua bìa đẹp và số trang, chỉ có ba thứ quyết định một cuốn sách có dùng được hay không.</p>

<p><strong style="color:#fff;">Một, có bản đồ trước khi vào chi tiết.</strong> Giao diện Blender gom mọi thứ vào một cửa sổ, nên người mới thường hoảng ngay buổi đầu. Một cuốn tốt dành hẳn một trang để chỉ ra năm vùng cần biết, thay vì bắt bạn nhớ từng menu.</p>

<figure>
  <img src="assets/basic-trang-06.webp" alt="Trang giáo trình vẽ sơ đồ năm vùng giao diện Blender gồm 3D Viewport, Outliner, Properties, Timeline và Toolbar" loading="lazy" width="1240" height="1754">
  <figcaption><strong>Sơ đồ giao diện ở chương 02, trang 6.</strong> Mẹo nghề in cuối trang này tiết kiệm cho người mới cả buổi: phím tắt chỉ có tác dụng ở vùng con chuột đang nằm, rất nhiều người tưởng phím tắt của mình bị hỏng vì chuyện đó.</figcaption>
</figure>

<p><strong style="color:#fff;">Hai, nguyên lý được vẽ thành sơ đồ, không chỉ tả bằng lời.</strong> Ánh sáng là chỗ phân biệt rõ nhất. Cuốn kém viết hãy đặt đèn key chéo 45 độ rồi thôi. Cuốn tốt vẽ luôn vị trí ba đèn nhìn từ trên xuống, kèm kết quả tương ứng ngay đầu chương.</p>

<figure>
  <img src="assets/basic-trang-24.webp" alt="Trang giáo trình vẽ sơ đồ ánh sáng ba điểm nhìn từ trên xuống với đèn key, fill và rim quanh vật thể" loading="lazy" width="1240" height="1754">
  <figcaption><strong>Sơ đồ ba đèn ở chương 13, trang 24.</strong> Chi tiết đáng chú ý là lời dặn bật từng đèn một và render thử sau mỗi đèn, vì bật cả ba cùng lúc thì bạn không bao giờ biết đèn nào đang gây ra vấn đề.</figcaption>
</figure>

<p><strong style="color:#fff;">Ba, có bảng tra cứu để quay lại.</strong> Bảng thông số, bảng phím tắt, bảng lỗi thường gặp. Đây là phần bạn dùng nhiều nhất sau khi đã đọc xong, và cũng là phần phân biệt một cuốn giáo trình với một tập ghi chép.</p>

<blockquote><p>Một cuốn sách hay không phải cuốn bạn đọc hết trong hai tối. Là cuốn bạn còn mở lại ở tháng thứ ba, khi đã quên mất Roughness bằng 0 nghĩa là gì.</p></blockquote>

<h2>Lộ trình sáu tuần đi kèm file PDF cơ bản</h2>

<p>Phần nhiều tài liệu dừng ở chỗ liệt kê kiến thức rồi để người đọc tự xoay. Cuối cuốn cơ bản có hẳn một lộ trình sáu tuần, mỗi tuần một bài tập cụ thể, vì mỗi ngày một tiếng đều đặn cho kết quả tốt hơn mười tiếng dồn vào cuối tuần rồi nghỉ luôn.</p>

<figure>
  <img src="assets/basic-trang-30.webp" alt="Trang lộ trình sáu tuần trong giáo trình Blender cơ bản, mỗi tuần gắn với một nhóm kiến thức và một bài tập" loading="lazy" width="1240" height="1754">
  <figcaption><strong>Lộ trình sáu tuần ở trang 30.</strong> Để ý cột bên phải: mỗi tuần đều có một thứ phải nộp cho chính mình, tuần cuối là một tấm hình đủ chất lượng đăng vào hồ sơ.</figcaption>
</figure>

<p>Nếu quỹ thời gian của bạn khác, cách chia giờ cho từng mức được viết kỹ hơn trong bài <a href="blog-lo-trinh-tu-hoc-blender.html">lộ trình tự học Blender</a>, dùng chung được với bất kỳ cuốn giáo trình nào.</p>

<p>Chưa biết nên lấy file ở đâu cho an toàn thì xem bài <a href="blog-tai-giao-trinh-blender-mien-phi.html">tải giáo trình Blender miễn phí</a>, trong đó có bốn thứ nên kiểm tra ngay sau khi tải. Riêng phần dựng hình, thứ tự học được tách riêng ở bài <a href="blog-giao-trinh-modeling-trong-blender.html">giáo trình modeling trong Blender</a>.</p>

<h2>Đọc file PDF thế nào để kiến thức ở lại</h2>

<p>Đây là phần ít tài liệu nào nói tới, dù nó quyết định kết quả nhiều hơn cả nội dung sách. Cuốn nâng cao của chúng tôi mở đầu bằng đúng ba quy tắc dưới đây.</p>

<figure>
  <img src="assets/cam-nang-trang-07.webp" alt="Trang hướng dẫn cách dùng cẩm nang Blender với ba quy tắc đọc tới đâu làm tới đó, làm lại ba lần và ghi nhật ký lỗi" loading="lazy" width="1240" height="1754">
  <figcaption><strong>Ba quy tắc đọc, đặt ở trang đầu cuốn nâng cao.</strong> Quy tắc ghi nhật ký lỗi là thứ người học hay bỏ qua nhất, nhưng sau ba tháng nó cho bạn một tài liệu còn hợp với bạn hơn cả cuốn sách gốc.</figcaption>
</figure>

<p>Rút gọn thành danh sách kiểm tra cho mỗi buổi ngồi vào máy:</p>

<ul>
<li>Chỉ đọc tối đa một chương trước khi mở Blender lên.</li>
<li>Làm bài tập của chương đó bằng một vật thật trên bàn, không chép nguyên vật trong sách.</li>
<li>Làm lại lần hai mà không nhìn sách, để lộ ra chỗ mình chưa thực sự hiểu.</li>
<li>Mỗi lần kẹt quá mười lăm phút thì ghi ba dòng: hiện tượng, nguyên nhân, cách sửa.</li>
<li>Đặt hạn cho mỗi bài, hết hạn thì cất đi và đi tiếp, đừng sửa mãi một bài.</li>
</ul>

<p>Nhịp này hợp với người đi làm: một chương đọc, một buổi làm, một bài tập nộp cho chính mình. Tiêu chí chọn giữa các nguồn khác nhau nằm ở bài <a href="blog-giao-trinh-blender-tieng-viet.html">giáo trình Blender tiếng Việt</a>.</p>

<h2>Chỗ một file PDF không làm được</h2>

<p>Sách nói được tiêu chuẩn, nhưng không mở file của bạn ra để kiểm tra. Chương đầu cuốn nâng cao bắt bạn đặt đơn vị đo về milimet trước khi dựng bất cứ thứ gì, vì sai đơn vị thì chiều sâu trường ảnh, cường độ sáng và tán xạ dưới bề mặt đều sai theo. Thứ sách không làm được là nhắc bạn vào tuần thứ tư, khi bạn mở file mới và quên mất.</p>

<figure>
  <img src="assets/cam-nang-trang-13.webp" alt="Trang chương một cẩm nang Blender hướng dẫn thiết lập đơn vị đo trong Scene Properties theo chuẩn production" loading="lazy" width="1240" height="1754">
  <figcaption><strong>Phần thiết lập đơn vị đo ở chương 01 cuốn nâng cao.</strong> Đây là loại lỗi không báo lỗi: file vẫn mở, vẫn render ra hình, chỉ có ánh sáng và tỉ lệ là sai, và thường ba tuần sau bạn mới nhận ra.</figcaption>
</figure>

<p>Dấu hiệu bạn chạm trần của việc đọc sách rất dễ nhận: dựng xong một món, thấy không ổn, nhưng không nói được là do tỉ lệ, do lưới, do vật liệu hay do ánh sáng. Lúc đó thứ bạn cần là một người xem bài. Cách rẻ nhất để thử là <a href="hoc-thu.html">học thử một bài Blender miễn phí</a>, trước khi tính tới học phí. Các hệ dài hơn nằm ở trang <a href="khoa-hoc.html">khoá học 3D Blender</a>.</p>

<p>Còn nếu bạn chưa mở Blender lần nào, đừng vội. Tải tài liệu học Blender PDF cơ bản về, dành một tháng đi hết sáu tuần trong lộ trình. Một tháng đó trả lời được câu hỏi quan trọng hơn mọi lựa chọn tài liệu: bạn có chịu được việc ngồi hàng giờ chỉnh một khung hình hay không.</p>
""",
    },
    {
        "slug": "giao-trinh-blender-tieng-viet",
        "title": "Giáo trình Blender tiếng Việt: chọn sao cho đúng",
        "desc": "Giáo trình Blender tiếng Việt nào còn dùng được, loại nào đã lỗi thời theo phiên bản, và cách đọc một cuốn tài liệu sao cho không bỏ cuộc ở tuần thứ ba.",
        "tag": "Tài liệu",
        "date": "2026-12-19",
        "date_vn": "19/12/2026",
        "updated": "2026-12-24",
        "updated_vn": "24/12/2026",
        "read": "11 phút đọc",
        "thumb": "assets/blog-thumb-giao-trinh-blender-tieng-viet.webp",
        "faq": [
            ("Giáo trình Blender tiếng Việt nào đang đáng đọc nhất?",
             "Không có một cuốn duy nhất đúng cho mọi người. Tiêu chí thực tế là ba thứ: viết cho Blender 4.x trở lên, có bài tập bắt buộc chứ không chỉ mô tả nút bấm, và có ảnh từ dự án thật để bạn biết đích đến trông ra sao. Bản của LXAM là một lựa chọn, nhưng bạn nên lấy ba tiêu chí trên áp vào bất kỳ tài liệu nào trước khi bỏ ra vài chục giờ."),
            ("Tài liệu học Blender bản PDF tiếng Việt có đủ để tự học không?",
             "Đủ cho phần nền. Một cuốn giáo trình tốt cho bạn thứ tự học và tiêu chuẩn để tự chấm bài, đó là hai thứ người tự học thiếu nhất. Cái nó không làm được là mở file của riêng bạn và chỉ ra chỗ sai. Khi bạn đã dựng được vài món mà không tự biết chúng hỏng ở đâu, lúc đó giáo trình hết tác dụng."),
            ("Tài liệu viết cho Blender 2.8 hay 3.x còn dùng được không?",
             "Dùng được một phần. Nguyên tắc về topology, bố cục ánh sáng và quy trình làm việc gần như không đổi. Phần hỏng là vị trí các mục trong giao diện, thông số của Principled BSDF sau bản 4.0 và toàn bộ phần EEVEE sau bản 4.2. Nếu bạn mới học, đi theo tài liệu cũ sẽ tốn rất nhiều thời gian tìm lại nút bấm."),
            ("Giáo trình Blender tiếng Việt của LXAM có mất phí không?",
             "Không. Bạn follow page LXAM Studio, share một reel, rồi nhắn tin chữ CẨM NANG để nhận file PDF. Nếu chưa muốn làm các bước đó, trang đọc thử đăng sẵn mười một trang trích thẳng từ bản đầy đủ, xem trực tiếp trên web, không cần để lại thông tin."),
            ("Nên đọc hết giáo trình rồi mới mở Blender, hay vừa đọc vừa làm?",
             "Vừa đọc vừa làm, và đừng đọc quá một chương trước khi ngồi vào máy. Đọc hết một cuốn 112 trang trong hai buổi tối cho cảm giác đã học rất nhiều, nhưng tuần sau mở Blender ra bạn sẽ không nhớ được bao nhiêu. Kiến thức 3D chỉ dính lại sau khi tay bạn đã làm sai một lần."),
        ],
        "body": """
<p class="lead">Giáo trình Blender tiếng Việt đang là thứ nhiều người tìm nhất trước khi đóng tiền học bất cứ đâu, và cũng là thứ dễ chọn sai nhất. Phần lớn tài liệu đang trôi nổi trên các nhóm được viết cho những phiên bản Blender đã cũ ba tới bốn thế hệ, nên người học mới mất phần lớn thời gian đi tìm lại cái nút mà sách nói là nằm ở đó. Bài này nói rõ các loại tài liệu hiện có, cách kiểm tra một cuốn trước khi bỏ thời gian vào nó, và cách đọc để không bỏ cuộc ở tuần thứ ba.</p>

<p>Chúng tôi dạy Blender và cũng tự viết một bộ tài liệu, nên sẽ nói luôn: bài này có phần giới thiệu cuốn của LXAM. Phần còn lại là tiêu chí dùng được cho mọi cuốn, kể cả khi bạn không đọc cuốn của chúng tôi.</p>

<h2>Giáo trình Blender tiếng Việt hiện có mấy loại</h2>

<p>Gọi chung là tài liệu, nhưng bốn nhóm dưới đây phục vụ bốn mục đích khác hẳn nhau. Chọn nhầm nhóm là lý do thường gặp khiến người ta thấy mình học mãi không tiến.</p>

<div class="table-wrap">
<table>
<thead><tr><th>Loại tài liệu</th><th>Mạnh ở đâu</th><th>Yếu ở đâu</th><th>Hợp với ai</th></tr></thead>
<tbody>
<tr><td>Bản dịch tài liệu chính thức của Blender</td><td>Chính xác, mô tả đúng từng tính năng</td><td>Dịch chưa đầy đủ, viết theo kiểu tra cứu nên không có thứ tự học</td><td>Người đã biết việc, cần tra một tính năng cụ thể</td></tr>
<tr><td>Ebook dịch lại từ sách nước ngoài</td><td>Nội dung bài bản, có hệ thống</td><td>Thường chậm hơn bản gốc vài năm, ví dụ không liên quan tới thị trường Việt</td><td>Người đọc tốt tiếng Việt và chấp nhận phần mềm trong sách khác bản mình đang dùng</td></tr>
<tr><td>Tổng hợp ghi chép khoá học, bản PDF trôi nổi</td><td>Miễn phí, dễ tìm</td><td>Không rõ nguồn, mất hình, thiếu chương, không ai sửa khi sai</td><td>Thật ra không hợp với ai, chỉ nên dùng để đọc tham khảo một mục</td></tr>
<tr><td>Giáo trình do studio trong nước tự viết</td><td>Bám phiên bản hiện hành, ví dụ lấy từ job thật, có bài tập</td><td>Mang quan điểm riêng của nơi viết, thường gắn với dịch vụ của họ</td><td>Người mới cần một thứ tự học rõ ràng từ đầu</td></tr>
</tbody>
</table>
</div>

<p>Điểm chung của ba nhóm đầu là chúng mô tả phần mềm. Nhóm thứ tư cố gắng mô tả nghề. Khác biệt đó quan trọng hơn vẻ ngoài của file PDF rất nhiều, vì thứ làm người tự học kẹt lại không phải là thiếu thông tin về nút bấm, mà là không biết nên học cái gì trước cái gì.</p>

<figure>
  <img src="assets/minh-hoa-giao-trinh-blender-tieng-viet-01.webp" alt="Sơ đồ xếp bốn nhóm giáo trình Blender tiếng Việt trên trục từ mô tả phần mềm tới mô tả nghề, kèm chỗ hụt của từng nhóm" loading="lazy" width="1600" height="900">
  <figcaption><strong>Bốn nhóm xếp theo mức độ gần với nghề.</strong> Chỗ hụt ghi ở đáy mỗi ô mới là thứ đáng nhớ: nhóm 3 không thiếu kiến thức, nó thiếu người chịu trách nhiệm khi nội dung sai, nên bạn không bao giờ biết chỗ nào trong file đó đang dạy sai mình.</figcaption>
</figure>

<h2>Vì sao phần lớn tài liệu tiếng Việt trôi nổi đã lỗi thời</h2>

<p>Blender đổi nhanh hơn tốc độ viết sách. Có ba mốc làm hỏng gần hết tài liệu cũ, và bạn nên nhớ ba mốc này để tự chấm bất kỳ cuốn nào.</p>

<p><strong style="color:#fff;">Mốc một, bản 2.8.</strong> Toàn bộ giao diện và phím tắt được làm lại. Mọi tài liệu viết cho 2.79 trở về trước coi như chỉ còn giá trị về nguyên tắc, không còn giá trị thao tác. Nếu ảnh chụp màn hình trong sách có nền xám và thanh công cụ bên trái kiểu cũ, bỏ qua.</p>

<p><strong style="color:#fff;">Mốc hai, bản 4.0.</strong> Principled BSDF được viết lại, nhóm thông số đổi tên và đổi cách tổ chức. Một cuốn sách dạy chỉnh vật liệu theo bảng thông số cũ sẽ khiến bạn ngồi dò từng ô mà không ra kết quả giống ảnh minh hoạ.</p>

<p><strong style="color:#fff;">Mốc ba, bản 4.2.</strong> EEVEE được thay bằng thế hệ mới. Phần render thời gian thực trong tài liệu cũ gần như phải đọc lại từ đầu, vì cách xử lý bóng đổ, khúc xạ và ánh sáng gián tiếp đã khác.</p>

<figure>
  <img src="assets/minh-hoa-giao-trinh-blender-tieng-viet-02.webp" alt="Dòng thời gian ba mốc phiên bản Blender 2.8, 4.0 và 4.2 với phần nội dung sách cũ chết ở từng mốc và danh sách phần không đổi" loading="lazy" width="1600" height="900">
  <figcaption><strong>Ba mốc, và dấu hiệu nhận ra ngay trong sách.</strong> Dòng dưới cùng là phần đáng giữ lại của tài liệu cũ: topology, bố cục ba đèn và quy trình giao file không đổi theo phiên bản, nên một cuốn 2019 vẫn đáng đọc nếu bạn chỉ lấy đúng những phần đó.</figcaption>
</figure>

<blockquote><p>Nguyên tắc thì sống lâu, nút bấm thì không. Một cuốn giáo trình tốt dành phần lớn số trang cho nguyên tắc, và chỉ dùng nút bấm để minh hoạ.</p></blockquote>

<p>Cách kiểm tra một cuốn ngay từ mục lục nằm trong bài <a href="blog-sach-hoc-blender-tieng-viet.html">sách học Blender tiếng Việt</a>, còn cách chấm bài sau khi làm xong thì xem <a href="blog-bai-tap-blender-co-loi-giai.html">bài tập Blender có lời giải</a>. Điều này không có nghĩa tài liệu cũ là rác. Phần nói về topology, về bố cục ba đèn, về cách đọc tham chiếu, về quy trình từ brief tới file giao khách gần như không đổi theo phiên bản. Nhưng với người mới, tỉ lệ thời gian mất vào việc tìm lại giao diện quá lớn, nên vẫn nên bắt đầu bằng một tài liệu viết cho 4.x.</p>

<h2>Bảy câu hỏi nên đặt cho một cuốn giáo trình trước khi đọc</h2>

<p>Danh sách kiểm tra dưới đây mất khoảng năm phút để chạy qua, và nó tiết kiệm cho bạn hàng chục giờ đọc nhầm.</p>

<ul>
<li>Sách viết cho phiên bản Blender nào, có ghi rõ ở đầu hay không. Không ghi là dấu hiệu xấu.</li>
<li>Có mục lục theo thứ tự kỹ năng, hay chỉ là danh sách công cụ xếp theo menu của phần mềm.</li>
<li>Có bài tập bắt buộc sau mỗi phần không, và bài tập có tiêu chí chấm hay chỉ là lời đề nghị làm thử.</li>
<li>Ảnh minh hoạ lấy từ dự án thật hay chỉ là khối lập phương trên nền xám.</li>
<li>Có nói chỗ nào nên dừng lại làm cho chắc, hay cuốn nào cũng chạy một mạch tới hết.</li>
<li>Người viết có đang làm nghề không, và có cách liên hệ lại khi bạn vướng hay không.</li>
<li>Có phần nói về việc đi từ biết phần mềm sang nhận được việc, hay dừng ở lúc bấm render.</li>
</ul>

<figure>
  <img src="assets/basic-trang-09.webp" alt="Trang bài tập 01 trong giáo trình Blender cơ bản của LXAM, dựng một góc bàn làm việc bằng khối hộp, kèm khung tự chấm bốn tiêu chí" loading="lazy" width="1240" height="1754">
  <figcaption><strong>Câu hỏi thứ ba nhìn vào đây là ra ngay.</strong> Khung Tự chấm ở nửa dưới trang mới là thứ phân biệt bài tập thật với lời đề nghị làm thử: có tiêu chí thì bạn biết lúc nào được đi tiếp, không có thì bạn sẽ sửa mãi một bài rồi chán.</figcaption>
</figure>

<p>Một cuốn đạt năm trên bảy câu là đã dùng tốt. Nếu một cuốn trượt cả câu đầu và câu thứ ba, tức là không rõ phiên bản và không có bài tập, bạn nên bỏ qua dù nó dày bao nhiêu trang.</p>

<h2>Bên trong giáo trình Blender tiếng Việt của LXAM</h2>

<p>Chúng tôi phát miễn phí hai cuốn, chia theo trình độ. Người chưa từng mở Blender bắt đầu ở cuốn <a href="giao-trinh-blender-co-ban.html">giáo trình Blender cơ bản</a>, dày 35 trang, 15 chương, kèm lộ trình sáu tuần và bảng phím tắt in ra dán cạnh màn hình, và cũng có mười trang <a href="doc-thu-giao-trinh-blender-co-ban.html">đọc thử giáo trình Blender cơ bản</a> xem thẳng trên web. Đi hết cuốn đó thì sang bản <a href="cam-nang.html">giáo trình Blender tiếng Việt</a> dày 112 trang, cũng là một file PDF đọc offline, viết theo Blender 4.x. Nội dung chia chín phần, 28 chương và 14 bài tập bắt buộc, xếp theo thứ tự kỹ năng chứ không theo thứ tự menu: nền tảng và tư duy 3D trước, rồi modeling sản phẩm, UV và texturing, ánh sáng, render, hậu kỳ, chuyển động, và phần cuối nói về chuyện chuyển từ người biết dùng phần mềm sang người kiếm được tiền bằng nghề.</p>

<p>Hai thứ chúng tôi cố làm khác so với tài liệu thông thường. Thứ nhất, mỗi phần đều gắn với ảnh của dự án đã giao cho khách, kể cả những chỗ phải làm lại, để bạn thấy tiêu chuẩn thật trông ra sao chứ không phải một quả donut.</p>

<figure>
  <img src="assets/vplas-exploded-view-blender.jpg" alt="Cảnh exploded view tách rời các chi tiết sản phẩm VPLAS dựng trong Blender" loading="lazy" width="1600" height="900">
  <figcaption><strong>Một cảnh exploded view trong dự án VPLAS đã giao cho khách.</strong> Cảnh tách rời là bài khó chịu nhất trong cuốn nâng cao, vì mỗi chi tiết bay ra đều lộ mặt trong, chỗ nào lưới ẩu hay thiếu vát mép là thấy ngay khi đèn quét qua.</figcaption>
</figure>

<p>Thứ hai, có một bản đồ năng lực sáu cấp để bạn tự định vị mình đang ở đâu, vì phần lớn người tự học không biết mình đang thiếu gì.</p>

<figure>
  <img src="assets/cam-nang-trang-09.webp" alt="Trang bản đồ năng lực trong cẩm nang Blender của LXAM với các cấp chưa bắt đầu, người dùng, thợ và artist kèm dấu hiệu nhận biết" loading="lazy" width="1240" height="1754">
  <figcaption><strong>Bản đồ năng lực đặt ở đầu cuốn nâng cao, trước cả chương một.</strong> Thứ đáng đọc là dòng Dấu hiệu in nghiêng dưới mỗi cấp. Phần lớn người tự học nhận ra mình đang ở cấp 1 chứ không phải cấp 2 như vẫn tưởng, và đó là lý do họ mãi không qua được vòng gửi hồ sơ.</figcaption>
</figure>

<p>Phần nào cũng có chỗ yếu, nên nói luôn. Cuốn này nặng về mảng sản phẩm và hình thương mại, không dạy nhân vật, không dạy game asset, phần animation chỉ đủ cho một shot quảng cáo chứ không phải phim. Nếu bạn muốn đi hướng nhân vật, nó không phải tài liệu cho bạn.</p>

<p>Danh sách những gì nên có bên trong một file, kèm ảnh chụp từng trang, nằm ở bài <a href="blog-tai-lieu-hoc-blender-pdf.html">tài liệu học Blender PDF</a>, còn nguồn nào đáng lấy file về thì xem bài <a href="blog-tai-giao-trinh-blender-mien-phi.html">tải giáo trình Blender miễn phí</a>. Nếu chưa muốn làm mấy bước để nhận file, trang <a href="doc-thu-cam-nang-blender.html">đọc thử cẩm nang Blender</a> đăng sẵn mười một trang trích thẳng từ bản đầy đủ, gồm mục lục, lời mở đầu và ba trang đầu của phần một. Xem được ngay trên web, không cần để lại thông tin. Đọc mục lục thôi cũng đủ để bạn quyết định có hợp hay không.</p>

<h2>Đọc một cuốn giáo trình thế nào để không bỏ cuộc</h2>

<p>Đây là phần ít tài liệu nào nói tới, dù nó quyết định kết quả nhiều hơn cả nội dung sách. Nhịp dùng được với phần lớn người đi làm chỉ gồm ba việc lặp lại mỗi tuần.</p>

<ul>
<li>Một chương đọc, không hơn, kể cả khi đang hứng.</li>
<li>Một buổi ngồi làm lại đúng chương đó trong Blender, không mở sách ra chép.</li>
<li>Một bài tập tự chấm theo tiêu chí có sẵn, chấm xong thì đi tiếp dù chưa ưng.</li>
</ul>

<h3>Đừng đọc quá một chương trước khi mở phần mềm</h3>

<p>Đọc liền ba chương cho cảm giác tiến nhanh, nhưng tuần sau mở Blender bạn sẽ không nhớ nổi thao tác nào. Kiến thức 3D dính lại sau khi tay đã làm sai một lần, không phải sau khi mắt đã đọc qua. Nhịp dùng được với phần lớn người đi làm là một chương đọc, một buổi làm, một bài tập nộp cho chính mình.</p>

<h3>Làm bài tập bằng vật thật trước mặt bạn</h3>

<p>Thay vì dựng lại đúng vật trong sách, hãy lấy một món trên bàn: hộp sữa, cái tai nghe, cái điều khiển. Dựng theo đúng kỹ thuật của chương vừa đọc. Cách này buộc bạn phải tự quyết định thay vì chép theo, và nó cũng cho bạn một bộ ảnh riêng để sau này đưa vào hồ sơ.</p>

<figure>
  <img src="assets/basic-trang-17.webp" alt="Trang bài tập 02 dựng một chiếc cốc cà phê trong giáo trình Blender cơ bản của LXAM, sáu bước thao tác và khung tự chấm" loading="lazy" width="1240" height="1754">
  <figcaption><strong>Bài tập cốc cà phê, trang 17 cuốn cơ bản.</strong> Để ý dòng tự chấm thứ hai: miệng cốc phải có độ dày. Người mới hay để miệng cốc mỏng bằng không, và đó là lỗi khiến một bài trông giả ngay cả khi ánh sáng đã đẹp.</figcaption>
</figure>

<h3>Chốt thời gian cho mỗi phần, và chấp nhận bài chưa đẹp</h3>

<figure>
  <img src="assets/cam-nang-trang-11.webp" alt="Trang lộ trình chín phần trong cẩm nang Blender của LXAM, bảng ghi thời lượng và cấp đạt được cho từng phần" loading="lazy" width="1240" height="1754">
  <figcaption><strong>Bảng thời lượng cho từng phần, trang 11 cuốn nâng cao.</strong> Con số đáng chú ý nằm ở dưới bảng: khoảng cách giữa sáu tháng có lộ trình và hai mươi tư tháng tự mò không nằm ở tài nguyên, nó nằm ở chỗ có ai chốt hạn cho bạn hay không.</figcaption>
</figure>

<p>Người tự học hay kẹt ở chỗ sửa mãi một bài vì thấy chưa giống ảnh trong sách. Đặt hạn cho mỗi bài tập, hết hạn thì cất đi và đi tiếp. Quay lại bài đó sau hai tháng, bạn sẽ tự nhìn ra chỗ sai mà hôm nay chưa thấy. Thứ tự và cách chia giờ cho từng mức quỹ thời gian được viết kỹ trong bài <a href="blog-lo-trinh-tu-hoc-blender.html">lộ trình tự học Blender</a>, dùng chung được với bất kỳ cuốn giáo trình nào.</p>

<h2>Khi nào giáo trình hết tác dụng</h2>

<p>Tài liệu giải quyết được hai thứ: thứ tự học và tiêu chuẩn để bạn tự chấm bài. Nó không giải quyết được điều thứ ba, là nhìn vào file của riêng bạn và nói chỗ nào sai. Dấu hiệu bạn đã chạm trần của việc đọc sách thường rất rõ: bạn dựng xong một món, thấy nó không ổn, nhưng không nói được là do tỉ lệ, do lưới, do vật liệu hay do ánh sáng.</p>

<figure>
  <img src="assets/minh-hoa-giao-trinh-blender-tieng-viet-03.webp" alt="Bảng bốn nghi can khi hình render không ổn gồm tỉ lệ, lưới, vật liệu và ánh sáng, mỗi nghi can kèm dấu hiệu và một phép thử" loading="lazy" width="1600" height="900">
  <figcaption><strong>Bốn nghi can và phép thử tự chạy được cho từng cái.</strong> Phép thử số ba là cái đáng làm trước nhất: thay cả cảnh bằng vật liệu xám trung tính, nếu hình vẫn kỳ thì vấn đề nằm ở lưới hoặc ánh sáng chứ không phải ở vật liệu, và bạn vừa loại được một nghi can trong năm phút.</figcaption>
</figure>

<p>Tới lúc đó có hai đường. Một là tìm người xem bài, dù chỉ vài buổi. Hai là vào một lớp có lộ trình, nếu bạn thấy mình cần nhịp ép từ bên ngoài. Nếu còn phân vân chưa biết mình thuộc nhóm nào, cách rẻ nhất là <a href="hoc-thu.html">học thử một bài Blender miễn phí</a> để xem cách người khác sửa bài của bạn có đáng tiền với bạn hay không, trước khi tính tới học phí. Các hệ dài hơn cùng mức phí hiện hành nằm ở trang <a href="khoa-hoc.html">khoá học 3D Blender</a>.</p>

<p>Còn nếu bạn chưa từng mở Blender lần nào, đừng vội tới bước đó. Dành một tháng đi theo cuốn <a href="giao-trinh-blender-co-ban.html">giáo trình Blender cơ bản cho người mới</a> và bài <a href="blog-hoc-do-hoa-3d-tu-con-so-0.html">học đồ hoạ 3D từ con số 0</a>, xem mình có thật sự chịu được việc ngồi hàng giờ chỉnh một khung hình hay không. Câu trả lời đó quan trọng hơn mọi lựa chọn giáo trình.</p>
""",
    },
    {
        "slug": "khoa-hoc-blender-nang-cao",
        "title": "Khoá học Blender nâng cao: đi tiếp sau basic",
        "desc": "Khoá học Blender nâng cao dạy gì, khi nào bạn đủ nền để vào, ba tháng nên chia ra sao, và bốn sai lầm làm người học mắc kẹt mãi ở vùng giữa.",
        "tag": "Lộ trình",
        "date": "2026-12-18",
        "date_vn": "18/12/2026",
        "read": "11 phút đọc",
        "thumb": "assets/blog-thumb-khoa-hoc-blender-nang-cao.webp",
        "faq": [
            ("Khi nào thì nên vào khoá học Blender nâng cao?",
             "Khi bạn dựng xong một vật thể có tham chiếu thật mà không mở hướng dẫn, đặt được ba đèn và giải thích được từng đèn làm gì. Nếu còn phải tra phím tắt giữa chừng thì chưa nên, vì phần nâng cao giả định thao tác đã thành phản xạ và sẽ dồn thời gian cho phần ra quyết định."),
            ("Khoá học Blender nâng cao kéo dài bao lâu?",
             "Khoảng ba tháng nếu bạn giữ được tám tới mười hai giờ mỗi tuần. Đây là ước lượng từ nhịp học của học viên LXAM, không phải cam kết. Người đi làm toàn thời gian thường cần bốn tới năm tháng cho cùng khối lượng đó, và như vậy vẫn hợp lý."),
            ("Phần nâng cao có bắt buộc phải học kèm không?",
             "Không bắt buộc, nhưng đây là chặng mà việc được chữa bài có giá trị cao nhất. Ở phần basic, cái sai thường rõ và tự thấy được. Ở phần nâng cao, cái sai nằm ở lựa chọn ánh sáng hoặc bố cục, thứ bạn phải có người chỉ mới nhận ra được."),
            ("Máy yếu có theo nổi phần nâng cao không?",
             "Theo được phần modeling và shading, nhưng sẽ chật vật ở phần render cảnh có ánh sáng gián tiếp và nhiều phản chiếu. Cách xử lý thực tế là dựng và canh sáng ở độ phân giải thấp, chỉ render bản cuối ở độ phân giải đầy đủ, chấp nhận chờ lâu hơn."),
            ("Học xong nâng cao đã nhận việc được chưa?",
             "Nhận được việc nhỏ nếu bạn có ba tới năm bài hoàn chỉnh trong portfolio và trả bài đúng hạn. Thứ quyết định không phải trình độ kỹ thuật tuyệt đối mà là bạn có chứng minh được mình làm xong việc hay không. Nhiều người giỏi hơn vẫn không nhận được việc chỉ vì không có gì để đưa ra xem."),
        ],
        "body": """
<p class="lead">Khoá học Blender nâng cao là chặng bạn ngừng học phần mềm và bắt đầu học cách ra quyết định. Phần basic trả lời câu hỏi làm thế nào. Phần nâng cao trả lời câu hỏi làm thế nào cho đúng brief, đúng hạn và đúng mức chất lượng mà khách hàng chịu trả tiền.</p>

<p>Bài này nói rõ phần nâng cao khác basic ở đâu, dấu hiệu bạn đã đủ nền để vào, nội dung một khoá học Blender nâng cao tử tế nên có, cách chia ba tháng, và bốn sai lầm làm người học mắc kẹt mãi ở vùng giữa. Chỗ nào chúng tôi thấy không đáng tiền ở chặng này thì cũng nói luôn.</p>

<h2>Khoá học Blender nâng cao khác phần basic ở chỗ nào</h2>

<p>Khác biệt không nằm ở số lượng công cụ. Blender ở phần nâng cao vẫn là Blender đó, bạn chỉ dùng thêm vài modifier và vài node. Khác biệt thật nằm ở ba chỗ.</p>

<p><strong style="color:#fff;">Đề bài mở.</strong> Ở phần basic, đề bài là dựng lại cái cốc này. Ở phần nâng cao, đề bài là làm một tấm hình cho sản phẩm này để đăng trang chủ. Không ai nói cho bạn góc máy, ánh sáng hay nền. Bạn phải tự chọn, và phải giải thích được vì sao chọn vậy.</p>

<p><strong style="color:#fff;">Tiêu chuẩn kỹ thuật cao hơn hẳn.</strong> Một tấm hình coi được ở phần basic sẽ rớt ngay khi phóng to. Noise ở vùng tối, bo cạnh không bắt sáng, phản chiếu không có gì để phản chiếu. Phần nâng cao là lúc bạn học cách nhìn ra những lỗi đó trước khi khách hàng nhìn ra.</p>

<p><strong style="color:#fff;">Có hạn nộp bài.</strong> Đây là phần ít được dạy nhất nhưng quyết định nhiều nhất. Một tấm hình tám điểm nộp đúng hạn có giá trị hơn hẳn tấm mười điểm nộp trễ ba ngày, vì bên kia còn cả dây chuyền chờ file của bạn.</p>

<blockquote><p>Phần nâng cao không làm bạn giỏi Blender hơn. Nó làm bạn bớt phụ thuộc vào may mắn, để tấm hình thứ mười của bạn đẹp vì bạn biết tại sao, chứ không vì bạn mò trúng.</p></blockquote>

<h2>Danh sách kiểm tra: bạn đã đủ nền để vào nâng cao chưa</h2>

<p>Đánh dấu từng dòng. Thiếu quá hai dòng thì nên ở lại phần nền thêm vài tuần, vì vào sớm chỉ làm bạn mệt và nản.</p>

<ul>
<li>Dựng lại một vật thật có tham chiếu, sai tỉ lệ dưới mười phần trăm, không mở hướng dẫn.</li>
<li>Thao tác điều hướng và chọn lọc đã thành phản xạ, không phải dừng lại tra phím tắt.</li>
<li>Biết khi nào dùng bevel, khi nào dùng subdivision, và nói được lý do.</li>
<li>Đặt được ba đèn và giải thích được mỗi đèn giải quyết việc gì trong khung hình.</li>
<li>Phân biệt được roughness cao và thấp khi chỉ nhìn ảnh, không cần mở file.</li>
<li>Đã hoàn thành trọn vẹn ít nhất ba bài, không bỏ dở ở phút thứ tám mươi.</li>
<li>Mở lại file của chính mình sau một tháng vẫn hiểu được cách tổ chức trong đó.</li>
</ul>

<p>Nếu bạn còn thiếu nhiều dòng, quay lại <a href="blog-khoa-hoc-blender-basic.html">khoá học Blender basic</a> và làm cho xong bốn tuần nền trước. Chặng đó rẻ hơn, nhanh hơn, và bỏ qua nó thì phần nâng cao sẽ biến thành ba tháng vá lỗ hổng.</p>

<h2>Nội dung một khoá học Blender nâng cao nên có</h2>

<p>Bảng dưới là bốn nhóm kỹ năng chúng tôi coi là bắt buộc ở chặng này, kèm thứ bạn phải cầm được trên tay sau mỗi nhóm. Một khoá thiếu cột bên phải thì chỉ là chuỗi bài giảng, không phải khoá đào tạo.</p>

<div class="table-wrap">
<table>
<thead><tr><th>Nhóm kỹ năng</th><th>Nội dung chính</th><th>Sản phẩm phải có sau nhóm</th></tr></thead>
<tbody>
<tr><td>Dựng hình chính xác</td><td>Topology sạch, bo cạnh đúng tỉ lệ vật thật, dựng theo bản vẽ có số đo</td><td>Một vật thể phóng to vẫn không lộ lưới hỏng</td></tr>
<tr><td>Vật liệu và shading</td><td>Node procedural, lớp phủ bẩn và xước, UV khi nào cần và khi nào không</td><td>Một bộ vật liệu dùng lại được cho bài sau</td></tr>
<tr><td>Ánh sáng và máy quay</td><td>Ánh sáng theo chất liệu, HDRI có kiểm soát, tiêu cự và bố cục</td><td>Cùng một vật thể, ba phương án sáng khác hẳn nhau</td></tr>
<tr><td>Render và hậu kỳ</td><td>Cycles so với Eevee, sampling, denoise, pass và ghép pass</td><td>Một hình cuối đạt chuẩn in và chuẩn web</td></tr>
</tbody>
</table>
</div>

<p>Phần render là chỗ người học hay đánh giá thấp nhất và trả giá nhiều nhất. Nếu bạn chưa chắc nên dựa vào engine nào cho loại việc nào, bài <a href="blog-hoc-render-cycles-va-eevee.html">học render Cycles và Eevee</a> phân tích từng trường hợp theo loại sản phẩm và theo thời gian bạn có.</p>

<h2>Ba tháng nâng cao nên chia thế nào</h2>

<p>Nhịp dưới đây giả định tám tới mười hai giờ mỗi tuần. Các mốc là ước lượng rút từ nhịp học của học viên LXAM, người nhanh chậm chênh nhau đáng kể nên đừng lấy làm thước đo giá trị bản thân.</p>

<div class="table-wrap">
<table>
<thead><tr><th>Giai đoạn</th><th>Trọng tâm</th><th>Cách biết là đã xong</th></tr></thead>
<tbody>
<tr><td>Tháng 1</td><td>Dựng hình chính xác và topology, làm lại một bài cũ ở chuẩn cao hơn</td><td>Bài cũ dựng lại nhìn hơn hẳn bản đầu, và bạn chỉ ra được hơn ở đâu</td></tr>
<tr><td>Tháng 2</td><td>Vật liệu, ánh sáng, ba phương án sáng cho cùng một vật thể</td><td>Chọn được một phương án và bảo vệ được lựa chọn đó</td></tr>
<tr><td>Tháng 3</td><td>Một bài trọn gói từ brief tới hình cuối, có hạn nộp thật</td><td>Nộp đúng hạn, kèm hai phương án và một ghi chú kỹ thuật</td></tr>
</tbody>
</table>
</div>

<p>Điểm quan trọng nhất của nhịp này nằm ở tháng đầu: làm lại một bài cũ thay vì bắt đầu bài mới. Dựng lại cái bạn từng làm là cách nhanh nhất để thấy khoảng cách giữa bạn hôm nay và bạn ba tháng trước, và cũng là cách rẻ nhất, vì bạn đã có sẵn tham chiếu.</p>

<figure>
  <img src="assets/mclaren-765lt-ba-xe-tren-mat-nuoc.webp" alt="Ba chiếc McLaren 765LT đặt trên mặt nước phản chiếu trong cảnh render Blender của LXAM Studio" loading="lazy" width="1600" height="900">
  <figcaption><strong>Phản chiếu là bài kiểm tra thật của chặng nâng cao.</strong> Mặt nước chỉ đẹp khi có thứ đáng để phản chiếu, nghĩa là ánh sáng và môi trường phải được dựng trước khi nghĩ tới hiệu ứng. Đây là loại quyết định phần basic không chạm tới.</figcaption>
</figure>

<h2>Ở chặng nâng cao bạn thực sự trả tiền cho cái gì</h2>

<p>Nói thẳng, kiến thức ở chặng này vẫn có trên mạng, tiếng Anh thì càng nhiều. Thứ không có trên mạng là ba thứ sau, và đó mới là chỗ học phí đi vào.</p>

<ul>
<li><strong style="color:#fff;">Người nhìn file của bạn.</strong> Không phải nhìn tấm hình, mà mở file ra xem bạn tổ chức thế nào, vì phần lớn lỗi nằm ở đó chứ không ở hình.</li>
<li><strong style="color:#fff;">Đề bài có ràng buộc.</strong> Brief thật kèm hạn nộp, điều bạn khó tự tạo ra cho mình khi tự học.</li>
<li><strong style="color:#fff;">Thứ tự học đúng.</strong> Biết nên bỏ qua cái gì cũng quan trọng ngang biết nên học cái gì, và đây là phần người tự học tốn nhiều tháng nhất để mò ra.</li>
</ul>

<p>Nếu bạn muốn ước lượng chi phí trước khi quyết định, cách bóc tách trong bài <a href="blog-hoc-phi-khoa-hoc-blender.html">học phí khoá học Blender</a> theo số lần được chữa bài cho con số sát thực tế hơn nhiều so với nhìn tổng học phí. Còn nếu bạn muốn thử cảm giác được chữa bài trước khi đóng tiền, bài giới thiệu ở trang <a href="hoc-thu.html">học thử Blender miễn phí</a> dài đúng một buổi và không cần đăng ký.</p>

<h2>Bốn sai lầm làm người học kẹt ở vùng giữa</h2>

<p><strong style="color:#fff;">Sưu tầm add-on thay vì làm bài.</strong> Add-on tiết kiệm thao tác cho người đã biết mình muốn gì. Với người chưa biết, nó chỉ thêm một lớp để học. Nếu bạn đang cân nhắc, đọc <a href="blog-add-on-hard-surface-blender.html">add-on hard surface cho Blender</a> rồi chọn đúng một cái, dùng cho xong ba bài đã.</p>

<p><strong style="color:#fff;">Đổi nhiều thứ cùng lúc khi hình chưa đẹp.</strong> Đổi đèn, đổi vật liệu, đổi góc máy trong cùng một lần thì không biết thứ nào tạo ra kết quả. Nguyên tắc ở chặng này là mỗi lần đổi một biến, lưu lại hình so sánh.</p>

<p><strong style="color:#fff;">Chạy theo độ khó thay vì độ hoàn chỉnh.</strong> Một chiếc xe dựng dở dang không nói lên điều gì, trong khi một cái đèn bàn làm tới nơi tới chốn thì nói rất nhiều. Phần <a href="blog-portfolio-3d-can-co-gi.html">portfolio 3D cần có gì</a> liệt kê thứ người tuyển thật sự nhìn, và độ khó không nằm đầu danh sách.</p>

<p><strong style="color:#fff;">Bỏ qua ánh sáng vì thấy khó.</strong> Ánh sáng là phần mơ hồ nhất nên dễ bị né, nhưng cũng là phần tạo khác biệt lớn nhất giữa hai tấm hình cùng một model. Năm lỗi hay gặp nhất nằm trong bài <a href="blog-5-loi-lighting.html">năm lỗi lighting thường gặp</a>.</p>

<h2>Sau khoá học Blender nâng cao thì đi tiếp đâu</h2>

<p>Xong ba tháng nâng cao, bạn đứng trước một lựa chọn về hướng chuyên sâu chứ không còn là lựa chọn về kỹ năng. Hướng sản phẩm hợp với người thích sự chính xác và chịu được việc dựng theo bản vẽ. Hướng automotive và chuyển động hợp với người thích phần không khí và nhịp của một cú máy, có thể xem trước nội dung ở <a href="blog-khoa-hoc-3d-automotive.html">khoá học 3D automotive</a>.</p>

<p>Dù chọn hướng nào, việc cần làm ngay sau chặng này là đóng gói ba tới năm bài thành một portfolio gọn. Trang <a href="khoa-hoc.html">khoá học 3D Blender</a> liệt kê các hệ đào tạo kèm thời lượng được chữa bài của từng thẻ, đọc qua là hình dung được nhịp học tiếp theo hợp với mình hay không. Muốn có bảng tra cứu dùng khi làm bài thì tải <a href="cam-nang.html">cẩm nang Blender</a>, phần thông số render trong đó dùng được cho cả chặng nâng cao.</p>

<hr class="hr">

<p>Tóm lại, một khoá học Blender nâng cao làm đúng không nhồi thêm công cụ. Nó đặt bạn trước những đề bài mở, bắt bạn chọn, rồi chỉ ra chỗ lựa chọn của bạn sai. Ba tháng như vậy đáng giá hơn một năm xem hướng dẫn.</p>

<p>Nếu bạn đang ở vùng giữa và không chắc mình thiếu gì, gửi cho chúng tôi một file bạn vừa làm. Chúng tôi nói thẳng bạn đang kẹt ở nhóm kỹ năng nào, kể cả khi câu trả lời là bạn chưa cần học thêm, chỉ cần làm xong ba bài nữa.</p>
""",
    },
    {
        "slug": "khoa-hoc-blender-basic",
        "title": "Khoá học Blender basic: học gì trong tháng đầu",
        "desc": "Khoá học Blender basic dạy gì trong tháng đầu, bao lâu thì dựng xong món đầu tiên, và dấu hiệu rõ ràng cho thấy bạn đã đủ nền để lên phần nâng cao.",
        "tag": "Bắt đầu",
        "date": "2026-12-17",
        "date_vn": "17/12/2026",
        "read": "9 phút đọc",
        "thumb": "assets/blog-thumb-khoa-hoc-blender-basic.webp",
        "faq": [
            ("Khoá học Blender basic kéo dài bao lâu là hợp lý?",
             "Khoảng một tháng nếu bạn ngồi được sáu tới mười giờ mỗi tuần. Ngắn hơn thì thường chỉ kịp xem thao tác chứ chưa kịp hình thành phản xạ. Dài hơn ba tháng mà vẫn quanh quẩn ở phần làm quen thì vấn đề nằm ở chỗ bạn chưa làm xong bài nào, không phải ở nội dung."),
            ("Chưa biết gì về 3D có vào được phần basic không?",
             "Được. Phần basic sinh ra đúng cho trường hợp đó. Điều kiện duy nhất là biết dùng máy tính ở mức bình thường và chịu được việc lặp lại một thao tác vài chục lần trong tuần đầu, vì phím tắt chỉ vào tay bằng cách đó."),
            ("Học Blender basic xong thì làm được gì?",
             "Dựng xong một vật thể đơn giản có tỉ lệ đúng, gán vật liệu cơ bản, đặt ba đèn và xuất ra một tấm hình coi được. Đó chưa phải hình thương mại, nhưng đủ để bạn biết mình có thích công việc này không trước khi đầu tư thêm."),
            ("Máy cấu hình yếu có học phần basic được không?",
             "Được, và đây là giai đoạn ít phụ thuộc máy nhất. Modeling và làm quen giao diện gần như không ăn cấu hình. Máy chỉ thành nút thắt khi bạn bắt đầu render cảnh có nhiều phản chiếu hoặc ánh sáng gián tiếp, tức là sau phần basic."),
            ("Nên học basic miễn phí trên YouTube hay trả tiền?",
             "Nếu bạn tự giác và có nhiều thời gian, nguồn miễn phí đủ cho phần basic. Thứ bạn trả tiền để mua không phải bài giảng mà là người nhìn file của bạn và chỉ ra chỗ sai trong tuần đó. Ở phần basic, giá trị đó thấp hơn các phần sau, nên đây cũng là chặng đáng tự học nhất."),
        ],
        "body": """
<p class="lead">Khoá học Blender basic là chặng ngắn nhất nhưng cũng là chặng bị hiểu sai nhiều nhất. Người mới hay nghĩ phần basic là học cho biết giao diện, xong rồi mới bắt đầu học thật. Thực tế ngược lại: đây là lúc bạn hình thành thói quen thao tác, và thói quen sai ở tháng đầu sẽ đi theo bạn suốt hai năm sau.</p>

<p>Bài này nói rõ một khoá học Blender basic tử tế dạy những gì trong tháng đầu, thứ tự bốn tuần nên đi, dấu hiệu nhận ra bạn đã xong phần nền, và ba sai lầm làm chặng này kéo dài gấp ba. Chúng tôi dạy phần này hằng tuần nên sẽ nói cả chỗ bạn không cần trả tiền.</p>

<h2>Khoá học Blender basic thật ra dạy gì</h2>

<p>Nội dung phần basic gói trong bốn nhóm, và chỉ bốn nhóm. Mọi thứ nghe hấp dẫn hơn đều thuộc chặng sau.</p>

<p><strong style="color:#fff;">Điều hướng và phím tắt.</strong> Xoay, phóng, chọn, nhân bản. Nghe tầm thường nhưng đây là nhóm quyết định tốc độ của bạn trong hai năm tới. Người thạo phím tắt làm nhanh hơn người không thạo khoảng ba lần, ước lượng từ việc quan sát học viên làm cùng một bài.</p>

<p><strong style="color:#fff;">Modeling cơ bản.</strong> Khối cơ bản, extrude, bevel, loop cut, và quan trọng nhất là đọc được tỉ lệ. Mục tiêu của tháng đầu không phải dựng được thứ phức tạp, mà là nhìn một vật và ước lượng được nó gồm mấy khối.</p>

<p><strong style="color:#fff;">Vật liệu ở mức tối thiểu.</strong> Base color, roughness, metallic. Ba thông số đó giải quyết tám mươi phần trăm nhu cầu ở giai đoạn này. Node phức tạp để dành cho sau.</p>

<p><strong style="color:#fff;">Ba đèn và một lần render.</strong> Key, fill, rim. Không cần hiểu sâu, chỉ cần đặt được và thấy được khác biệt khi dịch đèn.</p>

<blockquote><p>Phần basic không dạy bạn làm hình đẹp. Nó dạy bạn ngừng vật lộn với phần mềm, để từ tháng thứ hai bạn còn sức nghĩ về cái hình.</p></blockquote>

<h2>Bốn tuần đầu nên đi theo thứ tự nào</h2>

<p>Bảng dưới là nhịp chúng tôi dùng cho thẻ Bronze, giả định sáu tới mười giờ mỗi tuần. Các con số là ước lượng, người học nhanh chậm khác nhau đáng kể.</p>

<div class="table-wrap">
<table>
<thead><tr><th>Tuần</th><th>Làm gì</th><th>Xong tuần này bạn phải</th></tr></thead>
<tbody>
<tr><td>Tuần 1</td><td>Giao diện, điều hướng, phím tắt, khối cơ bản</td><td>Dựng lại một cái bàn hoặc cái cốc mà không mở hướng dẫn</td></tr>
<tr><td>Tuần 2</td><td>Extrude, bevel, loop cut, modifier Mirror và Subdivision</td><td>Dựng một vật có đối xứng, lưới không bị méo ở chỗ bo</td></tr>
<tr><td>Tuần 3</td><td>Vật liệu cơ bản, ba đèn, khung hình và bố cục</td><td>Ra được tấm hình đầu tiên có chủ ý về ánh sáng</td></tr>
<tr><td>Tuần 4</td><td>Làm trọn một món nhỏ từ tham chiếu thật tới hình cuối</td><td>Một bài hoàn chỉnh, không bỏ dở ở phút thứ tám mươi</td></tr>
</tbody>
</table>
</div>

<p>Thứ tự này không phải lựa chọn thẩm mỹ. Vật liệu đặt sau modeling vì vật liệu trên một khối sai tỉ lệ thì không đánh giá được. Ánh sáng đặt sau vật liệu vì hai thứ đó ảnh hưởng lẫn nhau, đổi cùng lúc thì không biết cái nào gây ra kết quả.</p>

<p>Nếu tới cuối tuần mà bạn chưa đạt cột bên phải, đừng đẩy sang tuần sau. Cách xử lý đúng là làm lại đúng bài đó bằng một vật khác, đơn giản hơn một bậc. Lặp lại một bước nghe như tụt lại, nhưng rẻ hơn nhiều so với việc mang lỗ hổng đi tiếp rồi phải quay về sửa ở tháng thứ tư.</p>

<p>Ngược lại, nếu bạn xong sớm, đừng nhảy cóc sang phần nâng cao. Hãy làm thêm hai vật nữa ở cùng mức độ khó. Thứ bạn đang xây trong tháng đầu là phản xạ, mà phản xạ đến từ số lần lặp chứ không đến từ độ khó của bài.</p>

<figure>
  <img src="assets/vplas-ban-ve-kich-thuoc-3d.jpg" alt="Bản vẽ kỹ thuật kèm kích thước dùng làm tham chiếu khi dựng thiết bị VPLAS trong Blender" loading="lazy" width="1600" height="900">
  <figcaption><strong>Tham chiếu có số đo là thứ phân biệt bài tập và bài làm thật.</strong> Ngay từ phần basic, nên tập thói quen dựng theo một ảnh hoặc bản vẽ cụ thể thay vì dựng theo trí nhớ, vì đó là cách duy nhất để biết mình sai tỉ lệ ở đâu.</figcaption>
</figure>

<h2>Tự học basic, học nhóm hay kèm riêng</h2>

<p>Đây là chặng mà sự khác nhau giữa ba hình thức nhỏ nhất, nên cũng là chặng đáng cân nhắc tự học nhất. Nói thẳng như vậy dù chúng tôi bán lớp kèm riêng.</p>

<div class="table-wrap">
<table>
<thead><tr><th>Tiêu chí</th><th>Tự học</th><th>Học nhóm</th><th>Kèm riêng</th></tr></thead>
<tbody>
<tr><td>Chi phí</td><td>Gần như bằng không</td><td>Thấp tới vừa</td><td>Cao nhất</td></tr>
<tr><td>Thời gian xong phần basic</td><td>1 tới 3 tháng</td><td>Khoảng 1 tháng</td><td>Khoảng 1 tháng</td></tr>
<tr><td>Rủi ro hình thành thói quen sai</td><td>Cao</td><td>Vừa</td><td>Thấp</td></tr>
<tr><td>Giá trị thêm so với tự học</td><td>Mốc so sánh</td><td>Có lịch, có bạn cùng học</td><td>Sửa trực tiếp trên file của bạn</td></tr>
<tr><td>Đáng tiền ở chặng này không</td><td>Đáng, nếu bạn kỷ luật</td><td>Đáng, nếu bạn hay bỏ cuộc</td><td>Đáng hơn ở chặng sau</td></tr>
</tbody>
</table>
</div>

<p>Nếu bạn chọn tự học, <a href="blog-lo-trinh-tu-hoc-blender.html">lộ trình tự học Blender</a> chia sẵn bảy bước và cách chia giờ theo quỹ thời gian từng người. Còn nếu bạn muốn thử cảm giác được chữa bài trước khi quyết định đóng tiền, bài giới thiệu ở trang <a href="hoc-thu.html">học thử Blender miễn phí</a> dài đúng một buổi và không cần đăng ký gì.</p>

<h2>Danh sách kiểm tra: bạn đã xong phần basic chưa</h2>

<p>Đánh dấu từng dòng. Thiếu quá hai dòng nghĩa là nên ở lại phần basic thêm vài tuần, chứ đừng vội lên nâng cao.</p>

<ul>
<li>Xoay và căn khung hình bằng phím tắt, không cần rê chuột tìm nút.</li>
<li>Dựng lại một vật thật trong nhà bạn, sai tỉ lệ dưới mười phần trăm.</li>
<li>Biết khi nào dùng bevel và khi nào dùng subdivision, nói được lý do.</li>
<li>Lưới của bạn không có mặt thừa nằm khuất bên trong vật thể.</li>
<li>Đặt được ba đèn và giải thích được mỗi đèn làm gì.</li>
<li>Phân biệt được roughness cao và thấp khi nhìn vào ảnh.</li>
<li>Có ít nhất một bài làm từ tham chiếu thật, đi tới hình cuối.</li>
<li>Đặt tên object và sắp xếp collection đủ gọn để mở lại sau một tháng vẫn hiểu.</li>
</ul>

<h2>Ba sai lầm làm phần basic kéo dài gấp ba</h2>

<p><strong style="color:#fff;">Học thao tác mà không làm bài.</strong> Xem hướng dẫn cho cảm giác tiến bộ nhưng không tạo ra phản xạ. Quy tắc đơn giản: mỗi giờ xem phải đi kèm ít nhất hai giờ mở Blender.</p>

<p><strong style="color:#fff;">Nhảy vào bài quá khó từ tuần hai.</strong> Dựng một khẩu súng hay một chiếc xe ở tuần hai là cách chắc chắn để bỏ dở. Cái bạn cần ở tháng đầu là số lượng bài hoàn thành, không phải độ khó.</p>

<p><strong style="color:#fff;">Nâng cấp máy quá sớm.</strong> Phần basic gần như không ăn cấu hình. Nếu bạn đang tính thay máy ngay từ tuần đầu, đọc <a href="blog-cau-hinh-may-hoc-blender.html">cấu hình máy học Blender</a> trước, phần lớn trường hợp là chưa cần.</p>

<h2>Sau khoá học Blender basic thì đi tiếp đâu</h2>

<p>Xong phần nền, bước kế tiếp là <a href="blog-khoa-hoc-blender-nang-cao.html">khoá học Blender nâng cao</a>, chặng ba tháng chuyển từ học thao tác sang học cách ra quyết định. Ở đó bạn đứng trước hai hướng. Hướng thứ nhất là đi sâu vào dựng hình, hợp với người thích sự chính xác và muốn làm hình sản phẩm. Bài <a href="blog-hoc-modeling-3d-tu-dau.html">học modeling 3D từ đâu</a> chia nhỏ chặng đó thành năm bước. Hướng thứ hai là đi sang ánh sáng và render, hợp với người thích phần không khí của tấm hình hơn phần cấu tạo.</p>

<p>Nếu bạn vẫn chưa chắc nên chọn hệ nào, trang <a href="khoa-hoc.html">khoá học 3D Blender</a> liệt kê các hệ đào tạo kèm thời lượng được kèm của từng thẻ, đọc qua là hình dung được nhịp học. Muốn so sánh chi phí trước thì xem cách bóc tách <a href="blog-hoc-phi-khoa-hoc-blender.html">học phí khoá học Blender</a> theo số lần được chữa bài, con số đó nói nhiều hơn tổng học phí.</p>

<p>Muốn có sẵn một tài liệu đi kèm trong tháng đầu thì xem bài <a href="blog-giao-trinh-blender-tieng-viet.html">giáo trình Blender tiếng Việt</a>, trong đó có bảy câu hỏi nên đặt cho một cuốn sách trước khi đọc. Người mới hoàn toàn và còn phân vân giữa các lựa chọn nên đọc thêm <a href="blog-khoa-hoc-blender-3d-cho-nguoi-moi.html">khoá học Blender 3D cho người mới</a>, bài đó so sánh các kiểu lớp đang có trên thị trường. Còn nếu bạn chỉ cần một bảng tra cứu để dùng khi làm bài, tải <a href="cam-nang.html">cẩm nang Blender</a> là đủ cho cả tháng đầu.</p>

<hr class="hr">

<p>Tóm lại, một khoá học Blender basic làm đúng không cố nhồi nhiều, mà cố làm cho bốn nhóm kỹ năng nền thành phản xạ trong một tháng. Dấu hiệu bạn đã xong không phải là biết nhiều lệnh, mà là mở Blender lên và không còn phải nghĩ về Blender nữa.</p>

<p>Nếu bạn đang ở tháng đầu và không chắc mình đi đúng nhịp hay chưa, gửi cho chúng tôi một file bạn vừa làm. Chúng tôi nói thẳng bạn đang thiếu gì, kể cả khi câu trả lời là chưa cần học thêm gì cả, cứ làm thêm năm bài nữa là qua.</p>
""",
    },
    {
        "slug": "hoc-blender-online",
        "title": "Học Blender online: cách học để không bỏ giữa chừng",
        "desc": "Học Blender online không khó ở bài giảng mà khó ở nhịp và phản hồi. Ba cách học, lịch một tuần làm được, danh sách tự chấm bài và bốn chỗ hay bỏ cuộc.",
        "tag": "Định hướng",
        "date": "2026-12-14",
        "date_vn": "14/12/2026",
        "read": "10 phút đọc",
        "thumb": "assets/blog-thumb-hoc-blender-online.webp",
        "faq": [
            ("Học Blender online có đủ để đi làm không?",
             "Đủ, nếu kết quả cuối cùng là một bộ bài làm chứ không phải một danh sách bài giảng đã xem. Nơi tuyển người gần như không hỏi bạn học ở đâu, họ mở portfolio và xem cảnh bạn dựng có sạch hình, đúng tỉ lệ, đủ ánh sáng hay không. Học online thua lớp trực tiếp ở không khí và ở việc nhìn người bên cạnh làm, nhưng toàn bộ phần kỹ thuật của Blender đều nằm trong màn hình nên không có rào cản nào thật sự thuộc về hình thức học."),
            ("Học Blender online mỗi ngày bao nhiêu tiếng là hợp lý?",
             "Quan trọng hơn số giờ là số buổi có chạm tay vào file. Một tiếng mỗi ngày, năm ngày một tuần, thường cho kết quả tốt hơn hẳn kiểu dồn tám tiếng vào chủ nhật, vì kỹ năng thao tác cần lặp lại gần nhau mới thành phản xạ. Nếu tuần nào quá bận, giữ lấy ba buổi ngắn còn hơn nghỉ hẳn một tuần rồi phải học lại thao tác cũ."),
            ("Học Blender online miễn phí trên YouTube có được không?",
             "Được ở phần thao tác và kỹ thuật, vì tài liệu miễn phí hiện nay rất đầy đủ. Thứ miễn phí không cho bạn là thứ tự học và người chỉ ra lỗi. Rất nhiều người xem hàng trăm video nhưng không có bài nào hoàn chỉnh, vì mỗi video dạy một mẩu rời rạc và không ai nói cho họ biết mẩu nào nên học trước."),
            ("Máy cấu hình thấp có học Blender online được không?",
             "Học được phần dựng hình và dựng cảnh, chỉ khó ở khâu render. Card rời là thứ tạo khác biệt lớn nhất, nhưng máy yếu vẫn chạy được nếu bạn giảm độ phân giải khi làm việc và chấp nhận render lâu hơn. Đổi máy nên là quyết định sau vài tuần học, khi bạn đã biết mình thật sự kẹt ở đâu, chứ không phải việc làm trước khi bắt đầu."),
            ("Học online nên bắt đầu từ bài nào?",
             "Bắt đầu từ một cảnh nhỏ có sản phẩm thật, loại vật thể có mặt phẳng và bo góc rõ ràng, chứ không phải nhân vật hay cảnh thiên nhiên. Vật thể đơn giản giúp bạn nhìn ra lỗi tỉ lệ và lỗi ánh sáng ngay, trong khi cảnh phức tạp che lỗi đi bằng chi tiết và khiến bạn tưởng mình đã làm đúng."),
        ],
        "body": """
<p class="lead">Học Blender online hoàn toàn đủ để đi tới mức nhận việc, vì toàn bộ công việc của Blender nằm trong màn hình và không có khâu nào bắt buộc phải ngồi cùng phòng. Chỗ gãy của phần lớn người học online không phải bài giảng, mà là hai thứ khác: không có nhịp cố định trong tuần và không có ai chỉ ra lỗi. Bài này đưa ba cách học, một lịch tuần làm được thật, danh sách tự chấm bài khi không có người ngồi cạnh, và bốn chỗ người học online hay rơi.</p>

<p>Nếu bạn đang ở bước sớm hơn, tức còn đang chọn lớp chứ chưa bắt đầu học, bài <a href="blog-khoa-hoc-3d-online.html">khoá học 3D online</a> bàn riêng về chuyện chọn nơi học và những gì cần kiểm tra trước khi đóng tiền. Bài này giả định bạn đã quyết học từ xa và cần biết cách chạy cho tới nơi.</p>

<h2>Học Blender online thật sự học những gì</h2>

<p>Blender là phần mềm rộng, nhưng phần cần cho người mới hẹp hơn nhiều so với cảm giác ban đầu. Nếu mục tiêu của bạn là hình sản phẩm, quảng cáo hoặc phối cảnh, năm nhóm dưới đây chiếm gần hết thời gian làm việc thật.</p>

<ul>
  <li><strong>Dựng hình.</strong> Khối cơ bản, modifier, cắt gọt, bo góc. Đây là phần tốn thời gian nhất và cũng là phần dễ thấy tiến bộ nhất.</li>
  <li><strong>Vật liệu.</strong> Hiểu vài thông số chính trước khi nghịch node, vì phần lớn vật liệu trong việc thật chỉ cần làm đúng độ bóng và độ nhám.</li>
  <li><strong>Ánh sáng.</strong> Phần quyết định tấm hình trông rẻ tiền hay không, và cũng là phần người tự học bỏ qua nhiều nhất.</li>
  <li><strong>Máy quay và bố cục.</strong> Tiêu cự, góc đặt, khoảng trống quanh vật thể.</li>
  <li><strong>Render và xử lý sau.</strong> Chọn engine, khử nhiễu, chỉnh màu ở bước cuối.</li>
</ul>

<p>Thứ tự trên cũng là thứ tự nên học. Rất nhiều người học Blender online đảo thứ tự này, lao vào node vật liệu và hiệu ứng ngay tuần đầu, rồi dừng lại ở chỗ hình vẫn trông sai mà không hiểu vì sao. Chi tiết từng bước nằm trong <a href="blog-lo-trinh-tu-hoc-blender.html">lộ trình tự học Blender</a>, phần đó không chép lại ở đây.</p>

<h2>Ba cách học Blender online, chọn theo thứ bạn đang thiếu</h2>

<p>Ba cách dưới đây không xếp từ dở tới hay. Mỗi cách mạnh ở một chỗ và tốn một thứ khác nhau, nên cách chọn đúng là nhìn vào thứ bạn đang thiếu nhất ở hiện tại.</p>

<table>
<thead><tr><th>Cách học</th><th>Mạnh ở</th><th>Thiếu cái gì</th><th>Hợp với ai</th></tr></thead>
<tbody>
<tr><td>Tự học qua tài liệu miễn phí</td><td>Không tốn tiền, học bất cứ lúc nào, kho bài khổng lồ</td><td>Không có thứ tự, không ai chấm bài, dễ học lệch</td><td>Người kỷ luật tốt, đã quen tự tìm tài liệu</td></tr>
<tr><td>Khoá học quay sẵn</td><td>Có thứ tự rõ ràng, xem lại được, rẻ hơn lớp trực tiếp</td><td>Phản hồi chậm hoặc không có, dễ bỏ giữa chừng</td><td>Người cần lộ trình nhưng lịch thất thường</td></tr>
<tr><td>Lớp có người sửa bài trực tiếp</td><td>Lỗi được chỉ ngay trên file của bạn, đi nhanh hơn hẳn</td><td>Tốn tiền nhất, phải cố định được lịch</td><td>Người đã làm vài bài và biết mình đang kẹt</td></tr>
</tbody>
</table>

<p>Cách ghép thường hiệu quả nhất không phải chọn một trong ba, mà là lấy tài liệu miễn phí làm nền cho phần thao tác, rồi mua phần phản hồi khi đã có bài để mang đi chữa. Bài <a href="blog-tu-hoc-blender-hay-hoc-kem.html">tự học Blender hay học kèm</a> so hai hướng này theo cả thời gian lẫn tiền, nếu bạn đang phân vân giữa chúng. Nếu muốn thử cảm giác học có lộ trình trước khi quyết, <a href="hoc-thu.html">học thử bài giới thiệu miễn phí</a> là cách rẻ nhất để biết mình có hợp với kiểu học này không.</p>

<figure>
  <img src="assets/anh-tuan-sian-luoi-toan-than.webp" alt="Khung nhìn Blender hiển thị lưới đa giác toàn thân một chiếc siêu xe, các mảng lưới được tô màu khác nhau và vành bánh xe đang được chọn sáng xanh" loading="lazy" width="720" height="466">
  <figcaption><strong>Bài dựng xe của học viên LXAM Academy, xem ở chế độ lưới.</strong> Khi học online, đây là thứ người sửa bài nhìn đầu tiên, trước cả bản render. Lưới cho biết bạn dựng hình sạch hay đang che lỗi bằng vật liệu, và đó cũng là thứ bạn tự kiểm tra được mỗi tối mà không cần ai hướng dẫn.</figcaption>
</figure>

<h2>Nhịp một tuần học Blender online làm được thật</h2>

<p>Người bỏ giữa chừng hiếm khi bỏ vì bài khó. Họ bỏ vì tuần đầu học bốn tiếng một ngày, tuần thứ ba bận việc nên nghỉ hẳn, rồi quay lại thấy quên hết thao tác và ngại mở phần mềm. Nhịp đều quan trọng hơn cường độ.</p>

<p>Một tuần chạy được với người vừa đi làm vừa học thường có hình dạng như sau.</p>

<table>
<thead><tr><th>Buổi</th><th>Thời lượng</th><th>Làm gì</th></tr></thead>
<tbody>
<tr><td>Ba buổi tối trong tuần</td><td>Khoảng 60 phút</td><td>Học thao tác mới, làm theo bài mẫu, không cố làm xong cả cảnh</td></tr>
<tr><td>Một buổi cuối tuần</td><td>Khoảng 2 giờ</td><td>Làm bài của riêng mình, không xem video trong lúc làm</td></tr>
<tr><td>Một lượt soát ngắn</td><td>15 tới 20 phút</td><td>Mở lại bài tuần trước, so với ảnh tham chiếu, ghi ra ba lỗi</td></tr>
</tbody>
</table>

<p>Điểm quan trọng nhất trong bảng trên là buổi cuối tuần làm bài riêng mà không mở video. Khi vừa xem vừa làm, bạn đang chép thao tác chứ chưa học. Cảm giác hiểu bài khi làm theo video là cảm giác giả, và nó sụp xuống ngay lần đầu bạn phải dựng một vật thể không có ai làm mẫu.</p>

<blockquote>Thước đo thật của một tuần học Blender online không phải số giờ đã xem, mà là số cảnh bạn mở ra làm được từ con số không.</blockquote>

<h2>Tự chấm bài khi không có ai ngồi cạnh</h2>

<p>Đây là kỹ năng tách người học online đi được đường dài khỏi người dừng lại sau vài tháng. Bạn không cần người kèm để phát hiện phần lớn lỗi, bạn cần một danh sách cố định và thói quen chạy qua nó trước khi tuyên bố một bài đã xong.</p>

<ul>
  <li>Mở bài ở chế độ lưới: có mặt nào bị méo, có bo góc nào gãy khối không.</li>
  <li>Đổi vật liệu toàn cảnh sang xám trắng: hình còn đọc được dáng không, hay chỉ đẹp nhờ màu.</li>
  <li>Tắt hết đèn rồi bật lại từng đèn một: bạn có biết đèn nào đang làm việc gì không.</li>
  <li>So với một ảnh chụp thật của loại vật thể đó: sai nhiều nhất ở tỉ lệ, ở độ bóng hay ở bóng đổ.</li>
  <li>Thu nhỏ ảnh render xuống bằng móng tay: bố cục còn rõ hay thành một mảng rối.</li>
  <li>Để qua một đêm rồi mở lại: lỗi nào đập vào mắt ngay trong năm giây đầu.</li>
</ul>

<p>Ba bước đầu đã lọc ra hầu hết lỗi dựng hình. Bước so với ảnh thật là bước người học online bỏ qua nhiều nhất, và cũng là lý do nhiều bài trông giống đồ hoạ máy tính thay vì giống vật thật. Riêng nhóm lỗi ánh sáng, <a href="blog-5-loi-lighting.html">năm lỗi lighting làm render rẻ tiền</a> liệt kê đủ để bạn dùng làm bảng đối chiếu.</p>

<h2>Bốn chỗ người học Blender online hay rơi</h2>

<p>Bốn chỗ dưới đây lặp lại ở gần như mọi người học từ xa, và đều có cách xử lý không tốn tiền.</p>

<p><strong>Rơi thứ nhất, sưu tầm thay vì học.</strong> Lưu hàng trăm video và vài khoá học nhưng không hoàn thành bài nào. Cách thoát là đặt luật mỗi tuần chỉ được mở một nguồn học duy nhất, và chỉ chuyển nguồn khi đã làm xong một bài.</p>

<p><strong>Rơi thứ hai, học thao tác mà không bao giờ dựng cảnh của mình.</strong> Dấu hiệu là bạn làm theo được mọi video nhưng mở Blender với màn hình trắng thì không biết bắt đầu từ đâu. Cách thoát là mỗi tuần dựng lại một vật trong nhà, loại đồ đơn giản như hộp, ly, đèn bàn.</p>

<p><strong>Rơi thứ ba, đổ lỗi cho máy.</strong> Máy yếu làm render lâu, nhưng rất hiếm khi là lý do thật khiến người ta dừng học. Trước khi tính chuyện nâng cấp, <a href="blog-cau-hinh-may-hoc-blender.html">cấu hình máy học Blender</a> nói rõ phần nào thật sự chặn bạn và phần nào chỉ gây khó chịu.</p>

<p><strong>Rơi thứ tư, học một mình quá lâu.</strong> Không ai nhìn bài khiến lỗi lặp lại hàng tháng mà bạn vẫn tưởng mình đang tiến. Cách rẻ nhất để phá thế này là đăng bài lên một nhóm nghề và hỏi đúng một câu cụ thể, chẳng hạn hỏi về ánh sáng chứ không hỏi chung chung là bài có đẹp không.</p>

<h2>Chuẩn bị chỗ học cho đỡ hụt về sau</h2>

<p>Học online không cần phòng riêng, nhưng vài thứ nhỏ ảnh hưởng tới việc bạn có quay lại bàn vào tối hôm sau hay không.</p>

<ul>
  <li><strong>Chuột có bánh xe và bàn phím đủ cụm số.</strong> Blender dựa rất nhiều vào hai thứ này, học bằng bàn rê của máy xách tay sẽ chậm gấp nhiều lần.</li>
  <li><strong>Một màn hình đủ rộng hoặc màn hình thứ hai.</strong> Khi học online bạn thường phải vừa xem bài vừa thao tác, chia đôi một màn hình nhỏ là cực hình.</li>
  <li><strong>Một thư mục dự án cố định.</strong> Đặt tên file theo ngày và giữ ảnh tham chiếu cạnh file, thói quen này tiết kiệm rất nhiều thời gian khi bài bắt đầu nhiều phiên bản.</li>
  <li><strong>Một chỗ ghi lỗi.</strong> Một trang giấy hoặc một ghi chú trong máy, ghi lại lỗi đã mắc và cách sửa, đọc lại trước mỗi bài mới.</li>
</ul>

<h2>Khi nào nên dừng học một mình</h2>

<p>Học online một mình có điểm dừng tự nhiên của nó. Dấu hiệu rõ nhất là khi bạn nhìn bài của mình, biết chắc là chưa đạt, nhưng không chỉ ra được hỏng ở khâu nào. Lúc đó thứ bạn thiếu không còn là bài giảng nữa, vì bài giảng dạy cách làm đúng chứ không chỉ ra cái sai trong file cụ thể của bạn.</p>

<p>Dấu hiệu thứ hai là ba bài liên tiếp mắc cùng một loại lỗi. Lỗi lặp lại nghĩa là cách bạn tự kiểm tra có một lỗ hổng cố định, và lỗ hổng đó thường chỉ cần một người nhìn qua là thấy. Đây là thời điểm vài buổi có người sửa bài đáng tiền nhất, chứ không phải lúc bạn mới bắt đầu.</p>

<p>Nếu bạn muốn xem lộ trình học có người sửa bài được xếp theo thứ tự nào, <a href="khoa-hoc.html">lộ trình khoá học 3D Blender</a> ghi rõ từng chặng và kết quả cuối mỗi chặng. Còn nếu chưa cần tới đó, bạn có thể tải <a href="cam-nang.html">cẩm nang Blender cho người mới</a> và chạy tiếp theo lộ trình tự học trong vài tuần nữa rồi tính lại.</p>

<p>Một câu hay đi kèm khi mới bắt đầu học online là học xong thì sống được bằng nghề này không. Phần khoảng thu nhập theo từng cấp, bốn thứ quyết định mức trả và cả chuyện AI ảnh hưởng tới đâu nằm trong bài <a href="blog-nghe-3d-artist-luong-bao-nhieu.html">nghề 3D artist lương bao nhiêu</a>, đọc trước để biết mình đang học hướng nào.</p>
""",
    },
    {
        "slug": "hoc-kem-3d-blender",
        "title": "Học kèm 3D Blender: chọn người kèm thế nào",
        "desc": "Học kèm 3D Blender chỉ đáng tiền khi chọn đúng người và chạy đúng cách. Năm tiêu chí chọn, cấu trúc một buổi kèm, bản đồ sáu bài và danh sách kiểm tra.",
        "tag": "Định hướng",
        "date": "2026-12-09",
        "date_vn": "09/12/2026",
        "read": "11 phút đọc",
        "thumb": "assets/blog-thumb-hoc-kem-3d-blender.webp",
        "faq": [
            ('Học kèm 3D Blender khác gì học lớp đông?',
             'Khác ở chỗ ai là trung tâm của buổi học. Lớp đông chạy theo giáo trình, bài của bạn chỉ được nhắc tới khi tới lượt. Buổi kèm chạy theo file của bạn: người kèm mở đúng cảnh bạn đang làm, chỉ chỗ sai và sửa ngay trước mặt bạn. Đổi lại, kèm đắt hơn trên mỗi giờ và không có bạn học để so bài, nên nhiều người chọn cách học lớp làm nền rồi mua vài buổi kèm vào đúng lúc kẹt.'),
            ('Người mới hoàn toàn có nên học kèm 3D Blender ngay không?',
             'Thường là chưa nên. Hai tới ba tuần đầu chỉ là làm quen giao diện và thao tác, phần đó tài liệu miễn phí dạy tốt và không đáng trả tiền theo giờ. Thời điểm kèm có giá trị nhất là khi bạn đã làm xong một hai bài, nhìn thấy nó chưa ổn nhưng không biết hỏng ở khâu nào. Lúc đó một buổi kèm tiết kiệm được nhiều tuần mò mẫm.'),
            ('Một tuần nên học kèm mấy buổi?',
             'Một buổi mỗi tuần là nhịp hợp lý với phần lớn người vừa đi học vừa đi làm, vì giữa hai buổi bạn cần thời gian làm bài để có cái mang đi chữa. Kèm hai ba buổi một tuần mà không kịp làm bài ở giữa thì buổi sau biến thành nghe giảng, đó là kiểu đốt tiền âm thầm nhất.'),
            ('Học kèm bao nhiêu buổi thì đủ?',
             'Không có con số chung, nhưng có một dấu hiệu dừng rõ ràng: khi bạn tự chỉ ra được lỗi của mình trước khi người kèm chỉ, và hai ba buổi liên tiếp không còn mở ra vấn đề mới. Lúc đó thứ bạn cần là làm nhiều bài hơn chứ không phải mua thêm giờ. Nhiều người quay lại kèm sau đó vài tháng, khi bước sang mảng mới và lại kẹt.'),
            ('Học kèm online có kém hơn kèm trực tiếp không?',
             'Với Blender thì gần như không, vì toàn bộ công việc nằm trong màn hình. Chia sẻ màn hình hai chiều cho phép người kèm nhìn thẳng vào file và thao tác mẫu, đôi khi còn rõ hơn ngồi cạnh nhau. Thứ online thua là không khí nhóm và việc nhìn người khác làm, nên ai cần áp lực đồng đội thì nên ghép thêm một lớp có bạn học.'),
        ],
        "body": """
<p class="lead">Học kèm 3D Blender đáng tiền khi bạn đã có bài để mang đi chữa và biết mình đang kẹt; nó lãng phí khi bạn trả tiền theo giờ để nghe giảng lại thứ tài liệu miễn phí đã giảng kỹ. Người kèm tốt không phải người render đẹp nhất, mà là người mở file của bạn trong mười phút và chỉ đúng chỗ làm hỏng cả tấm hình. Bài này đưa bộ tiêu chí chọn người kèm, cấu trúc một buổi chạy đúng, và bản đồ sáu bài chi tiết trong chuỗi học kèm.</p>

<p>Đây là trang tổng hợp của nhóm bài về kèm riêng. Nếu bạn còn đang cân nhắc giữa tự học và có người kèm, bài <a href="blog-tu-hoc-blender-hay-hoc-kem.html">tự học Blender hay học kèm</a> so hai đường theo thời gian và tiền bạc trước đã, vì phần lớn người hỏi về kèm thực ra chưa cần tới nó.</p>

<h2>Học kèm 3D Blender hợp với ai, không hợp với ai</h2>

<p>Kèm riêng giải quyết rất tốt một loại vấn đề và gần như không giải quyết được loại còn lại. Phân biệt sớm hai loại đó tiết kiệm cho bạn cả tiền lẫn vài tháng.</p>

<table>
<thead><tr><th>Bạn đang ở đâu</th><th>Kèm riêng làm được gì</th><th>Thứ kèm không làm thay</th></tr></thead>
<tbody>
<tr><td>Chưa mở Blender lần nào</td><td>Rất ít, chủ yếu là dựng thói quen thao tác</td><td>Thời gian ngồi bấm phím cho quen tay, không ai bấm hộ</td></tr>
<tr><td>Đã làm vài bài nhưng hình vẫn trông rẻ tiền</td><td>Chỉ đúng khâu hỏng, thường là ánh sáng hoặc chất liệu</td><td>Số lần bạn làm lại cho tới khi tay quen</td></tr>
<tr><td>Biết làm nhưng không biết học tiếp gì</td><td>Xếp lại thứ tự học và chốt mục tiêu từng tháng</td><td>Động lực duy trì khi không có buổi học</td></tr>
<tr><td>Cần hồ sơ để đi xin việc</td><td>Chọn món nào nên làm, bỏ món nào, chữa tới mức nộp được</td><td>Việc tự liên hệ và đi phỏng vấn</td></tr>
<tr><td>Đã đi làm, cần nâng một kỹ năng hẹp</td><td>Đi thẳng vào đúng kỹ năng đó, bỏ hết phần đã biết</td><td>Kinh nghiệm làm job thật với khách thật</td></tr>
</tbody>
</table>

<p>Nhìn bảng trên sẽ thấy một quy luật: kèm riêng mua được phản hồi và thứ tự, không mua được số giờ bạn ngồi làm. Ai kỳ vọng ngược lại thì buổi nào cũng thấy hụt. Năm hình thức kèm phổ biến và cách chọn giữa chúng được tách riêng trong bài <a href="blog-hoc-kem-3d.html">học kèm 3D</a>.</p>

<h2>Năm tiêu chí chọn người kèm 3D Blender</h2>

<p>Phần lớn người học chọn người kèm theo lượng người theo dõi hoặc theo một tấm hình đẹp trên trang cá nhân. Hai thứ đó nói rất ít về khả năng dạy. Năm tiêu chí dưới đây nói nhiều hơn.</p>

<h3>Có sản phẩm đã giao cho khách, không chỉ có bài tập</h3>
<p>Hình bài tập được làm trong điều kiện lý tưởng: không hạn chót, không khách sửa, không bản vẽ kỹ thuật phải bám. Người đã giao hàng thật biết chỗ nào trong quy trình hay vỡ và dạy bạn tránh từ đầu. Khi xem hồ sơ của người kèm, hỏi thẳng món nào là job thật và vòng sửa của nó diễn ra thế nào.</p>

<h3>Nhận xét vào file, không nhận xét vào cảm giác</h3>
<p>Nhận xét dùng được nghe như sau: lưới ở cạnh bo đang gãy vì thiếu một vòng cắt, phản xạ trên nắp chai bị bẩn vì đèn phụ đặt quá gần. Nhận xét không dùng được nghe như sau: hình chưa có hồn, cần tự nhiên hơn. Thử một buổi là đủ để phân biệt.</p>

<h3>Nói được thứ tự học, kể cả phần bạn chưa cần</h3>
<p>Người kèm tốt sẽ nói bạn tháng này bỏ qua phần nào. Nghe thì ngược đời vì họ đang bán giờ, nhưng đó chính là dấu hiệu đáng tin nhất. Thứ tự bảy kỹ năng của nghề được xếp sẵn trong bài <a href="blog-lo-trinh-tu-hoc-blender.html">lộ trình tự học Blender</a>, bạn có thể mang theo để đối chiếu với lộ trình mà người kèm đề xuất.</p>

<h3>Dám nói bạn chưa cần kèm</h3>
<p>Nếu bạn mới học hai tuần và người kèm đề nghị ngay gói dài hạn, đó là dấu hiệu nên chậm lại. Câu trả lời tử tế trong trường hợp đó là đi hết phần miễn phí trước đã, rồi quay lại khi có bài để chữa.</p>

<h3>Có cách đo tiến bộ ngoài cảm giác</h3>
<p>Buổi kèm nên kết thúc bằng một việc cụ thể phải làm xong trước buổi sau, và buổi sau mở ra bằng việc xem lại đúng việc đó. Không có vòng lặp này thì mọi buổi đều vui và không buổi nào dẫn tới đâu. Cách chọn gia sư theo từng mảng được nói kỹ hơn ở bài <a href="blog-gia-su-blender.html">gia sư Blender</a>.</p>

<blockquote><p>Thứ bạn trả tiền trong một buổi kèm không phải là kiến thức. Kiến thức miễn phí và nhiều tới mức thừa. Thứ bạn trả tiền là một người nhìn đúng file của bạn và nói đúng một câu khiến bạn không mất thêm ba tuần nữa.</p></blockquote>

<h2>Một buổi kèm chạy đúng trông như thế nào</h2>

<p>Giả định buổi học kéo dài chín mươi phút, học trực tuyến, hai bên cùng mở Blender. Cấu trúc dưới đây là cấu trúc dễ kiểm chứng nhất, bạn có thể dùng nó để tự chấm buổi học của mình.</p>

<table>
<thead><tr><th>Phút</th><th>Việc diễn ra</th><th>Dấu hiệu buổi học đang trôi</th></tr></thead>
<tbody>
<tr><td>0 tới 10</td><td>Mở file bạn làm tuần trước, nghe bạn kể chỗ kẹt</td><td>Người kèm nói liên tục còn bạn chưa mở file nào</td></tr>
<tr><td>10 tới 35</td><td>Soi bài: lưới, vật liệu, ánh sáng, bố cục, theo đúng thứ tự đó</td><td>Nhận xét chung chung, không chỉ được vào vùng nào trên màn hình</td></tr>
<tr><td>35 tới 70</td><td>Bạn sửa trực tiếp, người kèm ngồi cạnh và chỉnh khi bạn lệch</td><td>Người kèm giành chuột và sửa hộ cho nhanh</td></tr>
<tr><td>70 tới 85</td><td>Chốt một bài về nhà, nhỏ và làm được trong tuần</td><td>Bài về nhà to tới mức tuần sau bạn không mang gì tới</td></tr>
<tr><td>85 tới 90</td><td>Ghi lại ba câu: sai gì, sửa gì, tuần sau xem lại gì</td><td>Buổi học kết thúc bằng một câu động viên chung chung</td></tr>
</tbody>
</table>

<p>Điểm hay bị bỏ qua nhất là khoảng từ phút 35 tới 70. Người kèm sửa hộ thì hình đẹp lên ngay trong buổi, bạn thấy đáng tiền, nhưng tuần sau tay bạn vẫn không biết làm. Buổi kèm tốt thường kém vui hơn vì bạn phải tự làm phần khó trong khi có người nhìn.</p>

<figure>
  <img src="assets/hydran-mu-bao-hiem-va-may-bang-tu.webp" alt="Mũ bảo hiểm đua xe sờn vết xước đặt cạnh một máy ghi âm băng cối cũ trong căn phòng tối, ánh đèn vàng cam hắt từ bên phải làm nổi lớp bụi trên vỏ mũ" loading="lazy" width="1600" height="676">
  <figcaption><strong>Một cảnh trong bài tốt nghiệp của học viên LXAM Academy.</strong> Phần khó nhất của cảnh này không phải mô hình chiếc mũ, mà là lượng bụi và vết xước vừa đủ để vật trông đã qua sử dụng mà không thành bẩn. Đây đúng là loại quyết định mà người học rất khó tự chấm, và là lý do nhiều người tìm tới kèm riêng ở giai đoạn này.</figcaption>
</figure>

<h2>Bản đồ sáu bài trong chuỗi học kèm 3D Blender</h2>

<p>Sáu bài dưới đây giải quyết sáu tình huống khác nhau. Đọc đúng bài theo tình huống của bạn sẽ nhanh hơn đọc cả chuỗi.</p>

<table>
<thead><tr><th>Bạn đang hỏi gì</th><th>Bài nên đọc</th></tr></thead>
<tbody>
<tr><td>Kèm riêng có đáng tiền không, đáng vào lúc nào</td><td><a href="blog-hoc-blender-kem-1-1.html">học kèm 1 kèm 1 Blender</a></td></tr>
<tr><td>Có những hình thức kèm nào, chọn ra sao</td><td><a href="blog-hoc-kem-3d.html">học kèm 3D và năm hình thức</a></td></tr>
<tr><td>Mới vào đồ hoạ, chưa biết chọn nhánh nào</td><td><a href="blog-hoc-kem-1-1-do-hoa.html">học kèm 1 kèm 1 đồ hoạ</a></td></tr>
<tr><td>Cần người đồng hành dài hạn theo từng tuần</td><td><a href="blog-gia-su-blender.html">gia sư Blender</a></td></tr>
<tr><td>Muốn nhận việc dựng hình sản phẩm</td><td><a href="blog-kem-rieng-dung-hinh-san-pham.html">kèm riêng dựng hình sản phẩm</a></td></tr>
<tr><td>Cần hồ sơ đủ món để đi xin việc</td><td><a href="blog-kem-1-1-lam-portfolio-3d.html">kèm 1 kèm 1 làm portfolio 3D</a></td></tr>
</tbody>
</table>

<p>Nếu đọc xong vẫn thấy mình nghiêng về lớp có giáo trình hơn là kèm riêng, bản tổng hợp <a href="blog-chon-khoa-hoc-3d-blender.html">chọn khoá học 3D Blender</a> xếp các kiểu lớp theo bốn trục và dùng chung một cách so sánh với bài này.</p>

<h2>Danh sách kiểm tra trước khi đóng tiền buổi kèm</h2>

<p>Chạy qua danh sách này trước khi chuyển khoản. Thiếu hai mục trở lên thì nên hỏi lại cho rõ, đừng vội.</p>

<ul>
  <li>Bạn đã có ít nhất một file để mang tới buổi đầu, không phải tới tay không.</li>
  <li>Bạn nói được trong một câu thứ mình muốn có sau tám buổi, ví dụ một hình sản phẩm nộp được cho khách.</li>
  <li>Người kèm đã xem bài của bạn trước khi báo giá, thay vì báo giá trước rồi mới xem.</li>
  <li>Hai bên thống nhất buổi học có ghi hình lại hay không, để bạn xem lại phần thao tác.</li>
  <li>Có quy định rõ về dời buổi và hoàn tiền khi một bên bận đột xuất.</li>
  <li>Bạn biết sau buổi một mình sẽ phải làm gì ở nhà, và việc đó vừa với quỹ thời gian thật của bạn.</li>
  <li>Bạn đã quy học phí về một lần chữa bài để so với nơi khác, cách tính nằm trong bài <a href="blog-hoc-phi-khoa-hoc-blender.html">học phí khoá học Blender</a>.</li>
</ul>

<h2>Mặt bất lợi của học kèm, nói thẳng</h2>

<p>Chúng tôi có dạy kèm nên phần này càng phải nói rõ, nếu không bài viết chỉ là quảng cáo dài.</p>

<ul>
  <li><strong>Đắt trên mỗi giờ.</strong> Cùng một số tiền, lớp đông cho bạn nhiều giờ hơn nhiều. Kèm chỉ thắng khi bạn dùng đúng vào phần mình kẹt, dùng sai thì thua xa.</li>
  <li><strong>Dễ sinh ỷ lại.</strong> Có người chờ tới buổi kèm mới chịu động vào file, và tiến bộ dừng lại ngay giữa hai buổi.</li>
  <li><strong>Không có bạn học.</strong> Mất phần nhìn người khác làm và so bài, vốn là động lực lớn với nhiều người.</li>
  <li><strong>Phụ thuộc vào một người.</strong> Bạn thừa hưởng cả điểm mạnh lẫn điểm mù của người kèm. Xem bài của vài người khác nhau để không bị đóng khung.</li>
  <li><strong>Khó duy trì dài hạn.</strong> Học phí theo giờ cộng dồn nhanh. Nhiều người dùng kèm theo từng đợt ngắn vào lúc kẹt thay vì kèm liên tục cả năm, và đó thường là cách dùng tiền khôn hơn.</li>
</ul>

<p>Nói ngắn gọn, học kèm 3D Blender là công cụ sửa chỗ kẹt chứ không phải con đường chính. Con đường chính vẫn là số bài bạn làm xong. Nếu bạn muốn một bản đồ tổng thể để biết mình đang đứng ở khâu nào trước khi mua giờ kèm, phần mục lục của <a href="cam-nang.html">cẩm nang Blender</a> dùng được ngay cho việc đó.</p>

<h2>Hỏi đáp</h2>

<p class="faq-q">Học kèm 3D Blender khác gì học lớp đông?</p>
<p>Khác ở chỗ ai là trung tâm của buổi học. Lớp đông chạy theo giáo trình, bài của bạn chỉ được nhắc tới khi tới lượt. Buổi kèm chạy theo file của bạn: người kèm mở đúng cảnh bạn đang làm, chỉ chỗ sai và sửa ngay trước mặt bạn. Đổi lại, kèm đắt hơn trên mỗi giờ và không có bạn học để so bài, nên nhiều người chọn cách học lớp làm nền rồi mua vài buổi kèm vào đúng lúc kẹt.</p>

<p class="faq-q">Người mới hoàn toàn có nên học kèm 3D Blender ngay không?</p>
<p>Thường là chưa nên. Hai tới ba tuần đầu chỉ là làm quen giao diện và thao tác, phần đó tài liệu miễn phí dạy tốt và không đáng trả tiền theo giờ. Thời điểm kèm có giá trị nhất là khi bạn đã làm xong một hai bài, nhìn thấy nó chưa ổn nhưng không biết hỏng ở khâu nào. Lúc đó một buổi kèm tiết kiệm được nhiều tuần mò mẫm.</p>

<p class="faq-q">Một tuần nên học kèm mấy buổi?</p>
<p>Một buổi mỗi tuần là nhịp hợp lý với phần lớn người vừa đi học vừa đi làm, vì giữa hai buổi bạn cần thời gian làm bài để có cái mang đi chữa. Kèm hai ba buổi một tuần mà không kịp làm bài ở giữa thì buổi sau biến thành nghe giảng, đó là kiểu đốt tiền âm thầm nhất.</p>

<p class="faq-q">Học kèm bao nhiêu buổi thì đủ?</p>
<p>Không có con số chung, nhưng có một dấu hiệu dừng rõ ràng: khi bạn tự chỉ ra được lỗi của mình trước khi người kèm chỉ, và hai ba buổi liên tiếp không còn mở ra vấn đề mới. Lúc đó thứ bạn cần là làm nhiều bài hơn chứ không phải mua thêm giờ. Nhiều người quay lại kèm sau đó vài tháng, khi bước sang mảng mới và lại kẹt.</p>

<p class="faq-q">Học kèm online có kém hơn kèm trực tiếp không?</p>
<p>Với Blender thì gần như không, vì toàn bộ công việc nằm trong màn hình. Chia sẻ màn hình hai chiều cho phép người kèm nhìn thẳng vào file và thao tác mẫu, đôi khi còn rõ hơn ngồi cạnh nhau. Thứ online thua là không khí nhóm và việc nhìn người khác làm, nên ai cần áp lực đồng đội thì nên ghép thêm một lớp có bạn học.</p>

<hr class="hr">

<p>Việc cụ thể nên làm trong tuần này: mở lại file gần nhất của bạn và viết ra một câu duy nhất về chỗ bạn nghĩ nó đang hỏng. Mang đúng câu đó đi hỏi, dù là hỏi người kèm, hỏi cộng đồng hay tự tra, bạn sẽ đi nhanh hơn hẳn so với việc mô tả chung chung rằng hình chưa đẹp. Nếu muốn xem cách hai hệ học của chúng tôi chia chặng và quy định mỗi chặng phải nộp được gì, trang <a href="khoa-hoc.html">khoá học 3D Blender</a> ghi rõ từng mốc để bạn so với lộ trình của mình.</p>
""",
    },
    {
        "slug": "chon-khoa-hoc-3d-blender",
        "title": "Chọn khoá học 3D Blender: tổng hợp đầy đủ",
        "desc": "Chọn khoá học 3D Blender theo bốn trục: mục tiêu nghề, hình thức học, số lần được chữa bài và học phí. Kèm bảng so sánh và bản đồ tám bài hướng dẫn.",
        "tag": "Định hướng",
        "date": "2026-12-07",
        "date_vn": "07/12/2026",
        "read": "12 phút đọc",
        "thumb": "assets/blog-thumb-chon-khoa-hoc-3d-blender.webp",
        "faq": [
            ('Chọn khoá học 3D Blender nên bắt đầu từ câu hỏi nào?',
             'Bắt đầu từ việc bạn muốn làm ra loại hình nào sau sáu tháng: hình sản phẩm, shot xe, phối cảnh sự kiện hay animation. Trả lời được câu đó thì phần còn lại chỉ là chọn hình thức và đối chiếu số lần được chữa bài. Nếu chưa trả lời được, đừng đóng tiền ngay, hãy làm thử một món nhỏ trước đã.'),
            ('Người mới hoàn toàn có cần học modeling trước rồi mới học render không?',
             'Không bắt buộc. Thứ tự hợp lý hơn là đi một vòng ngắn qua cả chuỗi dựng hình, vật liệu, ánh sáng và kết xuất trên một món thật đơn giản, rồi mới đào sâu từng khâu. Học modeling một năm mà chưa bao giờ kết xuất xong một hình là lỗi thường gặp nhất ở người tự học.'),
            ('Khoá nào rẻ nhất trong các kiểu kể trên?',
             'Thư viện video tự học rẻ nhất tính theo số tiền bỏ ra, nhưng đắt nhất tính theo tỉ lệ bỏ giữa chừng. Cách so sánh công bằng hơn là chia học phí cho số lần bài của bạn được mở ra chữa. Chúng tôi không nêu con số cụ thể ở đây vì học phí mỗi nơi mỗi khác và thay đổi theo thời điểm.'),
            ('Đang dùng 3ds Max, chuyển sang Blender có phải học lại từ đầu không?',
             'Không. Phần tư duy khối, tỉ lệ, ánh sáng và bố cục giữ lại được gần hết, phần phải học lại chủ yếu là phím tắt và cách Blender tổ chức modifier với node. Khoảng thời gian làm quen thường tính bằng tuần chứ không phải bằng năm.'),
        ],
        "body": """
<p class="lead">Chọn khoá học 3D Blender đúng chỉ cần bốn thông tin: bạn muốn làm ra loại hình nào, bạn học được vào giờ nào, mỗi khoá cho bài của bạn được chữa bao nhiêu lần, và học phí quy về một lần chữa bài là bao nhiêu. Bốn câu đó lọc được gần hết thị trường, nhanh hơn việc đọc danh sách bài giảng của mười nơi khác nhau.</p>

<p>Trang này là bản tổng hợp: chỗ đứng cao hơn để bạn thấy toàn bản đồ và biết nên đọc bài nào trước. Phần nào bất lợi cho nơi dạy, kể cả chúng tôi, vẫn được nói thẳng.</p>

<h2>Bốn trục quyết định khi chọn khoá học 3D Blender</h2>

<p>Người mới thường so sánh theo số giờ video và số bài giảng. Hai chỉ số đó gần như không dự báo được kết quả. Bốn trục dưới đây thì có.</p>

<h3>Trục một: loại hình bạn muốn làm ra</h3>
<p>Các mảng của Blender cần bộ kỹ năng lệch nhau khá xa. Hình sản phẩm cần độ chính xác hình khối và kiểm soát phản xạ. Shot xe cần đọc ánh sáng trên bề mặt sơn. Phối cảnh sự kiện cần tư duy không gian. Chọn khoá trước khi chọn mảng là lý do phổ biến khiến người học mất vài tháng cho phần mình không dùng tới.</p>

<h3>Trục hai: hình thức học khớp với lịch sống của bạn</h3>
<p>Lớp trực tiếp cho nhịp đi học. Lớp trực tuyến giữ được nhịp đó mà bỏ được thời gian đi lại. Thư viện video cho tự do tối đa và lấy lại bằng tỉ lệ bỏ dở cao. Kèm riêng nhanh nhất nhưng đắt nhất trên mỗi giờ. Không có kiểu nào tốt nhất, chỉ có kiểu khớp hoặc không khớp với tuần của bạn.</p>

<h3>Trục ba: số lần bài của bạn được mở ra chữa</h3>
<p>Trục quan trọng nhất, và cũng là trục ít được ghi trên trang bán khoá nhất. Hỏi thẳng: trong cả khoá, file của riêng tôi được mở ra và nhận xét bao nhiêu lần? Nếu câu trả lời là hỏi đáp trong nhóm chat thì đó là thư viện video kèm diễn đàn, không phải lớp học.</p>

<h3>Trục bốn: học phí quy về cùng một đơn vị</h3>
<p>So học phí tổng giữa hai nơi là so hai thứ khác nhau. Cách đọc công bằng hơn là chia học phí cho số lần được chữa bài, rồi nhìn thêm số món hoàn chỉnh bạn cầm được khi hết khoá. Cách quy đổi chi tiết nằm trong bài <a href="blog-hoc-phi-khoa-hoc-blender.html">học phí khoá học Blender</a>.</p>

<blockquote><p>Thứ bạn trả tiền trong một khoá học 3D không phải quyền xem bài giảng, mà là thời gian của người mở file bạn ra và chỉ đúng chỗ sai. Mọi tiêu chí khác đều xếp sau tiêu chí đó.</p></blockquote>

<h2>Bảng so sánh bốn kiểu khoá học 3D Blender</h2>

<p>Bốn kiểu dưới đây tồn tại song song ở Việt Nam và đều tự gọi là khoá học 3D.</p>

<div class="table-wrap">
<table>
<thead><tr><th>Tiêu chí</th><th>Thư viện video</th><th>Lớp trực tiếp</th><th>Lớp trực tuyến</th><th>Kèm riêng 1 kèm 1</th></tr></thead>
<tbody>
<tr><td>Nhịp học</td><td>Bạn tự tạo</td><td>Mạnh nhất</td><td>Có lịch cố định</td><td>Hẹn theo bạn</td></tr>
<tr><td>Bài được chữa riêng</td><td>Hầu như không</td><td>Theo lượt trong lớp</td><td>Theo lượt trong lớp</td><td>Mỗi buổi</td></tr>
<tr><td>Tốc độ sửa sai</td><td>Chậm hoặc không</td><td>Trong buổi</td><td>Theo tuần</td><td>Ngay lập tức</td></tr>
<tr><td>Chi phí tương đối</td><td>Thấp nhất</td><td>Trung bình</td><td>Trung bình</td><td>Cao nhất</td></tr>
<tr><td>Rủi ro bỏ giữa chừng</td><td>Cao nhất</td><td>Thấp</td><td>Trung bình</td><td>Thấp nhất</td></tr>
<tr><td>Hợp với ai</td><td>Người đã có nền, cần tra cứu</td><td>Người mới ở gần trung tâm</td><td>Người ở xa hoặc đi làm</td><td>Người đang kẹt một khâu</td></tr>
<tr><td>Thứ thường thiếu</td><td>Chẩn đoán lỗi riêng</td><td>Thời lượng dành riêng</td><td>Cảm giác có người ngồi cạnh</td><td>Bạn học cùng tiến độ</td></tr>
</tbody>
</table>
</div>

<p>Bảng này không chỉ ra kiểu tốt nhất. Nó chỉ ra rằng chọn sai kiểu là cách mất tiền phổ biến nhất: mua thư viện video khi vấn đề thật là không biết mình sai ở đâu, hoặc mua kèm riêng khi chỉ thiếu nhịp ngồi vào bàn. So sánh sâu hai thái cực nằm trong bài <a href="blog-tu-hoc-blender-hay-hoc-kem.html">tự học Blender hay học kèm</a>.</p>

<h2>Chọn theo mục tiêu nghề: ba nhánh thường gặp</h2>

<p>Ba nhánh dưới đây chiếm phần lớn nhu cầu thật của thị trường hình thương mại ở Việt Nam.</p>

<h3>Nhánh dựng hình, nếu bạn thích hình khối và chi tiết</h3>
<p>Nhánh có nhiều việc ổn định nhất, vì job nào cũng cần người dựng. Thứ tự kỹ năng và bài tập đo được tiến bộ nằm trong bài <a href="blog-khoa-hoc-modeling-3d.html">khoá học modeling 3D</a>, còn bài <a href="blog-hoc-modeling-3d-tu-dau.html">học modeling 3D từ đâu</a> đi từ bước sớm hơn nữa.</p>

<h3>Nhánh ánh sáng và kết xuất, nếu bạn thích phần hình ra khỏi máy</h3>
<p>Nhánh này quyết định hình của bạn trông giống ảnh thật hay giống bài tập. Nội dung cần học nằm trong bài <a href="blog-khoa-hoc-render.html">khoá học render</a>, phần chọn engine có bài riêng về <a href="blog-hoc-render-cycles-va-eevee.html">học render Cycles và Eevee</a>.</p>

<h3>Nhánh hình sản phẩm thương mại, nếu bạn muốn nhận job sớm</h3>
<p>Nhánh ngắn nhất tính từ lúc học tới lúc có thứ bán được. Chuỗi việc từ nhận bản vẽ tới bàn giao file nằm trong bài <a href="blog-khoa-hoc-dung-hinh-san-pham.html">khoá học dựng hình sản phẩm</a>. Nếu bạn cần hình cho sản phẩm của mình chứ không phải để học, phần <a href="dich-vu.html">dịch vụ render 3D sản phẩm</a> mô tả cách chúng tôi nhận việc.</p>

<figure>
  <img src="assets/hydran-porsche-dan-dau-duong-dua.webp" alt="Shot xe đua dẫn đầu đường pit do học viên LXAM dựng và kết xuất trong Blender" loading="lazy" width="1600" height="676">
  <figcaption><strong>Một shot trong dự án Hydran do học viên thực hiện.</strong> Dạng bài này là thước đo tốt hơn mọi chứng chỉ: nó cho thấy người học đã đi hết chuỗi dựng hình, vật liệu, ánh sáng và hậu kỳ trên cùng một món, chứ không chỉ xem xong bài giảng.</figcaption>
</figure>

<h2>Chọn theo hoàn cảnh: ở TPHCM, ở xa, hay vừa đi làm</h2>

<p>Trục hình thức học nghe trừu tượng, nhưng đặt vào hoàn cảnh cụ thể thì gọn lại rất nhanh.</p>

<p><strong style="color:#fff;">Ở TPHCM và lịch làm việc đều đặn:</strong> lớp trực tiếp vẫn hơn ở phần nhịp và phần được nhìn bài ngay trên màn hình. Cách tính thời gian đi lại nằm trong bài <a href="blog-khoa-hoc-3d-tai-tphcm.html">khoá học 3D tại TPHCM</a>.</p>

<p><strong style="color:#fff;">Ở xa hoặc giờ giấc thất thường:</strong> lớp trực tuyến theo lịch là phương án cân bằng nhất. Bốn tiêu chí chọn lớp từ xa nằm trong bài <a href="blog-khoa-hoc-3d-online.html">khoá học 3D online</a>.</p>

<p><strong style="color:#fff;">Chưa từng mở Blender:</strong> đừng chọn khoá theo mảng ngay. Đi một vòng ngắn qua cả chuỗi trước, theo thứ tự trong bài <a href="blog-khoa-hoc-blender-3d-cho-nguoi-moi.html">khoá học Blender 3D cho người mới</a>, rồi mới đào sâu. Nền chung này cũng được mô tả trong bài <a href="blog-khoa-hoc-3d-blender.html">khoá học 3D Blender</a> học những gì.</p>

<p><strong style="color:#fff;">Đang dùng 3ds Max hoặc C4D:</strong> phần phải học lại ít hơn bạn tưởng. Lộ trình chuyển đổi nằm trong bài <a href="blog-chuyen-tu-3ds-max-sang-blender.html">chuyển từ 3ds Max sang Blender</a>.</p>

<h2>Hai thứ nên kiểm tra trước khi đóng tiền</h2>

<p>Thứ nhất là máy. Phát hiện máy không kham nổi khâu kết xuất vào giữa khoá là lúc tốn kém nhất. Mức nào đủ và mức nào chỉ là mong muốn được nói rõ trong bài <a href="blog-cau-hinh-may-hoc-blender.html">cấu hình máy học Blender</a>.</p>

<p>Thứ hai là kỳ vọng thời gian. Nhiều người bỏ ở tuần thứ tư không vì khoá dở, mà vì nghĩ hai tháng là xong. Các mốc thực tế nằm trong bài <a href="blog-hoc-blender-3d-bao-lau.html">học Blender 3D bao lâu</a>.</p>

<h2>Danh sách kiểm tra trước khi chọn khoá học 3D Blender</h2>

<p>Mười câu, dùng được cho bất cứ nơi dạy nào. Nơi làm tử tế trả lời thẳng cả những câu bất lợi cho họ.</p>

<ul>
<li>Trong cả khoá, file của riêng tôi được mở ra chữa bao nhiêu lần?</li>
<li>Chữa bài là nhận xét riêng cho file của tôi hay nhận xét chung trước lớp?</li>
<li>Khoá dừng ở dựng hình, hay có cả vật liệu, ánh sáng và kết xuất?</li>
<li>Hết khoá tôi cầm được bao nhiêu món hoàn chỉnh đủ đưa vào portfolio?</li>
<li>Người chữa bài đang làm dự án thật không, xem dự án đó ở đâu?</li>
<li>Cho tôi xem bài học viên, cả bài tốt lẫn bài còn yếu?</li>
<li>Có bài nộp bắt buộc kèm hạn không, nộp trễ thì xử lý thế nào?</li>
<li>Học phí đã gồm những gì, còn khoản nào phát sinh sau không?</li>
<li>Nghỉ giữa khoá thì bảo lưu ra sao, hết khoá còn được hỏi nghề không?</li>
<li>Yêu cầu cấu hình máy tối thiểu là bao nhiêu?</li>
</ul>

<p>Câu một, câu bốn và câu sáu lọc mạnh nhất. Nơi dạy có kết quả thật luôn có sẵn ví dụ đưa bạn xem ngay trong buổi tư vấn. Trang <a href="hoc-vien.html">bài tập học viên</a> là dạng bằng chứng bạn nên đòi ở bất cứ đâu.</p>

<h2>Bản đồ tám bài: nên đọc theo thứ tự nào</h2>

<p>Thứ tự dưới đây đi từ câu hỏi chung tới câu hỏi hẹp.</p>

<ul>
<li>Hiểu phạm vi trước: <a href="blog-khoa-hoc-3d-blender.html">khoá học 3D Blender</a> gồm những gì.</li>
<li>Nếu bạn là người mới: <a href="blog-khoa-hoc-blender-3d-cho-nguoi-moi.html">khoá học Blender 3D cho người mới</a>.</li>
<li>Chọn nhánh dựng hình: <a href="blog-khoa-hoc-modeling-3d.html">khoá học modeling 3D</a>.</li>
<li>Chọn nhánh kết xuất: <a href="blog-khoa-hoc-render.html">khoá học render</a>.</li>
<li>Chọn nhánh thương mại: <a href="blog-khoa-hoc-dung-hinh-san-pham.html">khoá học dựng hình sản phẩm</a>.</li>
<li>Học tại thành phố: <a href="blog-khoa-hoc-3d-tai-tphcm.html">khoá học 3D tại TPHCM</a>.</li>
<li>Học từ xa: <a href="blog-khoa-hoc-3d-online.html">khoá học 3D online</a>.</li>
<li>Cuối cùng mới tới tiền: <a href="blog-hoc-phi-khoa-hoc-blender.html">học phí khoá học Blender</a>.</li>
</ul>

<p>Có một đường ngắn hơn: tải <a href="cam-nang.html">cẩm nang Blender miễn phí</a>, làm phần bài tập đầu trong đó, rồi xem mình còn muốn đi tiếp không. Đó là cách thử nghề rẻ nhất.</p>

<h2>Chọn khoá học 3D Blender là chọn người chữa bài</h2>

<p>Rút lại một câu: chọn khoá học 3D Blender không phải chọn nơi có nhiều bài giảng nhất, mà chọn nơi có người mở file của bạn ra đủ nhiều lần để bạn kịp sửa trước khi mất hứng. Bốn trục ở đầu bài chỉ là cách kiểm tra điều đó một cách có hệ thống.</p>

<p>Muốn đối chiếu với một chương trình cụ thể, hai hệ đào tạo ở trang <a href="khoa-hoc.html">khoá học 3D Blender</a> ghi rõ bài nộp từng tuần và cách chữa bài, còn học phí từng gói nằm ở trang <a href="lo-trinh.html">lộ trình và học phí</a>. Mức thu nhập của mảng này được mô tả theo khoảng, ghi rõ là ước lượng, trong trang <a href="nghe-nghiep.html">nghề 3D artist</a>.</p>

<h2>Hỏi đáp</h2>

<p class="faq-q">Chọn khoá học 3D Blender nên bắt đầu từ câu hỏi nào?</p>
<p>Bắt đầu từ việc bạn muốn làm ra loại hình nào sau sáu tháng: hình sản phẩm, shot xe, phối cảnh sự kiện hay animation. Trả lời được câu đó thì phần còn lại chỉ là chọn hình thức và đối chiếu số lần được chữa bài. Nếu chưa trả lời được, đừng đóng tiền ngay, hãy làm thử một món nhỏ trước đã.</p>

<p class="faq-q">Người mới hoàn toàn có cần học modeling trước rồi mới học render không?</p>
<p>Không bắt buộc. Thứ tự hợp lý hơn là đi một vòng ngắn qua cả chuỗi dựng hình, vật liệu, ánh sáng và kết xuất trên một món thật đơn giản, rồi mới đào sâu từng khâu. Học modeling một năm mà chưa bao giờ kết xuất xong một hình là lỗi thường gặp nhất ở người tự học.</p>

<p class="faq-q">Khoá nào rẻ nhất trong các kiểu kể trên?</p>
<p>Thư viện video tự học rẻ nhất tính theo số tiền bỏ ra, nhưng đắt nhất tính theo tỉ lệ bỏ giữa chừng. Cách so sánh công bằng hơn là chia học phí cho số lần bài của bạn được mở ra chữa, như bài <a href="blog-hoc-phi-khoa-hoc-blender.html">học phí khoá học Blender</a> trình bày. Chúng tôi không nêu con số cụ thể ở đây vì học phí mỗi nơi mỗi khác và thay đổi theo thời điểm.</p>

<p class="faq-q">Đang dùng 3ds Max, chuyển sang Blender có phải học lại từ đầu không?</p>
<p>Không. Phần tư duy khối, tỉ lệ, ánh sáng và bố cục giữ lại được gần hết, phần phải học lại chủ yếu là phím tắt và cách Blender tổ chức modifier với node. Khoảng thời gian làm quen thường tính bằng tuần chứ không phải bằng năm, chi tiết trong bài <a href="blog-chuyen-tu-3ds-max-sang-blender.html">chuyển từ 3ds Max sang Blender</a>.</p>

<hr class="hr">

<p>Đang cầm hai ba lựa chọn và chưa biết chọn cái nào? Gửi cho chúng tôi mô tả từng khoá: số buổi, số người một lớp, số lần chữa bài và số bài nộp. Chúng tôi sẽ nói thẳng cái nào phù hợp hơn, kể cả khi câu trả lời là chưa nên học ở đâu cả. Bước tiếp theo cụ thể nhất: mở trang <a href="khoa-hoc.html">khoá học 3D Blender</a> xem lộ trình hai hệ, hoặc tải <a href="cam-nang.html">cẩm nang Blender</a> và làm bài tập đầu tiên trong tuần này.</p>
""",
    },
    {
        "slug": "ai-ket-hop-3d-quy-trinh-lam-hinh",
        "title": "AI kết hợp 3D: dùng ở khâu nào trong quy trình",
        "desc": "AI kết hợp 3D trong quy trình làm hình: khâu nào AI rút ngắn thật, khâu nào nó làm hỏng hình, và danh sách kiểm tra tám mục trước khi gửi khách duyệt.",
        "tag": "Kỹ thuật",
        "date": "2026-11-30",
        "date_vn": "30/11/2026",
        "read": "11 phút đọc",
        "thumb": "assets/blog-thumb-ai-ket-hop-3d-quy-trinh-lam-hinh.webp",
        "faq": [
            ("AI kết hợp 3D có thay được người dựng hình không?",
             "Ở mảng hình thương mại thì chưa, vì khách duyệt sản phẩm của họ chứ không duyệt một vật giống sản phẩm. AI đang thay được phần bối cảnh, phần biến thể và phần nháp ý tưởng. Phần hình khối đúng tỉ lệ và đúng chi tiết vẫn phải dựng."),
            ("Khách có chịu hình có dùng AI không?",
             "Tùy hợp đồng. Một số nhãn hàng cấm dùng ảnh sinh bằng AI trong vật liệu thương mại, một số chỉ cấm ở phần sản phẩm. Cách an toàn là hỏi trước khi báo giá và ghi rõ trong báo giá khâu nào có AI tham gia."),
            ("Nên học Blender trước hay học AI trước?",
             "Học dựng hình và ánh sáng trước. AI khuếch đại gốc của bạn, nên gốc sai thì nó chỉ làm cái sai đó nhiều hơn và nhanh hơn. Người chưa phân biệt được hình đẹp và hình đúng thường mất nhiều thời gian hơn khi có AI."),
            ("Dùng AI thì bớt được bao nhiêu thời gian?",
             "Theo ước lượng từ cách chúng tôi đang làm, phần rút ngắn rõ nhất nằm ở moodboard, biến thể bối cảnh và dọn hậu kỳ. Khâu dựng hình và khâu sửa theo góp ý của khách gần như không đổi. Đây là ước lượng, không phải số liệu đo."),
            ("Hình AI có nên đưa vào portfolio không?",
             "Được, nếu bạn ghi rõ khâu nào AI làm và khâu nào bạn làm. Người tuyển nhìn hình là biết, nên giấu thì mất điểm hơn là nói thật. Bộ hình mạnh nhất vẫn là bộ cho thấy bạn kiểm soát được kết quả."),
        ],
        "body": """
<p class="lead">AI kết hợp 3D trong quy trình làm hình hữu dụng nhất ở hai đầu: trước khi dựng, để chốt ý tưởng nhanh, và sau khi render, để nhân một bản gốc thành nhiều biến thể. Phần giữa, tức là dựng hình đúng tỉ lệ và đánh ánh sáng cho đúng chất liệu, hiện vẫn là phần bạn phải tự làm nếu hình đó phải qua một vòng duyệt thật.</p>

<p>Bài này viết từ góc một studio đang nhận job. Chúng tôi nói cả phần AI giúp thật và phần AI làm mất thêm thời gian, vì cả hai đều xuất hiện trong cùng một dự án.</p>

<h2>AI kết hợp 3D giải quyết được vấn đề gì</h2>

<p>Hình thương mại tốn thời gian ở ba chỗ: nghĩ ra phương án, dựng nó ra, và làm thêm các phiên bản cho từng nơi đăng. AI đang cắt được chỗ thứ nhất và chỗ thứ ba.</p>

<p>Ở chỗ thứ nhất, thay vì phác ba hướng trong một buổi, bạn đưa ra mười hướng trong nửa tiếng để khách chỉ vào cái họ muốn. Cái lợi nằm ở việc chốt hướng sớm, trước khi ai đó bỏ ba ngày dựng nhầm thứ.</p>

<p>Ở chỗ thứ ba, một bản render gốc sạch có thể thành năm tới mười biến thể bối cảnh mà không phải dựng lại cảnh. Khách luôn cần thêm tỉ lệ dọc, thêm màu nền, thêm phiên bản cho từng chiến dịch.</p>

<p>Cái AI chưa giải quyết được là chỗ thứ hai, tức phần dựng. Không phải vì AI vẽ xấu, mà vì khách duyệt đúng sản phẩm của họ: đúng số đường chỉ, đúng kiểu nắp, đúng chữ trên nhãn. Một vật trông giống sản phẩm không qua được vòng duyệt đó.</p>

<h2>Bảy khâu trong quy trình, AI vào được chỗ nào</h2>

<p>Bảng dưới đây là cách chúng tôi chia việc trong một dự án hình sản phẩm. Cột cuối là phần quan trọng nhất: rủi ro khi giao khâu đó cho AI.</p>

<div class="table-wrap">
<table>
<thead><tr><th>Khâu</th><th>AI làm được tới đâu</th><th>Nên giao cho AI</th><th>Rủi ro chính</th></tr></thead>
<tbody>
<tr><td>Moodboard, tìm hướng</td><td>Rất tốt</td><td>Có</td><td>Dễ chọn hướng không dựng nổi</td></tr>
<tr><td>Phác góc máy</td><td>Tốt ở mức tham khảo</td><td>Có</td><td>Tiêu cự và phối cảnh thường sai</td></tr>
<tr><td>Dựng hình sản phẩm</td><td>Chưa dùng được cho job duyệt</td><td>Không</td><td>Sai chi tiết, sai tỉ lệ, sai chữ</td></tr>
<tr><td>Chất liệu</td><td>Gợi ý được, làm thay thì chưa</td><td>Một phần</td><td>Không lặp lại được giữa các shot</td></tr>
<tr><td>Ánh sáng</td><td>Gợi ý bố cục sáng</td><td>Một phần</td><td>Không kiểm soát được phản chiếu</td></tr>
<tr><td>Bối cảnh, hậu kỳ</td><td>Rất tốt</td><td>Có</td><td>Lệ bóng và lệ chân trời</td></tr>
<tr><td>Nhân biến thể, đổi tỉ lệ</td><td>Rất tốt</td><td>Có</td><td>Trôi chi tiết sản phẩm ở rìa</td></tr>
</tbody>
</table>
</div>

<p>Đọc theo hàng dọc thì thấy một qui luật: AI mạnh ở những khâu không ai đếm từng chi tiết, và yếu ở những khâu có người ngồi so với mẫu thật. Trong <a href="blog-quy-trinh-mot-shot-tvc.html">dựng TVC 3D</a> cũng vậy, khâu bảng phân cảnh đi nhanh hơn hẳn, còn khâu shot sản phẩm vẫn phải dựng.</p>

<figure>
  <img src="assets/cover-ai.webp" alt="Cận cảnh mũ bảo hộ công nghệ màu trắng với tấm che trong suốt lộ bảng mạch, hình đại diện hệ 3D kết hợp A.I của LXAM Studio" loading="lazy" width="960" height="600">
  <figcaption><strong>Loại hình hợp với AI nhất là loại không có mẫu thật để đối chiếu.</strong> Với concept tự do như thế này, không ai bắt bẻ từng con ốc. Đổi sang một chai nước hoa có thật, mức độ soát của khách khác hẳn.</figcaption>
</figure>

<h2>Ba cách ghép AI vào quy trình, từ an toàn tới rủi ro</h2>

<h3>Cách một: AI ở đầu, chỉ để chốt hướng</h3>
<p>Sinh moodboard, phác không khí, thử vài bảng màu, rồi dừng. Tất cả hình cuối đều dựng và render bằng Blender. Đây là cách an toàn nhất và hợp với hầu hết hợp đồng, vì sản phẩm giao không chứa ảnh sinh bằng AI.</p>

<h3>Cách hai: render làm gốc, AI nhân biến thể</h3>
<p>Dựng và render một bản gốc đúng chuẩn, sau đó dùng AI đổi bối cảnh, đổi tỉ lệ khung, thêm phiên bản mùa vụ. Sản phẩm luôn giữ nguyên từ bản gốc, chỉ phần xung quanh thay đổi. Đây là cách cho lợi ích lớn nhất trên mỗi giờ bỏ ra, và cũng là cách hệ học <a href="lo-trinh-3d-ai.html">3D kết hợp A.I</a> của chúng tôi dạy ở tháng cuối.</p>

<h3>Cách ba: AI sinh toàn bộ, 3D chỉ sửa lại</h3>
<p>Nhanh nhất trên giấy, rủi ro nhất khi làm thật. Bạn mất kiểm soát ở đúng chỗ khách soát kỹ nhất, và mỗi vòng sửa phải sinh lại từ đầu thay vì chỉnh một thông số. Cách này chỉ hợp với hình đăng mạng xoay nhanh.</p>

<blockquote><p>AI không rút ngắn vòng duyệt. Nó chỉ rút ngắn đoạn trước vòng duyệt đầu tiên và đoạn sau vòng duyệt cuối cùng.</p></blockquote>

<h2>Những chỗ AI làm hỏng hình mà người mới không thấy</h2>

<h3>Bóng đổ không cùng một nguồn sáng</h3>
<p>Lỗi hay gặp nhất khi ghép sản phẩm render vào bối cảnh sinh bằng AI. Bóng của vật đổ một hướng, bóng trong nền đổ hướng khác. Người xem không gọi tên được lỗi này nhưng thấy hình giả. Nếu bạn chưa chắc tay ở khâu này, năm lỗi trong bài <a href="blog-5-loi-lighting.html">học lighting trong Blender</a> là chỗ nên đọc trước.</p>

<h3>Phản chiếu không khớp với cảnh</h3>
<p>Trên kim loại và thủy tinh, phản chiếu phải chứa chính cảnh đang ở quanh vật. Bối cảnh ghép thêm thường không có trong phản chiếu, nên chai rượu trông như bị dán lên ảnh. Cách xử lý là dùng chính bối cảnh đó làm ảnh môi trường khi render lại.</p>

<h3>Chữ và logo bị biến dạng</h3>
<p>Mọi khâu AI đụng vào vùng có chữ đều có rủi ro. Nhãn bị đổi một nét, logo lệch tỉ lệ, dòng thành phần thành chữ vô nghĩa. Với hình thương mại đây là lỗi nặng, vì nhãn hàng coi đó là làm sai nhận diện. Quy tắc trong xưởng chúng tôi là vùng chứa chữ luôn lấy từ bản render, không lấy từ bản sinh.</p>

<h3>Chi tiết trôi giữa các biến thể</h3>
<p>Khi nhân mười biến thể, hãy so chúng cạnh nhau ở cùng một kích thước. Bạn sẽ thấy có bản nắp chai dày hơn, có bản đường viền biến mất. Một bản sai thì khách kết luận cả bộ không đáng tin.</p>

<h2>Danh sách kiểm tra trước khi gửi hình có AI cho khách</h2>

<p>Dùng chung cho hình thương mại và cho bài nộp trong lớp. Chỉ cần trượt một mục là nên quay lại sửa trước khi gửi.</p>

<ul>
<li>Hợp đồng hoặc brief có cho phép dùng ảnh sinh bằng AI không?</li>
<li>Phần sản phẩm trong hình có đúng là bản render của bạn không?</li>
<li>Chữ và logo có còn đúng từng nét khi phóng lên một trăm phần trăm không?</li>
<li>Bóng đổ của vật và bóng trong nền có cùng hướng và cùng độ mềm không?</li>
<li>Phản chiếu trên bề mặt bóng có khớp với bối cảnh đang thấy không?</li>
<li>Đặt tất cả biến thể cạnh nhau, chi tiết sản phẩm có giống hệt nhau không?</li>
<li>Bạn còn file gốc để sửa theo góp ý mà không phải sinh lại từ đầu không?</li>
<li>Báo giá có ghi rõ khâu nào dùng AI để khách biết trước không?</li>
</ul>

<p>Mục cuối hay bị bỏ qua nhất và gây phiền nhiều nhất về sau. Cách chúng tôi bóc một yêu cầu thành các hạng mục, kể cả hạng mục có AI tham gia, nằm ở trang <a href="dich-vu.html">dịch vụ render 3D sản phẩm</a>.</p>

<h2>Học AI kết hợp 3D theo thứ tự nào</h2>

<p>Thứ tự quan trọng hơn công cụ, vì công cụ năm sau sẽ khác công cụ năm nay, còn thứ tự thì không đổi.</p>

<p>Bước một, dựng hình đúng tỉ lệ. Không có bước này thì bạn không phân biệt được hình AI đúng và hình AI trông đúng. Nếu bạn chưa đi qua bước này, bốn mốc tám tuần trong bài <a href="blog-khoa-hoc-blender-3d-cho-nguoi-moi.html">khoá học Blender 3D cho người mới</a> là thứ tự nên bám theo trước khi nghĩ tới AI.</p>

<p>Bước hai, ánh sáng và chất liệu. Đây là phần quyết định hình trông đắt hay rẻ, và cũng là phần giúp bạn ra lệnh cho AI bằng ngôn ngữ của người làm hình thay vì bằng tính từ chung chung. Hai cỗ máy kết xuất và việc nào dùng cái nào nằm trong bài <a href="blog-hoc-render-cycles-va-eevee.html">học render Cycles và Eevee</a>.</p>

<p>Bước ba, prompt và quy trình lặp. Thứ cần học không phải câu thần chú, mà là cách cố định một biến rồi đổi một biến, để biết điều gì gây ra thay đổi gì.</p>

<p>Bước bốn, ghép và kiểm soát chất lượng. Đây là bước phân biệt người dùng AI để làm việc và người dùng AI để nghịch. Nếu bạn đang xây bộ hình để đi xin việc, tiêu chí trong bài <a href="blog-portfolio-3d-can-co-gi.html">portfolio 3D cần có gì</a> áp dụng y nguyên cho hình có AI tham gia.</p>

<p>Thứ tự này cũng là lý do hệ bốn tháng của chúng tôi để ba tháng đầu cho 3D nền tảng rồi mới tới tháng AI, thay vì dạy AI từ tuần đầu cho dễ bán. Nội dung từng tháng nằm ở trang <a href="khoa-hoc.html">khoá học 3D Blender</a>.</p>

<h2>AI kết hợp 3D không thay được phần bạn phải tự kiểm soát</h2>

<p>Tóm lại, AI kết hợp 3D trong quy trình làm hình là chuyện chọn đúng khâu chứ không phải chuyện chọn đúng công cụ. Đặt AI ở đầu để chốt hướng và ở cuối để nhân bản, giữ phần dựng và phần ánh sáng cho mình, thì bạn đi nhanh hơn mà không mất quyền sửa.</p>

<p>Nói mặt bất lợi cho đủ: người chưa vững 3D thường chậm đi khi có AI, vì số lượng phương án tăng mà khả năng chọn thì không. Và có những khách sẽ từ chối toàn bộ hình có AI, bất kể hình đẹp tới đâu, nên đừng xây cả năng lực của bạn chỉ trên nhánh này.</p>

<p>Bước đi tiếp cụ thể: nếu bạn chưa dựng được một sản phẩm đúng tỉ lệ, tải <a href="cam-nang.html">cẩm nang Blender miễn phí</a> và làm hết phần bài tập trước. Nếu đã dựng được và muốn học phần nhân bản bằng AI cho đúng cách, xem nội dung từng tuần ở <a href="lo-trinh-3d-ai.html">lộ trình 3D kết hợp A.I</a>.</p>

<h2>Hỏi đáp</h2>

<p class="faq-q">AI kết hợp 3D có thay được người dựng hình không?</p>
<p>Ở mảng hình thương mại thì chưa, vì khách duyệt sản phẩm của họ chứ không duyệt một vật giống sản phẩm. AI đang thay được phần bối cảnh, phần biến thể và phần nháp ý tưởng. Phần hình khối đúng tỉ lệ và đúng chi tiết vẫn phải dựng.</p>

<p class="faq-q">Khách có chịu hình có dùng AI không?</p>
<p>Tùy hợp đồng. Một số nhãn hàng cấm dùng ảnh sinh bằng AI trong vật liệu thương mại, một số chỉ cấm ở phần sản phẩm. Cách an toàn là hỏi trước khi báo giá và ghi rõ trong báo giá khâu nào có AI tham gia.</p>

<p class="faq-q">Nên học Blender trước hay học AI trước?</p>
<p>Học dựng hình và ánh sáng trước. AI khuếch đại gốc của bạn, nên gốc sai thì nó chỉ làm cái sai đó nhiều hơn và nhanh hơn. Người chưa phân biệt được hình đẹp và hình đúng thường mất nhiều thời gian hơn khi có AI.</p>

<p class="faq-q">Dùng AI thì bớt được bao nhiêu thời gian?</p>
<p>Theo ước lượng từ cách chúng tôi đang làm, phần rút ngắn rõ nhất nằm ở moodboard, biến thể bối cảnh và dọn hậu kỳ. Khâu dựng hình và khâu sửa theo góp ý của khách gần như không đổi. Đây là ước lượng, không phải số liệu đo.</p>

<p class="faq-q">Hình AI có nên đưa vào portfolio không?</p>
<p>Được, nếu bạn ghi rõ khâu nào AI làm và khâu nào bạn làm. Người tuyển nhìn hình là biết, nên giấu thì mất điểm hơn là nói thật. Bộ hình mạnh nhất vẫn là bộ cho thấy bạn kiểm soát được kết quả.</p>

<hr class="hr">

<p>Bạn đang có một bộ hình làm bằng AI và không chắc nó qua được vòng duyệt của khách, gửi cho chúng tôi xem. Chúng tôi sẽ chỉ ra chỗ nào lộ và cần dựng lại phần nào, kể cả khi câu trả lời là nên làm lại từ đầu.</p>
""",
    },
    {
        "slug": "nghe-3d-artist-luong-bao-nhieu",
        "title": "Nghề 3D artist lương bao nhiêu ở Việt Nam",
        "desc": "Nghề 3D artist lương bao nhiêu ở Việt Nam: khoảng thu nhập ước lượng theo từng cấp, bốn thứ quyết định mức lương và cách tự kiểm tra con số trước khi tin.",
        "tag": "Nghề",
        "date": "2026-11-20",
        "date_vn": "20/11/2026",
        "updated": "2026-12-25",
        "updated_vn": "25/12/2026",
        "read": "14 phút đọc",
        "thumb": "assets/blog-thumb-nghe-3d-artist-luong-bao-nhieu.webp?v=2",
        "faq": [
            ('Nghề 3D artist lương bao nhiêu khi mới ra nghề?',
             'Theo ước lượng của chúng tôi từ việc thuê và cộng tác, người mới có portfolio đủ dùng thường nhận khoảng chín tới mười lăm triệu mỗi tháng ở TPHCM, thấp hơn nếu vào bằng vị trí thực tập. Đây là ước lượng, không phải số liệu khảo sát, và nó lệch khá nhiều theo mảng và theo nơi tuyển.'),
            ('Mảng nào trong nghề 3D trả cao nhất?',
             'Theo quan sát của chúng tôi, nhóm trả cao nhất trong hình tĩnh là automotive và key visual cho nhãn hàng lớn, vì ít người làm đạt chuẩn duyệt. Kế đó là lighting và kết xuất. Mảng dựng hình thuần thường trả thấp hơn vì dễ tìm người thay thế.'),
            ('Không có bằng thiết kế thì lương có bị thấp hơn không?',
             'Trong các job chúng tôi từng tham gia tuyển, khâu lọc đầu tiên luôn là portfolio, không phải bằng. Bằng giúp ích rõ nhất ở công ty lớn có quy định nhân sự cứng. Thứ thay thế được bằng là một bộ hình cho thấy bạn kiểm soát được kết quả.'),
            ('Freelance 3D thu nhập cao hơn đi làm công ty không?',
             'Tính theo giờ thì thường cao hơn, tính theo năm thì chưa chắc, vì có tháng trống việc, có khoản tự chịu như máy móc và bảo hiểm, và có phần thời gian không ai trả tiền như báo giá và đi đòi nợ. Nên tính theo thu nhập cả năm thay vì theo giá một dự án.'),
            ('Bao lâu thì lương tăng rõ rệt?',
             'Mốc tăng rõ nhất không gắn với số năm mà gắn với lần đầu bạn tự chịu trách nhiệm một shot từ brief tới duyệt. Nhiều người đạt mốc đó trong năm đầu, nhiều người sau ba năm vẫn chưa, vì vẫn làm phần việc được chia nhỏ.'),
            ('Làm 3D từ xa ở tỉnh thì lương có thấp hơn ở TPHCM không?',
             'Thường thấp hơn nếu bạn nhận việc theo mặt bằng địa phương, nhưng khoảng cách thu hẹp nhanh khi bạn làm từ xa cho studio ở thành phố lớn hoặc cho khách nước ngoài. Thứ quyết định không phải nơi bạn ngồi mà là bộ hình có đủ để người ta dám giao việc cho người chưa gặp mặt hay không.'),
            ('AI có làm nghề 3D mất giá không?',
             'Phần việc ai làm cũng được đang bị ép giá thật, nhất là hình nền đơn giản và biến thể màu. Phần phải khớp với vật có thật, đúng tỉ lệ, đúng chất liệu và sửa được theo ghi chú của khách thì vẫn giữ giá. Nói ngắn gọn, AI kéo giãn khoảng cách giữa hai nhóm chứ không kéo cả nghề xuống.'),
        ],
        "body": """
<p class="lead">Nghề 3D artist lương bao nhiêu thì câu trả lời ngắn là: ở Việt Nam, khoảng chín tới mười lăm triệu mỗi tháng cho người mới có portfolio đủ dùng, khoảng mười lăm tới hai mươi tám triệu khi bạn tự chạy được một shot từ brief tới duyệt, và cao hơn đáng kể ở mảng automotive hoặc key visual. Tất cả các con số trong bài là ước lượng của chúng tôi từ việc thuê người, cộng tác và nghe khách hàng báo mức họ trả, không phải số liệu khảo sát.</p>

<p>Chúng tôi viết bài này vì phần lớn bài về lương 3D trên mạng đưa ra một con số to mà không nói nó đến từ đâu và ai thật sự nhận được. Bên dưới là cách một studio đang nhận job nhìn vấn đề: khoảng nào là thật và thứ gì đẩy con số lên.</p>

<h2>Nghề 3D artist lương bao nhiêu: khoảng ước lượng theo từng cấp</h2>

<p>Bảng dưới đây chia theo năng lực chứ không theo số năm, vì hai thứ đó lệch nhau rất xa. Có người hai năm đã chạy được dự án, có người năm năm vẫn làm phần việc bị chia nhỏ.</p>

<div class="table-wrap">
<table>
<thead><tr><th>Cấp</th><th>Bạn làm được gì</th><th>Khoảng ước lượng mỗi tháng</th><th>Thứ cản bạn lên cấp</th></tr></thead>
<tbody>
<tr><td>Thực tập, mới vào</td><td>Làm theo hướng dẫn từng bước, cần người sửa lại</td><td>Khoảng 5 tới 9 triệu</td><td>Chưa có món nào hoàn chỉnh</td></tr>
<tr><td>Junior</td><td>Dựng hình đúng tỉ lệ, render ra hình dùng được</td><td>Khoảng 9 tới 15 triệu</td><td>Chưa kiểm soát được ánh sáng</td></tr>
<tr><td>Mid</td><td>Tự chạy một shot từ brief tới duyệt</td><td>Khoảng 15 tới 28 triệu</td><td>Chưa làm được chất liệu khó</td></tr>
<tr><td>Senior, mảng thường</td><td>Chịu trách nhiệm chất lượng cuối, hướng dẫn người khác</td><td>Khoảng 28 tới 45 triệu</td><td>Chưa có mảng mạnh riêng</td></tr>
<tr><td>Automotive, key visual</td><td>Làm được hình đạt chuẩn duyệt của nhãn hàng lớn</td><td>Từ khoảng 35 triệu trở lên</td><td>Số lượng job loại này có hạn</td></tr>
<tr><td>Freelance có khách đều</td><td>Tự tìm việc, tự báo giá, tự chịu vòng sửa</td><td>Dao động rất mạnh theo tháng</td><td>Tháng trống việc</td></tr>
</tbody>
</table>
</div>

<p>Nhắc lại cho rõ: đây là ước lượng, không phải khảo sát, và khoảng để rộng vì thực tế nó rộng. Một junior ở studio quảng cáo lớn tại TPHCM và một junior in-house cho nhãn hàng nhỏ ở tỉnh có thể chênh gần hai lần ở cùng mức năng lực. Mô tả từng vị trí và portfolio tương ứng nằm trong trang <a href="nghe-nghiep.html">cơ hội nghề nghiệp với 3D</a>.</p>

<figure>
  <img src="assets/mercedes-g63-khung-gam-va-doi-ky-thuat.webp" alt="Render khung gầm Mercedes G63 cùng đội kỹ thuật trong xưởng, dựng bằng Blender" loading="lazy" width="1800" height="1013">
  <figcaption><strong>Một shot kỹ thuật trong dự án Mercedes G63 của LXAM Studio.</strong> Dạng hình này là ví dụ cho phần trả cao hơn trong bảng trên: nó cần đọc được bản vẽ, dựng đúng cấu tạo và giữ được độ sạch khi nhìn gần, ba thứ làm số người nhận được việc hẹp lại rất nhanh.</figcaption>
</figure>

<h2>Vì sao các con số lương 3D trên mạng lệch nhau quá xa</h2>

<p>Tra vài bài về lương ngành này, bạn sẽ thấy từ sáu triệu tới sáu mươi triệu cho cùng một chức danh. Ba lý do, và không lý do nào là có ai nói dối.</p>

<p>Thứ nhất, chức danh 3D artist gộp quá nhiều việc. Người dựng hình nội thất theo mẫu có sẵn và người làm key visual cho một mẫu xe mới đều được gọi là 3D artist, trong khi độ khó chênh nhau rất xa.</p>

<p>Thứ hai, nhiều bài lấy mức cao nhất họ nghe được rồi đặt làm mức trung bình. Chuyện này hay gặp ở bài do nơi dạy học viết, vì một con số to làm người đọc muốn học.</p>

<p>Thứ ba, tin tuyển dụng ghi khoảng công ty mong muốn, không ghi mức họ chốt. Khoảng mười lăm tới ba mươi triệu thường nghĩa là mười lăm cho người đủ dùng, còn ba mươi dành cho người gần như không ứng tuyển vì đã có việc.</p>

<blockquote><p>Con số đáng tin duy nhất là con số có người thật đã nhận, ở một vị trí có tên, với một bộ portfolio bạn xem được.</p></blockquote>

<h2>Bốn thứ quyết định mức lương, không phải bằng cấp</h2>

<p>Trong các vòng tuyển chúng tôi từng tham gia, bốn thứ dưới đây giải thích gần hết khoảng chênh lệch giữa hai người cùng số năm kinh nghiệm.</p>

<h3>Bạn có kiểm soát được ánh sáng hay không</h3>
<p>Đây là ranh giới rõ nhất giữa junior và mid. Dựng hình là kỹ năng học được trong vài tháng. Biết vì sao khung hình này trông đắt và khung hình kia trông rẻ là thứ mất lâu hơn, và là thứ khách trả tiền. Nếu bạn đang ở đúng chỗ này, phần so sánh hai cỗ máy kết xuất trong bài <a href="blog-hoc-render-cycles-va-eevee.html">học render Cycles và Eevee</a> là chỗ nên đọc trước khi mua thêm khoá học.</p>

<p>Dấu hiệu nhận ra người đã qua mốc này rất cụ thể: họ đặt một nguồn sáng rồi nói được nó đang làm gì cho khung hình, thay vì bật thêm đèn cho tới khi hết tối. Trong hình dưới, gần như toàn bộ cảm giác đắt tiền đến từ một dải sáng chạy dọc sườn xe và một mảng hắt nền phía sau.</p>

<figure>
  <img src="assets/aston-dbx-goc-ben-dai-sang.webp" alt="Key visual Aston Martin DBX với dải sáng chạy dọc sườn xe, dựng bằng Blender tại LXAM Studio" loading="lazy" width="1800" height="1013">
  <figcaption><strong>Một dải sáng dài quyết định cả khung hình.</strong> Vệt highlight chạy dọc sườn xe chính là thứ vẽ ra đường thân; bỏ nó đi thì chiếc xe vẫn đúng hình nhưng hết sang. Người mới thường mất hai tới ba buổi chỉ để chỉnh độ dài và chỗ gãy của riêng vệt này.</figcaption>
</figure>

<h3>Bạn làm được chất liệu khó tới đâu</h3>
<p>Kim loại xước, nhựa trong, chất lỏng, vải. Mỗi chất liệu khó bạn làm được tử tế là một nhóm khách hàng bạn nhận được việc từ họ. Người chỉ làm được bề mặt nhựa mờ sẽ luôn cạnh tranh với số đông và luôn bị ép giá.</p>

<p>Cách tự chấm nhanh: mở một khung hình của bạn ra và đếm xem có bao nhiêu chất liệu khác loại đứng cạnh nhau mà vẫn phân biệt được. Một cụm đèn xe là bài kiểm tra gọn nhất, vì nó ép bạn làm kính trong, viền crôm, sơn nhũ và nhựa đen trong cùng một khung.</p>

<figure>
  <img src="assets/volvo-s90-cum-den-truoc-thor-hammer.webp" alt="Cận cảnh cụm đèn trước Volvo S90 với kính trong, viền crôm và sơn nhũ, render bằng Blender" loading="lazy" width="1800" height="1013">
  <figcaption><strong>Bốn chất liệu trong một cụm đèn.</strong> Kính trong có vân thấu, viền crôm bắt ánh trời, sơn nhũ hiện hạt kim loại và nhựa đen hút sáng. Chỗ người mới lộ nhanh nhất là viền crôm: để nó phản xạ nguyên bầu trời là khung hình ra ngay cảm giác đồ nhựa.</figcaption>
</figure>

<h3>Bộ hình của bạn cho thấy kết quả hay cho thấy nỗ lực</h3>
<p>Phần lớn portfolio bị loại không phải vì xấu mà vì không trả lời được câu hỏi bạn giỏi cái gì. Mười lăm hình mỗi hình một kiểu nói rằng bạn đang học, ba bộ hình cùng một chuẩn nói rằng bạn làm được. Tiêu chí cụ thể nằm trong bài <a href="blog-portfolio-3d-can-co-gi.html">portfolio 3D cần có gì</a>.</p>

<p>Phép thử nhanh: đưa bộ hình cho một người không làm 3D và hỏi họ đoán bạn nhận được loại việc gì. Nếu họ kể ra một nhóm sản phẩm thì bộ hình đang nói về kết quả, còn nếu họ chỉ nói trông khó làm thì nó mới đang nói về nỗ lực.</p>

<figure>
  <img src="assets/minh-hoa-nghe-3d-artist-luong-bao-nhieu-01.webp" alt="So sánh ảnh chụp lưới trong viewport Blender và khung hình cuối của cùng một mẫu xe, bài học viên LXAM" loading="lazy" width="1600" height="900">
  <figcaption><strong>Cùng một file, hai cách trình bày.</strong> Ảnh lưới nên nằm ở trang chi tiết dự án, không nên là hình đầu tiên người tuyển nhìn thấy. Chỉ đổi thứ tự hai hình này thôi cũng đã đổi hẳn kết quả của vòng lọc đầu tiên.</figcaption>
</figure>

<h3>Bạn có chạy nổi một vòng duyệt với khách hay không</h3>
<p>Thứ này ít ai nói mà lại là lý do tăng lương nhanh nhất. Người đọc được brief, chốt góc máy sớm và sống sót qua ba vòng sửa thì đáng giá hơn người render đẹp hơn chút ít nhưng cần ai đó đứng giữa. Chuỗi việc đó nằm trong bài <a href="blog-quy-trinh-mot-shot-tvc.html">dựng TVC 3D</a>.</p>

<h2>Làm thuê hay freelance: hai cách tính tiền khác nhau</h2>

<p>Nhiều người so sánh sai ở đây, vì đem giá một dự án freelance so với lương tháng đi làm. Hai thứ đó không cùng đơn vị.</p>

<p>Đi làm công ty, bạn bán thời gian và nhận lại sự ổn định cùng cơ hội học từ dự án của người khác. Phần lợi ít ai tính: máy móc, phần mềm và chỗ ngồi không phải tiền của bạn.</p>

<p>Freelance, bạn bán kết quả. Giá theo shot nghe cao hơn nhiều, nhưng bạn phải trừ đi tháng trống việc, thời gian báo giá và sửa ngoài phạm vi, tiền máy và tiền tự lo bảo hiểm. Theo ước lượng của chúng tôi, một người freelance cần giá gấp khoảng hai lần mức lương giờ tương đương mới thật sự bằng nhau về thu nhập năm. Phần chuẩn bị trước khi bước vào nhánh này, từ bộ kỹ năng tối thiểu tới cách báo giá, nằm ở bài <a href="blog-hoc-blender-de-lam-freelancer.html">học Blender để làm freelancer</a>.</p>

<p>Cách tính an toàn là lấy thu nhập cả mười hai tháng chia đều, chứ không lấy tháng tốt nhất. Nếu bạn đang định nhận việc ngoài, phần cách chúng tôi bóc một yêu cầu thành báo giá nằm trong trang <a href="dich-vu.html">dịch vụ render 3D sản phẩm</a>, đọc để biết khách thường hỏi gì trước khi chốt.</p>

<figure>
  <img src="assets/minh-hoa-nghe-3d-artist-luong-bao-nhieu-02.webp" alt="Biểu đồ minh hoạ dạng thu nhập mười hai tháng của người đi làm công ty và người làm freelance 3D" loading="lazy" width="1600" height="900">
  <figcaption><strong>Vấn đề của freelance không nằm ở đỉnh mà nằm ở đáy.</strong> Tháng cao nhất là con số người ta hay đem đi khoe, nhưng thứ quyết định bạn trụ được hay không là hai tháng thấp nhất và khoảng cách giữa chúng. Chưa có quỹ dự phòng ba tháng thì nhánh này rủi ro hơn bảng lương khá nhiều.</figcaption>
</figure>

<h2>Nghề 3D artist lương bao nhiêu khi làm ở tỉnh khác hoặc làm từ xa</h2>

<p>Phần lớn con số lan truyền trên mạng là mức ở TPHCM, nơi tập trung nhiều agency và nhãn hàng nhất. Đem nguyên mức đó áp cho nơi khác thì lệch, theo cả hai chiều.</p>

<table>
<thead><tr><th>Nơi làm</th><th>Khoảng ước lượng cho mức Mid</th><th>Điều cần biết thêm</th></tr></thead>
<tbody>
<tr><td>TPHCM</td><td>Khoảng 15 tới 28 triệu</td><td>Nhiều job nhất, cũng nhiều người cạnh tranh nhất, chuẩn duyệt khắt khe hơn</td></tr>
<tr><td>Hà Nội</td><td>Khoảng 13 tới 25 triệu</td><td>Mạnh ở kiến trúc và nội thất, mảng sản phẩm ít job hơn</td></tr>
<tr><td>Đà Nẵng và tỉnh khác</td><td>Khoảng 9 tới 18 triệu</td><td>Chi phí sống thấp hơn nhưng số nơi tuyển rất mỏng, hay phải nhận việc từ xa</td></tr>
<tr><td>Làm từ xa cho studio trong nước</td><td>Khoảng 12 tới 24 triệu</td><td>Trả theo kết quả, đòi bạn tự quản thời gian và tự chịu máy móc</td></tr>
<tr><td>Làm từ xa cho khách nước ngoài</td><td>Cao hơn đáng kể, biến động mạnh</td><td>Cần tiếng Anh làm việc, hồ sơ xem được và khả năng chạy duyệt qua email</td></tr>
</tbody>
</table>

<p>Các mức trên là ước lượng của chúng tôi, không phải khảo sát. Điều đáng chú ý nằm ở dòng cuối: với người ở xa trung tâm, cách rút ngắn khoảng cách thu nhập thường không phải chuyển chỗ ở mà là làm được việc từ xa, và việc đó lại đòi một bộ hình đủ thuyết phục để người ta dám giao hàng cho người họ chưa gặp mặt. Nếu bạn đang học ở xa, bài <a href="blog-hoc-blender-online.html">học Blender online</a> nói rõ nhịp học nào giữ được tiến độ khi không có lớp ngồi cạnh, còn <a href="blog-khoa-hoc-3d-tai-tphcm.html">khoá học 3D tại TPHCM</a> mô tả phần học trực tiếp cho người tiện đi lại.</p>

<h2>AI có kéo mức lương 3D xuống không</h2>

<p>Câu này xuất hiện trong gần như mọi buổi tư vấn gần đây, nên nói thẳng. Có một phần việc đang bị ép giá thật: hình nền đơn giản, biến thể màu, dựng hình dễ đoán, mấy thứ mà một mô tả tốt cộng vài vòng chỉnh là ra được. Ai sống bằng đúng phần việc đó đang thấy đơn giá giảm.</p>

<p>Phần không bị ép giá là phần phải khớp với một vật có thật: đúng tỉ lệ sản phẩm, đúng logo, đúng chất liệu mà nhãn hàng duyệt, sửa được theo ghi chú của khách ở vòng ba mà không làm lại từ đầu. Chỗ đó AI chưa làm thay được, vì sai một li là cả shot bị trả về.</p>

<figure>
  <img src="assets/jhm-chu-thich-lo-vua.webp" alt="Render móc treo JHM với chú thích chỉ vào lỗ vữa, dựng theo bản vẽ kỹ thuật bằng Blender" loading="lazy" width="1800" height="1012">
  <figcaption><strong>Dạng hình AI chưa thay được.</strong> Mỗi lỗ và mỗi mép gấp trên chiếc móc treo này phải khớp bản vẽ kỹ thuật của khách, còn đường chú thích phải chỉ đúng vào chi tiết có thật. Sai một chi tiết là cả bộ hình bị trả về, nên phần này vẫn có người trả tiền để ai đó chịu trách nhiệm.</figcaption>
</figure>

<blockquote>Ép giá rơi vào phần việc ai làm cũng được. Thứ giữ giá là khả năng chịu trách nhiệm cho một kết quả phải đúng.</blockquote>

<p>Nên câu trả lời thực tế: AI không kéo lương cả nghề xuống, nó kéo giãn khoảng cách giữa hai nhóm. Cách phản ứng khôn ngoan không phải tránh né mà là đưa nó vào quy trình để làm nhanh hơn phần nháp, rồi dồn thời gian tiết kiệm được vào phần duyệt. Chúng tôi viết chi tiết cách ghép trong bài <a href="blog-ai-ket-hop-3d-quy-trinh-lam-hinh.html">AI kết hợp 3D trong quy trình làm hình</a>.</p>

<h2>Mười hai tháng đầu làm gì để mức lương nhích lên</h2>

<p>Người hỏi nghề 3D artist lương bao nhiêu thường đang đứng trước câu hỏi thật hơn: năm nay làm gì để sang năm được trả khác đi. Danh sách dưới là thứ chúng tôi thấy tạo khác biệt rõ nhất, xếp theo thứ tự nên làm.</p>

<ul>
<li>Hoàn thành ba shot trọn vẹn thay vì mười file dở, vì nơi tuyển chỉ đếm thứ hoàn chỉnh.</li>
<li>Chọn một mảng hẹp và lặp lại nó ít nhất năm lần, đủ để bạn tự biết chỗ nào hay hỏng.</li>
<li>Tập nhận ghi chú sửa: nhờ người khó tính xem và sửa đúng điều họ nói, không sửa thứ bạn thích sửa.</li>
<li>Dựng lại một sản phẩm có thật theo bản vẽ hoặc ảnh kỹ thuật, không dựng theo trí nhớ.</li>
<li>Viết lại quy trình của chính bạn thành các bước, để lần sau không phải mò lại từ đầu.</li>
<li>Dọn portfolio mỗi quý, bỏ bớt bài cũ yếu hơn bài mới nhất.</li>
</ul>

<figure>
  <img src="assets/minh-hoa-nghe-3d-artist-luong-bao-nhieu-03.webp" alt="Sơ đồ sáu bước theo thứ tự nên làm trong mười hai tháng đầu của người học 3D" loading="lazy" width="1600" height="900">
  <figcaption><strong>Thứ tự quan trọng hơn số lượng.</strong> Làm đúng hai bước đầu trong sáu tháng vẫn hơn chạm vào cả sáu bước một cách hời hợt. Bước 05, viết lại quy trình của chính mình, chỉ tốn một buổi nhưng là bước tiết kiệm nhiều giờ nhất ở các dự án sau.</figcaption>
</figure>

<p>Việc đầu danh sách là việc bị bỏ qua nhiều nhất. Nếu bạn chưa chắc một shot hoàn chỉnh trông thế nào, bài <a href="blog-portfolio-3d-can-co-gi.html">portfolio 3D cần có gì</a> liệt kê đủ thành phần, và bạn có thể <a href="hoc-thu.html">học thử bài giới thiệu miễn phí</a> để xem chuẩn nộp bài của chúng tôi trước khi quyết định học ở đâu.</p>

<p>Nếu bạn đang ở tháng đầu và chưa biết luyện gì trước, cuốn <a href="giao-trinh-blender-co-ban.html">giáo trình Blender cơ bản</a> LXAM phát miễn phí có sẵn lộ trình sáu tuần và hai bài tập bắt buộc, đủ để lấp đúng bước 01 ở trên. Muốn so thêm nguồn khác thì bài <a href="blog-tai-lieu-hoc-blender-pdf.html">tài liệu học Blender PDF</a> chấm giúp bạn cái nào còn dùng được với bản Blender hiện tại.</p>

<h2>Danh sách kiểm tra trước khi tin một con số lương</h2>

<p>Dùng được cho tin tuyển dụng, bài báo và lời tư vấn của nơi dạy học, kể cả của chúng tôi.</p>

<ul>
<li>Con số này là mức chốt thật hay là khoảng mong muốn trong tin tuyển?</li>
<li>Nó thuộc mảng nào: dựng hình, lighting, animation, automotive hay kiến trúc?</li>
<li>Nó ở thành phố nào, công ty loại nào, in-house hay agency?</li>
<li>Người nhận mức đó có portfolio xem được ở đâu không?</li>
<li>Đó là lương cứng hay đã gộp thưởng dự án và tăng ca?</li>
<li>Người nói con số đó có đang bán khoá học cho tôi không?</li>
<li>Nếu là freelance, con số đó tính theo tháng tốt nhất hay theo cả năm?</li>
<li>Để nhận mức đó, tôi cần làm được chính xác những gì, nói thành danh sách việc?</li>
</ul>

<p>Câu cuối lọc mạnh nhất. Một người tư vấn tử tế sẽ trả lời bằng danh sách việc làm được, không trả lời bằng tên khoá học. Nếu bạn muốn đối chiếu, phần thời gian thực tế để đi hết từng mốc nằm trong bài <a href="blog-hoc-blender-3d-bao-lau.html">học Blender 3D bao lâu</a>.</p>

<h2>Nghề 3D artist lương bao nhiêu còn tuỳ bạn chọn mảng nào</h2>

<p>Câu hỏi nghề 3D artist lương bao nhiêu không có một đáp số, vì trong cùng một nghề có mảng đông người làm và mảng ít người làm được, và chênh lệch giữa hai nhóm đó lớn hơn chênh lệch giữa người mới và người cũ. Nếu bạn muốn thu nhập khá sớm, chọn một mảng hẹp có chuẩn cao và đi sâu, thay vì làm được nhiều thứ ở mức tạm.</p>

<p>Nói mặt bất lợi cho đủ: đây không phải nghề mà cứ học xong là có mức lương trong bảng. Khoảng trên áp dụng cho người đã có bộ hình được nhận, và khâu đó loại khá nhiều người trước khi họ nhận đồng lương đầu tiên. Ai nói với bạn khác đi thì đang bán gì đó.</p>

<p>Nếu bạn đang ở điểm bắt đầu và muốn biết cần dựng được những gì để vào nhóm có việc, hai hệ ở trang <a href="khoa-hoc.html">khoá học 3D Blender</a> ghi rõ bài nộp từng tuần, còn bài <a href="blog-khoa-hoc-dung-hinh-san-pham.html">khoá học dựng hình sản phẩm</a> mô tả mảng dễ tìm việc nhất cho người mới ở Việt Nam. Chưa muốn đóng tiền thì tải <a href="cam-nang.html">cẩm nang Blender miễn phí</a> và làm hết phần bài tập trong đó trước đã.</p>

<h2>Hỏi đáp</h2>

<p class="faq-q">Nghề 3D artist lương bao nhiêu khi mới ra nghề?</p>
<p>Theo ước lượng của chúng tôi từ việc thuê và cộng tác, người mới có portfolio đủ dùng thường nhận khoảng chín tới mười lăm triệu mỗi tháng ở TPHCM, thấp hơn nếu vào bằng vị trí thực tập. Đây là ước lượng, không phải số liệu khảo sát, và nó lệch khá nhiều theo mảng và theo nơi tuyển.</p>

<p class="faq-q">Mảng nào trong nghề 3D trả cao nhất?</p>
<p>Theo quan sát của chúng tôi, nhóm trả cao nhất trong hình tĩnh là automotive và key visual cho nhãn hàng lớn, vì ít người làm đạt chuẩn duyệt. Kế đó là lighting và kết xuất. Mảng dựng hình thuần thường trả thấp hơn vì dễ tìm người thay thế.</p>

<p class="faq-q">Không có bằng thiết kế thì lương có bị thấp hơn không?</p>
<p>Trong các job chúng tôi từng tham gia tuyển, khâu lọc đầu tiên luôn là portfolio, không phải bằng. Bằng giúp ích rõ nhất ở công ty lớn có quy định nhân sự cứng. Thứ thay thế được bằng là một bộ hình cho thấy bạn kiểm soát được kết quả.</p>

<p class="faq-q">Freelance 3D thu nhập cao hơn đi làm công ty không?</p>
<p>Tính theo giờ thì thường cao hơn, tính theo năm thì chưa chắc, vì có tháng trống việc, có khoản tự chịu như máy móc và bảo hiểm, và có phần thời gian không ai trả tiền như báo giá và đi đòi nợ. Nên tính theo thu nhập cả năm thay vì theo giá một dự án.</p>

<p class="faq-q">Bao lâu thì lương tăng rõ rệt?</p>
<p>Mốc tăng rõ nhất không gắn với số năm mà gắn với lần đầu bạn tự chịu trách nhiệm một shot từ brief tới duyệt. Nhiều người đạt mốc đó trong năm đầu, nhiều người sau ba năm vẫn chưa, vì vẫn làm phần việc được chia nhỏ.</p>

<p class="faq-q">Làm 3D từ xa ở tỉnh thì lương có thấp hơn ở TPHCM không?</p>
<p>Thường thấp hơn nếu bạn nhận việc theo mặt bằng địa phương, nhưng khoảng cách thu hẹp nhanh khi bạn làm từ xa cho studio ở thành phố lớn hoặc cho khách nước ngoài. Thứ quyết định không phải nơi bạn ngồi mà là bộ hình có đủ để người ta dám giao việc cho người chưa gặp mặt hay không.</p>

<p class="faq-q">AI có làm nghề 3D mất giá không?</p>
<p>Phần việc ai làm cũng được đang bị ép giá thật, nhất là hình nền đơn giản và biến thể màu. Phần phải khớp với vật có thật, đúng tỉ lệ, đúng chất liệu và sửa được theo ghi chú của khách thì vẫn giữ giá. Nói ngắn gọn, AI kéo giãn khoảng cách giữa hai nhóm chứ không kéo cả nghề xuống.</p>

<hr class="hr">

<p>Đang cân nhắc một lời mời làm việc và không rõ mức đó có hợp lý hay không, gửi cho chúng tôi mô tả công việc kèm bộ hình của bạn. Chúng tôi sẽ nói thẳng mức đó đang thấp, đúng hay cao so với thứ bạn làm được, kể cả khi câu trả lời là chưa nên nhận. Muốn xem chuẩn hình mà mảng trả cao đang duyệt, mở phần <a href="dich-vu.html">dịch vụ render 3D sản phẩm</a>.</p>
""",
    },
    {
        "slug": "lo-trinh-tu-hoc-blender",
        "title": "Lộ trình tự học Blender: 7 bước đúng thứ tự cho người mới",
        "desc": "Lộ trình tự học Blender cho người mới: bảy bước đúng thứ tự, mốc thời gian từng bước, cách chia giờ mỗi tuần và ba chỗ người tự học hay bỏ cuộc.",
        "tag": "Lộ trình",
        "date": "2026-09-07",
        "date_vn": "07/09/2026",
        "updated": "2026-12-29",
        "updated_vn": "29/12/2026",
        "read": "14 phút đọc",
        "thumb": "assets/blog-thumb-lo-trinh-tu-hoc-blender.webp",
        "faq": [
            ("Lộ trình tự học Blender mất bao lâu nếu học một mình?",
             "Ước lượng từ người học quanh LXAM Studio: đi hết bảy bước thường mất một tới hai năm nếu tự học hoàn toàn và học ngắt quãng, khoảng tám tới mười hai tháng nếu học đều mười giờ mỗi tuần và có người sửa bài. Phần lâu nhất không phải học thao tác mà là tự phát hiện bài mình sai ở đâu."),
            ("Nên học modeling trước hay lighting trước?",
             "Modeling trước. Ánh sáng chỉ đánh giá được khi hình khối đã đúng tỉ lệ. Chỉnh đèn trên một model sai tỉ lệ là sửa triệu chứng, càng chỉnh càng rối."),
            ("Tự học Blender có cần máy mạnh ngay không?",
             "Không trong sáu tháng đầu. Ba bước đầu của lộ trình gần như không phụ thuộc cấu hình. Máy chỉ thành nút thắt từ bước render trở đi, nhất là khi cảnh có volumetric hoặc nhiều ánh sáng gián tiếp."),
            ("Học xong bảy bước là đi làm được chưa?",
             "Chưa chắc. Bảy bước cho bạn kỹ năng, nhà tuyển dụng xem portfolio. Thường cần thêm ba tới năm bài hoàn chỉnh làm theo brief thật, có giới hạn thời gian và có người nhận xét, trước khi hồ sơ đủ sức thuyết phục."),
            ("Mỗi tuần chỉ có sáu giờ thì đi hết lộ trình tự học Blender được không?",
             "Được, nhưng nên tính theo năm chứ không theo tháng. Ở mức sáu giờ mỗi tuần, ước lượng tới hết bước ba là mười tới mười bốn tháng, cả bảy bước thường vượt hai năm. Điều kiện gần như bắt buộc là mỗi tuần có một buổi dài liền mạch từ ba giờ trở lên, nếu không phần lớn thời gian sẽ tiêu vào việc nhớ lại bài cũ."),
            ("Tự học xong bảy bước rồi muốn rẽ sang automotive thì cần thêm gì?",
             "Thêm ba thứ: đọc được lớp sơn xe và phản chiếu nhiều tầng, dựng được chi tiết lắp ghép đúng khe hở, và biết set bối cảnh studio. Nền bảy bước đủ để bắt đầu, nhưng mảng này đòi độ sạch của lưới và độ kỷ luật của ánh sáng cao hơn mức một bài tập cá nhân cần."),
            ("Có nên học Blender song song với 3ds Max không?",
             "Không nên trong năm đầu. Hai phần mềm chia nhỏ thời gian luyện tập mà kỹ năng cốt lõi thì giống nhau. Học chắc một cái rồi chuyển sang cái kia sẽ nhanh hơn nhiều."),
            ("Tự học Blender nên bắt đầu từ giáo trình nào?",
             "Chọn một cuốn làm trục chính rồi coi video là phần bổ sung, thay vì nhặt mười nguồn cùng lúc. Người mới có thể dùng giáo trình Blender cơ bản của LXAM, 35 trang và 15 chương, trong đó có lộ trình sáu tuần, hai bài tập và bảng mười lỗi hay gặp. Qua được bước ba rồi thì chuyển sang cẩm nang Từ Basic lên Master, 112 trang và 14 bài tập. Cả hai đang phát miễn phí."),
            ("Học Blender cơ bản bao lâu thì ra được tấm hình đầu tiên coi được?",
             "Ước lượng từ người học quanh LXAM Studio: khoảng bốn tới sáu buổi, mỗi buổi hai giờ, là đủ để có một tấm render tĩnh đơn giản không còn lộ rõ lỗi người mới. Điều kiện là chỉ làm một vật thể nhỏ và dựng theo ảnh tham chiếu thật, chứ không dựng theo trí nhớ."),
        ],
        "body": """
<p class="lead">Thứ tự đúng của một lộ trình tự học Blender là: modeling, vật liệu, ánh sáng, render, hard-surface, chuyển động, hậu kỳ. Học đảo thứ tự là lý do phổ biến nhất khiến người mới dừng lại ở tháng thứ ba, chứ không phải vì phần mềm khó. Dưới đây là đủ bảy bước, kèm mốc thời gian ước lượng và dấu hiệu để tự biết mình đã qua bước nào.</p>

<p>Blender là phần mềm hiếm hoi làm được gần như mọi khâu trong một pipeline 3D. Đó vừa là điểm mạnh vừa là cái bẫy: người mới mở lên, thấy hai chục tab, và bắt đầu học theo thứ tự ngẫu nhiên của video được đề xuất. Ba tháng sau họ biết dựng một cái ghế, biết bấm nút render, nhưng không giải thích được vì sao ảnh của mình trông rẻ tiền. Nếu bạn đang học bằng tài nguyên không mất tiền, bài <a href="blog-khoa-hoc-blender-mien-phi.html">khoá học Blender miễn phí</a> nói rõ phần nào trong số đó dạy được và phần nào không.</p>

<h2>Vì sao thứ tự quan trọng</h2>

<p>Mỗi kỹ năng trong 3D đều đứng trên vai kỹ năng trước nó. Bạn không thể đánh giá vật liệu của mình đúng hay sai nếu ánh sáng đang sai. Bạn không thể sửa ánh sáng nếu hình khối đã lệch. Học đảo thứ tự nghĩa là bạn liên tục sửa triệu chứng thay vì sửa nguyên nhân, và đó là lý do người ta bỏ cuộc, chứ không phải vì Blender khó.</p>

<p>Có một cách kiểm chứng rất nhanh. Mở lại bài render gần nhất của bạn và hỏi: nếu bây giờ tắt hết đèn rồi bật lại một đèn duy nhất, hình khối này còn đọc được không? Nếu câu trả lời là không, vấn đề nằm ở bước một chứ không nằm ở bước ba, và mọi giờ bạn đổ vào việc chỉnh đèn tuần này đều là giờ mất trắng.</p>

<blockquote><p>Một cái model sai tỉ lệ, lighting đẹp cỡ nào cũng không cứu được. Nhưng một cái model đúng, chỉ cần một nguồn sáng tử tế là đã dùng được.</p></blockquote>

<h2>Bảy kỹ năng, theo đúng thứ tự</h2>

<h3>1. Modeling: dựng hình</h3>
<p>Đây là nền. Không phải để bạn dựng được thứ phức tạp, mà để bạn đọc được hình khối: tỉ lệ, topology, đâu là bề mặt cong thật và đâu là cong giả. Người dựng hình tốt tiết kiệm được hàng giờ ở mọi khâu phía sau.</p>
<p>Nếu bạn đang phân vân nên bắt đầu dựng hình từ bài tập nào, phần đầu của bài <a href="blog-khoa-hoc-modeling-3d.html">khoá học modeling 3D</a> có liệt kê thứ tự bài tập mà người mới nên đi qua, dùng được cả khi bạn tự học.</p>
<p><strong style="color:#fff;">Dấu hiệu bạn đã qua bước này:</strong> nhìn một vật thể ngoài đời, bạn phác được trong đầu nó gồm mấy khối cơ bản và nối với nhau ra sao.</p>

<figure>
  <img src="assets/anh-tuan-sian-luoi-toan-than.webp" alt="Lưới đa giác toàn thân mẫu xe Lamborghini Sian dựng trong Blender, bài của học viên LXAM, các cụm chi tiết được tô màu khác nhau" loading="lazy" width="720" height="466">
  <figcaption><strong>Lưới của một bài học viên đang ở bước một.</strong> Chỗ đáng nhìn không phải số đa giác mà là các vòng lưới có chạy theo chiều cong của thân xe hay không. Người mới thường nhìn hình trước và nhìn lưới sau, nên bài hỏng chỉ lộ ra lúc bật subdivision, khi sửa đã tốn gấp đôi.</figcaption>
</figure>

<h3>2. Materials: vật liệu</h3>
<p>Vật liệu là nơi người mới hay đốt thời gian nhất mà thu về ít nhất, vì họ chỉnh nó dưới ánh sáng sai. Học đủ để hiểu ba thông số thật sự quan trọng là base color, roughness và metallic, rồi đi tiếp. Phần còn lại quay lại sau khi biết lighting.</p>

<figure>
  <img src="assets/mercedes-g63-lop-va-mam-xe.webp" alt="Cận cảnh lốp và mâm xe Mercedes G63 dựng bằng Blender, cao su nhám nằm cạnh vành kim loại đánh bóng và ống xả crôm" loading="lazy" width="1800" height="1013">
  <figcaption><strong>Một khung hình chứa đủ hai thái cực của roughness.</strong> Cao su nuốt gần hết ánh sáng, vành kim loại trả lại gần hết, và mắt người xem đọc được chênh lệch đó trước cả khi nhận ra đây là ảnh dựng. Mẹo tự kiểm tra: nếu mọi vật trong cảnh đều phản chiếu na ná nhau thì bạn đang chỉnh màu chứ chưa chỉnh chất liệu.</figcaption>
</figure>
<p><strong style="color:#fff;">Dấu hiệu bạn đã qua bước này:</strong> bạn phân biệt được khi nào một bề mặt trông sai vì sai thông số vật liệu, và khi nào nó sai vì thiếu một nguồn sáng để phản chiếu.</p>

<h3>3. Lighting: ánh sáng</h3>
<p>Đây là bước tạo ra khác biệt lớn nhất giữa ảnh nghiệp dư và ảnh thương mại, và cũng là bước bị bỏ qua nhiều nhất. Ánh sáng quyết định người xem nhìn vào đâu, cảm thấy gì, và tin sản phẩm đó đắt hay rẻ.</p>
<p>Nếu bạn chỉ có thời gian để giỏi một kỹ năng duy nhất trong bảy cái này, chọn cái này. Trước khi học thêm kỹ thuật mới, nên đọc bài <a href="blog-5-loi-lighting.html">học lighting trong Blender và năm lỗi làm render rẻ tiền</a>, vì phần lớn bài của người tự học mắc ít nhất hai trong số đó.</p>

<figure>
  <img src="assets/chivas15-glorifier-logo-anh-sang.webp" alt="Mô hình glorifier trưng bày Chivas Regal XV dựng bằng Blender, chai vàng kim loại và viền chữ phát sáng trên nền đen" loading="lazy" width="1800" height="1013">
  <figcaption><strong>Glorifier trưng bày trong dự án Chivas 15 của LXAM Studio.</strong> Gần như toàn bộ sức nặng của hình này đến từ ánh sáng và chất liệu phản chiếu, hình khối bên dưới thực ra rất đơn giản. Đó là lý do bước ba đáng đầu tư hơn bước một về lâu dài.</figcaption>
</figure>

<h3>4. Rendering: kết xuất</h3>
<p>Không phải học bấm nút render, mà học đọc kết quả: nhiễu đến từ đâu, vì sao cảnh này lâu bất thường, khi nào nên dùng Cycles và khi nào EEVEE là đủ. Hiểu render giúp bạn tiết kiệm hàng chục giờ chờ máy mỗi tháng.</p>

<figure>
  <img src="assets/mercedes-g63-canh-mo-trong-duong-ham.webp" alt="Cảnh Mercedes G63 đứng trong nhà chứa máy bay mù sương, dựng bằng Blender, ánh sáng xuyên qua lớp khói và hắt lên vòm mái kim loại" loading="lazy" width="1800" height="1013">
  <figcaption><strong>Cảnh sương trong nhà chứa máy bay của dự án Mercedes G63.</strong> Lớp sương mới là thứ đắt nhất trong shot này, vì ánh sáng phải nảy nhiều lần trong khối khói trước khi tới camera nên nhiễu rất lâu tan. Gặp cảnh kiểu này, cách rẻ nhất gần như luôn là giảm mật độ khói, không phải tăng sample.</figcaption>
</figure>
<p>Đây cũng là bước đầu tiên mà cấu hình máy thật sự thành nút thắt. Trước đó bạn học được trên gần như mọi máy, nên đừng vội nâng cấp sớm; bài <a href="blog-cau-hinh-may-hoc-blender.html">cấu hình máy học Blender</a> có bảng tham khảo theo giai đoạn để bạn không mua thừa.</p>

<h3>5. Hard-surface: bề mặt cứng</h3>
<p>Đến đây bạn mới nên đụng vào sản phẩm công nghiệp: máy móc, thiết bị, xe cộ. Hard-surface đòi hỏi kỷ luật về topology và bevel mà ba bước đầu đã rèn cho bạn. Vào sớm hơn, bạn sẽ chỉ tạo ra những khối méo mà không biết vì sao nó méo.</p>
<p>Chắc tay rồi thì mới tới lúc xem danh sách <a href="blog-add-on-hard-surface-blender.html">add-on hard-surface Blender</a> để bớt thao tác lặp lại. Cài sớm hơn chỉ che được lỗi topology chứ không sửa được, và đó là cái bẫy đắt tiền nhất ở bước này.</p>

<figure>
  <img src="assets/jhm-khoi-kinh-ky-thuat.webp" alt="Chi tiết giá treo kim loại JHM dựng hard-surface bằng Blender, đặt trong khối kính trong suốt trên nền lưới kỹ thuật tối màu" loading="lazy" width="1800" height="1012">
  <figcaption><strong>Chi tiết giá treo kim loại trong dự án JHM.</strong> Một chi tiết cơ khí nhỏ như thế này là bài kiểm tra thẳng thắn cho bước năm: bevel sai một chút là ánh sáng trượt trên cạnh và mắt người xem nhận ra ngay, dù họ không gọi được tên lỗi.</figcaption>
</figure>

<h3>6. Animation: chuyển động</h3>
<p>Chuyển động là ngôn ngữ riêng, không phải phần mở rộng của dựng hình. Timing, easing, và quan trọng nhất là biết khi nào <em>không</em> nên cho vật thể chuyển động. Một shot sản phẩm đứng yên với camera trôi chậm thường thuyết phục hơn một shot mọi thứ đều quay.</p>

<figure>
  <img src="assets/vplas-hieu-ung-plasma-blender.jpg" alt="Đầu kim của thiết bị VPlas phóng tia plasma màu tím trên nền đen, dựng và mô phỏng bằng Blender" loading="lazy" width="1600" height="900">
  <figcaption><strong>Shot plasma trong dự án VPlas.</strong> Trong cả khung hình chỉ có tia điện là động, thân máy và camera gần như bất động. Đây là bài tập tốt để bắt đầu bước sáu: chọn đúng một thứ được phép chuyển động rồi giữ nguyên phần còn lại, khó hơn nhiều so với cho mọi thứ cùng chạy.</figcaption>
</figure>

<h3>7. VFX và hậu kỳ</h3>
<p>Bước cuối, và là bước dễ bị lạm dụng nhất. Hậu kỳ để nâng một shot đã tốt lên, không phải để cứu một shot hỏng. Nếu bạn thấy mình đang kéo curve rất nhiều để ảnh đỡ tệ, vấn đề nằm ở khâu ba hoặc khâu một.</p>

<h2>Bảng lộ trình: mốc thời gian và dấu hiệu đã qua</h2>

<p>Các con số dưới đây là ước lượng, dựa trên người học quanh studio và giả định bạn bỏ ra khoảng tám tới mười hai giờ mỗi tuần. Học ít hơn thì kéo dài ra theo tỉ lệ, học nhiều hơn không rút ngắn được tương ứng vì mắt nhìn cần thời gian chứ không chỉ cần số giờ.</p>

<div class="table-wrap">
<table>
<thead><tr><th>Bước</th><th>Thời gian ước lượng</th><th>Dấu hiệu đã qua</th></tr></thead>
<tbody>
<tr><td>1. Modeling</td><td>6 đến 10 tuần</td><td>Phác được vật thể thành các khối cơ bản</td></tr>
<tr><td>2. Vật liệu</td><td>2 đến 3 tuần</td><td>Đọc được roughness và metallic qua mắt</td></tr>
<tr><td>3. Ánh sáng</td><td>8 đến 12 tuần</td><td>Nói được vì sao đặt đèn ở đúng chỗ đó</td></tr>
<tr><td>4. Render</td><td>2 đến 4 tuần</td><td>Chẩn đoán được nguồn gốc của nhiễu</td></tr>
<tr><td>5. Hard-surface</td><td>8 đến 14 tuần</td><td>Giữ được cạnh sạch khi lên subdivision</td></tr>
<tr><td>6. Chuyển động</td><td>6 đến 10 tuần</td><td>Nhận ra timing sai khi xem lại bản nháp</td></tr>
<tr><td>7. Hậu kỳ</td><td>3 đến 5 tuần</td><td>Dừng lại đúng lúc, không chỉnh quá tay</td></tr>
</tbody>
</table>
</div>

<p>Mỗi bước có một kiểu đi sai riêng. Đây là những cái hay gặp nhất:</p>

<ul>
<li><strong style="color:#fff;">Bước 1:</strong> nhảy ngay vào model phức tạp thay vì luyện đọc khối cơ bản.</li>
<li><strong style="color:#fff;">Bước 2:</strong> tải bừa thư viện material rồi dừng ở đó, không hiểu thông số.</li>
<li><strong style="color:#fff;">Bước 3:</strong> thêm đèn để cứu hình, trong khi cách đúng thường là bớt đèn đi.</li>
<li><strong style="color:#fff;">Bước 4:</strong> tăng sample cho hết nhiễu thay vì tìm nguồn gốc của nhiễu.</li>
<li><strong style="color:#fff;">Bước 5:</strong> vào hard-surface khi bước 1 chưa vững, rồi bế tắc với topology.</li>
<li><strong style="color:#fff;">Bước 6:</strong> cho mọi thứ trong khung hình cùng chuyển động một lúc.</li>
<li><strong style="color:#fff;">Bước 7:</strong> dùng hậu kỳ để cứu một shot vốn đã hỏng từ khâu ánh sáng.</li>
</ul>

<p>Cộng lại khoảng tám tới mười hai tháng nếu mọi thứ suôn sẻ. Thực tế thì ít ai suôn sẻ, nên con số một tới hai năm cho người tự học hoàn toàn là hợp lý. Bài <a href="blog-hoc-blender-3d-bao-lau.html">học Blender 3D bao lâu</a> tách riêng hai trường hợp này kỹ hơn.</p>

<h2>Ba chỗ người tự học hay kẹt lại</h2>

<p><strong style="color:#fff;">Kẹt ở bước ba.</strong> Đây là chỗ đông người dừng nhất. Lý do là ánh sáng không có đáp án đúng sai rõ ràng như modeling, nên không có người nhận xét thì bạn không biết mình tiến hay lùi. Cách tự cứu rẻ nhất: chọn một ảnh tham chiếu thật, dựng lại bằng một đèn duy nhất, so sánh, lặp lại trong bốn tuần.</p>

<p><strong style="color:#fff;">Kẹt vì học quá nhiều nguồn.</strong> Mỗi người dạy một quy trình khác nhau, và người mới chưa đủ nền để biết quy trình nào hợp với mình. Kết quả là bạn có mười cách làm nửa vời thay vì một cách làm được. Trong ba tháng đầu, chọn một nguồn và đi hết nó. Nếu bạn vẫn đang ở chặng đó, bài <a href="blog-hoc-do-hoa-3d-tu-con-so-0.html">học đồ hoạ 3D từ con số 0</a> chia đúng ba tháng ấy thành việc của từng tháng.</p>

<p><strong style="color:#fff;">Kẹt vì không bao giờ hoàn thành bài.</strong> Bỏ dở ở phút thứ tám mươi là thói quen tốn kém nhất, vì mọi kỹ năng khó đều nằm ở hai mươi phần trăm cuối. Thà làm ba bài nhỏ xong hẳn còn hơn mười bài dang dở.</p>

<div class="table-wrap">
<table>
<thead><tr><th>Chỗ kẹt</th><th>Dấu hiệu nhận ra sớm</th><th>Việc làm ngay trong tuần này</th></tr></thead>
<tbody>
<tr><td>Kẹt ở bước ba</td><td>Chỉnh đèn cả buổi mà không nói được mình đổi gì</td><td>Dựng lại một ảnh tham chiếu bằng đúng một đèn</td></tr>
<tr><td>Học quá nhiều nguồn</td><td>Có ba cách làm cho cùng một việc, không cách nào xong</td><td>Chốt một nguồn chính, tạm bỏ qua phần còn lại</td></tr>
<tr><td>Không hoàn thành bài</td><td>Thư mục đầy file dang dở, không file nào render cuối</td><td>Chọn một file cũ, làm tới ảnh cuối rồi mới mở bài mới</td></tr>
</tbody>
</table>
</div>

<h2>Dùng một giáo trình làm bản đồ cho bảy bước</h2>

<p>Cách chữa gọn nhất cho cái kẹt thứ hai là lấy một cuốn làm trục chính, rồi coi mọi video khác là phần bổ sung. Người tự học thường làm ngược lại: nhặt mười nguồn rồi mong chúng tự ghép thành lộ trình, trong khi mỗi nguồn lại dạy theo một thứ tự khác nhau.</p>

<p>LXAM đang phát miễn phí hai cuốn, chia theo đúng chặng. Người mới nên lấy <a href="giao-trinh-blender-co-ban.html">giáo trình Blender cơ bản</a>, dày 35 trang và 15 chương, trong đó có lộ trình sáu tuần, hai bài tập và bảng mười lỗi người mới hay gặp; nhận bằng cách nhắn chữ BASIC trên page. Muốn xem trước nội dung thì có <a href="doc-thu-giao-trinh-blender-co-ban.html">bản đọc thử 10 trang</a>. Ai đã qua bước ba thì cuốn hợp hơn là <a href="cam-nang.html">cẩm nang Từ Basic lên Master</a>, 112 trang với 14 bài tập, nhận bằng cách nhắn chữ CẨM NANG.</p>

<figure>
  <img src="assets/basic-trang-19.webp" alt="Trang chương Principled BSDF trong giáo trình Blender cơ bản của LXAM, sáu quả cầu chất liệu và bảng giải thích base color, metallic, roughness, IOR, transmission, emission" loading="lazy" width="1240" height="1754">
  <figcaption><strong>Chương vật liệu trong giáo trình cơ bản.</strong> Đúng ba thông số mà bước hai cần nằm gọn trong một bảng kèm mẹo nhớ. Đây là kiểu trang nên in ra dán cạnh màn hình, vì lỗi phổ biến nhất ở bước hai là để metallic ở mức lưng chừng trong khi thông số này gần như luôn chỉ nên là 0 hoặc 1.</figcaption>
</figure>

<p>Một cuốn giáo trình không dạy nhanh hơn video, nhưng nó giữ thứ tự giúp bạn. Lúc bí, bạn mở mục lục ra là biết mình đang hổng chương nào, thay vì mở kênh gợi ý rồi lạc sang một kỹ thuật của bước năm trong khi bước hai còn chưa xong.</p>

<h2>Chia giờ trong tuần sao cho không bỏ cuộc</h2>

<p>Phần lớn người tự học Blender dừng lại không phải vì thiếu tài liệu, mà vì lịch học vỡ sau tuần thứ ba. Bảng dưới là cách chia giờ mà người học quanh LXAM Studio giữ được lâu nhất, theo ba mức quỹ thời gian. Các con số là ước lượng, không phải chuẩn.</p>

<div class="table-wrap">
<table>
<thead><tr><th>Quỹ thời gian mỗi tuần</th><th>Cách chia</th><th>Tiến độ ước lượng</th></tr></thead>
<tbody>
<tr><td>6 giờ, đang đi làm toàn thời gian</td><td>Hai buổi tối 2 giờ, một buổi cuối tuần 2 giờ</td><td>Hết bước 3 sau khoảng 10 tới 14 tháng</td></tr>
<tr><td>10 giờ, có buổi tối đều</td><td>Ba buổi tối 2 giờ, một buổi cuối tuần 4 giờ</td><td>Hết bước 3 sau khoảng 6 tới 9 tháng</td></tr>
<tr><td>20 giờ, sinh viên hoặc đang chuyển nghề</td><td>Năm buổi 3 giờ, một buổi cuối tuần 5 giờ</td><td>Hết bước 3 sau khoảng 4 tới 6 tháng</td></tr>
</tbody>
</table>
</div>

<p>Nguyên tắc quan trọng hơn con số: mỗi tuần phải có ít nhất một buổi dài liền mạch từ ba giờ trở lên. Modeling và lighting cần thời gian vào guồng, còn những buổi bốn mươi lăm phút lẻ thường chỉ đủ để mở file rồi đóng lại.</p>

<p>Mặt bất lợi của mức sáu giờ nên nói thẳng: ở nhịp đó bạn sẽ quên thao tác giữa hai buổi, nên mỗi buổi mất mười lăm phút đầu chỉ để nhớ lại. Cách giảm thiệt hại rẻ nhất là cuối mỗi buổi ghi đúng hai dòng vào một file ghi chú: đang làm gì, và bước kế tiếp là gì.</p>

<p>Nếu chưa rõ nhịp nào hợp với mình, cách rẻ nhất là học thật một buổi rồi đo lại chính mình. Bài giới thiệu ở trang <a href="hoc-thu.html">học thử Blender miễn phí</a> dài đúng một buổi, đủ để biết bạn ngồi được bao lâu trước khi mất tập trung.</p>

<h2>Tự học hết bảy bước, hay học có người sửa bài</h2>

<p>Cả hai đường đều tới đích. Khác nhau ở chi phí: tự học rẻ tiền nhưng đắt thời gian, học kèm ngược lại. Thứ bạn thật sự mua khi trả học phí không phải bài giảng, vì bài giảng miễn phí đầy trên mạng, mà là người ngồi nhìn file của bạn và nói đúng chỗ sai.</p>

<div class="table-wrap">
<table>
<thead><tr><th>Tiêu chí</th><th>Tự học hoàn toàn</th><th>Có người sửa bài</th></tr></thead>
<tbody>
<tr><td>Chi phí tiền</td><td>Gần như bằng không</td><td>Đáng kể, cần tính kỹ</td></tr>
<tr><td>Thời gian tới portfolio</td><td>Thường gấp hai tới gấp ba</td><td>Ngắn hơn rõ rệt</td></tr>
<tr><td>Rủi ro đi sai đường</td><td>Cao, phát hiện muộn</td><td>Thấp, phát hiện trong tuần</td></tr>
<tr><td>Tính kỷ luật đòi hỏi</td><td>Rất cao</td><td>Vừa phải vì có lịch</td></tr>
<tr><td>Hợp với ai</td><td>Người có nhiều thời gian rảnh</td><td>Người đang đi làm, ít thời gian</td></tr>
</tbody>
</table>
</div>

<p>Nếu bạn đã đi được tới bước ba rồi đứng yên, đó đúng là lúc hình thức <a href="blog-hoc-blender-kem-1-1.html">học kèm 1 kèm 1 Blender</a> phát huy, vì cái bạn thiếu không còn là bài giảng mà là người chẩn đoán đúng chỗ kẹt. Còn nếu bạn mới ở bước một và chưa chắc có theo nghề hay không, một <a href="blog-khoa-hoc-blender-3d-cho-nguoi-moi.html">khoá học Blender 3D cho người mới</a> hoặc đơn giản là ba tháng tự học nữa đều hợp lý hơn.</p>

<p>Trước khi quyết định đóng tiền ở bất kỳ đâu, nên xem qua cách bóc tách <a href="blog-hoc-phi-khoa-hoc-blender.html">học phí khoá học Blender</a> theo số lần được chữa bài. Con số đó nói nhiều hơn tổng học phí.</p>

<h2>Danh sách kiểm tra mỗi tháng một lần</h2>

<p>Tự học thiếu nhất là cơ chế phản hồi. Dùng danh sách này mỗi tháng, đánh dấu từng dòng. Thiếu quá ba dòng nghĩa là tháng vừa rồi bạn bận rộn chứ không tiến bộ.</p>

<ul>
<li>Tháng này có ít nhất một bài hoàn thành tới khâu cuối, không bỏ dở.</li>
<li>Nói được bằng một câu mình đang ở bước nào trong bảy bước.</li>
<li>Có ít nhất một bài được người khác nhận xét, dù chỉ là bạn cùng học.</li>
<li>Xem lại bài của tháng trước và chỉ ra được ít nhất hai lỗi.</li>
<li>Không dành quá một phần tư thời gian cho việc xem video mà không mở Blender.</li>
<li>Không nâng cấp phần cứng hoặc mua add-on mới nào trong tháng trừ khi đã chạm trần thật sự.</li>
<li>Có một ảnh tham chiếu thật cho mỗi bài, không dựng theo trí nhớ.</li>
<li>File đặt tên và sắp xếp sao cho mở lại sau ba tháng vẫn hiểu.</li>
</ul>

<h2>Sau bảy bước thì rẽ đi đâu</h2>

<p>Hết bảy bước, bạn có nền chung. Việc tiếp theo là chọn một mảng để đào sâu, vì thị trường trả tiền cho người chuyên chứ không trả cho người biết đều. Ba hướng phổ biến ở Việt Nam là <a href="blog-khoa-hoc-dung-hinh-san-pham.html">khoá học dựng hình sản phẩm</a>, <a href="blog-phoi-canh-su-kien-3d.html">phối cảnh sự kiện 3D</a> cho triển lãm và booth, và <a href="blog-khoa-hoc-3d-automotive.html">khoá học 3D automotive</a> cho xe và TVC.</p>

<p>Cách chọn đơn giản nhất là nhìn vào loại công việc thật đang có trên thị trường. Phần <a href="dich-vu.html">dịch vụ render 3D sản phẩm</a> của studio liệt kê các dạng đầu việc thường gặp, đọc qua là hình dung được mảng nào hợp với mình. Nếu muốn đi theo đường có lộ trình sẵn thay vì tự ghép, hai hệ trong trang <a href="khoa-hoc.html">khoá học 3D Blender</a> được dựng đúng theo thứ tự bảy bước ở trên, chỉ khác là có người chữa bài ở mỗi mốc.</p>

<p>Một cách luyện mắt gần như không tốn gì là mở file dự án thật của người khác ra xem. Cách <a href="blog-kho-hau-truong-overgrown-blender-studio.html">học Blender qua nhật ký sản xuất</a> của một ê-kíp làm phim thật giúp bạn lần theo cách họ chia shot và quản lý phiên bản, thứ khó tự nghĩ ra khi làm một mình. Muốn tập riêng phần không khí trong một buổi thì xem bài <a href="blog-sau-node-va-mot-hanh-lang.html">sáu node và một hành lang</a>.</p>

<p>Dù chọn đường nào, nên tải <a href="cam-nang.html">cẩm nang Blender</a> để có sẵn checklist lighting và quy trình render dùng khi làm việc thật. Có bảng tra cứu bên cạnh thì bớt được kha khá thời gian mò mẫm ở bước ba và bước bốn. Nếu bạn đang cân nhắc giữa nhiều tài liệu khác nhau, bài <a href="blog-giao-trinh-blender-tieng-viet.html">giáo trình Blender tiếng Việt</a> đưa ra bộ tiêu chí để loại nhanh những cuốn đã lỗi thời theo phiên bản.</p>

<h2>Hỏi đáp nhanh</h2>

<p class="faq-q">Lộ trình tự học Blender mất bao lâu nếu học một mình?</p>
<p>Ước lượng từ người học quanh LXAM Studio: đi hết bảy bước thường mất một tới hai năm nếu tự học hoàn toàn và học ngắt quãng, khoảng tám tới mười hai tháng nếu học đều mười giờ mỗi tuần và có người sửa bài. Phần lâu nhất không phải học thao tác mà là tự phát hiện bài mình sai ở đâu.</p>

<p class="faq-q">Nên học modeling trước hay lighting trước?</p>
<p>Modeling trước. Ánh sáng chỉ đánh giá được khi hình khối đã đúng tỉ lệ. Chỉnh đèn trên một model sai tỉ lệ là sửa triệu chứng, càng chỉnh càng rối.</p>

<p class="faq-q">Tự học Blender có cần máy mạnh ngay không?</p>
<p>Không trong sáu tháng đầu. Ba bước đầu của lộ trình gần như không phụ thuộc cấu hình. Máy chỉ thành nút thắt từ bước render trở đi, nhất là khi cảnh có volumetric hoặc nhiều ánh sáng gián tiếp.</p>

<p class="faq-q">Học xong bảy bước là đi làm được chưa?</p>
<p>Chưa chắc. Bảy bước cho bạn kỹ năng, nhà tuyển dụng xem portfolio. Thường cần thêm ba tới năm bài hoàn chỉnh làm theo brief thật, có giới hạn thời gian và có người nhận xét, trước khi hồ sơ đủ sức thuyết phục.</p>

<p class="faq-q">Mỗi tuần chỉ có sáu giờ thì đi hết lộ trình tự học Blender được không?</p>
<p>Được, nhưng nên tính theo năm chứ không theo tháng. Ở mức sáu giờ mỗi tuần, ước lượng tới hết bước ba là mười tới mười bốn tháng, cả bảy bước thường vượt hai năm. Điều kiện gần như bắt buộc là mỗi tuần có một buổi dài liền mạch từ ba giờ trở lên, nếu không phần lớn thời gian sẽ tiêu vào việc nhớ lại bài cũ.</p>

<p class="faq-q">Tự học xong bảy bước rồi muốn rẽ sang automotive thì cần thêm gì?</p>
<p>Thêm ba thứ: đọc được lớp sơn xe và phản chiếu nhiều tầng, dựng được chi tiết lắp ghép đúng khe hở, và biết set bối cảnh studio. Nền bảy bước đủ để bắt đầu, nhưng mảng này đòi độ sạch của lưới và độ kỷ luật của ánh sáng cao hơn mức một bài tập cá nhân cần.</p>

<p class="faq-q">Có nên học Blender song song với 3ds Max không?</p>
<p>Không nên trong năm đầu. Hai phần mềm chia nhỏ thời gian luyện tập mà kỹ năng cốt lõi thì giống nhau. Học chắc một cái rồi chuyển sang cái kia sẽ nhanh hơn nhiều.</p>

<p class="faq-q">Tự học Blender nên bắt đầu từ giáo trình nào?</p>
<p>Chọn một cuốn làm trục chính rồi coi video là phần bổ sung, thay vì nhặt mười nguồn cùng lúc. Người mới có thể dùng <a href="giao-trinh-blender-co-ban.html">giáo trình Blender cơ bản</a> của LXAM, 35 trang và 15 chương, trong đó có lộ trình sáu tuần, hai bài tập và bảng mười lỗi hay gặp. Qua được bước ba rồi thì chuyển sang cẩm nang Từ Basic lên Master, 112 trang và 14 bài tập. Cả hai đang phát miễn phí.</p>

<p class="faq-q">Học Blender cơ bản bao lâu thì ra được tấm hình đầu tiên coi được?</p>
<p>Ước lượng từ người học quanh LXAM Studio: khoảng bốn tới sáu buổi, mỗi buổi hai giờ, là đủ để có một tấm render tĩnh đơn giản không còn lộ rõ lỗi người mới. Điều kiện là chỉ làm một vật thể nhỏ và dựng theo ảnh tham chiếu thật, chứ không dựng theo trí nhớ.</p>

<hr class="hr">

<p>Bảy bước này đi nhanh hơn nhiều nếu bạn có sẵn một cuốn sách làm bản đồ, cách chọn và đọc nằm ở bài <a href="blog-tai-lieu-hoc-blender-pdf.html">tài liệu học Blender PDF</a>.</p>

<p>Tóm lại, một lộ trình tự học Blender hiệu quả không nằm ở việc biết thêm thủ thuật, mà ở việc đứng đúng bước và không nhảy cóc. Bảy bước ở trên có thể đi một mình, chỉ là chậm hơn và cần kỷ luật hơn.</p>

<p>Nếu bạn đang tự học và thấy mình mắc kẹt ở đâu đó trong bảy bước, cứ nhắn cho tôi mô tả chỗ kẹt. Tôi trả lời được thì trả lời, không thì chỉ bạn chỗ tìm. Không cần đăng ký gì cả. Muốn đi theo đường có người chữa bài ở từng mốc, xem lộ trình hai hệ ở trang <a href="khoa-hoc.html">khoá học 3D Blender</a>. Đi hết bảy bước rồi thì chặng kế tiếp là <a href="blog-khoa-hoc-blender-nang-cao.html">khoá học Blender nâng cao</a>.</p>
""",
    },
    {
        "slug": "5-loi-lighting",
        "title": "Học lighting trong Blender: 5 lỗi làm render rẻ tiền",
        "desc": "Học lighting trong Blender hay mắc năm lỗi làm render trông rẻ tiền. Bài này chỉ rõ từng lỗi, cách sửa trong một buổi và bài kiểm tra ảnh xám ba mươi giây.",
        "tag": "Kỹ thuật",
        "date": "2026-09-07",
        "date_vn": "07/09/2026",
        "updated": "2026-12-31",
        "updated_vn": "31/12/2026",
        "read": "11 phút đọc",
        "thumb": "assets/blog-thumb-5-loi-lighting.webp",
        "faq": [
            ("Học lighting trong Blender mất bao lâu để dùng được?",
             "Ước lượng từ các nhóm chúng tôi đã chữa bài, cần khoảng tám tới mười hai tuần làm đều để đặt đèn có lý do thay vì mò. Riêng việc sửa năm lỗi trong bài này thì nhanh hơn nhiều, thường chỉ một tới hai buổi là thấy khác."),
            ("Nên học lighting trong Cycles hay Eevee?",
             "Học nguyên lý trong Cycles vì nó phản ứng gần với ánh sáng thật, sai là thấy ngay. Eevee dùng để xem nhanh và cho việc cần tốc độ. Nguyên lý đặt đèn giống nhau, chỉ khác cách xử lý phản chiếu và bóng đổ."),
            ("Có cần mua HDRI hoặc add-on lighting trả phí không?",
             "Không cần, nhất là trong giai đoạn học. Năm lỗi phổ biến nhất đều sửa bằng area light và vài mặt phẳng hắt sáng có sẵn trong Blender. Add-on tiết kiệm thời gian khi đã biết mình muốn gì, chứ không dạy bạn muốn gì."),
            ("Máy yếu có học lighting được không?",
             "Được. Lighting là khâu ít ngốn máy nhất nếu bạn làm việc với ảnh xám và render nháp ở độ phân giải thấp. Phần cần máy mạnh là bản render cuối, và đó là việc có thể để sau."),
            ("Render vẫn trông giả dù đã sửa hết năm lỗi, vấn đề ở đâu?",
             "Thường là vật liệu hoặc bố cục, không phải đèn nữa. Làm bài kiểm tra ảnh xám trong bài này: nếu ảnh xám đã có chiều sâu mà bản màu vẫn giả, lỗi nằm ở roughness và màu bề mặt."),
        ],
        "body": """
<p class="lead">Học lighting trong Blender không vướng ở plugin hay cấu hình máy. Khi có người gửi tôi một bài render và hỏi sao nhìn nó chưa đã, tám trên mười lần vấn đề nằm ở ánh sáng, không phải model, không phải vật liệu, và gần như không bao giờ do card đồ hoạ. Năm lỗi dưới đây gặp ở gần như mọi bài tự học, và cái nào cũng sửa được trong một buổi.</p>

<p>Bài này xếp theo đúng thứ tự tôi dùng khi chữa bài: xét nguồn sáng chính trước, rồi mới tới kích thước đèn, môi trường phản chiếu, vùng tối và cuối cùng là hậu kỳ. Sửa theo thứ tự đó thì mỗi lần sửa một thứ là hình khá lên thật, không phải vá chỗ nọ hỏng chỗ kia.</p>

<h2>Học lighting trong Blender nên bắt đầu từ đâu</h2>

<p>Phần lớn người mới học ánh sáng theo kiểu sưu tầm. Thấy một setup ba đèn trên YouTube thì dựng lại ba đèn, thấy một HDRI đẹp thì tải về dùng. Cách đó cho ra ảnh tạm được nhưng không tích luỹ, lần sau gặp vật thể khác là mò lại từ đầu.</p>

<p>Thứ tích luỹ được là ba câu hỏi, đặt theo đúng thứ tự này cho mọi cảnh:</p>

<ul>
<li>Nguồn chính đến từ hướng nào, và vì sao hướng đó hợp với hình khối của vật thể này?</li>
<li>Bề mặt đang phản chiếu cái gì? Nếu câu trả lời là không có gì, đó đã là một lỗi.</li>
<li>Vùng tối nằm ở đâu, và nó có đang giúp mắt người đọc được hình khối hay chỉ làm mất chi tiết?</li>
</ul>

<p>Ba câu đó là toàn bộ nội dung của năm phần tiếp theo. Nếu bạn muốn biết ánh sáng nằm ở chỗ nào trong cả chuỗi kỹ năng, <a href="blog-lo-trinh-tu-hoc-blender.html">lộ trình tự học Blender</a> đặt nó ở bước ba, sau modeling và vật liệu, và đó cũng là bước chiếm nhiều thời gian nhất trong bảy bước.</p>

<h2>Lỗi 1: dùng đúng một HDRI rồi gọi đó là lighting</h2>

<p>HDRI cho bạn ánh sáng môi trường tử tế trong ba mươi giây, nên rất dễ dừng lại ở đó. Vấn đề là HDRI chiếu đều từ mọi phía. Nó xoá đi cái bạn cần nhất: hướng. Không có hướng thì không có khối, không có khối thì vật thể trông như dán lên nền.</p>

<p><strong style="color:#fff;">Sửa:</strong> giữ HDRI làm nền, hạ cường độ xuống còn khoảng một phần ba, rồi thêm một area light làm nguồn chính. Chỉ một đèn thôi. So sánh trước và sau, bạn sẽ thấy vật thể đột nhiên có trọng lượng.</p>

<p>Một cách kiểm tra nhanh: xoay HDRI đi chín mươi độ. Nếu ảnh gần như không đổi, nghĩa là bạn đang không có nguồn chính nào cả, chỉ có ánh sáng môi trường.</p>

<figure>
  <img src="assets/mclaren-765lt-goc-thap-hoang-hon.webp" alt="Hai chiếc McLaren 765LT render bằng Blender trên mặt nước phẳng lúc hoàng hôn, sườn xe có một dải sáng chạy dọc từ nguồn nằm thấp bên phải" loading="lazy" width="1800" height="1013">
  <figcaption><strong>Dự án McLaren 765LT của LXAM Studio.</strong> Môi trường hoàng hôn chỉ lo phần không khí, còn cái dải sáng chạy dọc sườn xe là của một nguồn chính đặt thấp bên phải. Bỏ nguồn đó đi, hai chiếc xe sẽ tụt xuống thành hai mảng màu dán lên nền trời. Người mới hay dừng ngay trước bước thêm nguồn này vì ảnh lúc đó đã trông tạm ổn.</figcaption>
</figure>

<h2>Lỗi 2: đèn quá nhỏ so với vật thể</h2>

<p>Đây là lỗi âm thầm nhất. Nguồn sáng nhỏ tạo bóng đổ sắc cạnh và highlight nhỏ như đầu kim, thứ ngoài đời chỉ xuất hiện dưới nắng gắt hoặc đèn flash trần. Sản phẩm chụp studio luôn dùng nguồn lớn, vì nguồn lớn cho chuyển sáng mềm dọc theo bề mặt cong, và chính cái chuyển đó nói cho mắt người biết vật thể làm bằng gì.</p>

<p><strong style="color:#fff;">Sửa:</strong> phóng area light của bạn to lên. To hơn nữa. Quy tắc thô: nguồn chính nên lớn ít nhất bằng vật thể, thường là gấp hai đến ba lần.</p>

<blockquote><p>Nếu highlight trên bề mặt kim loại của bạn là một chấm nhỏ thay vì một vệt dài, đèn của bạn đang quá nhỏ.</p></blockquote>

<figure>
  <img src="assets/volvo-s90-cum-den-truoc-thor-hammer.webp" alt="Cận cảnh cụm đèn trước Volvo S90 render bằng Blender, mảng sáng trải dài và mềm dọc theo nắp capo cong thay vì đọng thành một chấm" loading="lazy" width="1800" height="1013">
  <figcaption><strong>Cụm đèn trước Volvo S90 trong dự án của LXAM Studio.</strong> Nhìn chỗ nắp capo cong lên: mảng sáng trải dài cả gang tay rồi tắt dần, đó là dấu vết của một nguồn rộng đặt gần. Mẹo đo nhanh khi dựng: nếu phải zoom vào mới thấy highlight, đèn đang nhỏ hơn mức cần ít nhất một nửa.</figcaption>
</figure>

<p>Đi kèm kích thước là khoảng cách. Đèn lớn đặt xa sẽ hành xử như đèn nhỏ. Khi muốn chuyển sáng mềm hơn mà không đổi cường độ cảm nhận, kéo đèn lại gần và hạ power, thay vì phóng to mãi.</p>

<h2>Lỗi 3: không có gì để phản chiếu</h2>

<p>Kim loại và nhựa bóng không tự đẹp, chúng đẹp nhờ những gì xung quanh phản chiếu vào. Render một chiếc đồng hồ trong không gian trống, bề mặt của nó sẽ chỉ có màu xám chết. Studio thật luôn đầy vật thể: hắt sáng, cờ đen, tường, trần.</p>

<p><strong style="color:#fff;">Sửa:</strong> đặt vài mặt phẳng lớn quanh vật thể, một trắng để hắt sáng, một đen để tạo mảng tối tương phản trên cạnh. Tắt bóng đổ của chúng nếu cần. Chi phí render gần như bằng không, khác biệt thì thấy ngay.</p>

<p>Trang sức là trường hợp cực đoan của lỗi này, vì gần như toàn bộ bề mặt đều là thứ phản chiếu lại môi trường. Có thể xem <a href="du-an-locphuc-bo-suu-tap.html">key visual bộ sưu tập trang sức Lộc Phúc</a> để thấy mảng sáng và mảng tối trên kim loại được dựng từ vật đặt quanh chứ không phải từ việc tăng số đèn.</p>

<p>Lỗi này cũng là chỗ lộ rõ nhất khi ghép sản phẩm render vào một bối cảnh sinh bằng máy, vì phản chiếu không chứa cái cảnh đang thấy. Cách tránh nằm trong bài <a href="blog-ai-ket-hop-3d-quy-trinh-lam-hinh.html">AI kết hợp 3D</a> trong quy trình làm hình.</p>

<p>Lỗi này nặng hơn hẳn khi bạn render bằng Eevee, vì engine đó gần như không biết tới vật nằm ngoài khung hình. Cách bù lại bằng ảnh môi trường và khối chắn sáng được nói kỹ trong bài <a href="blog-hoc-render-cycles-va-eevee.html">học render Cycles và Eevee</a>.</p>

<figure>
  <img src="assets/mercedes-g63-cum-den-truoc-can-canh.webp" alt="Cận cảnh cụm đèn trước Mercedes G63 render bằng Blender, vệt sáng dài trên mặt kính và viền kim loại phản chiếu mảng tối" loading="lazy" width="1800" height="1013">
  <figcaption><strong>Cụm đèn trước trong dự án Mercedes G63 của LXAM Studio.</strong> Toàn bộ cảm giác kim loại và kính ở đây đến từ cái mà bề mặt phản chiếu, chủ yếu là các mặt hắt sáng và cờ đen quanh xe, không phải từ số lượng đèn.</figcaption>
</figure>

<h2>Lỗi 4: sáng đều tuyệt đối, không có vùng tối</h2>

<p>Người mới sợ vùng tối, nên thêm fill light cho tới khi mọi ngóc ngách đều nhìn rõ. Kết quả là ảnh phẳng lì. Vùng tối không phải chỗ thiếu thông tin. Nó là chỗ mắt người nghỉ, và là thứ làm vùng sáng trở nên sáng.</p>

<p><strong style="color:#fff;">Sửa:</strong> tắt hết đèn phụ, chỉ để nguồn chính. Nhìn kỹ. Rồi thêm lại từng đèn một, mỗi lần tự hỏi đèn này đang giải quyết vấn đề gì. Đèn nào không trả lời được thì xoá.</p>

<figure>
  <img src="assets/axehibition-khoi-dau-nguoi-khoi-suong.webp" alt="Phối cảnh 3D sảnh triển lãm Axehibition, khối đầu người đặt giữa làn sương tím, hai bên gian hàng chìm trong tối chỉ còn vài quầng đèn" loading="lazy" width="1800" height="1200">
  <figcaption><strong>Phối cảnh sảnh triển lãm Axehibition do LXAM Studio dựng.</strong> Hơn một nửa khung hình ở đây gần như đen, và đó là lý do khối đầu người ở giữa hút mắt ngay. Thử tưởng tượng kéo sáng hai bên lên cho thấy rõ gian hàng: cảnh sẽ đọc như một nhà kho. Khi làm phối cảnh sự kiện, phần khó nhất thường là thuyết phục chính mình để yên những mảng tối đó.</figcaption>
</figure>

<p>Một ví dụ đi ngược cả bốn lỗi trên: <a href="du-an-volvo-s90.html">bộ hình Volvo S90 dựng và render bằng Blender</a>, đèn lớn, có vật để phản chiếu, và vùng tối được giữ nguyên thay vì kéo sáng cho đều.</p>

<h2>Lỗi 5: chỉnh màu ở hậu kỳ để cứu ánh sáng sai</h2>

<p>Kéo contrast và saturation trong Compositor cho tới khi ảnh đỡ tệ là dấu hiệu bạn đang vá triệu chứng. Hậu kỳ nên là bước tinh chỉnh cuối, không phải bước cứu hộ. Nếu bạn phải kéo mạnh tay, quay lại sửa đèn, nhanh hơn nhiều.</p>

<figure>
  <img src="assets/minh-hoa-5-loi-lighting-01.webp" alt="Sơ đồ LXAM so sánh hai cách xử lý một bản render phẳng, bên trái kéo tương phản ở hậu kỳ, bên phải thêm một nguồn sáng chính rồi render lại" loading="lazy" width="1600" height="900">
  <figcaption><strong>Hai đường đi từ cùng một bản render phẳng.</strong> Chỗ người mới hay vấp là bước kéo tương phản cho cảm giác tiến bộ ngay lập tức, nên rất khó bỏ. Cách tự bắt mình: nếu phải kéo quá hai nấc trên bất kỳ thanh nào, đóng Compositor lại và quay về cửa sổ đặt đèn.</figcaption>
</figure>

<p>Có một ngoại lệ đáng nói: khi ánh sáng đã đúng, hậu kỳ nhẹ lại rất hiệu quả, và đó cũng là lúc nên nghĩ tới thời gian render. Các cách cắt thời gian mà không làm hình xấu đi nằm trong bài <a href="blog-render-nhanh-hon-blender-cycles.html">render nhanh hơn trong Blender Cycles</a>. Và nếu cảnh sẽ có khách duyệt, nên đọc thêm <a href="blog-quy-trinh-mot-shot-tvc.html">quy trình dựng TVC 3D một shot sản phẩm</a> để biết lúc nào chốt ánh sáng là an toàn, lúc nào còn phải chờ duyệt bố cục.</p>

<h2>Ba kiểu setup đèn thường gặp và lúc nào nên dùng</h2>

<p>Không có setup nào đúng cho mọi cảnh. Bảng dưới là ba kiểu tôi dùng nhiều nhất khi làm hình sản phẩm, kèm điểm bất lợi của từng kiểu, vì phần bất lợi mới là thứ quyết định nên chọn cái nào.</p>

<table>
<thead><tr><th>Kiểu setup</th><th>Hợp với</th><th>Điểm bất lợi</th></tr></thead>
<tbody>
<tr><td>Một đèn lớn, nhiều mặt hắt</td><td>Sản phẩm bóng, kim loại, kính</td><td>Cần kiên nhẫn dịch từng mặt hắt</td></tr>
<tr><td>Đèn chính và một đèn viền</td><td>Vật thể tối trên nền tối</td><td>Dễ thành viền giả nếu đèn viền quá mạnh</td></tr>
<tr><td>HDRI hạ cường độ và một area light</td><td>Cảnh ngoại cảnh, dựng nhanh</td><td>Khó kiểm soát phản chiếu chi tiết</td></tr>
</tbody>
</table>

<figure>
  <img src="assets/minh-hoa-5-loi-lighting-02.webp" alt="Sơ đồ mặt bằng LXAM vẽ ba kiểu setup đèn nhìn từ trên xuống, gồm một đèn lớn cộng mặt hắt, bộ ba key fill rim, và HDRI cộng một đèn nhấn" loading="lazy" width="1600" height="900">
  <figcaption><strong>Cùng một vật thể, ba cách vây đèn quanh nó.</strong> Thứ sơ đồ này nói mà bảng ở trên không nói được là khoảng cách: trong kiểu đầu, mặt hắt phải đặt sát vật thể hơn bạn tưởng, thường chỉ cách một tới hai lần bề ngang của vật. Đặt xa ra một chút là mất gần hết tác dụng.</figcaption>
</figure>

<p>Khi chưa chắc, chọn dòng đầu. Một đèn lớn với ba bốn mặt hắt sạch sẽ hầu như luôn cho kết quả đọc được, và nó cũng là nền để hiểu hai kiểu còn lại. Đây cũng là cách chúng tôi dựng phần lớn shot trong <a href="dich-vu.html">dịch vụ render 3D sản phẩm</a>.</p>

<h2>Cách tự kiểm tra trong ba mươi giây</h2>

<p>Đổi toàn bộ vật liệu trong cảnh sang một chất xám trung tính rồi render nháp. Nếu ảnh xám đó đã đọc được hình khối và có chiều sâu, ánh sáng của bạn ổn, phần còn lại là chuyện vật liệu. Nếu ảnh xám trông phẳng và nhạt, không vật liệu nào cứu được nó.</p>

<p>Bài kiểm tra này tôi dùng cho gần như mọi shot, và nó bắt lỗi sớm hơn bất kỳ thứ gì khác. Lý do nó hiệu quả: khi còn màu và texture, mắt bạn bị lừa bởi chi tiết đẹp và bỏ qua việc hình khối đang phẳng.</p>

<figure>
  <img src="assets/minh-hoa-5-loi-lighting-03.webp" alt="Sơ đồ LXAM bốn bước làm bài kiểm tra ảnh xám trong Blender, kèm hai ô so sánh bản xám phẳng một tông và bản xám đã có chuyển sáng tối" loading="lazy" width="1600" height="900">
  <figcaption><strong>Bốn bước và hai kết quả có thể xảy ra.</strong> Bước hay bị bỏ qua là số một: nhiều người chỉ tắt texture chứ không override material, nên màu gốc vẫn còn và mắt lại bị đánh lừa lần nữa. Trong Blender, chỗ cần dùng là Material Override trong tab View Layer.</figcaption>
</figure>

<p>Làm thêm một bước nữa thì tốt: thu ảnh xám xuống bằng con tem rồi nhìn. Ở kích thước đó chỉ còn mảng sáng và mảng tối. Nếu không phân biệt được vật thể với nền, ánh sáng chưa xong, dù zoom vào vẫn thấy đẹp.</p>

<h2>Danh sách kiểm tra trước khi render bản cuối</h2>

<p>Chạy qua danh sách này trước mỗi bản render cuối. Thiếu quá hai dòng thì nên quay lại sửa đèn, đừng render, vì render một bản sai mất nhiều thời gian hơn sửa.</p>

<ul>
<li>Có một nguồn chính rõ ràng, nói được nó đến từ hướng nào.</li>
<li>Nguồn chính lớn ít nhất bằng vật thể, thường là gấp hai tới ba lần.</li>
<li>Mỗi đèn phụ trả lời được câu hỏi nó đang giải quyết vấn đề gì.</li>
<li>Có ít nhất một mặt hắt trắng và một cờ đen quanh vật thể bóng.</li>
<li>Highlight trên bề mặt kim loại là vệt có hình, không phải chấm.</li>
<li>Vùng tối còn nguyên, không bị fill light kéo sáng cho đều.</li>
<li>Ảnh xám đã đọc được hình khối trước khi gắn vật liệu thật.</li>
<li>Hậu kỳ chỉ còn là tinh chỉnh nhẹ, không phải cứu hộ.</li>
<li>Có một ảnh tham chiếu thật đặt cạnh để so, không dựng theo trí nhớ.</li>
</ul>

<h2>Lộ trình học lighting trong Blender trong tám tuần</h2>

<p>Nếu bạn muốn một cách làm có thứ tự thay vì sửa lỗi lẻ, đây là khung tám tuần đủ để đi từ mò mẫm sang đặt đèn có lý do. Mỗi tuần một bài, làm xong mới sang tuần sau.</p>

<p>Hai tuần đầu chỉ dùng một đèn duy nhất, không HDRI, dựng lại ba vật thể đơn giản cho tới khi nói được vì sao đặt đèn ở đúng chỗ đó. Hai tuần tiếp thêm mặt hắt và cờ đen, làm việc với một vật thể kim loại. Hai tuần sau đó tập vùng tối: dựng lại cùng một shot theo ba phương án sáng khác nhau. Hai tuần cuối ghép vào quy trình thật, gồm cả hậu kỳ nhẹ và kiểm tra bằng ảnh xám.</p>

<p>Khung này cố tình không có phần học thêm phần mềm hay add-on mới. Phần khó của ánh sáng là thói quen đọc ảnh, và thói quen đó chỉ hình thành khi làm lại cùng một việc với điều kiện khác nhau. Bộ bảng tra cứu đi kèm nằm trong <a href="cam-nang.html">cẩm nang Blender</a>, trong đó có checklist lighting và quy trình render dùng khi làm việc thật.</p>

<p>Một cách luyện mắt rẻ tiền là xem người có nghề dựng đèn ở cảnh thật thay vì ở cảnh dạy. Bài <a href="blog-kho-hau-truong-overgrown-blender-studio.html">học Blender qua nhật ký sản xuất</a> chỉ cách chọn đúng khâu ánh sáng trong kho hậu trường của Blender Studio và bóc một shot ra để đối chiếu với checklist ở trên.</p>

<figure>
  <img src="assets/porsche-911-tren-nen-asphalt-uot.webp" alt="Porsche 911 render bằng Blender đỗ trên nền asphalt ướt, thân xe hứng một nguồn sáng rộng còn mặt đường quanh xe giữ nguyên mảng tối" loading="lazy" width="1800" height="1800">
  <figcaption><strong>Đích đến sau tám tuần, lấy từ dự án Porsche 911 của LXAM Studio.</strong> Shot này gói cả năm lỗi vào một chỗ: một nguồn chính rộng, nền ướt làm vật phản chiếu, mảng tối được để yên. Ước lượng của chúng tôi là phần đặt đèn chiếm khoảng một phần ba thời gian của cả shot, nhiều hơn khâu dựng hình.</figcaption>
</figure>

<p>Muốn có bản in để vừa làm vừa tra, phần ánh sáng trong <a href="giao-trinh-blender-co-ban.html">giáo trình Blender cơ bản</a> đi kèm bảng phím tắt và bảng mười lỗi người mới hay gặp, hợp với ai mới bắt đầu. Nếu bạn muốn thử nhịp dạy trước khi quyết định, bài giới thiệu trong trang <a href="hoc-thu.html">học thử Blender miễn phí</a> mở sẵn, không cần đăng ký.</p>

<p>Năm lỗi trên đều sửa được một mình. Thứ khó tự sửa là thói quen đọc ảnh, và đó là phần một <a href="blog-khoa-hoc-render.html">khoá học render</a> có người nhận xét từng vòng làm tốt hơn hẳn video hướng dẫn. Nếu bạn muốn học cả khâu dựng hình trước đó, hai hệ trong trang <a href="khoa-hoc.html">khoá học 3D Blender</a> đi theo đúng thứ tự modeling, vật liệu, rồi ánh sáng.</p>

<h2>Hỏi đáp về học lighting trong Blender</h2>

<p>Muốn tập riêng phần không khí trong một buổi, làm bài tập 90 phút trong bài <a href="blog-sau-node-va-mot-hanh-lang.html">dựng không khí trong Blender</a>. Bài đó cho thấy ánh sáng đúng quan trọng tới mức nào khi cảnh gần như không có model.</p>

<p class="faq-q">Học lighting trong Blender mất bao lâu để dùng được?</p>
<p>Ước lượng từ các nhóm chúng tôi đã chữa bài, cần khoảng tám tới mười hai tuần làm đều để đặt đèn có lý do thay vì mò. Riêng việc sửa năm lỗi trong bài này thì nhanh hơn nhiều, thường chỉ một tới hai buổi là thấy khác.</p>

<p class="faq-q">Nên học lighting trong Cycles hay Eevee?</p>
<p>Học nguyên lý trong Cycles vì nó phản ứng gần với ánh sáng thật, sai là thấy ngay. Eevee dùng để xem nhanh và cho việc cần tốc độ. Nguyên lý đặt đèn giống nhau, chỉ khác cách xử lý phản chiếu và bóng đổ.</p>

<p class="faq-q">Có cần mua HDRI hoặc add-on lighting trả phí không?</p>
<p>Không cần, nhất là trong giai đoạn học. Năm lỗi phổ biến nhất đều sửa bằng area light và vài mặt phẳng hắt sáng có sẵn trong Blender. Add-on tiết kiệm thời gian khi đã biết mình muốn gì, chứ không dạy bạn muốn gì.</p>

<p class="faq-q">Máy yếu có học lighting được không?</p>
<p>Được. Lighting là khâu ít ngốn máy nhất nếu bạn làm việc với ảnh xám và render nháp ở độ phân giải thấp. Phần cần máy mạnh là bản render cuối, và đó là việc có thể để sau. Mức cấu hình hợp lý cho từng giai đoạn nằm trong bài <a href="blog-cau-hinh-may-hoc-blender.html">cấu hình máy học Blender</a>.</p>

<p class="faq-q">Render vẫn trông giả dù đã sửa hết năm lỗi, vấn đề ở đâu?</p>
<p>Thường là vật liệu hoặc bố cục, không phải đèn nữa. Làm bài kiểm tra ảnh xám ở trên: nếu ảnh xám đã có chiều sâu mà bản màu vẫn giả, lỗi nằm ở roughness và màu bề mặt.</p>

<hr class="hr">

<p>Muốn học đèn theo thứ tự thay vì sửa từng lỗi lẻ thì xem bài <a href="blog-giao-trinh-lighting-va-render-trong-blender.html">giáo trình lighting và render trong Blender</a>, nó xếp năm bước từ một đèn tới lúc xuất file.</p>

<p>Nếu bạn đang mắc ở một shot cụ thể, cứ gửi ảnh render kèm ảnh chụp màn hình phần đặt đèn. Chúng tôi xem và nói thẳng lỗi nào đang ăn nhiều nhất, kể cả khi câu trả lời là bố cục chứ không phải ánh sáng. Không cần đăng ký gì.</p>
""",
    },
    {
        "slug": "quy-trinh-mot-shot-tvc",
        "title": "Dựng TVC 3D: quy trình một shot sản phẩm",
        "desc": "Dựng TVC 3D cho một shot sản phẩm đi qua chín bước, từ brief tới vòng sửa. Bài viết nói cả phần ít ai quay hướng dẫn: chốt góc máy sớm và tách lớp render.",
        "tag": "Nghề",
        "date": "2026-09-07",
        "date_vn": "07/09/2026",
        "updated": "2026-10-20",
        "updated_vn": "20/10/2026",
        "read": "11 phút đọc",
        "thumb": "assets/blog-thumb-quy-trinh-mot-shot-tvc.webp",
        "faq": [
            ("Dựng TVC 3D một shot sản phẩm mất bao lâu?",
             "Ước lượng cho một shot độ phức tạp trung bình là bốn tới bảy ngày làm việc nếu khách phản hồi trong ngày, và dài hơn đáng kể khi vòng duyệt chậm. Phần chiếm thời gian thật thường không phải render mà là chờ duyệt bố cục và vật liệu."),
            ("Vì sao phải chốt góc máy trước khi model chi tiết?",
             "Vì chi tiết ở mặt không lên hình là chi tiết bỏ đi. Chốt camera từ giai đoạn khối xám cho biết chính xác cần làm kỹ chỗ nào, và ngăn tình huống dựng xong mới nghe khách nói muốn nhìn từ hướng khác."),
            ("Có nhất thiết phải render theo lớp không?",
             "Với bài tập cá nhân thì không. Với dự án có khách duyệt thì gần như bắt buộc, vì phần lớn yêu cầu sửa chỉ liên quan tới một lớp. Tách lớp biến một vòng sửa từ việc render lại cả cảnh thành việc chỉnh trong vài phút."),
            ("Người mới nên bắt đầu học khâu nào trong chuỗi này?",
             "Khối thô và góc máy. Hai khâu đó quyết định phần lớn chất lượng cuối cùng, lại ít phụ thuộc cấu hình máy và ít phụ thuộc phần mềm nhất, nên học sớm là có lãi lâu nhất."),
            ("Studio tính báo giá dựng 3D sản phẩm theo shot hay theo ngày?",
             "Cách phổ biến ở Việt Nam là tính theo shot với số vòng sửa ghi rõ trong hợp đồng, vì khách dễ hình dung hơn. Dù tính kiểu nào, phần cần chốt bằng văn bản là số vòng sửa được bao gồm và mốc nào coi là đã duyệt."),
        ],
        "body": """
<p class="lead">Dựng TVC 3D cho một shot sản phẩm là chuỗi chín bước, và nút render nằm ở khoảng giữa chuỗi đó chứ không phải ở cuối. Thứ tự chạy được trong dự án thật là: đọc brief, dựng khối thô, chốt góc máy, lighting trên chất xám, vật liệu, render theo lớp, hậu kỳ, duyệt, vòng sửa. Bài này đi hết chín bước theo cách một studio 3D làm việc với khách, kèm thời gian ước lượng và những chỗ quy trình hay vỡ.</p>

<p>Phần lớn hướng dẫn trên mạng dừng lại ở lúc bấm render. Hệ quả là nhiều người dựng hình khá nhưng vỡ ở khâu phối hợp, vì chỗ một dự án thương mại chết thường không nằm trong phần mềm: brief thiếu thông tin, duyệt sai thời điểm, file gộp một cục nên mỗi lần khách đổi ý là render lại từ đầu.</p>

<h2>Quy trình dựng TVC 3D trong một bảng</h2>

<p>Đây là bản đồ trước khi vào chi tiết. Cột thời gian là ước lượng cho một shot sản phẩm độ phức tạp trung bình, tính theo ngày làm việc. Con số sẽ lệch tuỳ số chi tiết phải dựng, cấu hình máy render và nhất là tốc độ phản hồi của khách.</p>

<div class="table-wrap">
<table>
<thead><tr><th>Bước</th><th>Kết quả giao ra</th><th>Ai duyệt</th><th>Ước lượng</th></tr></thead>
<tbody>
<tr><td>1. Đọc brief, hỏi lại</td><td>Danh sách thông số đã chốt</td><td>Khách</td><td>Nửa ngày</td></tr>
<tr><td>2. Khối thô</td><td>Ảnh xám khối, chưa chi tiết</td><td>Nội bộ</td><td>Nửa tới một ngày</td></tr>
<tr><td>3. Chốt góc máy</td><td>Ảnh xám đúng khung hình cuối</td><td>Khách</td><td>Nửa ngày cộng thời gian chờ</td></tr>
<tr><td>4. Lighting trên chất xám</td><td>Bản ánh sáng trung tính</td><td>Nội bộ</td><td>Một ngày</td></tr>
<tr><td>5. Vật liệu</td><td>Bản màu đầu tiên</td><td>Khách</td><td>Một tới hai ngày</td></tr>
<tr><td>6. Render theo lớp</td><td>Các pass rời</td><td>Nội bộ</td><td>Nửa tới hai ngày máy</td></tr>
<tr><td>7. Hậu kỳ</td><td>Bản ghép hoàn chỉnh</td><td>Nội bộ</td><td>Nửa ngày</td></tr>
<tr><td>8. Gửi duyệt</td><td>Bản có số phiên bản</td><td>Khách</td><td>Tuỳ khách</td></tr>
<tr><td>9. Vòng sửa</td><td>Bản cuối</td><td>Khách</td><td>Nửa ngày mỗi vòng</td></tr>
</tbody>
</table>
</div>

<p>Nhìn bảng này sẽ thấy ngay một điều: khách xuất hiện ở bốn trong chín bước. Quy trình dựng TVC 3D vì thế không chỉ là chuỗi việc kỹ thuật, nó là chuỗi điểm duyệt. Đặt điểm duyệt sai chỗ là nguyên nhân phổ biến nhất khiến dự án đội thời gian gấp đôi.</p>

<h2>Bước 1: Đọc brief, và hỏi lại</h2>

<p>Brief từ khách hầu như luôn thiếu thứ quan trọng nhất: shot này dùng ở đâu. Cùng một sản phẩm, dựng cho banner web khác hẳn dựng cho màn LED ngoài trời hay cho video dọc trên điện thoại. Tỉ lệ khung, khoảng cách người xem, thời lượng họ dừng lại, ba thứ đó quyết định gần như mọi lựa chọn phía sau.</p>

<h3>Ba câu phải hỏi trước khi mở Blender</h3>

<p>Đăng ở đâu. Khung hình gì. Có chữ đè lên không. Câu thứ ba cứu được rất nhiều thời gian, vì bố cục đẹp mà chừa sai chỗ cho chữ thì vẫn phải dựng lại từ bước hai.</p>

<div class="table-wrap">
<table>
<thead><tr><th>Nơi đăng</th><th>Tỉ lệ thường gặp</th><th>Phải tính trước</th></tr></thead>
<tbody>
<tr><td>Banner web</td><td>16:9 hoặc rộng hơn</td><td>Chừa khoảng trống cho chữ một bên</td></tr>
<tr><td>Feed Facebook, Instagram</td><td>1:1 hoặc 4:5</td><td>Sản phẩm phải đọc được ở kích thước nhỏ</td></tr>
<tr><td>Reels, TikTok, YouTube Shorts</td><td>9:16</td><td>Chi tiết dồn vào giữa khung, tránh viền</td></tr>
<tr><td>Màn LED ngoài trời</td><td>Tuỳ thiết bị</td><td>Tương phản cao, bỏ chi tiết quá nhỏ</td></tr>
<tr><td>Catalogue, in ấn</td><td>Tuỳ khổ</td><td>Độ phân giải cao hơn, không gian màu khác</td></tr>
</tbody>
</table>
</div>

<p>Nếu khách chưa chốt được nơi đăng, cách an toàn là dựng cho khung rộng nhất rồi cắt, nhưng phải nói trước rằng bản cắt sẽ không tối ưu bằng bản dựng riêng. Các dạng đầu việc thường gặp và cách mô tả yêu cầu nằm ở trang <a href="dich-vu.html">dịch vụ render 3D sản phẩm</a>, đọc qua là dễ hỏi đúng câu hơn.</p>

<h2>Bước 2 và 3: Khối thô trước, chốt góc máy trước khi làm chi tiết</h2>

<p>Trước khi model chi tiết, dựng khối thô rồi chốt camera. Lý do đơn giản: chi tiết ở mặt không lên hình là chi tiết vứt đi. Chốt góc máy sớm cho biết chính xác cần làm kỹ chỗ nào, và cũng cho biết chỗ nào có thể bỏ qua hoàn toàn mà không ai nhận ra.</p>

<p>Ở bước này nên gửi khách ảnh xám khối thô. Nghe thô sơ, nhưng nó ngăn được thảm hoạ lớn nhất: làm xong hết rồi khách mới nói muốn nhìn từ bên kia.</p>

<blockquote><p>Duyệt bố cục ở giai đoạn khối xám mất của bạn một ngày. Duyệt ở giai đoạn đã render mất của bạn một tuần.</p></blockquote>

<p>Khâu này cũng là chỗ đo được trình độ dựng hình nhanh nhất. Người dựng chắc tay thì khối thô đã đúng tỉ lệ và đã đọc được là sản phẩm gì. Nếu khối thô còn méo, phần sau càng làm càng phải quay lại. Đây là phần được luyện kỹ nhất trong <a href="blog-khoa-hoc-dung-hinh-san-pham.html">khoá học dựng hình sản phẩm</a>, vì nó quyết định phần lớn chất lượng cuối cùng.</p>

<h2>Bước 4: Lighting trước, vật liệu sau</h2>

<p>Dựng ánh sáng khi mọi thứ còn là chất xám trung tính. Ánh sáng đúng ở trạng thái xám thì gần như chắc chắn đúng khi có vật liệu. Làm ngược lại, tức chỉnh vật liệu dưới ánh sáng tạm, là tự tạo việc cho mình hai lần: sửa vật liệu rồi lại sửa đèn, rồi lại sửa vật liệu.</p>

<figure>
  <img src="assets/mercedes-g63-canh-mo-trong-duong-ham.webp" alt="Mercedes-AMG G63 đứng trong đường hầm bê tông, ánh sáng dải dài hai bên thân xe, dựng bằng Blender cho TVC 3D" loading="lazy" width="1800" height="1013">
  <figcaption><strong>Shot mở trong dự án TVC Mercedes G63 của LXAM Studio.</strong> Toàn bộ cảm giác khối của thân xe ở đây đến từ hai dải sáng dọc hành lang, không phải từ số lượng đèn. Đó là loại quyết định phải chốt ở bước bốn, lúc cảnh vẫn còn là chất xám.</figcaption>
</figure>

<p>Một cách kiểm tra nhanh: nhìn bản xám và tự hỏi có đọc được hình khối hay không. Nếu bản xám đã phẳng thì thêm vật liệu cũng không cứu được. Những lỗi hay gặp ở khâu này được mổ kỹ trong bài về <a href="blog-5-loi-lighting.html">lỗi lighting làm render rẻ tiền</a>, phần lớn đều xuất phát từ việc chỉnh đèn khi đã có màu.</p>

<h2>Bước 5: Vật liệu, và kiềm chế</h2>

<p>Sản phẩm thương mại thường đơn giản hơn người ta tưởng: vài chất liệu sạch, đúng độ nhám, đúng màu thương hiệu. Cám dỗ lớn nhất là thêm trầy xước, bụi, vân tay cho thật. Với hình bán hàng, những thứ đó thường làm hại, vì khách muốn hàng mới tinh.</p>

<p>Ngoại lệ là các shot kể chuyện, nơi vết dùng thật làm hình có đời sống hơn. Phân biệt hai trường hợp này dựa vào mục đích của shot, không dựa vào sở thích người dựng. Toàn bộ chuỗi chín bước chạy trọn một lần trong <a href="du-an-mercedes-g63-tvc.html">dự án dựng TVC 3D Mercedes G63</a>, xem bản hoàn chỉnh dễ hình dung hơn đọc mô tả quy trình.</p>

<h2>Bước 6: Render theo lớp, không render một cục</h2>

<p>Tách render thành các pass riêng: sản phẩm, nền, bóng đổ, phản chiếu, phần phát sáng. Lý do không phải kỹ thuật mà là thực tế: khi khách nói nền tối hơn chút, bạn chỉnh trong ba phút thay vì render lại bốn tiếng.</p>

<figure>
  <img src="assets/mercedes-g63-khung-gam-va-doi-ky-thuat.webp" alt="Khung gầm Mercedes G63 và đội kỹ thuật đang lắp ráp trong cảnh TVC 3D dựng bằng Blender" loading="lazy" width="1800" height="1013">
  <figcaption><strong>Cảnh nhiều thành phần trong dự án Mercedes G63.</strong> Một cảnh có người, khung gầm, khói và sàn phản chiếu như thế này gần như không thể sửa được nếu render thành một file duy nhất. Tách lớp ở đây không phải để đẹp hơn mà để còn sửa được.</figcaption>
</figure>

<p>Đây là khâu tách người làm nghề với người làm bài tập rõ nhất. Người mới render ra một file duy nhất rồi cầu trời khách duyệt. Phần cài đặt render, kiểm soát nhiễu và chia pass là nội dung chính của <a href="blog-khoa-hoc-render.html">khoá học render</a>, và cũng là chỗ tiết kiệm được nhiều giờ máy nhất.</p>

<h3>Tách tới mức nào là đủ</h3>

<p>Nguyên tắc gọn: tách theo thứ khách hay yêu cầu sửa. Nền, bóng đổ, cường độ phát sáng và màu sản phẩm là bốn thứ bị sửa nhiều nhất, nên để riêng bốn thứ đó là đã đủ cho phần lớn shot. Tách quá vụn thì khâu ghép lại thành gánh nặng mới.</p>

<h2>Bước 7: Hậu kỳ nhẹ tay</h2>

<p>Ghép pass, cân bằng tổng thể, thêm chút bloom nếu cảnh cần, xuất đúng không gian màu nơi sẽ đăng. Nếu ở bước này phải kéo mạnh tay, nên quay lại bước bốn. Luôn nhanh hơn, vì sửa gốc một lần rẻ hơn che bằng hậu kỳ ở mọi bản sau.</p>

<h2>Bước 8 và 9: Gửi duyệt và sống sót qua vòng sửa</h2>

<p>Sẽ có sửa. Luôn luôn. Điều kiểm soát được là chi phí mỗi vòng sửa, và nó được quyết định từ bước sáu: file tách lớp gọn gàng thì một vòng sửa là buổi chiều, file gộp một cục thì là hai ngày.</p>

<p>Một thói quen nhỏ giúp rất nhiều: mỗi lần gửi duyệt, đánh số phiên bản và ghi lại đúng một dòng đã đổi những gì. Khi khách bảo quay lại bản hôm trước, bạn có bản hôm trước thật, không phải dựng lại từ ký ức.</p>

<h3>Danh sách kiểm tra trước khi gửi khách</h3>

<ul>
<li>Khung hình đúng tỉ lệ đã chốt ở bước một, kể cả bản cắt cho từng nền tảng.</li>
<li>Chỗ chừa cho chữ còn trống, không bị chi tiết sản phẩm lấn vào.</li>
<li>Màu thương hiệu kiểm tra lại trên ảnh cuối, không chỉ trong cửa sổ render.</li>
<li>Không còn vết nhiễu ở vùng tối và vùng phản chiếu.</li>
<li>Logo và chữ trên bao bì đọc được ở kích thước thật khi đăng.</li>
<li>File xuất đúng không gian màu và đúng định dạng khách yêu cầu.</li>
<li>Tên file có số phiên bản và ngày, kèm một dòng ghi đã đổi gì.</li>
</ul>

<h2>Những chỗ quy trình này hay vỡ</h2>

<p>Nói cho công bằng, chuỗi chín bước không miễn nhiễm rủi ro. Có ba chỗ hay vỡ.</p>

<p>Thứ nhất, khách không duyệt ở bước ba. Nhiều khách thấy ảnh xám thì chưa hình dung được nên bảo cứ làm tiếp. Cách giảm thiệt hại là ghi rõ trong email rằng bố cục coi như đã chốt, và mọi thay đổi góc máy sau bước năm sẽ tính thành vòng sửa.</p>

<p>Thứ hai, brief đổi giữa đường vì phía khách đổi người phụ trách. Không ai chống được việc này, chỉ có thể giảm đau bằng cách giữ file tách lớp và giữ khối thô đủ sạch để dựng lại nhanh.</p>

<p>Thứ ba, shot đơn giản tới mức quy trình thành nặng. Một ảnh sản phẩm nền trắng cho sàn thương mại điện tử không cần chín bước. Dùng đúng mức phức tạp của việc là một phần của tay nghề, và các dạng shot khác nhau có thể xem ở <a href="du-an-san-pham.html">các dự án render sản phẩm</a> để ước lượng mức đầu tư hợp lý.</p>

<h2>Dựng TVC 3D: bước đi tiếp cho người đang học</h2>

<p>Không bước nào ở trên đòi hỏi kỹ thuật cao siêu. Chúng đòi hỏi biết trước điều gì sắp xảy ra, thứ mà học một mình thì phải trả giá bằng vài dự án hỏng mới rút ra được. Nếu bạn đang tự học và muốn rút ngắn đoạn đó, hai hệ trong <a href="khoa-hoc.html">khoá học 3D Blender</a> được dựng theo đúng thứ tự chín bước này, chỉ khác là có người chữa bài ở mỗi mốc.</p>

<h2>Hỏi đáp nhanh</h2>

<p class="faq-q">Dựng TVC 3D một shot sản phẩm mất bao lâu?</p>
<p>Ước lượng cho một shot độ phức tạp trung bình là bốn tới bảy ngày làm việc nếu khách phản hồi trong ngày, và dài hơn đáng kể khi vòng duyệt chậm. Phần chiếm thời gian thật thường không phải render mà là chờ duyệt bố cục và vật liệu.</p>

<p class="faq-q">Vì sao phải chốt góc máy trước khi model chi tiết?</p>
<p>Vì chi tiết ở mặt không lên hình là chi tiết bỏ đi. Chốt camera từ giai đoạn khối xám cho biết chính xác cần làm kỹ chỗ nào, và ngăn tình huống dựng xong mới nghe khách nói muốn nhìn từ hướng khác.</p>

<p class="faq-q">Có nhất thiết phải render theo lớp không?</p>
<p>Với bài tập cá nhân thì không. Với dự án có khách duyệt thì gần như bắt buộc, vì phần lớn yêu cầu sửa chỉ liên quan tới một lớp. Tách lớp biến một vòng sửa từ việc render lại cả cảnh thành việc chỉnh trong vài phút.</p>

<p class="faq-q">Người mới nên bắt đầu học khâu nào trong chuỗi này?</p>
<p>Khối thô và góc máy. Hai khâu đó quyết định phần lớn chất lượng cuối cùng, lại ít phụ thuộc cấu hình máy và ít phụ thuộc phần mềm nhất, nên học sớm là có lãi lâu nhất. Cách nhanh nhất để thấy chuỗi này chạy thật là xem một đoàn phim bóc từng khâu ra, mình viết cách đọc kho hậu trường đó trong bài <a href="blog-kho-hau-truong-overgrown-blender-studio.html">học Blender qua nhật ký sản xuất phim OVERGROWN</a>.</p>

<p class="faq-q">Studio tính báo giá dựng 3D sản phẩm theo shot hay theo ngày?</p>
<p>Cách phổ biến ở Việt Nam là tính theo shot với số vòng sửa ghi rõ trong hợp đồng, vì khách dễ hình dung hơn. Dù tính kiểu nào, phần cần chốt bằng văn bản là số vòng sửa được bao gồm và mốc nào coi là đã duyệt. Cách so giữa freelancer, studio và agency nằm trong bài <a href="blog-studio-3d-chon-the-nao.html">studio 3D là gì và chọn thế nào</a>, còn phần đầu vào và báo giá thì ở bài <a href="blog-dich-vu-render-3d-san-pham.html">dịch vụ render 3D sản phẩm</a>. Với một chương trình thay vì một món hàng, các mốc duyệt tương ứng nằm ở bài <a href="blog-phoi-canh-su-kien-3d.html">phối cảnh sự kiện 3D cần gì</a>.</p>

<hr class="hr">

<p>Nếu bạn muốn tự chạy thử chuỗi này trên một shot của mình, tải <a href="cam-nang.html">cẩm nang Blender</a> để có sẵn checklist lighting và bảng cài đặt render, rồi làm lại đúng một sản phẩm theo chín bước trên. Gửi bản xám ở bước ba cho một người biết nghề xem trước khi đi tiếp, đó là một bước nhỏ nhưng tiết kiệm nhiều nhất.</p>
""",
    },
    {
        "slug": "kho-hau-truong-overgrown-blender-studio",
        "title": "Học Blender qua nhật ký sản xuất phim OVERGROWN",
        "desc": "Học Blender qua nhật ký sản xuất của phim OVERGROWN: nên xem khâu nào trước, cách bóc một shot ra để học, và bảng đối chiếu với tutorial thường.",
        "tag": "Tài nguyên",
        "date": "2026-09-07",
        "date_vn": "07/09/2026",
        "updated": "2026-11-05",
        "updated_vn": "05/11/2026",
        "read": "10 phút đọc",
        "thumb": "assets/blog-thumb-kho-hau-truong-overgrown-blender-studio.webp",
        "sources": [
            ("Blender Studio Opens OVERGROWN's Free Behind-the-Scenes Archive (80 Level)",
             "https://80.lv/articles/blender-studio-opens-overgrown-s-free-behind-the-scenes-archive"),
            ("Blender Studio, trang dự án chính thức", "https://studio.blender.org/"),
        ],
        "faq": [
            ("Kho hậu trường OVERGROWN còn miễn phí không?",
             "Đợt mở của Blender Studio có giới hạn thời gian nên trạng thái có thể đã thay đổi. Kiểm tra trực tiếp trên trang dự án ở studio.blender.org trước khi sắp lịch xem. Cách học mô tả trong bài vẫn áp dụng được cho các nhật ký sản xuất khác."),
            ("Chưa giỏi tiếng Anh thì xem được không?",
             "Được, nhưng chậm hơn. Phần lớn giá trị nằm ở hình ảnh quá trình và thứ tự công việc, không nằm ở lời nói. Bật phụ đề, xem chậm, và tập trung vào cái họ làm trên màn hình hơn là nghe hết từng câu."),
            ("Học Blender qua nhật ký sản xuất có thay được một khoá học không?",
             "Không thay được phần chữa bài. Nhật ký cho bạn cách nghĩ của người có nghề, nhưng không ai nhìn file của bạn và chỉ ra lỗi. Nếu bạn tự đánh giá được bài của mình thì nó đủ, còn nếu chưa thì vẫn cần người sửa."),
            ("Nên xem trước phần nào nếu chỉ có một buổi tối?",
             "Xem phần ánh sáng. Đây là khâu tạo khác biệt lớn nhất trên ảnh cuối và cũng là khâu bạn áp dụng lại được ngay trong cảnh đang làm dở, không cần đổi cách dựng hình."),
            ("Xem xong thì nên làm bài gì để không quên?",
             "Chép lại đúng một shot trong vòng ba ngày kể từ lúc xem. Để lâu hơn thì phần quyết định sẽ mờ đi và bạn chỉ còn nhớ thao tác, tức là phần ít giá trị nhất."),
        ],
        "body": """
<p class="lead">Học Blender qua nhật ký sản xuất nghĩa là xem lại ghi chép của một ê-kíp làm phim thật thay vì xem tutorial. Blender Studio đã mở kho hậu trường của phim hoạt hình OVERGROWN theo dạng này, gồm nhiều nhật ký trải khắp pipeline. Bài này nói rõ nên xem khâu nào trước, cách bóc một shot ra để học, và khi nào cách học này chưa hợp với bạn.</p>

<p>Trước khi đi tiếp, một lưu ý về thời hạn. Đợt mở miễn phí của Blender Studio có giới hạn thời gian, nên trạng thái truy cập lúc bạn đọc bài này có thể đã khác. Vào thẳng trang dự án trên studio.blender.org để kiểm tra. Phần phương pháp bên dưới vẫn dùng được cho bất kỳ nhật ký sản xuất nào khác.</p>

<h2>Nhật ký sản xuất là gì</h2>

<p>Nhật ký sản xuất là ghi chép trong lúc làm, không phải bài dạy viết sau khi xong. Người viết chưa biết kết quả cuối sẽ ra sao, nên họ ghi cả phương án bị loại, chỗ phải làm lại, và lý do cắt gọt vì hết thời gian.</p>

<p>Đó là khác biệt lớn nhất so với video hướng dẫn. Tutorial được dựng ngược: người dạy đã biết đích, rồi quay lại đi từng bước cho mượt. Bạn xem xong thấy mọi quyết định đều hiển nhiên, và dễ tưởng nghề này là chuỗi bước đúng nối nhau.</p>

<blockquote><p>Xem tutorial dạy bạn làm được một thứ. Đọc nhật ký sản xuất dạy bạn cách nghĩ khi chưa biết phải làm gì.</p></blockquote>

<h2>Trong kho OVERGROWN có gì</h2>

<p>Theo bài giới thiệu của 80 Level, bộ tài liệu gồm sáu nhật ký sản xuất trải khắp pipeline: rigging nhân vật và xử lý lông, casting lồng tiếng, dựng bối cảnh, shading, animation từng shot, phát triển hình ảnh, hiệu ứng nước và giọt nước, ánh sáng, nhạc và compositing cuối. Kèm theo là một masterclass của Simon Thommes về kỹ thuật đổ bóng theo hướng painterly.</p>

<p>Khối lượng đó đủ để bạn xem hai ngày liền rồi không nhớ gì. Nên trước khi mở, hãy chọn trước một khâu. Bảng dưới là cách đối chiếu nhanh giữa khâu bạn đang yếu và phần nên xem.</p>

<div class="table-wrap">
<table>
<thead><tr><th>Bạn đang kẹt ở</th><th>Phần nên xem trước</th><th>Thứ nên rút ra</th></tr></thead>
<tbody>
<tr><td>Hình ra nhưng nhìn phẳng, thiếu không khí</td><td>Ánh sáng và compositing</td><td>Thứ tự dựng đèn, chỗ nào họ cố tình để tối</td></tr>
<tr><td>Vật liệu nhìn như nhựa dù chỉnh nhiều</td><td>Shading và masterclass painterly</td><td>Cách họ quyết định dừng chỉnh thông số</td></tr>
<tr><td>Dựng xong một cảnh là loạn file</td><td>Dựng bối cảnh và animation từng shot</td><td>Cách chia shot, đặt tên, quản lý phiên bản</td></tr>
<tr><td>Làm một mình, không biết thứ tự việc</td><td>Phát triển hình ảnh</td><td>Khâu nào phải chốt trước khi sang khâu sau</td></tr>
</tbody>
</table>
</div>

<p>Nếu bạn chưa biết mình đang kẹt ở đâu để chọn dòng nào trong bảng, bài <a href="blog-lo-trinh-tu-hoc-blender.html">lộ trình tự học Blender</a> giúp định vị theo từng mốc kỹ năng. Người mới hoàn toàn nên đi qua <a href="blog-hoc-do-hoa-3d-tu-con-so-0.html">học đồ hoạ 3D từ con số 0</a> trước đã, vì xem nhật ký sản xuất khi chưa dựng nổi một khối cơ bản thì chỉ thấy hay mà không rút ra được gì.</p>

<h2>Nhật ký sản xuất, tutorial và học kèm khác nhau thế nào</h2>

<p>Ba cách học này không thay thế nhau. Chúng giải quyết ba vấn đề khác nhau, và dùng sai thứ tự là lý do phổ biến khiến người tự học chững lại.</p>

<div class="table-wrap">
<table>
<thead><tr><th></th><th>Tutorial</th><th>Nhật ký sản xuất</th><th>Học kèm</th></tr></thead>
<tbody>
<tr><td>Dạy được gì</td><td>Thao tác cụ thể, nút nào ở đâu</td><td>Cách ra quyết định và tổ chức công việc</td><td>Sửa đúng lỗi của riêng bạn</td></tr>
<tr><td>Hợp với giai đoạn</td><td>Tháng đầu, khi chưa thuộc giao diện</td><td>Sau khi đã tự dựng xong vài cảnh</td><td>Khi đã có bài để đem ra sửa</td></tr>
<tr><td>Điểm yếu</td><td>Làm theo được nhưng không chuyển sang bài khác được</td><td>Không ai chỉ ra bạn đang sai chỗ nào</td><td>Tốn tiền, và phụ thuộc vào người dạy</td></tr>
<tr><td>Chi phí</td><td>Phần lớn miễn phí</td><td>Miễn phí hoặc theo đợt mở</td><td>Trả phí, ước lượng theo buổi hoặc theo khoá</td></tr>
</tbody>
</table>
</div>

<p>Nói thẳng mặt bất lợi của nhật ký sản xuất: nó không có vòng phản hồi. Bạn xem xong, làm theo, và không ai nói cho bạn biết bản của bạn sai ở đâu. Đó đúng là chỗ nó thua hẳn hình thức có người chữa bài, và bài <a href="blog-tu-hoc-blender-hay-hoc-kem.html">tự học Blender hay học kèm</a> so sánh kỹ hơn hai hướng này theo chi phí và tốc độ.</p>

<h2>Bốn bước khai thác một nhật ký sản xuất</h2>

<h3>Bước 1: chọn một khâu, đừng xem hết</h3>
<p>Cám dỗ lớn nhất là mở tất cả rồi lướt. Chọn đúng khâu bạn đang yếu theo bảng ở trên, xem hết khâu đó rồi mới tính tiếp. Một khâu làm tới nơi hơn sáu khâu xem lướt.</p>

<h3>Bước 2: dừng lại ở mỗi quyết định, tự trả lời trước</h3>
<p>Khi họ nêu vấn đề, bấm dừng. Tự hỏi mình sẽ xử lý thế nào, viết ra một câu. Rồi mới xem tiếp. Chênh lệch giữa câu trả lời của bạn và của họ chính là bài học, phần bạn xem trôi tuột không phải.</p>

<h3>Bước 3: chép lại một shot, không phải cả phim</h3>
<p>Lấy một shot bạn thích, dựng lại bằng tài sản của riêng bạn. Không cần giống. Cần hiểu vì sao ánh sáng đặt ở đó và vì sao camera dừng lại chỗ đó. Nếu bạn muốn một quy trình có sẵn để bám theo khi chép shot, phần <a href="blog-quy-trinh-mot-shot-tvc.html">quy trình dựng một shot TVC 3D</a> chia đúng chuỗi việc từ chốt góc máy tới xuất file.</p>

<h3>Bước 4: ghi lại ba quyết định, không ghi thao tác</h3>
<p>Sau mỗi buổi xem, viết ba dòng: họ đứng trước lựa chọn gì, họ chọn gì, và vì sao. Thao tác bạn sẽ quên trong một tuần. Ba dòng đó thì không, vì lần sau gặp tình huống tương tự bạn sẽ nhớ ra.</p>

<figure>
  <img src="assets/mercedes-g63-khung-gam-va-doi-ky-thuat.webp" alt="Khung gầm xe Mercedes G63 dựng 3D bằng Blender, ba nhân vật mặc đồ bảo hộ quỳ quanh khung xe trần trên mặt đường, tông nâu xám" loading="lazy" width="1800" height="1013">
  <figcaption><strong>Một cảnh bị bóc tới khung.</strong> Nhật ký sản xuất cho bạn thấy cảnh ở đúng trạng thái này, trước khi vật liệu và ánh sáng che hết các quyết định bên dưới. Đó là trạng thái đáng học nhất, và cũng là trạng thái tutorial gần như không bao giờ quay.</figcaption>
</figure>

<h2>Ba trường hợp chưa nên bắt đầu từ nhật ký sản xuất</h2>

<ul>
<li><strong style="color:#fff;">Bạn chưa dựng xong cảnh nào của riêng mình.</strong> Chưa có trải nghiệm bị kẹt thì xem người khác gỡ kẹt không đọng lại gì. Làm một cảnh nhỏ tới cuối trước đã.</li>
<li><strong style="color:#fff;">Bạn đang cần ra bài nộp trong hai tuần.</strong> Nhật ký sản xuất là khoản đầu tư dài. Sát hạn thì một quy trình rõ ràng và một người chữa bài có ích hơn.</li>
<li><strong style="color:#fff;">Bạn đang yếu phần thao tác cơ bản.</strong> Nếu còn loay hoay với modifier và UV, tutorial đúng trọng tâm vẫn hiệu quả hơn. Quay lại nhật ký sau khoảng vài tháng.</li>
</ul>

<p>Về thời gian, ước lượng theo kinh nghiệm dạy của chúng tôi là sau khoảng ba tới bốn tháng làm bài đều, tức là khi bạn đã tự đi hết một cảnh từ dựng hình tới xuất ảnh. Bài <a href="blog-hoc-blender-3d-bao-lau.html">học Blender 3D bao lâu</a> nói kỹ hơn các mốc này.</p>

<h2>Phong cách phim và job thương mại là hai bài toán khác nhau</h2>

<p>OVERGROWN đi theo hướng stylized, không phải render sản phẩm thương mại. Nếu bạn đang học để làm TVC hay hình ảnh sản phẩm, đừng bê nguyên bảng màu và cách đổ bóng của phim vào job thương mại. Khách hàng sản phẩm thường cần vật liệu đọc đúng chất và logo đọc được ở mọi tỉ lệ, hai ràng buộc mà phim hoạt hình không có.</p>

<p>Cái đáng lấy là <strong style="color:#fff;">cách tổ chức công việc</strong>: chia shot ra sao, quản lý phiên bản thế nào, ai quyết cái gì ở khâu nào. Phần đó dùng được cho mọi thể loại, và là phần khó tự nghĩ ra nhất khi làm một mình.</p>

<p>Riêng phần ánh sáng thì nên xem song song với một checklist của chính bạn, vì đây là khâu dễ bắt chước sai nhất. Bài <a href="blog-5-loi-lighting.html">học lighting trong Blender</a> liệt kê năm lỗi khiến render trông rẻ tiền, dùng nó làm thước đo khi đối chiếu với cách ê-kíp họ dựng đèn.</p>

<h2>Danh sách kiểm tra sau khi xem xong một khâu</h2>

<p>Xem xong mà không làm gì thì coi như chưa xem. Năm mục dưới là mức tối thiểu để buổi xem đó biến thành kỹ năng.</p>

<ul>
<li>Viết được ba dòng quyết định theo bước 4, không phải ba dòng thao tác.</li>
<li>Chép lại một shot bằng tài sản của mình, dù xấu hơn bản gốc.</li>
<li>Nêu được một thứ trong cách họ làm mà bạn cố ý không áp dụng, kèm lý do.</li>
<li>Đổi được một thói quen cũ trong file của mình, ví dụ cách đặt tên collection.</li>
<li>Lên lịch xem khâu tiếp theo, hoặc quyết định dừng và quay lại luyện tay.</li>
</ul>

<h2>Học Blender qua nhật ký sản xuất hợp với giai đoạn nào</h2>

<p>Gọn lại: dùng tutorial để qua tháng đầu, dùng nhật ký sản xuất để hiểu cách nghĩ sau khi đã tự dựng được vài cảnh, và dùng người chữa bài khi cần biết chính xác mình sai ở đâu. Học Blender qua nhật ký sản xuất mạnh ở phần giữa, chỗ phần lớn người tự học hay chững lại vì không biết mình đang làm sai cái gì.</p>

<p>Nếu bạn muốn tự thử trước, tải <a href="cam-nang.html">cẩm nang Blender</a> rồi đối chiếu checklist trong đó với cách ê-kíp OVERGROWN xử lý khâu ánh sáng. Còn nếu bạn thấy mình xem nhiều nhưng bài làm ra không khá lên, đó là dấu hiệu thiếu vòng phản hồi chứ không phải thiếu tài liệu, và hai hệ ở trang <a href="khoa-hoc.html">khoá học 3D Blender</a> đi theo đúng thứ tự kỹ năng nói trong bài.</p>

<h2>Hỏi đáp về học Blender qua nhật ký sản xuất</h2>

<p class="faq-q">Kho hậu trường OVERGROWN còn miễn phí không?</p>
<p>Đợt mở của Blender Studio có giới hạn thời gian nên trạng thái có thể đã thay đổi. Kiểm tra trực tiếp trên trang dự án ở studio.blender.org trước khi sắp lịch xem. Cách học mô tả trong bài vẫn áp dụng được cho các nhật ký sản xuất khác.</p>

<p class="faq-q">Chưa giỏi tiếng Anh thì xem được không?</p>
<p>Được, nhưng chậm hơn. Phần lớn giá trị nằm ở hình ảnh quá trình và thứ tự công việc, không nằm ở lời nói. Bật phụ đề, xem chậm, và tập trung vào cái họ làm trên màn hình hơn là nghe hết từng câu.</p>

<p class="faq-q">Học Blender qua nhật ký sản xuất có thay được một khoá học không?</p>
<p>Không thay được phần chữa bài. Nhật ký cho bạn cách nghĩ của người có nghề, nhưng không ai nhìn file của bạn và chỉ ra lỗi. Nếu bạn tự đánh giá được bài của mình thì nó đủ, còn nếu chưa thì vẫn cần người sửa.</p>

<p class="faq-q">Nên xem trước phần nào nếu chỉ có một buổi tối?</p>
<p>Xem phần ánh sáng. Đây là khâu tạo khác biệt lớn nhất trên ảnh cuối và cũng là khâu bạn áp dụng lại được ngay trong cảnh đang làm dở, không cần đổi cách dựng hình.</p>

<p class="faq-q">Xem xong thì nên làm bài gì để không quên?</p>
<p>Chép lại đúng một shot trong vòng ba ngày kể từ lúc xem. Để lâu hơn thì phần quyết định sẽ mờ đi và bạn chỉ còn nhớ thao tác, tức là phần ít giá trị nhất.</p>

<hr class="hr">

<p>Bước tiếp theo gọn nhất: chọn một khâu theo bảng đối chiếu ở đầu bài, xem hết khâu đó, rồi chép lại một shot trong ba ngày. Nếu muốn có người xem bản chép đó và nói thẳng nó thiếu gì, xem trước hai hệ đào tạo ở trang <a href="khoa-hoc.html">khoá học Blender 3D</a>.</p>
""",
    },
    {
        "slug": "add-on-hard-surface-blender",
        "title": "Add-on hard-surface Blender: nên cài những gì",
        "desc": "Add-on hard-surface Blender nào thật sự cần khi dựng sản phẩm thương mại, cái nào cài sớm thì hại topology. Bảng chọn theo giai đoạn và checklist mua.",
        "tag": "Công cụ",
        "date": "2026-09-07",
        "date_vn": "07/09/2026",
        "read": "12 phút đọc",
        "updated": "2026-11-12",
        "updated_vn": "12/11/2026",
        "thumb": "assets/blog-thumb-add-on-hard-surface-blender.webp",
        "sources": [
            ("Tools and Tips for Hard-Surface Modeling in Blender (80 Level, Michał Kalisz, CD Projekt Red)",
             "https://80.lv/articles/tools-and-tips-for-hard-surface-modeling-in-blender-2-8"),
            ("Ahmed Yahya Shared a Breakdown of Hard-Surface Modeling Process (80 Level)",
             "https://80.lv/articles/artist-shared-how-to-make-hard-surface-modeling-more-artistic-easy"),
        ],
        "faq": [
            ('Người mới nên cài add-on hard-surface Blender từ lúc nào?',
             'Sau khi bạn đã dựng tay xong ít nhất ba món có cạnh bo và lỗ khoan mà không dùng boolean. Mốc đó quan trọng vì add-on hard-surface chủ yếu rút ngắn thao tác, không dạy bạn nhận ra topology xấu. Cài sớm thì bạn vẫn ra hình nhanh, nhưng tới lúc bevel vỡ hoặc bóng trên bề mặt gợn sóng thì không biết bắt đầu sửa từ đâu.'),
            ('Blender bản thường có đủ để làm hard-surface thương mại không?',
             'Đủ cho phần lớn việc dựng sản phẩm tĩnh. Bevel, boolean, mirror, array và subdivision có sẵn trong Blender đã giải được hầu hết chi tiết của đồ gia dụng, thiết bị và bao bì. Add-on tiết kiệm thao tác chứ không mở ra hình dạng mới, nên thiếu chúng thì chậm hơn chứ không phải không làm được.'),
            ('Chỉ được chọn ba add-on hard-surface thì chọn gì?',
             'Hard Ops, Boxcutter và MESHMachine, theo thứ tự đó, và chỉ sau khi đã qua được mốc dựng tay. Hai cái đầu lo tốc độ cắt khối, cái thứ ba lo chỗ giao nhau giữa các bề mặt sau boolean, đúng chỗ người mới hay bỏ cuộc. Modifier List nên cài kèm vì nhẹ và gần như không có rủi ro.'),
            ('Add-on hard-surface có làm file nặng hoặc khó mở trên máy khác không?',
             'Bản thân add-on không đi theo file. Rủi ro nằm ở chỗ chúng khuyến khích để nguyên một chồng modifier và một loạt vật thể boolean chưa áp dụng, nên file mở trên máy khác dễ chậm hoặc khác đi nếu bên kia thiếu đúng phiên bản. Trước khi gửi file cho người khác, nên áp dụng modifier và gom lại cho gọn.'),
            ('Có nên mua add-on trả phí ngay trong năm đầu học không?',
             'Thường là chưa cần. Trong năm đầu, phần làm hình xấu hiếm khi là thiếu công cụ, mà là tham chiếu sơ sài và bevel đặt sai chất liệu. Số tiền đó dùng cho tham chiếu tốt hoặc một chặng có người chữa file sẽ đổi lại nhiều hơn. Khi đã nhận việc thật và thời gian là chi phí thật thì add-on trả phí mới hoàn vốn nhanh.'),
        ],
        "body": """
<p class="lead">Câu trả lời ngắn cho add-on hard-surface Blender: ba cái đáng cài là Hard Ops, Boxcutter và MESHMachine, và chỉ nên cài sau khi bạn đã dựng tay được vài món có cạnh bo tử tế. Trước mốc đó, add-on làm bạn ra hình nhanh hơn nhưng giấu đi đúng thứ bạn cần học.</p>

<p>Michał Kalisz, Environment và Prop Artist tại CD Projekt Red, từng chia sẻ trên 80 Level danh sách add-on anh dùng cho hard-surface. Danh sách đó tốt, nhưng nó viết cho người làm asset game. Nếu bạn đang học để dựng sản phẩm thương mại, nhu cầu khác đi khá nhiều: ít bake texture hơn, nhiều cạnh bo sạch và phản chiếu đúng hơn.</p>

<p>Bài này đi qua danh sách của anh ấy, kèm đánh giá thẳng về mức độ cần thiết cho công việc dựng sản phẩm và TVC, một bảng chọn theo giai đoạn, và danh sách kiểm tra trước khi bạn bỏ tiền.</p>

<h2>Ba câu hỏi lọc trước khi cài bất kỳ add-on hard-surface nào</h2>

<p>Phần lớn thời gian lãng phí quanh chủ đề này không nằm ở chọn sai add-on, mà ở cài đúng cái nhưng sai lúc. Ba câu hỏi dưới đây lọc được gần hết.</p>

<p><strong style="color:#fff;">Một: bạn đã dựng tay được món nào có cạnh bo và lỗ khoan chưa?</strong> Nếu chưa, chưa phải lúc. Boolean tạo ra topology xấu, và nếu bạn chưa biết topology tốt trông thế nào thì bạn sẽ không thấy nó xấu, cho tới lúc bevel vỡ và không hiểu vì sao.</p>

<p><strong style="color:#fff;">Hai: bạn làm asset game hay làm ảnh sản phẩm?</strong> Hai hướng này cần hai nhóm công cụ khác nhau. Nhóm UV và texel density chỉ đáng cài ở hướng thứ nhất. Hướng thứ hai dùng vật liệu procedural là chính, nên nửa danh sách trở thành thừa.</p>

<p><strong style="color:#fff;">Ba: chỗ nghẽn hiện tại của bạn là thao tác hay là mắt nhìn?</strong> Nếu bạn biết phải làm gì mà làm chậm, add-on giúp thật. Nếu bạn nhìn render của mình thấy chưa ổn mà không chỉ ra được vì sao, không add-on nào chữa được, chỗ đó cần người xem file. Bài <a href="blog-hoc-modeling-3d-tu-dau.html">học modeling 3D từ đâu</a> mô tả đúng chuỗi mốc này và chỉ ra chỗ phần lớn người học đứng lại.</p>

<h2>Nhóm add-on hard-surface đáng cài sớm</h2>

<h3>Hard Ops và Boxcutter</h3>
<p>Hai cái này thường đi cùng nhau. Boxcutter lo phần cắt boolean nhanh, Hard Ops là bộ trợ lý gom các thao tác lặp lại. Với đồ công nghiệp như vỏ máy, thiết bị, chi tiết kim loại, cặp này rút ngắn thời gian rõ rệt.</p>
<p><strong style="color:#fff;">Nhưng:</strong> đừng cài khi chưa dựng được vỏ máy bằng tay. Chúng không dạy bạn vì sao một cạnh bo trông đắt tiền còn cạnh khác trông như nhựa rẻ. Chúng chỉ giúp bạn tới chỗ đó nhanh hơn, kể cả khi hướng đi đang sai.</p>

<h3>MESHMachine</h3>
<p>Chuyên xử lý phần khó nhất của hard-surface: chỗ giao nhau giữa các bề mặt sau khi boolean. Đây là add-on tôi cho là đáng tiền nhất trong danh sách, vì nó giải quyết đúng chỗ mà người mới hay bỏ cuộc. Khi ba mặt gặp nhau ở một góc và bevel bắt đầu chồng lên nhau, sửa tay mất rất nhiều thời gian.</p>

<h3>Modifier List</h3>
<p>Nhỏ nhưng dùng hàng ngày. Chồng modifier mặc định của Blender khó đọc khi dài; cái này làm nó gọn lại. Rẻ, không rủi ro, và không che giấu kiến thức nào cả.</p>

<h2>Nhóm add-on tuỳ việc</h2>

<h3>Texel Density Checker và UVPackMaster</h3>
<p>Cả hai đều xoay quanh UV. Nếu bạn làm asset game hoặc cần bake texture, chúng cần thiết. Nếu bạn render sản phẩm tĩnh với vật liệu procedural, và phần lớn job TVC sản phẩm rơi vào đây, thì bạn hiếm khi động tới.</p>

<h3>GroupPro, Array Tools, QBlocker, Rebevel</h3>
<p>Đều là tiện ích tiết kiệm thao tác. Hữu ích khi bạn đã làm nhanh và muốn nhanh hơn. Không nên là thứ bạn cài trong sáu tháng đầu, vì mỗi add-on thêm vào là một bộ phím tắt phải nhớ, và trí nhớ của bạn lúc đó nên dành cho thứ khác.</p>

<h2>Bảng chọn add-on hard-surface theo giai đoạn</h2>

<p>Bảng dưới đây không xếp hạng add-on theo chất lượng. Nó xếp theo thời điểm cài vào thì có lợi, vì đó mới là chỗ hay sai.</p>

<div class="table-wrap">
<table>
<thead><tr><th>Giai đoạn</th><th>Dấu hiệu nhận biết</th><th>Nên cài</th><th>Chưa nên cài</th><th>Việc quan trọng hơn add-on</th></tr></thead>
<tbody>
<tr><td>Ba tháng đầu</td><td>Còn phải tra phím tắt khi bo cạnh</td><td>Không cài gì, hoặc chỉ Modifier List</td><td>Mọi thứ liên quan boolean</td><td>Dựng tay ba món có lỗ khoan và cạnh bo</td></tr>
<tr><td>Đã dựng tay được vài món</td><td>Hình đúng khối nhưng làm rất chậm</td><td>Hard Ops, Boxcutter</td><td>Nhóm UV</td><td>Tập blockout trước khi vào chi tiết</td></tr>
<tr><td>Bắt đầu nhận bài khó</td><td>Bevel vỡ ở chỗ ba mặt gặp nhau</td><td>MESHMachine</td><td>Nhóm tiện ích tăng tốc</td><td>Học đọc chất liệu từ ảnh tham chiếu</td></tr>
<tr><td>Làm asset có bake texture</td><td>Cần trải UV đều và xếp khít</td><td>Texel Density Checker, UVPackMaster</td><td>Không có</td><td>Quy ước đặt tên và tổ chức file</td></tr>
<tr><td>Làm nghề, tính theo giờ</td><td>Lặp lại một dạng chi tiết nhiều lần</td><td>GroupPro, Array Tools, Rebevel</td><td>Không có</td><td>Thư viện chi tiết dùng lại của riêng bạn</td></tr>
</tbody>
</table>
</div>

<p>Nếu bạn đang ở hai hàng đầu, kết luận thực tế là chưa nên mua gì. Thứ tự bài tập để qua được mốc đó nằm trong bài <a href="blog-khoa-hoc-modeling-3d.html">khoá học modeling 3D</a>, dùng được cả khi bạn tự học.</p>

<figure>
  <img src="assets/jhm-chi-tiet-lo-bat.webp" alt="Cận cảnh chi tiết lỗ bắt vít trên giá treo kim loại JHM dựng bằng Blender, thấy rõ cạnh bo và nếp gấp tôn trên nền tối" loading="lazy" width="1800" height="1012">
  <figcaption><strong>Chi tiết lỗ bắt vít trong dự án JHM của LXAM Studio.</strong> Dạng chi tiết này là bài kiểm tra thẳng thắn cho mọi add-on hard-surface: chỉ cần bevel sai tỉ lệ hoặc topology quanh lỗ khoan lộn xộn là phản chiếu trên mặt phẳng gợn ngay, nhìn ảnh nhỏ cũng thấy.</figcaption>
</figure>

<h2>Phần quan trọng hơn cả danh sách add-on</h2>

<p>Kalisz nhấn mạnh nghiên cứu tham chiếu kỹ trước khi dựng, và làm blockout trước khi vào chi tiết. Về topology: giữ số vòng loop ở mức vừa đủ để kiểm soát, ưu tiên quad nhưng chấp nhận tam giác trên bề mặt phẳng, và bevel theo đúng chất liệu, vì kim loại gia công có cạnh khác với nhựa đúc khuôn.</p>

<p>Dòng cuối cùng đó là dòng đáng tiền nhất trong cả bài gốc. Một cạnh bo rộng ba milimet trên vỏ nhựa là bình thường, nhưng đặt lên tấm thép dập thì món đồ lập tức trông như đồ chơi. Không add-on nào biết bạn đang dựng vật liệu gì, chỉ ảnh tham chiếu mới nói được điều đó.</p>

<p>Không add-on nào thay được mấy điều trên. Một người nắm chắc blockout và bevel, dùng Blender trần, vẫn ra sản phẩm tốt hơn người cài đủ mười add-on mà bỏ qua tham chiếu. Nếu bạn đang nhắm hẳn vào mảng hàng tiêu dùng và thiết bị, bài <a href="blog-khoa-hoc-dung-hinh-san-pham.html">khoá học dựng hình sản phẩm</a> nói rõ bốn kỹ năng một lớp dạng này phải dạy và chỗ các lớp hay cắt bớt.</p>

<h2>Góc nhìn ngược: đừng để kỹ thuật lấn hết</h2>

<p>Ahmed Yahya, một 3D Environment và Prop Artist khác, đưa ra lập luận đáng cân nhắc: tập trung quá mức vào kỹ thuật làm gián đoạn quá trình sáng tạo, và định hướng nghệ thuật nên dẫn dắt kỹ thuật chứ không phải ngược lại. Quy trình của anh đi qua Plasticity để dựng, Blender để dọn dẹp, ZBrush để lên high-poly.</p>

<p>Tôi đồng ý với nguyên tắc, nhưng có một điều kiện: nó chỉ đúng khi bạn đã đủ kỹ thuật để nó không cản đường. Người mới nghe câu nghệ thuật quan trọng hơn kỹ thuật rất dễ dùng nó làm cớ để không học topology, rồi mắc kẹt ở đúng chỗ topology.</p>

<blockquote><p>Kỹ thuật đủ tốt là kỹ thuật bạn không phải nghĩ tới. Trước khi tới được đó, bỏ qua kỹ thuật không phải là tự do, mà là trần thấp.</p></blockquote>

<h2>Danh sách kiểm tra trước khi bỏ tiền mua add-on</h2>

<p>Chạy qua danh sách này trước mỗi lần định mua. Thiếu quá hai dòng thì nên hoãn lại một tháng và quay lại sau.</p>

<ul>
<li>Bạn chỉ ra được đúng thao tác mình đang mất thời gian, bằng câu cụ thể chứ không phải cảm giác làm chậm.</li>
<li>Bạn đã thử làm thao tác đó bằng công cụ có sẵn của Blender ít nhất ba lần.</li>
<li>Add-on còn được cập nhật cho phiên bản Blender bạn đang dùng trong vòng một năm gần đây.</li>
<li>Có bản dùng thử hoặc có video dài ai đó làm việc thật với nó, không chỉ đoạn quảng cáo ba mươi giây.</li>
<li>Bạn biết trước nó ảnh hưởng gì tới topology, và biết cách dọn sau khi dùng.</li>
<li>File bạn tạo ra vẫn mở được bình thường trên máy không cài add-on đó.</li>
<li>Bạn không mua nó để tránh phải học một thứ cơ bản mà mình đang né.</li>
</ul>

<p>Dòng cuối là dòng hay bị vi phạm nhất. Mua một add-on để khỏi phải hiểu bevel cũng giống mua thêm giá sách để khỏi phải đọc. Dạng bằng chứng về việc học thật trông như trang <a href="hoc-vien.html">bài tập học viên</a> của chúng tôi, có cả bài tốt lẫn bài còn yếu kèm nhận xét.</p>

<h2>Nếu chỉ được cài ba thứ</h2>

<p>Với người học hard-surface để làm sản phẩm thương mại, tôi chọn: <strong style="color:#fff;">Hard Ops, Boxcutter, MESHMachine</strong>, và chỉ sau khi đã dựng tay được vài món tử tế. Số tiền còn lại để dành mua tham chiếu tốt hoặc một chặng có người sửa bài, giá trị cao hơn.</p>

<p>Một lưu ý về máy móc: nhóm add-on boolean làm chồng modifier dài ra, và cảnh nặng lên nhanh hơn bạn nghĩ khi chưa áp dụng modifier. Mức cấu hình đủ cho từng giai đoạn nằm trong bài <a href="blog-cau-hinh-may-hoc-blender.html">cấu hình máy học Blender</a>, đọc trước khi đổ tiền vào phần mềm thay vì phần cứng.</p>

<p>Muốn biết hard-surface nằm ở đâu trong lộ trình học, xem <a href="blog-lo-trinh-tu-hoc-blender.html">lộ trình tự học Blender</a>. Nó là bước thứ năm, và có lý do nó không đứng sớm hơn.</p>

<h2>Hỏi đáp nhanh</h2>

<p class="faq-q">Người mới nên cài add-on hard-surface Blender từ lúc nào?</p>
<p>Sau khi bạn đã dựng tay xong ít nhất ba món có cạnh bo và lỗ khoan mà không dùng boolean. Mốc đó quan trọng vì add-on hard-surface chủ yếu rút ngắn thao tác, không dạy bạn nhận ra topology xấu. Cài sớm thì bạn vẫn ra hình nhanh, nhưng tới lúc bevel vỡ hoặc bóng trên bề mặt gợn sóng thì không biết bắt đầu sửa từ đâu.</p>

<p class="faq-q">Blender bản thường có đủ để làm hard-surface thương mại không?</p>
<p>Đủ cho phần lớn việc dựng sản phẩm tĩnh. Bevel, boolean, mirror, array và subdivision có sẵn trong Blender đã giải được hầu hết chi tiết của đồ gia dụng, thiết bị và bao bì. Add-on tiết kiệm thao tác chứ không mở ra hình dạng mới, nên thiếu chúng thì chậm hơn chứ không phải không làm được.</p>

<p class="faq-q">Chỉ được chọn ba add-on hard-surface thì chọn gì?</p>
<p>Hard Ops, Boxcutter và MESHMachine, theo thứ tự đó, và chỉ sau khi đã qua được mốc dựng tay. Hai cái đầu lo tốc độ cắt khối, cái thứ ba lo chỗ giao nhau giữa các bề mặt sau boolean, đúng chỗ người mới hay bỏ cuộc. Modifier List nên cài kèm vì nhẹ và gần như không có rủi ro.</p>

<p class="faq-q">Add-on hard-surface có làm file nặng hoặc khó mở trên máy khác không?</p>
<p>Bản thân add-on không đi theo file. Rủi ro nằm ở chỗ chúng khuyến khích để nguyên một chồng modifier và một loạt vật thể boolean chưa áp dụng, nên file mở trên máy khác dễ chậm hoặc khác đi nếu bên kia thiếu đúng phiên bản. Trước khi gửi file cho người khác, nên áp dụng modifier và gom lại cho gọn.</p>

<p class="faq-q">Có nên mua add-on trả phí ngay trong năm đầu học không?</p>
<p>Thường là chưa cần. Trong năm đầu, phần làm hình xấu hiếm khi là thiếu công cụ, mà là tham chiếu sơ sài và bevel đặt sai chất liệu. Số tiền đó dùng cho tham chiếu tốt hoặc một chặng có người chữa file sẽ đổi lại nhiều hơn. Khi đã nhận việc thật và thời gian là chi phí thật thì add-on trả phí mới hoàn vốn nhanh.</p>

<hr class="hr">

<p>Tóm lại, chọn add-on hard-surface Blender là bài toán thời điểm nhiều hơn là bài toán danh sách. Ba cái đáng cài vẫn là Hard Ops, Boxcutter và MESHMachine, nhưng cài trước mốc dựng tay thì chúng che mất đúng thứ bạn cần nhìn thấy.</p>

<p>Nếu bạn muốn có người soi topology từng tuần thay vì tự đoán, hai hệ ở trang <a href="khoa-hoc.html">khoá học 3D Blender</a> chữa bài theo đúng thứ tự trên, còn hình thức ngắn hơn theo chỗ kẹt thì xem bài <a href="blog-hoc-kem-3d.html">học kèm 3D</a>. Cần bộ checklist bevel và quy trình kết xuất để dùng khi làm việc thật thì tải <a href="cam-nang.html">cẩm nang Blender</a>. Còn nếu bạn đang cần ảnh sản phẩm cho thương hiệu chứ không phải học dựng, xem <a href="dich-vu.html">dịch vụ render 3D sản phẩm</a> của chúng tôi.</p>
""",
    },
    {
        "slug": "sau-node-va-mot-hanh-lang",
        "title": "Dựng không khí trong Blender: sáu node là đủ",
        "desc": "Dựng không khí trong Blender không cần model chi tiết. Mổ cảnh Backrooms sáu node của Andrew Price và cách dùng lại nguyên tắc đó cho cảnh nền của job thật.",
        "tag": "Kỹ thuật",
        "date": "2026-09-07",
        "date_vn": "07/09/2026",
        "read": "11 phút đọc",
        "updated": "2026-11-17",
        "updated_vn": "17/11/2026",
        "thumb": "assets/blog-thumb-sau-node-va-mot-hanh-lang.webp",
        "faq": [
            (u"Dựng không khí trong Blender có cần máy mạnh không?",
             u"Phần dựng thì không. Cảnh kiểu này nhẹ vì hầu như không có model chi tiết. Phần nặng là volumetric và số bounce khi render, và cả hai đều giảm được mà người xem không nhận ra. Máy phổ thông dựng và xem thử thoải mái, chỉ chậm ở bản render cuối."),
            (u"Không biết Geometry Nodes thì bắt đầu từ đâu?",
             u"Bắt đầu từ một cụm bốn năm node giải quyết đúng một việc, ví dụ rải cột theo một đường. Học theo kiểu đi hết danh sách node thường bỏ giữa chừng vì không thấy dùng vào đâu."),
            (u"Cách làm này có dùng được cho job thương mại không?",
             u"Dùng được cho phần nền và bối cảnh, không dùng được cho chủ thể ở tiền cảnh. Khách trả tiền cho món đồ của họ thì mọi cạnh bông đều bị soi, còn bối cảnh thì họ chỉ cảm nhận tổng thể."),
            (u"Bỏ UV unwrap có sao không?",
             u"Với bề mặt phẳng và lặp lại như tường, sàn, trần thì box projection cho kết quả đủ tốt. Chỉ cần UV khi bề mặt cong, có đường may, hoặc khi bạn phải đặt nhãn và chữ vào đúng vị trí."),
            (u"Làm sao biết cảnh đã đủ không khí hay chưa?",
             u"Thu nhỏ ảnh xuống bằng móng tay rồi nhìn. Nếu vẫn đọc được không gian và vẫn thấy có chỗ sáng chỗ tối rõ rệt thì đã đủ. Nếu phải phóng to mới thấy hay, cảnh đang dựa vào chi tiết chứ không dựa vào không khí."),
        ],
        "sources": [
            ("Blender Guru Shares How to Create The Backrooms Using Blender (80 Level)",
             "https://80.lv/articles/blender-guru-shares-how-to-create-the-backrooms-using-blender"),
        ],
        "body": """
<p class="lead">Dựng không khí trong Blender không bắt đầu từ model, mà bắt đầu từ việc quyết định cái gì không cần dựng. Andrew Price dựng lại cảnh Backrooms và cho biết khoảng 90% hiệu quả đến từ sáu node, không model, không UV unwrap. Bài này mổ cách làm đó và chỉ ra phần bạn mang được sang job thật.</p>

<p>Viết từ chỗ ngồi dựng bối cảnh cho phim quảng cáo và phối cảnh sự kiện mỗi tuần. Không phải bài khoe mẹo, mà là bài về thứ tự ưu tiên: tiền và thời gian nên đổ vào đâu trong một cảnh mà người xem chỉ nhìn hai giây.</p>

<h2>Dựng không khí trong Blender thực chất là dựng cái gì</h2>

<p>Không khí là thứ người xem cảm được trước khi kịp đọc chi tiết. Nó đến từ ba thứ, và cả ba đều không đòi hỏi bạn model giỏi.</p>

<ul>
<li><strong style="color:#fff;">Sự lặp lại.</strong> Một hành lang dài, một dãy cột, một trần đèn đều tăm tắp. Lặp lại tạo cảm giác không gian còn kéo dài ngoài khung hình.</li>
<li><strong style="color:#fff;">Ánh sáng có tính cách.</strong> Bẹt và xanh thì thành bệnh viện, ấm và lệch một bên thì thành chiều muộn. Đèn quyết định cảm xúc nhanh hơn mọi thứ khác.</li>
<li><strong style="color:#fff;">Chiều sâu nhìn thấy được.</strong> Một lớp sương mỏng, bụi trong luồng sáng, hoặc đơn giản là vật ở xa mờ hơn vật ở gần.</li>
</ul>

<p>Ba thứ đó cộng lại là khoảng tám phần mười cảm giác của một cảnh nền. Phần còn lại, tức chi tiết bề mặt và đồ đạc nhỏ, là phần người mới thường đổ hết thời gian vào, rồi ngạc nhiên vì ảnh vẫn chưa ra.</p>

<h2>Andrew Price dựng cảnh Backrooms bằng gì</h2>

<p>Theo mô tả trên 80 Level: tường được sinh ra bằng tính toán thay vì model thủ công, đường đi tạo từ texture, các khoảng khoét bằng khối hộp, texture áp bằng projection thay vì UV. Nhóm node chính gồm Grid, Greater Than, Mesh to Curve, Quadrilateral và Curve to Mesh. Đường đi được điều khiển bằng cách chỉnh scale của Noise Texture.</p>

<p>Phần render đi qua Cycles, chỉnh màu bằng RGB curve, thêm film grain cho chất analog, và thêm glare khi compositing. Giá trị shader được nối vào Geometry Nodes để bật tắt đèn và tạo sự ngẫu nhiên cho các tấm đèn trần.</p>

<h3>Dịch sang tiếng Việt dễ hiểu</h3>
<p>Một lưới được tạo ra, một phần lưới bị lọc bỏ theo nhiễu để thành đường đi, phần còn lại được kéo lên thành tường. Bạn không vẽ mê cung, bạn mô tả luật sinh ra mê cung rồi để máy dựng. Đổi một con số là có một mặt bằng khác, trong khi dựng tay thì đổi bố cục đồng nghĩa với làm lại.</p>

<h2>Phần đáng học không phải là sáu node</h2>

<p>Nếu bạn chép lại đúng cụm node đó, bạn có một cảnh Backrooms. Hết. Thứ mang đi được là câu hỏi đặt ra trước khi mở Blender: <strong style="color:#fff;">cảnh này thật ra cần gì để thuyết phục?</strong></p>

<p>Backrooms thuyết phục nhờ sự lặp lại đến mức bất an, ánh sáng huỳnh quang bẹt, và cảm giác không gian kéo dài vô tận. Không thứ nào trong ba thứ đó đòi hỏi model chi tiết. Nhận ra điều đó cho phép bỏ qua phần lớn khối lượng công việc mà không mất gì.</p>

<blockquote><p>Trước khi hỏi làm thế nào, hỏi cảnh này thật sự cần gì. Câu trả lời thường ngắn hơn bạn tưởng.</p></blockquote>

<p>Đây cũng là lý do kỹ năng đọc hình được xếp trước kỹ năng phần mềm trong <a href="blog-lo-trinh-tu-hoc-blender.html">lộ trình tự học Blender</a>. Biết cái gì không cần dựng tiết kiệm nhiều giờ hơn mọi phiêm tắt bạn học được trong một năm.</p>

<h2>Khi nào dựng bằng node, khi nào phải model thật</h2>

<p>Đây là phần hay bị bỏ qua khi người học xem xong một video mẹo. Cách làm procedural rất mạnh ở đúng chỗ của nó và gây hại ở chỗ khác.</p>

<div class="table-wrap">
<table>
<thead><tr><th>Loại cảnh</th><th>Nên dựng bằng</th><th>Lý do</th></tr></thead>
<tbody>
<tr><td>Hành lang, kho, bãi đỗ xe, nội thất công nghiệp</td><td>Node và đèn</td><td>Người xem cảm tổng thể, không soi chi tiết</td></tr>
<tr><td>Nền phía sau chủ thể trong ảnh sản phẩm</td><td>Node và đèn</td><td>Nền chỉ cần đúng vệt phản chiếu và đúng độ mờ</td></tr>
<tr><td>Sản phẩm nằm ở tiền cảnh</td><td>Model thật, có bản vẽ</td><td>Mọi cạnh bông và đường ghép đều bị khách soi</td></tr>
<tr><td>Gian hàng, sân khấu phải thi công được</td><td>Model theo kích thước thật</td><td>Bản vẽ phải khớp vật tư và kết cấu</td></tr>
<tr><td>Cảnh cần đổi bố cục nhiều lần theo góp ý</td><td>Node</td><td>Đổi một tham số nhanh hơn dựng lại</td></tr>
</tbody>
</table>
</div>

<p>Nói ngắn: node lo phần không ai soi, model lo phần khách trả tiền để soi. Trong một job <a href="dich-vu.html">dịch vụ render 3D sản phẩm</a>, hai cách này luôn đi cặp nhau chứ không thay thế nhau. Với <a href="blog-phoi-canh-su-kien-3d.html">phối cảnh sự kiện 3D</a>, ranh giới còn rõ hơn nữa vì bản vẽ còn phải mang đi thi công.</p>

<figure>
  <img src="assets/chivas18-vcca-duong-ham-loi-vao.webp" alt="Hành lang lối vào triển lãm dựng 3D, một bên là màn LED chữ lớn, một bên là tường logo, sàn bê tông kéo dài về phía khối trưng bày phía trong" loading="lazy" width="1800" height="810">
  <figcaption><strong>Một hành lang trong phối cảnh triển lãm.</strong> Hai bức tường này gần như không có chi tiết hình học nào. Thứ làm người xem tin là độ dài, độ lặp, và chỗ sáng chỗ tối được đặt có chủ ý.</figcaption>
</figure>

<h2>Bốn chi tiết nhỏ làm nên không khí</h2>

<h3>Box projection thay cho UV</h3>
<p>Với bề mặt phẳng và lặp lại, projection cho kết quả đủ tốt và tiết kiệm hoàn toàn khâu UV. Đây là thứ nhiều người học Blender không biết mình được phép bỏ qua. Mẹo nhỏ: đặt blend của box projection khoảng 0.2 để góc tường không lộ đường cắt.</p>

<h3>Ngẫu nhiên hoá đèn trần</h3>
<p>Một vài tấm đèn tắt, một vài tấm sáng yếu hơn. Chi tiết rất nhỏ nhưng là thứ tách cảnh CG khỏi cảnh trông như thật, vì sự đều tăm tắp là dấu hiệu của máy tính. Nguyên tắc này áp được cho mọi thứ lặp lại: gạch sàn, ghế, vệt bẩn.</p>

<h3>Một lớp sương rất mỏng</h3>
<p>Volumetric là con dao hai lưỡi. Đủ mỏng thì nó tách lớp gần khỏi lớp xa và cho luồng đèn một hình dạng. Quá tay thì cảnh đục như sương mù và thời gian render tăng gấp nhiều lần. Nếu máy bạn chậm, các cách <a href="blog-render-nhanh-hon-blender-cycles.html">render nhanh hơn trong Blender Cycles</a> chỉ rõ phần volumetric nào cắt được mà không ai nhận ra.</p>

<h3>Film grain và glare ở cuối</h3>
<p>Hai thứ này thêm ở khâu compositing, nhưng chỉ hiệu quả khi ánh sáng bên dưới đã đúng. Nếu bạn thấy mình dựa vào grain để cảnh đỡ giả, vấn đề nằm ở đèn. Năm lỗi hay gặp nhất mình viết trong bài <a href="blog-5-loi-lighting.html">học lighting trong Blender</a>, và gần như lần nào chữa bài cũng gặp ít nhất hai trong số đó.</p>

<h2>Danh sách kiểm tra trước khi render cảnh không khí</h2>

<ol>
<li><strong style="color:#fff;">Thu nhỏ ảnh bằng móng tay.</strong> Còn đọc được không gian thì bố cục đã đứng.</li>
<li><strong style="color:#fff;">Che chủ thể đi xem nền có tự sống không.</strong> Nền nhạt nhẽo khi che chủ thể là nền chưa làm việc.</li>
<li><strong style="color:#fff;">Đếm số nguồn sáng.</strong> Trên bốn nguồn trong một cảnh không khí thường là dấu hiệu đang chữa cháy.</li>
<li><strong style="color:#fff;">Tắt volumetric một lần để so.</strong> Nếu tắt đi mà cảnh vẫn đứng, bạn đang dùng sương đúng liều.</li>
<li><strong style="color:#fff;">Kiểm tra độ lặp.</strong> Tìm một vết bẩn hoặc một tấm đèn hỏng lặp lại đúng chu kỳ, đó là thứ mắt người bắt được.</li>
<li><strong style="color:#fff;">Xuất thử ở độ phân giải thấp trước.</strong> Mọi lỗi bố cục đều hiện ra ở bản nháp, không cần chờ bản cuối.</li>
<li><strong style="color:#fff;">Lưu một phiên bản trước khi thêm grain.</strong> Để còn so được cảnh trần và cảnh đã xử lý.</li>
</ol>

<h2>Cách làm này không giải quyết được gì</h2>

<p>Nói thật phần bất lợi, vì các video mẹo thường bỏ qua.</p>

<p>Thứ nhất, cảnh procedural rất khó chỉnh cục bộ. Khách muốn dịch một cái cột sang trái nửa mét thì bạn phải thêm cả một nhánh node để làm ngoại lệ. Dựng tay thì chỉ cần kéo chuột. Với cảnh có nhiều vòng sửa theo ý khách, cân nhắc trước.</p>

<p>Thứ hai, file node phức tạp khó bàn giao. Người nhận file của bạn phải hiểu cả cây node mới sửa được. Trong một ê kíp, đó là chi phí thật. Hãy đặt tên node group và phơi ra ngoài vài tham số chính, coi như làm một bảng điều khiển cho người sau.</p>

<p>Thứ ba, nó không dạy bạn model. Nếu bạn đang ở giai đoạn chưa dựng nổi một món đồ để đưa lên tiền cảnh, thì mấy cụm node này không lấp được khoảng trống đó. Phần nền đẹp mà chủ thể xấu là một kiểu ảnh rất dễ nhận ra. Muốn chữa đúng chỗ đó thì đi đường dài hơn: luyện dựng hình đều tay, và nếu cần người chữa bài thì một <a href="blog-khoa-hoc-render.html">khoá học render</a> tử tế sẽ nhanh hơn tự mò nhiều tháng.</p>

<p>Thứ tư, nó không làm thay việc lên kịch bản hình. Trong một job <a href="blog-quy-trinh-mot-shot-tvc.html">dựng TVC 3D</a>, thứ tự công việc vẫn là chốt góc máy trước, rồi mới dựng cái gì lọt khung. Node chỉ giúp bước sau đó rẻ hơn.</p>

<h2>Bài tập 90 phút</h2>

<p>Lấy một không gian bạn từng dựng thủ công và tự hỏi: nếu chỉ được dùng năm node, phần nào của cảnh này thật sự cần thiết? Viết câu trả lời ra giấy trước khi mở Blender.</p>

<p>Sau đó dựng lại trong 90 phút với luật chơi: không model thủ công vật nào, không UV, tối đa ba nguồn sáng. Hết giờ thì render một khung ở độ phân giải thấp và đặt cạnh bản cũ. Phần lớn người làm bài này nhận ra bản 90 phút đọc được không gian rõ hơn bản họ tốn ba buổi.</p>

<p>Nếu máy bạn đuối khi bật volumetric, xem trước bài <a href="blog-cau-hinh-may-hoc-blender.html">cấu hình máy học Blender</a> để biết phần nào nên giảm khi luyện. Còn nếu bạn định đi sâu vào mảng hard-surface, danh sách <a href="blog-add-on-hard-surface-blender.html">add-on hard-surface Blender</a> nên cài giúp bạn khỏi rải tiền vào thứ chưa dùng tới.</p>

<h2>Hỏi đáp nhanh</h2>

<p class="faq-q">Dựng không khí trong Blender có cần máy mạnh không?</p>
<p>Phần dựng thì không, vì cảnh kiểu này hầu như không có model chi tiết. Phần nặng là volumetric và số bounce khi render, cả hai đều giảm được mà người xem không nhận ra.</p>

<p class="faq-q">Không biết Geometry Nodes thì bắt đầu từ đâu?</p>
<p>Bắt đầu từ một cụm bốn năm node giải quyết đúng một việc, ví dụ rải cột theo một đường. Học theo kiểu đi hết danh sách node thường bỏ giữa chừng vì không thấy dùng vào đâu.</p>

<p class="faq-q">Cách làm này có dùng được cho job thương mại không?</p>
<p>Dùng được cho nền và bối cảnh, không dùng được cho chủ thể ở tiền cảnh. Đây cũng là cách một studio chia thời gian: nền làm nhanh, chủ thể làm kỹ.</p>

<p class="faq-q">Bỏ UV unwrap có sao không?</p>
<p>Với bề mặt phẳng và lặp lại như tường, sàn, trần thì box projection đủ tốt. Chỉ cần UV khi bề mặt cong, có đường may, hoặc khi phải đặt nhãn và chữ vào đúng vị trí.</p>

<p class="faq-q">Làm sao biết cảnh đã đủ không khí hay chưa?</p>
<p>Thu nhỏ ảnh xuống bằng móng tay rồi nhìn. Nếu vẫn đọc được không gian và vẫn thấy chỗ sáng chỗ tối rõ rệt thì đã đủ. Nếu phải phóng to mới thấy hay, cảnh đang dựa vào chi tiết chứ không dựa vào không khí.</p>

<hr class="hr">

<p>Bài tập 90 phút ở trên thuộc nhóm bài luyện mắt mà hai hệ ở trang <a href="khoa-hoc.html">khoá học 3D Blender</a> cho làm ngay tuần đầu, vì nó lọc ra rất nhanh ai đang dựng theo thói quen và ai dựng theo ý đồ. Tự luyện thì checklist trong <a href="cam-nang.html">cẩm nang Blender</a> đủ dùng, miễn là bạn chịu viết ra câu trả lời trước khi mở file tham chiếu.</p>
""",
    },
    {
        "slug": "hoc-blender-3d-bao-lau",
        "title": "Học Blender 3D bao lâu thì nhận được job đầu tiên?",
        "desc": "Học Blender 3D bao lâu mới nhận được job đầu tiên? Mốc thời gian theo số giờ học mỗi tuần, bốn giai đoạn kèm dấu hiệu đã qua và cách rút ngắn quãng đường.",
        "tag": "Định hướng",
        "date": "2026-09-07",
        "date_vn": "07/09/2026",
        "updated": "2026-10-22",
        "updated_vn": "22/10/2026",
        "read": "12 phút đọc",
        "thumb": "assets/blog-thumb-hoc-blender-3d-bao-lau.webp",
        "faq": [
            ("Không biết vẽ có học Blender được không?",
             "Được. 3D thương mại, từ sản phẩm, hard-surface tới kiến trúc, không đòi hỏi kỹ năng vẽ tay. Mảng cần vẽ là character và concept stylized, không phải hướng duy nhất của nghề."),
            ("Học Blender rồi có phải học thêm 3ds Max hay Maya không?",
             "Không, trừ khi bạn nhắm vào một studio bắt buộc dùng phần mềm đó. Blender làm được trọn pipeline sản phẩm và TVC. Nắm chắc một công cụ hơn là biết lõm bõm ba cái."),
            ("Trên 30 tuổi học Blender có muộn không?",
             "Không. Khách hàng nhìn portfolio, không nhìn tuổi. Người đi làm chuyển ngành thường còn có lợi thế: đã quen deadline và làm việc với khách, hai thứ dân mới ra trường phải học lại từ đầu."),
            ("Học Blender bao lâu thì nên bỏ tiền đi học khoá?",
             "Thường là sau khi bạn đã tự đi được một tới hai tháng và bắt đầu thấy mình lặp lại cùng một lỗi. Lúc đó bạn đủ nền để tận dụng buổi chữa bài. Cách bóc tách học phí khoá học Blender theo số lần được chữa bài giúp bạn so các nơi bằng cùng một thước."),
            ("Học 3D online có chậm hơn học trực tiếp không?",
             "Không chậm hơn đáng kể, miễn là bài của bạn vẫn được mở ra và sửa trực tiếp trên file. Cái quyết định là tần suất phản hồi chứ không phải ngồi cùng phòng. Chi tiết nằm ở bài khoá học 3D online."),
            ("Cần máy mạnh để học Blender không?",
             "Lúc bắt đầu thì không. Tôi có viết riêng một bài về cấu hình máy học Blender và khi nào thật sự cần nâng cấp."),
        ],
        "body": """
<p class="lead">Học Blender 3D bao lâu thì nhận được job đầu tiên? Với người học đều 10 tới 15 giờ mỗi tuần và có người sửa bài, mốc thường thấy là 4 tới 6 tháng để có portfolio nhận job nhỏ, 10 tới 14 tháng để nhận job thương mại. Tự học một mình thường cộng thêm gấp hai tới gấp ba. Đây là khoảng ước lượng rút ra từ việc kèm học viên, không phải cam kết.</p>

<h2>Câu trả lời ngắn</h2>

<p>Với người học đều <strong style="color:#fff;">10 đến 15 giờ mỗi tuần</strong> và có người sửa bài: khoảng <strong style="color:#fff;">4 đến 6 tháng</strong> để có portfolio đủ nhận job nhỏ, <strong style="color:#fff;">10 đến 14 tháng</strong> để nhận được job thương mại tử tế.</p>

<p>Tự học hoàn toàn, không ai sửa: cộng thêm gấp đôi tới gấp ba. Không phải vì bạn học chậm hơn, mà vì bạn mất nhiều tháng đi sai hướng rồi mới nhận ra.</p>

<p>Câu "ba tháng là làm được" nghe thì dễ chốt đơn, nhưng nó bỏ qua phần tốn thời gian nhất của nghề: không phải học nút bấm, mà học cách nhìn ra hình của mình sai ở đâu. Phần đó không rút ngắn được bằng cách xem thêm video.</p>

<h2>Học Blender 3D bao lâu nếu mỗi tuần chỉ rảnh vài giờ</h2>

<p>Số giờ mỗi tuần là biến dễ đo nhất, nên bắt đầu từ đó. Bảng dưới là ước lượng cho người có người chữa bài định kỳ. Nếu tự học hoàn toàn, nhân đôi mọi cột.</p>

<div class="table-wrap">
<table>
<thead><tr><th>Số giờ mỗi tuần</th><th>Có bài tử tế đầu tiên</th><th>Nhận được job nhỏ</th><th>Nhận job thương mại</th></tr></thead>
<tbody>
<tr><td>4 tới 6 giờ</td><td>5 tới 8 tháng</td><td>12 tới 18 tháng</td><td>Khó nói trước</td></tr>
<tr><td>10 tới 15 giờ</td><td>3 tới 4 tháng</td><td>4 tới 6 tháng</td><td>10 tới 14 tháng</td></tr>
<tr><td>25 giờ trở lên</td><td>6 tới 10 tuần</td><td>3 tới 5 tháng</td><td>8 tới 11 tháng</td></tr>
</tbody>
</table>
</div>

<p>Dòng đầu tiên là dòng cần nói thẳng. Bốn tới sáu giờ mỗi tuần vẫn học được, nhưng quãng đường dài tới mức phần lớn người bỏ giữa chừng vì không thấy mình nhúc nhích. Nếu lịch của bạn chỉ cho phép tới đó, nên thu hẹp mục tiêu lại: chọn một mảng hẹp, ví dụ dựng hình sản phẩm, thay vì học dàn trải cả modeling, lighting, chuyển động và hậu kỳ cùng lúc.</p>

<h2>Bốn giai đoạn, và dấu hiệu bạn đã qua</h2>

<h3>Tháng 1 đến 2: làm quen công cụ</h3>
<p>Bạn dựng được vật thể đơn giản, biết di chuyển trong viewport không phải nghĩ, hiểu modifier cơ bản. Đây là giai đoạn dễ chịu nhất và cũng gây ảo tưởng nhất, vì nhiều người tưởng mình đã học được nghề.</p>
<p><strong style="color:#fff;">Dấu hiệu qua:</strong> bạn dựng được một vật ngoài đời mà không cần xem hướng dẫn từng bước.</p>

<h3>Tháng 3 đến 5: hình bắt đầu "trông được"</h3>
<p>Ánh sáng và vật liệu vào cuộc. Đây là chỗ khoảng cách giữa người có người kèm và người tự học mở ra lớn nhất, vì bạn không tự thấy được ánh sáng của mình sai ở đâu khi chưa có ai chỉ. Phần lớn lỗi ở giai đoạn này lặp lại y hệt nhau, tôi gom trong bài <a href="blog-5-loi-lighting.html">năm lỗi lighting thường gặp</a>.</p>
<p><strong style="color:#fff;">Dấu hiệu qua:</strong> bạn nhìn render của mình và nói được cụ thể chỗ nào chưa ổn, chứ không chỉ cảm giác "chưa đã".</p>

<figure>
  <img src="assets/vplas-render-san-pham-blender.jpg" alt="Render sản phẩm thiết bị y tế VPLAS dựng bằng Blender, bề mặt kim loại, ánh sáng studio nền tối" loading="lazy" width="1600" height="900">
  <figcaption><strong>Shot sản phẩm trong dự án VPLAS của LXAM Studio.</strong> Chỉ một nguồn sáng chính và vài mặt hắt, cái khó không nằm ở số lượng đèn mà ở việc đặt đúng chỗ để bề mặt kim loại có chuyển sáng.</figcaption>
</figure>

<h3>Tháng 6 đến 10: làm được sản phẩm hoàn chỉnh</h3>
<p>Bạn xử lý được hard-surface, biết tổ chức scene cho dự án nhiều shot, render ra file dùng được chứ không phải file phải sửa lại. Đây là lúc portfolio bắt đầu có sức nặng. Số món cần có và thứ tự làm chúng nằm ở bài <a href="blog-kem-1-1-lam-portfolio-3d.html">kèm 1 kèm 1 làm portfolio 3D</a>.</p>
<p><strong style="color:#fff;">Dấu hiệu qua:</strong> bạn hoàn thành một dự án từ đầu tới cuối mà không bỏ dở giữa chừng.</p>

<h3>Tháng 10 trở đi: làm được job thật</h3>
<p>Khác biệt ở giai đoạn này không còn là kỹ thuật. Là biết đọc brief, biết báo giá, biết xử lý khi khách đổi ý ở phút cuối, biết chia file để sửa nhanh. Tôi có viết riêng về <a href="blog-quy-trinh-mot-shot-tvc.html">quy trình một shot chạy thật</a>.</p>

<figure>
  <img src="assets/khoa-cua-thong-minh-tach-roi-linh-kien.webp" alt="Key visual khoá cửa thông minh dựng bằng Blender, hai thân khoá màu đen lơ lửng trên nền xám sáng với dòng chữ DIGITAL LOCK phía sau" loading="lazy" width="1800" height="1013">
  <figcaption><strong>Một key visual sản phẩm trong dự án khoá cửa thông minh của LXAM Studio.</strong> Mức hoàn thiện mà khách trả tiền không nằm ở số chi tiết trên mẫu, mà ở chỗ bố cục, chữ và ánh sáng cùng phục vụ một thông điệp.</figcaption>
</figure>

<h2>Danh sách kiểm tra: bạn đang ở giai đoạn nào</h2>

<p>Đọc từ trên xuống, dừng ở dòng đầu tiên bạn chưa làm được. Đó là chỗ bạn đang đứng, và cũng là việc cần làm trong vài tuần tới. Phần lớn người tự học kẹt ở dòng thứ ba hoặc thứ tư mà tưởng mình đã ở dòng thứ sáu.</p>

<ul>
<li>Mở Blender và dựng được một vật đơn giản mà không bật video hướng dẫn.</li>
<li>Nói được vì sao đặt đèn chính ở đúng hướng đó, không phải thử tới khi thấy ổn.</li>
<li>Nhìn render của mình và chỉ ra được ít nhất hai chỗ sai cụ thể.</li>
<li>Hoàn thành một bài tới khâu cuối, kể cả phần hậu kỳ, không bỏ dở.</li>
<li>Dựng lại cùng một vật lần thứ hai và thấy rõ bản sau tốt hơn ở chỗ nào.</li>
<li>Giữ được cạnh sạch trên hard-surface khi lên subdivision.</li>
<li>Mở lại file của ba tháng trước và vẫn hiểu mình đặt tên, chia nhóm thế nào.</li>
<li>Có ít nhất ba bài đủ chất lượng đặt cạnh nhau mà không bài nào kéo hai bài kia xuống.</li>
<li>Đọc một brief và ước lượng được số buổi làm, không phải đoán bừa.</li>
</ul>

<p>Danh sách này dùng tốt nhất mỗi tháng một lần. Nếu sau ba tháng bạn vẫn dừng ở đúng một dòng, vấn đề không phải thời gian, mà là thiếu phản hồi. Bài <a href="blog-tu-hoc-blender-hay-hoc-kem.html">tự học Blender hay học kèm</a> so sánh thẳng hai con đường ở chính điểm này.</p>

<h2>Học bao lâu còn tuỳ hướng bạn chọn</h2>

<p>"Nghề 3D" không phải một nghề. Mỗi hướng có độ dốc khác nhau, và chọn sai hướng so với quỹ thời gian của mình là cách mất một năm êm ái nhất.</p>

<h3>Dựng hình sản phẩm: dốc thoải nhất</h3>
<p>Vật thể có ảnh tham chiếu rõ, yêu cầu của khách cụ thể, và bạn biết ngay mình đúng hay sai vì đặt cạnh ảnh thật là thấy. Đây là hướng cho kết quả sớm nhất, thường 6 tới 10 tháng là có bài dùng được. Nội dung của hướng này nằm ở <a href="blog-khoa-hoc-dung-hinh-san-pham.html">khoá học dựng hình sản phẩm</a>.</p>

<h3>Hard-surface và automotive: lâu hơn, rõ ràng hơn</h3>
<p>Bề mặt phản chiếu không tha cho lỗi nào, nên yêu cầu về lưới và ánh sáng cao hơn hẳn. Cộng thêm 4 tới 8 tháng so với sản phẩm thường. Bù lại thị trường hẹp và người làm được không nhiều.</p>

<p>Dù chọn hướng nào, mốc kết thúc của giai đoạn học luôn là một bộ hồ sơ gửi đi được, và bài <a href="blog-portfolio-3d-can-co-gi.html">portfolio 3D cần có gì</a> liệt kê sáu món tối thiểu cùng bảng tự chấm.</p>

<h3>Phối cảnh sự kiện và triển lãm: nhanh có việc</h3>
<p>Hướng này ở Việt Nam có nhu cầu đều, vì mỗi sự kiện đều cần phối cảnh để duyệt trước khi dựng thật. Yêu cầu về độ chính xác bề mặt thấp hơn automotive, nhưng đòi hỏi đọc được bản vẽ và làm việc theo deadline gấp. Xem các dạng việc thật ở trang <a href="dich-vu.html">dịch vụ render 3D và phối cảnh sự kiện</a>.</p>

<h3>TVC và chuyển động: dốc nhất</h3>
<p>Cộng thêm timing, camera, mô phỏng và hậu kỳ, nên thời gian gần như nhân đôi so với làm hình tĩnh. Đừng bắt đầu từ đây nếu bạn chưa làm chủ được một shot tĩnh.</p>

<h2>Bốn thứ quyết định bạn nhanh hay chậm</h2>

<h3>1. Có được sửa bài hay không</h3>
<p>Đây là biến số lớn nhất, hơn cả tài năng hay số giờ ngồi máy. Người tự học có thể ngồi sáu tháng với một thói quen sai mà không biết. Người được sửa bài mất một buổi để bỏ thói quen đó. Nếu chưa muốn đi học hẳn, thuê <a href="blog-gia-su-blender.html">gia sư Blender</a> theo buổi cũng đủ để cắt những vòng lặp sai dài nhất.</p>

<h3>2. Làm dự án hay làm bài tập</h3>
<p>Bài tập có đáp án sẵn, làm xong thấy vui rồi thôi. Dự án có ràng buộc thật: deadline, yêu cầu, người duyệt, và ép bạn giải quyết vấn đề chưa ai dạy. Một dự án hoàn chỉnh dạy nhiều hơn hai mươi bài tập.</p>

<h3>3. Đi đúng thứ tự kỹ năng</h3>
<p>Học đúng nội dung nhưng sai thứ tự vẫn chậm, vì mỗi bước cần bước trước làm nền. Bảng <a href="blog-lo-trinh-tu-hoc-blender.html">lộ trình tự học Blender</a> chia bảy bước kèm mốc thời gian ước lượng, dùng để tự kiểm tra xem mình có đang nhảy cóc hay không.</p>

<h3>4. Đều đặn hơn là dồn dập</h3>
<p>10 giờ mỗi tuần trong sáu tháng ăn đứt 40 giờ một tuần rồi nghỉ hai tháng. Kỹ năng 3D là kỹ năng vận động, mắt và tay cần lặp lại thường xuyên mới giữ được.</p>

<blockquote><p>Thứ khiến người ta bỏ Blender hiếm khi là độ khó. Thường là sáu tháng không thấy mình tiến bộ, vì không ai nói cho họ biết họ đang sai ở đâu.</p></blockquote>

<h2>Rút ngắn thời gian mà không đốt cháy giai đoạn</h2>

<p>Có vài cách rút ngắn thật sự có tác dụng, và chúng đều nhàm chán hơn người ta mong đợi.</p>

<ul>
<li><strong style="color:#fff;">Dựng lại một vật ba lần, thay vì dựng ba vật một lần.</strong> Lần hai và lần ba là nơi kỹ năng thật sự hình thành, vì bạn đã biết chỗ khó nằm ở đâu.</li>
<li><strong style="color:#fff;">Nhờ nhận xét sớm, đừng đợi đến khi thấy mình đủ giỏi.</strong> Bài càng thô thì lỗi càng cơ bản, mà lỗi cơ bản sửa một lần là xong, để lâu thành thói quen.</li>
<li><strong style="color:#fff;">Luôn có ảnh tham chiếu thật đặt cạnh.</strong> Dựng theo trí nhớ là cách luyện sai nhanh nhất.</li>
<li><strong style="color:#fff;">Đừng đổi phần mềm giữa chừng.</strong> Nếu còn phân vân, đọc <a href="blog-blender-hay-3dsmax-c4d.html">so sánh Blender với 3ds Max và C4D</a> một lần rồi chốt, đừng để câu hỏi đó quay lại mỗi hai tháng.</li>
<li><strong style="color:#fff;">Giới hạn thời gian xem video.</strong> Quá một phần tư quỹ thời gian dành cho việc xem mà không mở Blender nghĩa là bạn đang tiêu thụ chứ không học.</li>
</ul>

<p>Thứ không rút ngắn được là số lần bạn làm hỏng rồi sửa. Khoá học, gia sư hay nhóm học chỉ làm một việc: rút ngắn quãng giữa lúc bạn làm hỏng và lúc bạn biết mình đã hỏng ở đâu. Toàn bộ chênh lệch thời gian trong bài này nằm ở đó.</p>

<h2>Vài câu hỏi hay gặp</h2>

<p class="faq-q">Không biết vẽ có học Blender được không?</p>
<p>Được. 3D thương mại, từ sản phẩm, hard-surface tới kiến trúc, không đòi hỏi kỹ năng vẽ tay. Mảng cần vẽ là character và concept stylized, không phải hướng duy nhất của nghề.</p>

<p class="faq-q">Học Blender rồi có phải học thêm 3ds Max hay Maya không?</p>
<p>Không, trừ khi bạn nhắm vào một studio bắt buộc dùng phần mềm đó. Blender làm được trọn pipeline sản phẩm và TVC. Nắm chắc một công cụ hơn là biết lõm bõm ba cái.</p>

<p class="faq-q">Trên 30 tuổi học Blender có muộn không?</p>
<p>Không. Khách hàng nhìn portfolio, không nhìn tuổi. Người đi làm chuyển ngành thường còn có lợi thế: đã quen deadline và làm việc với khách, hai thứ dân mới ra trường phải học lại từ đầu.</p>

<p class="faq-q">Học Blender bao lâu thì nên bỏ tiền đi học khoá?</p>
<p>Thường là sau khi bạn đã tự đi được một tới hai tháng và bắt đầu thấy mình lặp lại cùng một lỗi. Lúc đó bạn đủ nền để tận dụng buổi chữa bài. Cách bóc tách <a href="blog-hoc-phi-khoa-hoc-blender.html">học phí khoá học Blender</a> theo số lần được chữa bài giúp bạn so các nơi bằng cùng một thước.</p>

<p class="faq-q">Học 3D online có chậm hơn học trực tiếp không?</p>
<p>Không chậm hơn đáng kể, miễn là bài của bạn vẫn được mở ra và sửa trực tiếp trên file. Cái quyết định là tần suất phản hồi chứ không phải ngồi cùng phòng. Chi tiết nằm ở bài <a href="blog-khoa-hoc-3d-online.html">khoá học 3D online</a>, còn người vừa đi làm vừa học nên xem thêm bài <a href="blog-khoa-hoc-3d-blender-cho-nguoi-di-lam.html">khoá học 3D Blender cho người đi làm</a> để biết chỗ nào hay vỡ lịch.</p>

<p class="faq-q">Cần máy mạnh để học Blender không?</p>
<p>Lúc bắt đầu thì không. Tôi có viết riêng một bài về <a href="blog-cau-hinh-may-hoc-blender.html">cấu hình máy học Blender</a> và khi nào thật sự cần nâng cấp.</p>

<hr class="hr">

<p>Tóm lại, học Blender 3D bao lâu phụ thuộc vào ba thứ theo đúng thứ tự: có ai sửa bài cho bạn không, bạn học đều hay học dồn, và bạn chọn hướng nào. Nếu muốn xem nội dung từng chặng được chia ra sao, hai hệ đào tạo nằm ở trang <a href="khoa-hoc.html">khoá học 3D Blender</a>, còn bản tóm tắt lộ trình để tự dò thì tải ở <a href="cam-nang.html">cẩm nang 3D</a>.</p>

<p>Nếu bạn đang tự học và không chắc mình đang ở giai đoạn nào, gửi tôi vài bài render, tôi xem qua và nói thẳng bạn đang mắc ở đâu, kể cả khi câu trả lời là bạn chưa cần học khoá nào cả.</p>
""",
    },
    {
        "slug": "cau-hinh-may-hoc-blender",
        "title": "Cấu hình máy học Blender 3D: máy yếu có học được?",
        "desc": "Cấu hình máy học Blender 3D tối thiểu: card rời 6GB VRAM, 16GB RAM, một ổ SSD. Bài này nói rõ máy yếu kẹt ở khâu nào và khi nào nâng cấp mới đáng tiền.",
        "tag": "Thiết bị",
        "date": "2026-09-07",
        "date_vn": "07/09/2026",
        "read": "11 phút đọc",
        "updated": "2026-12-08",
        "updated_vn": "08/12/2026",
        "thumb": "assets/blog-thumb-cau-hinh-may-hoc-blender.webp",
        "faq": [
            ('Cấu hình máy học Blender tối thiểu là gì?',
             'Một máy có card rời bất kỳ từ 6GB VRAM, 16GB RAM và một ổ SSD là đủ để đi hết phần modeling, vật liệu và ánh sáng cơ bản, tức là khoảng nửa năm đầu học. Máy không có card rời vẫn mở và dựng hình được, chỉ chậm hơn ở viewport và render lâu hơn nhiều. Trong nửa năm đầu, thứ chặn bạn lại gần như luôn là kỹ năng chứ không phải phần cứng.'),
            ('Máy yếu có học Blender được không?',
             'Được, và đây là câu trả lời thật chứ không phải câu động viên. Toàn bộ phần dựng hình, UV, dựng vật liệu và căn ánh sáng đều làm được trên máy yếu nếu bạn chịu tắt subdivision khi làm việc, ẩn thứ chưa dùng và render nháp ở độ phân giải thấp. Chỗ máy yếu thật sự chặn bạn là render bản cuối của cảnh nặng, và chỗ đó tới muộn hơn bạn tưởng.'),
            ('Nên nâng GPU hay RAM trước?',
             'Nâng cái nào đầy trước. Mở cảnh nặng nhất bạn đang có, render một lần, rồi xem dung lượng bộ nhớ card và RAM hệ thống trong lúc render. Nếu bộ nhớ card tiến sát giới hạn thì nâng GPU trước, vì tràn VRAM làm thời gian render đội lên nhiều lần. Nếu RAM gần đầy mà card còn thừa thì nâng RAM trước, rẻ hơn nhiều. Nếu cả hai còn thừa mà render vẫn lâu thì vấn đề ở thiết lập render, không ở phần cứng.'),
            ('Laptop có làm được việc 3D thương mại không?',
             'Làm được, nhưng cùng tầm tiền thì máy để bàn mạnh hơn đáng kể và chịu được render dài. Laptop render lâu sẽ giảm xung để hạ nhiệt, nên con số trên trang thông số không phải con số bạn nhận được sau hai mươi phút render. Chọn laptop khi bạn thật sự cần di chuyển, và nếu chọn thì ưu tiên máy có VRAM cao hơn là máy có điểm chuẩn cao.'),
            ('Máy Mac học Blender có ổn không?',
             'Ổn cho học và cho việc sản phẩm vừa phải. Blender chạy Cycles trên chip Apple qua Metal, và bộ nhớ dùng chung của máy Mac là một lợi thế thật với cảnh nặng vì không có cái ngưỡng VRAM riêng để tràn. Mặt bất lợi là tốc độ render thuần thường còn sau card NVIDIA cùng tầm giá, và một số add-on cộng đồng vẫn ưu tiên Windows. Nếu bạn đã có máy Mac, cứ học trên đó, đừng đổi máy vì Blender.'),
        ],
        "body": """
<p class="lead">Cấu hình máy học Blender 3D cần ít hơn bạn nghĩ: một máy có card rời bất kỳ từ 6GB VRAM, 16GB RAM và một ổ SSD là đủ cho khoảng nửa năm đầu. Câu hỏi này thường đến kèm một mong đợi ngầm, rằng máy mạnh hơn sẽ làm hình đẹp hơn. Nói thẳng: không. Máy mạnh làm bạn chờ ít hơn, còn đẹp hay không nằm ở chỗ khác.</p>

<p>Nhưng chờ ít hơn cũng đáng tiền, nên đây là hướng dẫn thật theo từng giai đoạn, kèm cách tự đo xem máy bạn đang kẹt ở đâu trước khi mở ví.</p>

<h2>Giai đoạn 1: Mới học: đừng mua gì cả</h2>

<p>Blender chạy được trên máy khá phổ thông. Nếu máy bạn có card rời bất kỳ, 16GB RAM và SSD, bạn đủ đi hết giai đoạn học modeling, vật liệu và ánh sáng cơ bản, tức là khoảng nửa năm đầu.</p>

<p>Ở giai đoạn này cảnh của bạn nhẹ, render nháp vài phút là xong. Nâng cấp máy lúc này giống mua giày chạy marathon khi mới tập đi bộ. Thứ nên đổ công vào thay vì phần cứng được liệt kê trong bài <a href="blog-hoc-do-hoa-3d-tu-con-so-0.html">học đồ hoạ 3D từ con số 0</a>.</p>

<blockquote><p>Người mới hay đổ cho máy khi hình chưa đẹp. Chín trên mười lần, đổi máy xong hình vẫn vậy, chỉ là ra kết quả nhanh hơn.</p></blockquote>

<p>Kể cả máy không có card rời vẫn học được. Bạn mất thêm thời gian chờ ở mỗi bản render nháp, và bù lại bằng cách render nhỏ hơn, dùng EEVEE để căn chỉnh và chỉ bật Cycles ở bản cuối. Cách làm cụ thể nằm ở mục ba cách tiết kiệm phía dưới.</p>

<h2>Máy yếu kẹt lại ở khâu nào trước</h2>

<p>Biết thứ tự này giúp bạn khỏi nâng cấp sai chỗ. Một máy yếu không vỡ đều ở mọi khâu, nó vỡ theo đúng một trình tự.</p>

<p>Đầu tiên là viewport. Cảnh lên vài triệu mặt, quay góc máy bắt đầu giật, nhưng bạn vẫn dựng hình được, chỉ bớt thoải mái. Chặng này chưa cần mua gì, chỉ cần tắt subdivision khi làm việc và ẩn những gì chưa dùng tới.</p>

<p>Thứ hai là VRAM khi render Cycles. Đây là chỗ máy yếu thật sự chặn bạn lại: cảnh không nhét vừa bộ nhớ card thì Blender đổ ngược về RAM hệ thống và chậm đi thảm hại, hoặc báo hết bộ nhớ rồi dừng.</p>

<p>Thứ ba là RAM hệ thống, biểu hiện là máy đơ dần khi bạn mở nhiều texture độ phân giải cao hoặc vừa mở Blender vừa mở phần mềm dựng phim. Cuối cùng mới tới CPU, chủ yếu lộ ra ở mô phỏng vật lý, bake và khâu dựng phim.</p>

<p>Nói ngắn: trong nửa năm đầu bạn chỉ gặp vấn đề số một, và vấn đề số một không giải quyết bằng tiền. Những chặng về sau, thứ tự trên chính là bản đồ nâng cấp. Nếu chưa rõ mình đang ở chặng nào, bài <a href="blog-hoc-blender-3d-bao-lau.html">học Blender 3D bao lâu</a> mô tả dấu hiệu của từng giai đoạn, còn thứ tự kỹ năng thì nằm ở <a href="blog-lo-trinh-tu-hoc-blender.html">lộ trình tự học Blender</a>.</p>

<h2>Giai đoạn 2: Bắt đầu render nặng: ưu tiên GPU và RAM</h2>

<p>Khi cảnh có nhiều vật thể, vật liệu phức tạp và bạn render Cycles, thứ tự ưu tiên rất rõ:</p>

<h3>GPU: quan trọng nhất</h3>
<p>Cycles render bằng GPU nhanh hơn CPU nhiều lần. Điều cần chú ý không chỉ là tốc độ mà là <strong style="color:#fff;">dung lượng VRAM</strong>: nếu cảnh không nhét vừa VRAM, render sẽ đổ ngược về RAM hệ thống và chậm đi thảm hại, hoặc lỗi hẳn. Với công việc sản phẩm, 12GB VRAM là mức dễ thở, 24GB thì thoải mái.</p>

<p>Trước khi quyết đổi card, nên thử hết các cách <a href="blog-render-nhanh-hon-blender-cycles.html">render nhanh hơn trong Blender Cycles</a>. Khá nhiều cảnh chậm vì thiết lập sai chứ không vì máy yếu, và máy mới không chữa được nguyên nhân đó, chỉ làm nó đỡ lộ ra trong vài tháng.</p>

<h3>RAM: thứ hai</h3>
<p>32GB là mức làm việc được. 64GB dành cho cảnh nặng, nhiều texture độ phân giải cao, hoặc khi bạn vừa mở Blender vừa mở phần mềm dựng phim. Thiếu RAM biểu hiện rất khó chịu: máy không báo lỗi, chỉ đơ dần.</p>

<h3>CPU: thứ ba</h3>
<p>Ảnh hưởng tới thao tác trong viewport, mô phỏng vật lý, và khâu dựng phim. Không cần đắt nhất; một CPU tầm trung đời mới là đủ.</p>

<h3>SSD: bắt buộc, nhưng rẻ</h3>
<p>File Blender dự án thương mại dễ vượt 200MB, có khi vài trăm. Mỗi lần lưu và mở trên ổ cứng cơ là một lần bạn mất kiên nhẫn. NVMe rẻ hơn nhiều so với thời gian nó tiết kiệm.</p>

<figure>
  <img src="assets/vplas-hieu-ung-plasma-blender.jpg" alt="Hiệu ứng tia plasma render bằng Blender Cycles trong dự án TVC VPLAS" loading="lazy" width="1600" height="900">
  <figcaption><strong>Shot hiệu ứng trong TVC VPLAS.</strong> Những cảnh có phát sáng và volumetric như thế này là chỗ VRAM và thời gian render bắt đầu thành vấn đề thật, không phải ở khâu dựng hình.</figcaption>
</figure>

<h2>Bảng tham khảo theo giai đoạn</h2>

<div class="table-wrap">
<table>
<thead><tr><th>Thành phần</th><th>Mới học (0 đến 6 tháng)</th><th>Làm dự án thật</th><th>Dấu hiệu đang thiếu</th></tr></thead>
<tbody>
<tr><td>GPU</td><td>Card rời bất kỳ, ≥6GB VRAM</td><td>≥12GB VRAM, lý tưởng 24GB</td><td>Render báo hết bộ nhớ, hoặc chậm gấp nhiều lần so với bản nháp</td></tr>
<tr><td>RAM</td><td>16GB</td><td>32 đến 64GB</td><td>Máy đơ dần khi mở nhiều texture, không báo lỗi gì</td></tr>
<tr><td>CPU</td><td>Tầm trung đời gần</td><td>Nhiều nhân, đời mới</td><td>Mô phỏng và bake lâu, dựng phim giật khi xem trước</td></tr>
<tr><td>Ổ cứng</td><td>SSD 512GB</td><td>NVMe 1 đến 2TB</td><td>Mở và lưu file dự án mất hàng chục giây</td></tr>
<tr><td>Màn hình</td><td>Cái đang có</td><td>Màu chuẩn, hiệu chuẩn được</td><td>Hình trên máy khác hẳn hình khách nhìn thấy</td></tr>
</tbody>
</table>
</div>

<h2>Nâng GPU hay RAM trước: phép thử mười phút</h2>

<p>Đừng đoán theo cảm giác, cũng đừng tin bảng điểm chuẩn của người khác vì cảnh của họ không phải cảnh của bạn. Mở cảnh nặng nhất bạn đang có, render một lần ở kích thước thật, rồi xem hai chỗ.</p>

<h3>Thống kê trong Blender</h3>
<p>Bật Statistics trong Viewport Overlays và theo dõi dòng bộ nhớ trong lúc render. Nếu con số tiến sát dung lượng VRAM của card, bạn đang kẹt ở GPU, và mọi đồng bỏ vào RAM lúc này gần như không đổi gì.</p>

<h3>Đồng hồ tài nguyên của hệ điều hành</h3>
<p>Trên Windows mở Task Manager, tab Performance, xem mục bộ nhớ riêng của GPU và mục Memory. Cái nào gần đầy trước thì nâng cái đó trước. Nếu cả hai còn thừa mà render vẫn lâu, nguyên nhân nằm ở thiết lập render chứ không ở phần cứng, và đó là lúc quay lại danh sách cách <a href="blog-render-nhanh-hon-blender-cycles.html">render nhanh hơn trong Blender Cycles</a> thay vì đi mua card.</p>

<p>Một lưu ý dễ bị bỏ qua: VRAM còn bị chia cho hệ điều hành, trình duyệt và màn hình phụ. Đóng bớt tab trước khi đo, nếu không bạn sẽ kết luận sai về card của mình.</p>

<h2>Card NVIDIA, AMD hay máy Mac</h2>

<p>Cycles hỗ trợ cả ba hướng, nhưng mức độ trưởng thành khác nhau, và tới thời điểm viết bài thì bức tranh như sau.</p>

<p>Card NVIDIA đi đường OptiX, dùng được phần lõi dựng tia riêng của card, nên thường là lựa chọn nhanh và ít rắc rối nhất cho người làm sản phẩm. Phần lớn add-on và hướng dẫn trong cộng đồng cũng được thử trên nền này trước.</p>

<p>Card AMD chạy qua HIP. Dùng được, nhưng bạn nên chuẩn bị tinh thần gặp vài trường hợp phải cập nhật driver hoặc đổi thiết lập mới chạy đúng, nhất là với cảnh có volumetric.</p>

<p>Máy Mac chip Apple chạy qua Metal. Lợi thế thật của nó là bộ nhớ dùng chung: không có một ngưỡng VRAM riêng để tràn, nên cảnh nặng ít gặp lỗi hết bộ nhớ hơn. Mặt bất lợi là tốc độ render thuần thường còn sau card NVIDIA cùng tầm giá. Nếu bạn đã có máy Mac thì cứ học trên đó, đừng đổi máy vì Blender.</p>

<figure>
  <img src="assets/aston-dbx-goc-cao-key-visual.webp" alt="Key visual xe Aston Martin DBX render bằng Blender với vật liệu sơn bóng và phản chiếu môi trường" loading="lazy" width="1800" height="1013">
  <figcaption><strong>Key visual xe trong dự án Aston Martin DBX.</strong> Vật liệu sơn bóng nhiều lớp và phản chiếu môi trường là nhóm cảnh ăn VRAM nhanh nhất, nên đây là loại việc nên lấy làm cảnh thử khi đo máy.</figcaption>
</figure>

<h2>Thứ ít người nhắc: màn hình</h2>

<p>Nếu bạn làm hình ảnh thương mại, màn hình sai màu là vấn đề nghiêm trọng hơn card yếu. Bạn chỉnh ánh sáng và màu theo cái mình thấy, nên màn ám xanh hoặc quá sáng nghĩa là mọi quyết định màu của bạn đều lệch, và khách sẽ thấy khác hẳn.</p>

<p>Không cần màn đắt tiền. Cần một màn có thể hiệu chuẩn và một lần hiệu chuẩn tử tế. Đây cũng là khoản dễ bị bỏ sót nhất khi người ta dồn hết ngân sách vào card.</p>

<h2>Máy tính xách tay hay để bàn?</h2>

<p>Cùng tầm tiền, máy để bàn mạnh hơn đáng kể và tản nhiệt tốt hơn. Laptop render lâu sẽ giảm xung để hạ nhiệt, nghĩa là con số trên giấy không phải con số bạn nhận được. Chọn laptop khi bạn thật sự cần di chuyển, không phải vì "cho tiện".</p>

<p>Nếu buộc phải chọn laptop, ưu tiên máy có VRAM cao hơn là máy có điểm chuẩn cao, và luôn render khi cắm sạc. Rất nhiều máy hạ hiệu năng GPU khi chạy pin, nên bài thử của bạn phải làm trong đúng điều kiện bạn sẽ làm việc.</p>

<h2>Ba cách tiết kiệm không cần mua gì</h2>

<ul>
<li><strong style="color:#fff;">Render nháp ở độ phân giải thấp.</strong> Kiểm tra ánh sáng và bố cục ở 50% là đủ; chỉ render đủ kích thước ở bản cuối.</li>
<li><strong style="color:#fff;">Dùng EEVEE để căn chỉnh.</strong> Dựng ánh sáng ở EEVEE cho nhanh, chuyển Cycles ở bước cuối.</li>
<li><strong style="color:#fff;">Giảm texture khi làm việc.</strong> Texture 4K trong lúc dựng là lãng phí VRAM; chỉ bật lên ở bản render cuối.</li>
</ul>

<p>Thêm hai cách nữa khi cảnh đã nặng: render theo lớp rồi ghép ở hậu kỳ, thay vì ép máy làm một cú một; và cắt bớt số lần nảy sáng ở những vật liệu không ai nhìn kỹ. Cách thứ hai là chỗ tiết kiệm nhiều nhất mà ít ai chịu làm, vì nó đòi bạn biết cảnh của mình đang tốn ở đâu. Nếu bạn muốn học phần này cho có hệ thống thay vì mò, nội dung đó nằm trong một <a href="blog-khoa-hoc-render.html">khoá học render</a> tử tế.</p>

<h2>Danh sách kiểm tra trước khi bỏ tiền nâng cấp</h2>

<ul>
<li>Bạn đã chạy phép thử mười phút ở trên và biết chính xác VRAM hay RAM đầy trước chưa?</li>
<li>Bạn đã thử hết các cách cắt thời gian render ở mức thiết lập chưa, hay chỉ mới nghe nói máy yếu?</li>
<li>Trong ba tháng gần nhất, bạn có cảnh nào thật sự không render nổi, hay chỉ là render lâu hơn mức bạn muốn?</li>
<li>Bạn đang chờ nhiều hơn làm, hay đang làm nhiều hơn chờ? Chỉ trường hợp đầu mới đáng nâng cấp.</li>
<li>Nếu nâng, bạn đã tính cả màn hình và ổ lưu trữ vào ngân sách, hay dồn hết vào card?</li>
<li>Khoản tiền này nếu dùng để học thay vì mua máy thì đổi được gì? So thẳng hai phương án trước khi quyết.</li>
<li>Máy mới có chỗ nâng tiếp không, hay một năm sau phải đổi cả bộ?</li>
</ul>

<h2>Nâng máy hay nâng kỹ năng: so bằng cùng một đơn vị</h2>

<p>Đây là phần hay bị bỏ qua. Một khoản tiền nâng card thường tương đương một chặng học có người sửa bài, nên hai phương án đó đáng được đặt cạnh nhau chứ không phải nằm ở hai ngăn khác nhau trong đầu. Nếu bạn còn đang cân nhắc chặng học nào, bản tổng hợp cách <a href="blog-chon-khoa-hoc-3d-blender.html">chọn khoá học 3D Blender</a> đặt bốn trục so sánh cạnh nhau, trong đó có cả yêu cầu máy móc của từng mảng.</p>

<p>Nguyên tắc đơn giản: nếu hình của bạn chưa đủ tốt để bán được, nâng kỹ năng trước. Nếu hình đã đủ tốt mà bạn không giao kịp hạn vì thời gian render, nâng máy trước. Cách bóc tách các khoản khi học nằm ở bài <a href="blog-hoc-phi-khoa-hoc-blender.html">học phí khoá học Blender</a>.</p>

<p>Khi đã nhận việc thật, máy chuyển từ chi phí sang biến số trong giá. Thời gian render là một dòng có thật trong <a href="blog-bao-gia-dung-3d-san-pham.html">báo giá dựng 3D sản phẩm</a>, vì nó quyết định bạn nhận được mấy việc trong một tháng. Đó cũng là lý do một <a href="dich-vu.html">dịch vụ render 3D sản phẩm</a> làm thường xuyên thì khoản đầu tư phần cứng hoàn lại nhanh hơn nhiều so với lúc còn học.</p>

<h2>Hỏi đáp về cấu hình máy học Blender</h2>

<p class="faq-q">Cấu hình máy học Blender tối thiểu là gì?</p>
<p>Một máy có card rời bất kỳ từ 6GB VRAM, 16GB RAM và một ổ SSD là đủ để đi hết phần modeling, vật liệu và ánh sáng cơ bản, tức là khoảng nửa năm đầu học. Máy không có card rời vẫn mở và dựng hình được, chỉ chậm hơn ở viewport và render lâu hơn nhiều. Trong nửa năm đầu, thứ chặn bạn lại gần như luôn là kỹ năng chứ không phải phần cứng.</p>

<p class="faq-q">Máy yếu có học Blender được không?</p>
<p>Được, và đây là câu trả lời thật chứ không phải câu động viên. Toàn bộ phần dựng hình, UV, dựng vật liệu và căn ánh sáng đều làm được trên máy yếu nếu bạn chịu tắt subdivision khi làm việc, ẩn thứ chưa dùng và render nháp ở độ phân giải thấp. Chỗ máy yếu thật sự chặn bạn là render bản cuối của cảnh nặng, và chỗ đó tới muộn hơn bạn tưởng.</p>

<p class="faq-q">Nên nâng GPU hay RAM trước?</p>
<p>Nâng cái nào đầy trước. Mở cảnh nặng nhất bạn đang có, render một lần, rồi xem dung lượng bộ nhớ card và RAM hệ thống trong lúc render. Nếu bộ nhớ card tiến sát giới hạn thì nâng GPU trước, vì tràn VRAM làm thời gian render đội lên nhiều lần. Nếu RAM gần đầy mà card còn thừa thì nâng RAM trước, rẻ hơn nhiều. Nếu cả hai còn thừa mà render vẫn lâu thì vấn đề ở thiết lập render, không ở phần cứng.</p>

<p class="faq-q">Laptop có làm được việc 3D thương mại không?</p>
<p>Làm được, nhưng cùng tầm tiền thì máy để bàn mạnh hơn đáng kể và chịu được render dài. Laptop render lâu sẽ giảm xung để hạ nhiệt, nên con số trên trang thông số không phải con số bạn nhận được sau hai mươi phút render. Chọn laptop khi bạn thật sự cần di chuyển, và nếu chọn thì ưu tiên máy có VRAM cao hơn là máy có điểm chuẩn cao.</p>

<p class="faq-q">Máy Mac học Blender có ổn không?</p>
<p>Ổn cho học và cho việc sản phẩm vừa phải. Blender chạy Cycles trên chip Apple qua Metal, và bộ nhớ dùng chung của máy Mac là một lợi thế thật với cảnh nặng vì không có cái ngưỡng VRAM riêng để tràn. Mặt bất lợi là tốc độ render thuần thường còn sau card NVIDIA cùng tầm giá, và một số add-on cộng đồng vẫn ưu tiên Windows. Nếu bạn đã có máy Mac, cứ học trên đó, đừng đổi máy vì Blender.</p>

<hr class="hr">

<p>Tóm lại, cấu hình máy học Blender 3D nên bắt đầu bằng máy đang có. Khi nào bạn thấy mình <em>chờ</em> nhiều hơn <em>làm</em>, lúc đó nâng cấp, và nâng đúng cái đầy trước, thường là GPU. Còn nếu vấn đề là hình chưa đẹp thì máy mới không giải quyết được; cái cần xem lại là ánh sáng, xem bài <a href="blog-5-loi-lighting.html">học lighting trong Blender</a>.</p>

<p>Ba cách tiết kiệm ở trên nằm trong checklist render của <a href="cam-nang.html">cẩm nang Blender</a>, tải về để cạnh máy lúc làm thì đỡ phải nhớ. Nếu bạn vẫn không chắc máy đang có đủ cho mảng mình nhắm tới, phần mô tả hai hệ ở trang <a href="khoa-hoc.html">khoá học 3D Blender</a> ghi rõ cấu hình tối thiểu cho từng hệ.</p>

<p>Bước đi tiếp cụ thể: chạy phép thử mười phút ở trên với cảnh nặng nhất bạn có, ghi lại hai con số, rồi đối chiếu với bảng tham khảo theo giai đoạn. Nếu kết quả cho thấy máy vẫn đủ, bạn vừa tiết kiệm được một khoản và biết nên dồn thời gian vào đâu.</p>
""",
    },
    {
        "slug": "tu-hoc-blender-hay-hoc-kem",
        "title": "Tự học Blender hay học kèm 3D? So sánh thẳng thắn",
        "desc": "Tự học Blender miễn phí và nhiều người thành công. Vậy học kèm 3D Blender đáng tiền khi nào, lãng phí khi nào? Phân tích thẳng từ người đang dạy.",
        "tag": "Định hướng",
        "date": "2026-10-06",
        "date_vn": "06/10/2026",
        "read": "11 phút đọc",
        "thumb": "assets/blog-thumb-tu-hoc-blender-hay-hoc-kem.webp",
        "faq": [
            ('Tự học Blender có xin được việc không?',
             'Được. Không ai hỏi bằng, người ta xem portfolio. Nhưng tự học thường mất lâu hơn để đạt mức portfolio đủ thuyết phục, vì phần lâu nhất không phải học kỹ thuật mà là tự nhận ra bài mình còn thiếu gì.'),
            ('Học kèm 3D Blender online có kém hơn ngồi cạnh nhau không?',
             'Khác biệt nhỏ, vì bài nộp là file và ảnh, gửi đi rất nhanh. Phần quyết định là người kèm có mở được file của bạn và sửa trực tiếp trong đó không, và buổi học có được ghi hình để bạn xem lại không.'),
            ('Đã tự học một năm rồi, học kèm có bị trùng lặp không?',
             'Thường là không, nếu bạn nói rõ trình độ từ đầu và người kèm chịu bỏ qua phần nền. Đây cũng là lý do kèm riêng hoặc gia sư theo buổi hợp với người đã tự học hơn là lớp nhóm có giáo trình cố định.'),
            ('Cần bao nhiêu buổi thì thấy khác?',
             'Ước lượng bốn tới sáu buổi, với điều kiện giữa hai buổi bạn có làm bài mới. Nếu sau sáu buổi bạn vẫn không tự chẩn đoán được lỗi của chính mình, vấn đề nằm ở cách dạy hoặc ở lượng bài bạn làm, không nằm ở số buổi.'),
            ('Không có tiền học thì nên làm gì trước?',
             'Lấy một vật thể thật trên bàn, dựng lại ba lần trong ba tuần, mỗi lần tự so với ảnh gốc và ghi ra ba chỗ lệch. Cách này rèn đúng cái mà học kèm bán cho bạn, chỉ chậm hơn. Phần nền để làm việc đó có trong cẩm nang Blender 3D, tải miễn phí, không cần đăng ký khoá nào.'),
        ],
        "body": """
<p class="lead">Câu trả lời ngắn: tự học đủ để bạn đi hết phần nền, còn học kèm 3D Blender chỉ đáng tiền khi bạn đã có bài nộp và bắt đầu đứng yên. Nếu bạn chưa mở Blender bao giờ, chưa cần trả đồng nào. Nếu bạn đã học vài tháng mà chất lượng không nhích, phần dưới đây là chỗ để đọc.</p>

<p>Tôi đang bán khoá học, nên bạn có quyền nghi ngờ bài này. Vì vậy tôi bắt đầu bằng phần bất lợi cho mình: rất nhiều người tự học Blender thành công, hoàn toàn miễn phí, và bạn có thể là một trong số đó.</p>

<h2>Tự học được gì</h2>

<p>Blender là phần mềm miễn phí có cộng đồng dạy học tốt nhất trong ngành 3D. Tài nguyên chất lượng cao, miễn phí, nhiều tới mức không xem hết. Riêng khoản tài liệu, bạn không thiếu gì. Muốn biết phần không mất tiền đưa bạn tới đâu rồi dừng lại, bài <a href="blog-khoa-hoc-blender-mien-phi.html">khoá học Blender miễn phí</a> vạch rõ ranh giới đó kèm lộ trình tám tuần.</p>

<p>Nếu bạn nghiêng về phía có người kèm, bước tiếp theo không phải chọn chỗ mà chọn hình thức: bài <a href="blog-hoc-kem-3d.html">học kèm 3D</a> tách năm hình thức đang phổ biến kèm danh sách kiểm tra trước khi đóng tiền buổi đầu.</p>

<p>Người tự học tốt thường có ba đặc điểm: kỷ luật ngồi đều mà không cần ai nhắc, khả năng tự đánh giá bài mình khá chính xác, và kiên nhẫn với việc thử sai. Nếu bạn có đủ ba thứ đó, tự học là lựa chọn đúng, và tôi nói thật lòng.</p>

<p>Nhóm tự học tốt cũng thường biết khai thác tài liệu nặng hơn tutorial. Ví dụ rõ nhất là <a href="blog-kho-hau-truong-overgrown-blender-studio.html">học Blender qua nhật ký sản xuất</a> của một ê-kíp làm phim thật, nơi bạn thấy cả phương án bị loại chứ không chỉ phương án đúng.</p>

<h2>Tự học mắc ở đâu</h2>

<p>Vấn đề của tự học không nằm ở thiếu thông tin. Nằm ở ba chỗ khác:</p>

<h3>Không biết mình sai ở đâu</h3>
<p>Đây là cái kẹt lớn nhất. Bạn nhìn render của mình, thấy "chưa đã", nhưng không chỉ ra được vì sao. Không chỉ ra được thì không sửa được, và bạn lặp lại cùng một lỗi qua hàng chục bài.</p>

<h3>Không biết thứ tự học</h3>
<p>YouTube gợi ý theo lượt xem, không theo trình độ của bạn. Nhiều người học vật liệu nâng cao trước khi biết đặt đèn, rồi kết luận mình không có năng khiếu. Tôi có viết riêng về <a href="blog-lo-trinh-tu-hoc-blender.html">lộ trình tự học Blender</a> và vì sao đảo thứ tự lại hại.</p>

<p>Chọn sai nhánh còn tốn hơn đảo sai thứ tự. Bài <a href="blog-hoc-kem-1-1-do-hoa.html">học kèm 1 kèm 1 đồ hoạ</a> có bảng so sánh bốn nhánh theo số giờ tự làm cần có và theo độ đều của đơn ở thị trường Việt Nam.</p>

<h3>Không ai dạy phần ngoài phần mềm</h3>
<p>Báo giá thế nào, nhận brief ra sao, file phải chia thế nào để sửa nhanh, trình bày một shot ra sao để người duyệt hiểu ngay. Không có video nào dạy mấy thứ này, vì chúng đến từ việc làm job thật và va vấp.</p>

<figure>
  <img src="assets/vplas-exploded-view-blender.jpg" alt="Ảnh render tách rời linh kiện thiết bị VPLAS dựng bằng Blender, hard-surface, bo mạch, vỏ kim loại" loading="lazy" width="1600" height="900">
  <figcaption><strong>Shot tách rời linh kiện, dự án VPLAS.</strong> Loại shot này không khó về kỹ thuật. Khó ở chỗ sắp xếp sao cho người xem đọc được thứ tự lắp ráp. Đây là quyết định thẩm mỹ, và là thứ khó tự học nhất.</figcaption>
</figure>

<h2>Học kèm 3D Blender gồm mấy hình thức</h2>

<p>Nói "học kèm" là nói gộp bốn thứ rất khác nhau về giá và về tác dụng. Biết mình đang cần cái nào thì đỡ trả tiền cho cái mình không dùng.</p>

<h3>Kèm 1 kèm 1</h3>
<p>Một người dạy, một người học, toàn bộ buổi dành cho bài của bạn. Đắt nhất trên mỗi giờ, nhưng hiệu quả nhất ở giai đoạn đã mắc kẹt, vì không có phút nào bị chia cho người khác. Phần chi tiết hơn về cách một buổi nên diễn ra nằm ở bài <a href="blog-hoc-blender-kem-1-1.html">học kèm 1 kèm 1 Blender</a>.</p>

<h3>Lớp nhóm nhỏ</h3>
<p>Khoảng năm tới mười người, có giáo trình, có bài nộp theo tuần. Rẻ hơn kèm riêng, và phần nghe người khác bị sửa bài thực sự có giá trị, vì bạn thấy được những lỗi mình chưa kịp mắc. Nhược điểm là nhịp lớp không chờ bạn.</p>

<h3>Gia sư Blender theo buổi</h3>
<p>Không giáo trình, bạn mang vấn đề tới, trả tiền theo giờ. Hợp với người đang tự học và chỉ cần gỡ đúng một chỗ, chẳng hạn topology một chi tiết khó hoặc một cảnh render chậm bất thường. Với trường hợp sau, nên loại nguyên nhân phần cứng ra trước bằng phép thử trong bài <a href="blog-cau-hinh-may-hoc-blender.html">cấu hình máy học Blender</a>, để không trả tiền giờ cho một vấn đề của cái card. Không hợp nếu bạn còn chưa biết mình thiếu gì, vì lúc đó tiền giờ sẽ trôi vào việc chẩn đoán. Ranh giới giữa hai trường hợp đó, cùng cách kiểm tra người dạy trước buổi đầu, được viết kỹ trong bài <a href="blog-gia-su-blender.html">gia sư Blender</a>.</p>

<h3>Kèm theo dự án</h3>
<p>Bạn làm một shot hoàn chỉnh, người kèm đi cùng từ brief tới file giao. Đây là hình thức giống việc thật nhất và cũng là cách nhanh nhất để có một bài portfolio dùng được. Cách gộp nhiều shot như vậy thành một bộ bốn tới sáu món nằm ở bài <a href="blog-kem-1-1-lam-portfolio-3d.html">kèm 1 kèm 1 làm portfolio 3D</a>. Hai hệ chuyên sâu theo hướng sản phẩm và hướng automotive đang mô tả ở trang <a href="khoa-hoc.html">khoá học 3D Blender</a>, xem để biết một lộ trình đầy đủ gồm những chặng nào.</p>

<h2>So sánh trực tiếp</h2>

<div class="table-wrap">
<table>
<thead><tr><th></th><th>Tự học</th><th>Có người kèm</th></tr></thead>
<tbody>
<tr><td>Chi phí</td><td>Gần như 0</td><td>Vài triệu đến vài chục triệu</td></tr>
<tr><td>Thời gian tới portfolio dùng được</td><td>Thường 1 đến 2 năm</td><td>Thường 6 đến 12 tháng</td></tr>
<tr><td>Rủi ro lớn nhất</td><td>Đi sai hướng nhiều tháng mà không biết</td><td>Chọn nhầm người dạy</td></tr>
<tr><td>Phần kỹ năng nghề</td><td>Phải tự va vấp mà học</td><td>Được truyền lại trực tiếp</td></tr>
<tr><td>Tốc độ phát hiện lỗi của mình</td><td>Tính bằng tuần hoặc tháng</td><td>Tính bằng buổi</td></tr>
<tr><td>Yêu cầu kỷ luật</td><td>Rất cao, không ai nhắc</td><td>Vừa, có nhịp bài nộp giữ chân</td></tr>
<tr><td>Phù hợp với</td><td>Người kỷ luật cao, không gấp</td><td>Người cần đi nhanh, hoặc đã mắc kẹt</td></tr>
</tbody>
</table>
</div>

<p>Hai dòng thời gian trong bảng là ước lượng từ những người tôi quan sát được, không phải số liệu khảo sát. Khoảng dao động thật rộng hơn nhiều, và nó phụ thuộc gần như hoàn toàn vào số giờ bạn ngồi mỗi tuần. Bài <a href="blog-hoc-blender-3d-bao-lau.html">học Blender 3D bao lâu</a> bóc kỹ hơn từng mốc.</p>

<h2>Học phí gồm những khoản nào</h2>

<p>Đừng so hai khoá bằng con số tổng. Một khoá mười triệu có hai mươi lần chữa bài rẻ hơn một khoá sáu triệu chỉ có bốn lần, dù nhìn vào giá thì ngược lại. Cách bóc hợp lý hơn là chia học phí cho số lần bài của bạn thật sự được một người có nghề ngồi xem và nói đúng chỗ sai.</p>

<p>Những khoản thường bị gộp vào mà bạn nên tách ra để hỏi riêng:</p>

<ul>
<li><strong style="color:#fff;">Số lần chữa bài,</strong> và ai chữa. Giảng viên chính hay trợ giảng là hai giá trị khác nhau.</li>
<li><strong style="color:#fff;">Bản ghi buổi học của chính bạn</strong> có được giữ không, giữ bao lâu.</li>
<li><strong style="color:#fff;">Phản hồi giữa hai buổi</strong> có hay không. Đây là khoản chênh lệch lớn mà ít nơi nói rõ.</li>
<li><strong style="color:#fff;">Tài nguyên kèm theo:</strong> model mẫu, HDRI, file dự án mở ra xem được.</li>
<li><strong style="color:#fff;">Thời gian truy cập</strong> sau khi khoá kết thúc.</li>
</ul>

<p>Bộ tiêu chí đầy đủ hơn, gồm cả những lời quảng cáo nên bỏ qua, nằm ở bài <a href="blog-khoa-hoc-blender-3d-o-viet-nam.html">khoá học Blender 3D ở Việt Nam</a>. Nếu phần bạn còn yếu là dựng hình chứ không phải ánh sáng, đọc <a href="blog-khoa-hoc-modeling-3d.html">khoá học modeling 3D</a> trước để biết mình nên trả tiền cho chặng nào.</p>

<h2>Khi nào bỏ tiền học là hợp lý</h2>

<ul>
<li>Bạn đã tự học vài tháng và <strong style="color:#fff;">cảm thấy đứng yên</strong>, làm được thêm thứ mới nhưng chất lượng không nhích.</li>
<li>Bạn cần <strong style="color:#fff;">đi nhanh vì lý do cụ thể</strong>: chuyển nghề, có deadline, đang cần portfolio để ứng tuyển.</li>
<li>Bạn biết mình <strong style="color:#fff;">không giữ được kỷ luật khi học một mình</strong>, điều này không có gì đáng xấu hổ, đa số là vậy.</li>
<li>Bạn <strong style="color:#fff;">đã có bài nộp</strong> nhưng không ai cho bạn một nhận xét nào ngoài "đẹp đó".</li>
</ul>

<h2>Khi nào chưa nên</h2>

<ul>
<li>Bạn <strong style="color:#fff;">chưa mở Blender bao giờ</strong>. Học miễn phí một tháng trước đã, để chắc mình thật sự thích công việc này.</li>
<li>Bạn kỳ vọng khoá học <strong style="color:#fff;">thay bạn luyện tập</strong>. Không có khoá nào làm được điều đó.</li>
<li>Học phí <strong style="color:#fff;">ảnh hưởng tới sinh hoạt của bạn</strong>. Nghề này không đi đâu mất; học sau vẫn kịp.</li>
<li>Bạn <strong style="color:#fff;">chưa biết mình muốn đi hướng nào</strong>. Chọn sai hướng chuyên sâu thì tiền học thành tiền thử.</li>
</ul>

<blockquote><p>Tiền học không mua kỹ năng. Nó mua thời gian, cụ thể là mấy tháng bạn sẽ mất để tự nhận ra điều một người có kinh nghiệm chỉ trong mười phút.</p></blockquote>

<figure>
  <img src="assets/insta360-gimbal-hoc-vien-loc.jpg" alt="Bài hard-surface của học viên Lộc, dựng gimbal Insta360 bằng Blender, thân máy đen và tay cầm trên nền sáng" loading="lazy" width="1600" height="900">
  <figcaption><strong>Bài hard-surface của học viên Lộc, gimbal Insta360.</strong> Mức hoàn thiện này không đến từ một buổi học nào cả. Nó đến từ việc cùng một vật thể được dựng lại ba lần, mỗi lần sau khi nghe đúng một câu về chỗ sai.</figcaption>
</figure>

<h2>Nếu chọn học, hỏi ba câu này trước</h2>

<ol>
<li><strong style="color:#fff;">Người dạy có đang làm job thật không?</strong> Người chỉ dạy mà không làm sẽ dạy những thứ đúng của năm năm trước. Xem tác phẩm gần đây của chính người đứng lớp, không phải brochure của trung tâm.</li>
<li><strong style="color:#fff;">Bài của tôi được sửa như thế nào?</strong> "Có hỗ trợ" là câu vô nghĩa. Hỏi cụ thể: sửa mấy lần, ai sửa, phản hồi dạng gì.</li>
<li><strong style="color:#fff;">Kết thúc khoá tôi cầm về cái gì?</strong> Câu trả lời tốt là một danh sách sản phẩm cụ thể, không phải một danh sách bài giảng.</li>
</ol>

<p>Ba câu này áp dụng cho mọi khoá học, kể cả của tôi. Nếu ai không trả lời được rõ ràng, đó là câu trả lời rồi. Muốn thấy mức hoàn thiện mà khách thật thường yêu cầu, xem vài shot ở trang <a href="dich-vu.html">dịch vụ render 3D sản phẩm</a>, rồi so với bài gần nhất của bạn. Khoảng cách đó chính là thứ bạn đang cân nhắc trả tiền để rút ngắn.</p>

<h2>Danh sách kiểm tra trước khi quyết định</h2>

<p>Đánh dấu từng dòng. Thiếu quá hai dòng thì hoãn một tuần, không mất gì cả.</p>

<ul>
<li>Đã tự chạy Blender ít nhất bốn tuần và có ít nhất ba bài hoàn chỉnh.</li>
<li>Viết ra được bằng một câu mình đang kẹt ở đâu, không phải "muốn giỏi hơn".</li>
<li>Đã biết mình cần hình thức nào trong bốn hình thức ở trên.</li>
<li>Đã xem tác phẩm gần đây của chính người sẽ kèm mình.</li>
<li>Đã biết số buổi, số bài nộp và số lần được chữa bài.</li>
<li>Đã tính học phí chia cho số lần chữa bài, và thấy con số đó chấp nhận được.</li>
<li>Đã hỏi về bản ghi buổi học và phản hồi giữa hai buổi.</li>
<li>Không bị hối phải chốt trong hôm nay.</li>
</ul>

<h2>Hỏi đáp nhanh</h2>

<p class="faq-q">Tự học Blender có xin được việc không?</p>
<p>Được. Không ai hỏi bằng, người ta xem portfolio. Nhưng tự học thường mất lâu hơn để đạt mức portfolio đủ thuyết phục, vì phần lâu nhất không phải học kỹ thuật mà là tự nhận ra bài mình còn thiếu gì.</p>

<p class="faq-q">Học kèm 3D Blender online có kém hơn ngồi cạnh nhau không?</p>
<p>Khác biệt nhỏ, vì bài nộp là file và ảnh, gửi đi rất nhanh. Phần quyết định là người kèm có mở được file của bạn và sửa trực tiếp trong đó không, và buổi học có được ghi hình để bạn xem lại không.</p>

<p class="faq-q">Đã tự học một năm rồi, học kèm có bị trùng lặp không?</p>
<p>Thường là không, nếu bạn nói rõ trình độ từ đầu và người kèm chịu bỏ qua phần nền. Đây cũng là lý do kèm riêng hoặc gia sư theo buổi hợp với người đã tự học hơn là lớp nhóm có giáo trình cố định.</p>

<p class="faq-q">Cần bao nhiêu buổi thì thấy khác?</p>
<p>Ước lượng bốn tới sáu buổi, với điều kiện giữa hai buổi bạn có làm bài mới. Nếu sau sáu buổi bạn vẫn không tự chẩn đoán được lỗi của chính mình, vấn đề nằm ở cách dạy hoặc ở lượng bài bạn làm, không nằm ở số buổi.</p>

<p class="faq-q">Không có tiền học thì nên làm gì trước?</p>
<p>Lấy một vật thể thật trên bàn, dựng lại ba lần trong ba tuần, mỗi lần tự so với ảnh gốc và ghi ra ba chỗ lệch. Cách này rèn đúng cái mà học kèm bán cho bạn, chỉ chậm hơn. Phần nền để làm việc đó có trong <a href="cam-nang.html">cẩm nang Blender 3D</a>, tải miễn phí, không cần đăng ký khoá nào. Cách đọc một cuốn tài liệu sao cho không bỏ cuộc giữa chừng nằm ở bài <a href="blog-giao-trinh-blender-tieng-viet.html">chọn giáo trình Blender tiếng Việt</a>.</p>

<hr class="hr">

<p>Bước tiếp theo cụ thể: nếu bạn chưa biết mình đang ở chặng nào, mở <a href="khoa-hoc.html">lộ trình hai hệ ở trang khoá học</a> và đọc mô tả đầu vào của từng chặng, chỗ nào bạn thấy quen là chỗ bạn đang đứng. Nếu bạn vẫn muốn tự học thêm một thời gian, tải <a href="cam-nang.html">cẩm nang Blender 3D</a> và cứ nhắn cho tôi mô tả chỗ kẹt. Tôi trả lời được thì trả lời, không thì chỉ bạn chỗ tìm, không cần đăng ký gì cả.</p>
""",
    },
    {
        "slug": "khoa-hoc-blender-3d-o-viet-nam",
        "title": "Khoá học Blender 3D ở Việt Nam: chọn sao cho đúng",
        "desc": "Chọn khoá học Blender 3D ở Việt Nam: bốn loại khoá đang có, học phí gồm những khoản nào, bảy câu nên hỏi trước khi đóng tiền và quảng cáo nên bỏ qua.",
        "tag": "Định hướng",
        "date": "2026-09-26",
        "date_vn": "26/09/2026",
        "read": "12 phút đọc",
        "thumb": "assets/blog-thumb-khoa-hoc-blender-3d-o-viet-nam.webp",
        "faq": [
            ("Học phí khoá học Blender ở Việt Nam khoảng bao nhiêu?",
             "Theo quan sát của chúng tôi: khoá quay sẵn vài triệu, lớp nhóm có chữa bài vài chục triệu cho chương trình dài, kèm riêng tính theo giờ và đắt nhất. Đây là ước lượng. Hãy hỏi số buổi và số lần chữa bài rồi chia ra, con số đó mới so sánh được."),
            ("Khoá học 3D online có kém hơn học trực tiếp tại TPHCM không?",
             "Với 3D thì không. Toàn bộ công việc diễn ra trên màn hình, và buổi học online ghi hình lại được. Học trực tiếp hơn ở kỷ luật và quan hệ nghề nghiệp, không hơn ở chất lượng dạy."),
            ("Máy yếu có nên đợi nâng cấp rồi mới học Blender?",
             "Không cần. Giai đoạn đầu bạn làm cảnh nhỏ, máy phổ thông chạy được. Chúng tôi có bài riêng về cấu hình máy học Blender và mốc nào thì nâng cấp mới đáng."),
            ("Học xong một khoá là đủ để nhận job chưa?",
             "Thường là chưa. Khoá học đưa bạn tới chỗ làm xong một shot có hướng dẫn. Job đầu tiên thường tới sau vài shot bạn tự làm từ đầu tới cuối, và sau khi bạn đã sửa lại chúng vài lần theo góp ý."),
        ],
        "body": """
<p class="lead">Gõ "khoá học Blender 3D" bây giờ ra vài chục kết quả, cái nào cũng hứa đi làm được sau ba tháng. Câu trả lời ngắn: ở Việt Nam đang có bốn loại khoá, giá chênh nhau hàng chục lần, và thứ duy nhất đáng so sánh là số lần bài của bạn được người có nghề ngồi sửa. Bài này không kể tên ai. Nó đưa bạn bộ tiêu chí để tự chấm, và nói thẳng khi nào bạn chưa cần đóng tiền cho ai cả.</p>

<h2>Ở Việt Nam đang có mấy loại khoá</h2>

<p>Gom lại thì chỉ có bốn nhóm, và mỗi nhóm giải quyết một vấn đề khác nhau. Chọn sai nhóm là lý do phổ biến nhất khiến người học thấy tiền bỏ ra không đổi được gì. Bảng đối chiếu nhanh bốn nhóm này, kèm gợi ý nên đọc tiếp bài nào, nằm ở trang tổng hợp <a href="blog-khoa-hoc-3d-blender.html">khoá học 3D Blender</a>.</p>

<h3>Khoá quay sẵn, học theo video</h3>
<p>Rẻ nhất, học lúc nào cũng được. Điểm yếu nằm ở chỗ không ai nhìn bài của bạn. Bạn xem giảng viên làm một cảnh đẹp, làm theo ra cảnh gần giống, rồi tự mở một dự án của riêng mình và bế tắc, vì phần khó không nằm ở thao tác mà ở quyết định.</p>
<p>Nhóm này hợp với người đã biết tự đánh giá tác phẩm của mình, hoặc chỉ cần bổ một mảng cụ thể như khoá học render hay khoá học modeling 3D.</p>

<h3>Lớp theo nhóm, có buổi chữa bài</h3>
<p>Phổ biến nhất và cũng là lựa chọn hợp lý cho đa số người mới. Có lịch cố định nên bạn khó bỏ giữa chừng, có bạn học để so sánh tiến độ. Chất lượng phụ thuộc gần như hoàn toàn vào việc giảng viên dành bao nhiêu thời gian cho từng bài nộp. Nếu bạn xuất phát từ con số 0, xem thêm một <a href="blog-khoa-hoc-blender-3d-cho-nguoi-moi.html">khoá học Blender 3D cho người mới</a> cần đạt tới đâu sau tám tuần.</p>

<h3>Kèm riêng một kèm một</h3>
<p>Đắt nhất trên mỗi giờ, nhưng đi nhanh nhất nếu bạn đã có nền và đang mắc ở một chỗ cụ thể. Người kèm nhìn thẳng vào file của bạn, thấy cái sai trong ba phút thay vì để bạn mò ba tuần. Chúng tôi viết riêng một bài về <a href="blog-hoc-blender-kem-1-1.html">học kèm một kèm một</a>, khi nào đáng tiền và khi nào phí.</p>

<h3>Trung tâm đa ngành</h3>
<p>Dạy đủ thứ từ photoshop tới dựng phim, 3D chỉ là một môn trong danh mục. Được cái có cơ sở vật chất và giấy chứng nhận, tiện cho người cần bằng cấp để nộp hồ sơ. Điểm cần hỏi kỹ là người đứng lớp có đang làm dự án thương mại hay không, vì giáo trình đa ngành thường cập nhật chậm hơn tốc độ đổi của phần mềm.</p>

<h2>Học phí khoá học Blender gồm những khoản nào</h2>

<p>Mặt bằng chung ở Việt Nam hiện nay trải từ vài triệu cho khoá quay sẵn, tới vài chục triệu cho chương trình dài kèm chữa bài hằng tuần. Đây là ước lượng theo quan sát, không phải bảng giá, vì mỗi nơi gói nội dung một kiểu.</p>

<p>Cách so sánh công bằng nhất là bỏ qua con số tổng và tách học phí thành bốn khoản: giờ giảng, số lần bài được chữa, tài nguyên đi kèm và hỗ trợ sau khoá. Hai nơi cùng báo một mức giá có thể chênh nhau nhiều lần ở khoản thứ hai. Phần tính chi tiết theo đơn giá mỗi lần được chữa bài nằm trong bài <a href="blog-hoc-phi-khoa-hoc-blender.html">học phí khoá học Blender</a>.</p>

<div class="table-wrap">
<table>
<thead><tr><th>Cách họ nói về học phí</th><th>Nên hiểu là</th></tr></thead>
<tbody>
<tr><td>Nói rõ số buổi, số bài được chữa, ai chữa</td><td>Họ đã tính chi phí thật của việc dạy</td></tr>
<tr><td>Chỉ nhấn mạnh "ưu đãi hôm nay", giục chốt</td><td>Giá được đặt theo tâm lý, không theo nội dung</td></tr>
<tr><td>Không công bố giá, phải để lại số mới biết</td><td>Giá sẽ thay đổi theo mức độ bạn tỏ ra muốn mua</td></tr>
<tr><td>Cam kết việc làm kèm điều kiện mập mờ</td><td>Đọc kỹ phần điều kiện trước khi tin phần cam kết</td></tr>
<tr><td>Tính theo số giờ video, không nhắc tới bài nộp</td><td>Bạn đang mua một thư viện, không phải một lớp học</td></tr>
</tbody>
</table>
</div>

<figure>
  <img src="assets/mercedes-g63-canh-chay-no-phia-sau.webp" alt="Khung hình TVC 3D xe Mercedes AMG G63 dựng bằng Blender, có hiệu ứng cháy nổ và nhân vật" loading="lazy" width="1800" height="759">
  <figcaption><strong>Một khung trong TVC 3D dựng bằng Blender.</strong> Mức này không đến từ một khoá học nào cả. Nó đến từ vài trăm giờ làm lại cùng một cảnh cho tới khi ánh sáng, chuyển động và hậu kỳ khớp nhau.</figcaption>
</figure>

<h2>Bảy câu hỏi nên hỏi trước khi đóng tiền</h2>

<ol>
<li><strong style="color:#fff;">Ai đứng lớp và họ đang làm dự án gì?</strong> Xin xem sản phẩm gần nhất, có năm tháng cụ thể.</li>
<li><strong style="color:#fff;">Một bài của tôi được chữa bao nhiêu lần?</strong> Con số cụ thể, không phải chữ "hỗ trợ trọn đời".</li>
<li><strong style="color:#fff;">Chữa bài bằng hình thức nào?</strong> Nhận xét bằng chữ, vẽ đè lên hình, hay ngồi sửa trực tiếp trong file.</li>
<li><strong style="color:#fff;">Học xong tôi cầm về sản phẩm gì?</strong> Nên là danh sách shot cụ thể, đủ để dựng portfolio.</li>
<li><strong style="color:#fff;">Lớp bao nhiêu người?</strong> Trên hai mươi người mà một giảng viên thì phần chữa bài sẽ mỏng.</li>
<li><strong style="color:#fff;">Có được xem lại bài giảng không, trong bao lâu?</strong> Hỏi luôn là bản ghi buổi chữa bài của chính mình có được giữ không.</li>
<li><strong style="color:#fff;">Học viên cũ giờ đang làm gì?</strong> Xin liên hệ một hai người để hỏi trực tiếp, nơi tử tế sẽ không ngại.</li>
</ol>

<h2>Danh sách kiểm tra trước khi chuyển khoản</h2>

<p>In ra hoặc chép vào ghi chú, đánh dấu từng dòng. Thiếu quá hai dòng thì hoãn lại một tuần, không mất gì cả.</p>

<ul>
<li>Đã xem ít nhất ba tác phẩm gần đây của chính người sẽ đứng lớp, không phải của trung tâm.</li>
<li>Đã biết số buổi, thời lượng mỗi buổi và tổng số bài mình phải nộp.</li>
<li>Đã biết ai chữa bài và chữa bằng cách nào.</li>
<li>Đã xem thử một bản ghi buổi học hoặc một buổi học thử.</li>
<li>Đã đọc điều khoản hoàn tiền và điều kiện của mọi lời cam kết việc làm.</li>
<li>Đã tự chạy Blender ít nhất vài buổi và biết mình đang thiếu gì.</li>
<li>Đã tính được học phí chia cho số lần bài được chữa, và thấy con số đó chấp nhận được.</li>
<li>Không bị hối phải chốt trong hôm nay.</li>
</ul>

<blockquote><p>Một khoá học tốt không bán cho bạn kiến thức. Kiến thức nằm đầy trên mạng và miễn phí. Thứ bạn trả tiền là người chịu ngồi nhìn bài của bạn và nói đúng chỗ sai.</p></blockquote>

<h2>Những lời quảng cáo nên bỏ qua</h2>

<ul>
<li><strong style="color:#fff;">"Không cần năng khiếu, ai cũng học được."</strong> Đúng một nửa. Ai cũng học được phần thao tác, nhưng mắt nhìn thì phải luyện, và luyện thì mất thời gian.</li>
<li><strong style="color:#fff;">"Ra trường thu nhập trăm triệu."</strong> Có người đạt được, nhưng sau nhiều năm và thường nhờ nhận dự án trực tiếp chứ không phải nhờ khoá học.</li>
<li><strong style="color:#fff;">"Trọn bộ hai trăm giờ video."</strong> Số giờ video là thước đo tệ. Không ai xem hết, và xem hết cũng không đồng nghĩa làm được.</li>
<li><strong style="color:#fff;">"Cam kết đầu ra, không có việc hoàn tiền."</strong> Đọc phần điều kiện đi kèm. Thường có ràng buộc về số buổi vắng, điểm bài tập và thời hạn nộp hồ sơ, đủ để lời cam kết gần như không bao giờ phải thực hiện.</li>
</ul>

<h2>Khoá học 3D online hay khoá học 3D tại TPHCM</h2>

<p>Với 3D, online không thua trực tiếp, vì mọi thứ đều diễn ra trên màn hình. Chia sẻ màn hình cộng với ghi hình buổi học thậm chí tiện hơn: bạn xem lại được đoạn giảng viên sửa file của chính mình, đoạn đó mới là phần đắt nhất của buổi học.</p>

<p>Học trực tiếp hơn ở hai điểm: bạn khó lười khi có người ngồi cạnh, và ở TPHCM bạn gặp được người cùng nghề ngoài đời, nơi phần lớn job đầu tiên xuất hiện. Nếu nhà bạn cách lớp hơn một tiếng chạy xe, hãy trừ thẳng thời gian đó vào giờ luyện tập rồi mới quyết.</p>

<p>Phần khó nhất của hình thức từ xa không phải chất lượng bài giảng mà là giữ nhịp học hằng tuần. Bốn tiêu chí chọn lớp và cách dựng nhịp được viết riêng trong bài <a href="blog-khoa-hoc-3d-online.html">khoá học 3D online</a>.</p>

<div class="table-wrap">
<table>
<thead><tr><th>Tiêu chí</th><th>Khoá học 3D online</th><th>Học trực tiếp tại TPHCM</th></tr></thead>
<tbody>
<tr><td>Xem lại buổi học</td><td>Gần như luôn có bản ghi</td><td>Tuỳ nơi, nhiều chỗ không ghi</td></tr>
<tr><td>Thời gian di chuyển</td><td>Không</td><td>Đáng kể nếu ở xa</td></tr>
<tr><td>Kỷ luật</td><td>Phải tự giữ</td><td>Dễ hơn vì có lịch và có người</td></tr>
<tr><td>Quan hệ nghề nghiệp</td><td>Chậm hơn, qua nhóm chat</td><td>Nhanh hơn, gặp mặt trực tiếp</td></tr>
<tr><td>Máy móc</td><td>Dùng máy của bạn</td><td>Có thể dùng máy phòng học</td></tr>
</tbody>
</table>
</div>

<p>Nếu bạn đang ở Sài Gòn và cần so sánh chi tiết hơn về học phí, thời gian đi lại và cách kiểm tra một lớp, bài <a href="blog-khoa-hoc-3d-tai-tphcm.html">khoá học 3D tại TPHCM</a> đi sâu vào riêng phần chọn giữa offline và online.</p>

<h2>Khoá tổng hợp, khoá render hay khoá modeling</h2>

<p>Người mới hay bị hút vào khoá chuyên sâu vì tên nghe chuyên nghiệp. Nhưng khi chưa đi hết một quy trình từ dựng hình, vật liệu, ánh sáng tới render và hậu kỳ, bạn không có dữ kiện để biết mình yếu ở đâu, nên tiền bỏ vào một <a href="blog-khoa-hoc-render.html">khoá học render</a> riêng thường bị phí ở giai đoạn này.</p>

<p>Thứ tự hợp lý là học một khoá tổng hợp đưa bạn qua trọn một shot, làm thêm hai ba shot của riêng mình, rồi mới chọn mảng để đào sâu. Bài <a href="blog-lo-trinh-tu-hoc-blender.html">lộ trình tự học Blender</a> mô tả thứ tự bảy kỹ năng, và bài <a href="blog-hoc-blender-3d-bao-lau.html">học Blender 3D bao lâu thì nhận job đầu tiên</a> cho bạn mốc thời gian để đối chiếu xem mình đang nhanh hay chậm.</p>

<h2>Tự học một tháng trước khi đóng tiền</h2>

<p>Nếu bạn chưa mở Blender bao giờ, đừng đóng tiền vội. Dành một tháng làm theo tài liệu miễn phí, xem mình có thật sự thích ngồi hàng giờ chỉnh một khung hình hay không. Bên mình để sẵn <a href="giao-trinh-blender-co-ban.html">giáo trình Blender cơ bản</a> 35 trang cho người bắt đầu từ con số 0, và bản <a href="cam-nang.html">giáo trình Blender tiếng Việt</a> 112 trang cho bước sau, cả hai tải miễn phí và bài <a href="blog-hoc-do-hoa-3d-tu-con-so-0.html">học đồ hoạ 3D từ con số 0</a> để bạn thử trước. Trước khi tải bất kỳ tài liệu nào, nên xem qua bài <a href="blog-giao-trinh-blender-tieng-viet.html">cách chọn giáo trình Blender tiếng Việt</a> để biết cuốn nào còn dùng được với bản 4.x.</p>

<p>Sau một tháng đó, nếu bạn vẫn muốn đi tiếp mà thấy mình đang loay hoay, lúc đó tiền học mới đáng, vì bạn đã biết mình cần gì. Nếu còn phân vân giữa hai hướng, bài <a href="blog-tu-hoc-blender-hay-hoc-kem.html">tự học Blender hay học khoá có người kèm</a> phân tích kỹ hơn từng trường hợp.</p>

<p>Nếu bạn không phải người mới mà đã đi làm bằng phần mềm khác, cách tính sẽ khác hẳn, vì bạn chỉ cần học lại giao diện chứ không học lại nghề. Trường hợp hay gặp nhất, cùng mốc thời gian và bảng đối chiếu công cụ, nằm ở bài <a href="blog-chuyen-tu-3ds-max-sang-blender.html">chuyển từ 3ds Max sang Blender</a>.</p>

<h2>Sau khoá học, cái gì thật sự quyết định bạn có việc</h2>

<p>Không phải chứng chỉ. Người thuê nhìn ba thứ: portfolio có đủ shot hoàn chỉnh hay không, bạn có tự đi hết một dự án mà không cần cầm tay hay không, và bạn có giao đúng hạn hay không. Khoá học chỉ rút ngắn giai đoạn đầu.</p>

<p>Vì vậy, khi so hai khoá ngang giá, hãy chọn khoá buộc bạn nộp nhiều bài hơn, kể cả khi nghe có vẻ mệt hơn. Muốn biết mức hoàn thiện mà thị trường đang trả tiền, xem phần <a href="dich-vu.html">dịch vụ render 3D sản phẩm</a> rồi lấy các shot ở đó làm chuẩn tự chấm bài mình.</p>

<h2>Vài câu hỏi hay gặp</h2>

<p class="faq-q">Học phí khoá học Blender ở Việt Nam khoảng bao nhiêu?</p>
<p>Theo quan sát của chúng tôi: khoá quay sẵn vài triệu, lớp nhóm có chữa bài vài chục triệu cho chương trình dài, kèm riêng tính theo giờ và đắt nhất. Đây là ước lượng. Hãy hỏi số buổi và số lần chữa bài rồi chia ra, con số đó mới so sánh được.</p>

<p class="faq-q">Khoá học 3D online có kém hơn học trực tiếp tại TPHCM không?</p>
<p>Với 3D thì không. Toàn bộ công việc diễn ra trên màn hình, và buổi học online ghi hình lại được. Học trực tiếp hơn ở kỷ luật và quan hệ nghề nghiệp, không hơn ở chất lượng dạy.</p>

<p class="faq-q">Máy yếu có nên đợi nâng cấp rồi mới học Blender?</p>
<p>Không cần. Giai đoạn đầu bạn làm cảnh nhỏ, máy phổ thông chạy được. Chúng tôi có bài riêng về <a href="blog-cau-hinh-may-hoc-blender.html">cấu hình máy học Blender</a> và mốc nào thì nâng cấp mới đáng.</p>

<p class="faq-q">Học xong một khoá là đủ để nhận job chưa?</p>
<p>Thường là chưa. Khoá học đưa bạn tới chỗ làm xong một shot có hướng dẫn. Job đầu tiên thường tới sau vài shot bạn tự làm từ đầu tới cuối, và sau khi bạn đã sửa lại chúng vài lần theo góp ý.</p>

<hr class="hr">

<p>LXAM Academy có hai hệ đào tạo, nội dung và học phí công khai ở trang <a href="khoa-hoc.html">khoá học Blender 3D</a>. Bước tiếp theo gọn nhất: mở trang đó so hai hệ, rồi tải cẩm nang và làm hết bài tập trong ba tuần. Sau đó bạn sẽ tự biết mình cần khoá học hay chỉ cần thêm kỷ luật.</p>
""",
    },
    {
        "slug": "hoc-blender-kem-1-1",
        "title": "Học kèm 1 kèm 1 Blender: khi nào đáng tiền",
        "desc": "Học kèm 1 kèm 1 Blender đắt hơn lớp nhóm nhiều lần. Ai thật sự hợp, một buổi kèm tử tế diễn ra thế nào và cách thử người kèm trước khi trả tiền.",
        "tag": "Định hướng",
        "date": "2026-09-26",
        "date_vn": "26/09/2026",
        "read": "10 phút đọc",
        "thumb": "assets/blog-thumb-hoc-blender-kem-1-1.webp",
        "faq": [
            ("Học kèm 1 kèm 1 Blender giá khoảng bao nhiêu?",
             "Chúng tôi không nêu một con số cố định vì nó phụ thuộc số buổi, thời lượng và mức người kèm. Cách đọc giá hợp lý hơn là hỏi mỗi buổi gồm bao nhiêu phút sửa bài trực tiếp, có ghi hình buổi học không và có được nhận xét giữa hai buổi không. Hai lớp cùng giá mà khác ba điểm đó thì giá trị thật khác nhau rất xa."),
            ("Người chưa từng mở Blender có nên học kèm 1 kèm 1 luôn không?",
             "Thường là không nên. Giai đoạn làm quen giao diện và phím tắt thì video miễn phí dạy tốt và rẻ hơn, kèm riêng sẽ trôi vào việc chỉ nút bấm. Hợp hơn là học nền bằng một khoá cho người mới hoặc lớp nhóm, rồi dùng kèm riêng khi đã có bài nộp và bắt đầu bị mắc kẹt."),
            ("Học kèm 1 kèm 1 online có kém hơn ngồi cạnh nhau không?",
             "Với đồ hoạ 3D thì khác biệt nhỏ, vì bài nộp là file và ảnh, gửi đi rất nhanh. Phần quan trọng là người kèm có mở được file của bạn và sửa trực tiếp trong đó hay không, cùng với việc buổi học có được ghi hình để bạn xem lại. Hình thức online còn tiện hơn ở chỗ bạn giữ lại được bản ghi."),
            ("Cần bao nhiêu buổi kèm riêng thì thấy tiến bộ?",
             "Ước lượng từ các nhóm học viên đã đi qua, khoảng bốn tới sáu buổi là đủ để thấy khác biệt, với điều kiện giữa hai buổi bạn có làm bài mới. Nếu sau sáu buổi mà bạn vẫn không tự chẩn đoán được lỗi của chính mình, vấn đề nằm ở cách dạy hoặc ở lượng bài bạn làm, không nằm ở số buổi."),
            ("Kèm riêng có giúp làm portfolio 3D nhanh hơn không?",
             "Có, và đây là chặng kèm riêng phát huy rõ nhất. Ở giai đoạn hoàn thiện portfolio, mỗi nhận xét đều đắt giá vì nó quyết định một shot được giữ hay bị bỏ. Nhưng người kèm chỉ nên chỉ ra vấn đề, không làm hộ, vì portfolio có bàn tay người khác trong đó sẽ lộ ngay ở buổi phỏng vấn."),
        ],
        "body": """
<p class="lead">Học kèm 1 kèm 1 là hình thức đắt nhất tính trên mỗi giờ học, và nó chỉ xứng đáng với một nhóm người khá hẹp: người đã có nền, có bài nộp đều và đang mắc kẹt ở một chỗ mà tự mò không ra. Nếu bạn chưa từng mở Blender, kèm riêng gần như chắc chắn là lãng phí. Phần khó là biết mình thuộc nhóm nào trước khi trả tiền.</p>

<p>Bài này đưa bộ tiêu chí để bạn tự soi: kèm riêng mua cái gì, so với lớp nhóm khác ở đâu, một buổi tử tế diễn ra thế nào và làm sao thử một gia sư Blender trước khi cam kết cả khoá.</p>

<h2>Học kèm 1 kèm 1 thật ra mua cái gì</h2>

<p>Bạn không mua thêm kiến thức. Kiến thức trong một buổi kèm không nhiều hơn một video hướng dẫn tốt. Cái bạn mua là ba thứ khó kiếm ở chỗ khác.</p>

<p>Kèm một kèm một chỉ là một trong năm hình thức <a href="blog-hoc-kem-3d.html">học kèm 3D</a>. Nếu bạn còn chưa chắc hình thức nào hợp với mình, bài đó có bảng so sánh cả năm và ba câu hỏi để tự chọn trước khi nhắn cho ai.</p>

<h3>Chẩn đoán đúng chỗ đang kẹt</h3>
<p>Người có nghề nhìn render của bạn vài giây là chỉ ra được vấn đề nằm ở ánh sáng, ở vật liệu hay ở bố cục. Bạn tự mò chỗ này có khi mất vài tháng, và cái mất lớn nhất không phải thời gian mà là việc bạn tập được một thói quen sai rồi khó sửa.</p>

<h3>Thứ tự ưu tiên</h3>
<p>Một bài có thể sai mười chỗ. Sửa chín chỗ nhỏ không làm hình khá hơn, sửa đúng một chỗ lớn thì khác hẳn. Người kèm giúp bạn biết sửa cái nào trước, và quan trọng hơn là giải thích vì sao chỗ đó lớn hơn, để lần sau bạn tự xếp được thứ tự.</p>

<h3>Phần nghề nằm ngoài phần mềm</h3>
<p>Báo giá ra sao, nhận brief thế nào, chia file để sửa nhanh, trình bày một shot cho người duyệt hiểu ngay. Mấy thứ này không có trong giáo trình vì chúng đến từ việc đi làm, và chúng thường là lý do thật khiến một người tự học mãi không chuyển được sang làm có tiền.</p>

<p>Ba thứ trên không chỉ đúng với Blender. Nếu bạn còn đang cân giữa các nhánh khác nhau của ngành, bài <a href="blog-hoc-kem-1-1-do-hoa.html">học kèm 1 kèm 1 đồ hoạ</a> so sánh bốn nhánh thường gặp và nói rõ kèm riêng trả về kết quả nhanh ở nhánh nào, chậm ở nhánh nào.</p>

<figure>
  <img src="assets/porsche-911-pit-lane-toan-canh.webp" alt="Cảnh xe Porsche 911 trong pit lane dựng 3D bằng Blender, ánh sáng chiều và mặt đường ướt" loading="lazy" width="1800" height="1013">
  <figcaption><strong>Một cảnh automotive dựng bằng Blender.</strong> Người mới thường nghĩ khó ở model xe. Thực tế phần quyết định là hướng đèn, phản chiếu trên thân và độ ướt của mặt đường, và đó là những thứ dễ chỉ nhất khi ngồi cạnh nhau.</figcaption>
</figure>

<h2>Học kèm 1 kèm 1 so với lớp nhóm và tự học</h2>

<p>Ba hình thức này không thay thế nhau, chúng giải quyết ba việc khác nhau. Bảng dưới đối chiếu theo những tiêu chí mà người học thường quên hỏi.</p>

<div class="table-wrap">
<table>
<thead><tr><th></th><th>Tự học</th><th>Lớp nhóm</th><th>Kèm 1 kèm 1</th></tr></thead>
<tbody>
<tr><td>Chi phí mỗi giờ</td><td>Gần như không</td><td>Thấp</td><td>Cao nhất</td></tr>
<tr><td>Nhịp sửa bài</td><td>Không có</td><td>Theo lịch lớp, chia cho nhiều người</td><td>Toàn bộ buổi dành cho bài của bạn</td></tr>
<tr><td>Linh hoạt giờ học</td><td>Hoàn toàn</td><td>Lịch cố định</td><td>Thoả thuận theo tuần</td></tr>
<tr><td>Nội dung</td><td>Bạn tự chọn, dễ chọn sai</td><td>Giáo trình chung</td><td>Cắt theo mục tiêu của bạn</td></tr>
<tr><td>Rủi ro lớn nhất</td><td>Đi sai hướng nhiều tháng mà không biết</td><td>Bị bỏ lại khi lớp đi nhanh hơn mình</td><td>Trả giá cao cho giai đoạn chưa cần</td></tr>
<tr><td>Hợp nhất với</td><td>Giai đoạn làm quen công cụ</td><td>Giai đoạn xây nền có hệ thống</td><td>Giai đoạn phá vỡ bế tắc và hoàn thiện portfolio</td></tr>
</tbody>
</table>
</div>

<p>Đọc bảng này theo chặng sẽ đúng hơn là theo giá. Nếu bạn đang ở chặng đầu, một <a href="blog-khoa-hoc-blender-3d-cho-nguoi-moi.html">khoá học Blender 3D cho người mới</a> có lịch nộp bài sẽ cho bạn nhiều hơn với cùng số tiền. Nếu bạn muốn nhìn toàn bộ các loại khoá trước khi chọn, bài <a href="blog-khoa-hoc-3d-blender.html">khoá học 3D Blender</a> tập hợp đủ các hướng kèm tiêu chí so sánh.</p>

<h2>Ai hợp với học kèm 1 kèm 1</h2>

<ul>
<li><strong style="color:#fff;">Người đã tự học vài tháng và đang đứng yên.</strong> Có nền, có bài nộp, chỉ thiếu người soi.</li>
<li><strong style="color:#fff;">Người đi làm, giờ giấc thất thường.</strong> Lớp nhóm có lịch cố định thường bị bỏ giữa chừng vì công việc.</li>
<li><strong style="color:#fff;">Người có đích cụ thể.</strong> Cần portfolio automotive để ứng tuyển, cần làm được một dạng shot cho công ty đang làm.</li>
<li><strong style="color:#fff;">Người đã đi làm ngành khác muốn chuyển sang.</strong> Cần lộ trình rút gọn, bỏ hết phần không phục vụ mục tiêu.</li>
<li><strong style="color:#fff;">Người cần sửa một kỹ năng hẹp.</strong> Dựng hình thì ổn nhưng ánh sáng mãi không lên, hoặc ngược lại. Trường hợp này kèm riêng vài buổi rẻ hơn học lại cả khoá.</li>
</ul>

<h2>Ai chưa nên</h2>

<ul>
<li><strong style="color:#fff;">Người chưa từng mở Blender.</strong> Buổi kèm sẽ trôi vào việc chỉ nút bấm, phần đó video miễn phí làm tốt hơn và rẻ hơn.</li>
<li><strong style="color:#fff;">Người không có thời gian làm bài giữa các buổi.</strong> Kèm riêng chỉ có tác dụng khi bạn mang bài mới tới mỗi lần gặp.</li>
<li><strong style="color:#fff;">Người kỳ vọng người kèm làm hộ.</strong> Sửa hộ thì hình đẹp lên, còn bạn thì không.</li>
<li><strong style="color:#fff;">Người chưa biết mình muốn làm dòng hình nào.</strong> Kèm riêng là dao mổ, không phải bản đồ. Chưa có đích thì nên đi qua một lộ trình chung trước, xem <a href="blog-lo-trinh-tu-hoc-blender.html">lộ trình tự học Blender</a> để chọn hướng.</li>
</ul>

<h2>Một buổi kèm tử tế diễn ra thế nào</h2>

<ol>
<li><strong style="color:#fff;">Xem bài bạn làm từ buổi trước</strong>, không phải bắt đầu bằng bài giảng.</li>
<li><strong style="color:#fff;">Chỉ ra một hoặc hai vấn đề lớn nhất</strong>, kèm lý do vì sao nó lớn hơn các lỗi khác.</li>
<li><strong style="color:#fff;">Sửa trực tiếp trong file của bạn</strong> để bạn thấy thao tác, không chỉ nghe mô tả.</li>
<li><strong style="color:#fff;">Giao bài tiếp theo</strong> có mục tiêu rõ, ví dụ dựng lại cùng cảnh đó với một nguồn sáng duy nhất.</li>
<li><strong style="color:#fff;">Ghi hình buổi học</strong> để bạn xem lại đoạn sửa.</li>
</ol>

<blockquote><p>Nếu buổi kèm nào cũng bắt đầu bằng việc thầy mở slide, bạn đang trả giá lớp riêng để nghe một bài giảng chung.</p></blockquote>

<h2>Kèm 1 kèm 1 làm portfolio 3D: dùng đúng chặng</h2>

<p>Đây là chặng kèm riêng đáng tiền nhất, vì mỗi nhận xét ở đây quyết định một shot được giữ hay bị bỏ. Một portfolio sáu shot đều tay thắng một portfolio mười hai shot lệch chất lượng, và người ngoài nhìn ra chỗ lệch nhanh hơn bạn rất nhiều.</p>

<p>Việc của người kèm ở chặng này gồm bốn phần: bỏ những shot kéo mặt bằng xuống, chỉ ra shot nào còn cứu được và cứu bằng cách nào, xếp thứ tự để shot mạnh nhất đứng đầu, và soát phần kỹ thuật như độ phân giải, tỷ lệ khung và cách xuất file cho từng kênh. Phần ánh sáng chiếm nhiều thời gian nhất, nên đọc trước <a href="blog-khoa-hoc-render.html">khoá học render</a> để biết những gì sẽ bị soi.</p>

<p>Một giới hạn cần nói thẳng: người kèm không được làm hộ. Portfolio có bàn tay người khác trong đó sẽ lộ ngay khi bạn phải mở file ra giải thích ở buổi phỏng vấn hoặc khi khách yêu cầu sửa.</p>

<p>Chặng này đủ dài để tách thành một bài riêng. Bộ hồ sơ cần mấy món, chia theo tuần thế nào và ba tình huống chưa nên trả tiền nằm ở bài <a href="blog-kem-1-1-lam-portfolio-3d.html">kèm 1 kèm 1 làm portfolio 3D</a>.</p>

<h2>Cách thử một gia sư Blender trước khi trả tiền</h2>

<p>Xin một buổi thử, mang theo một bài bạn làm và đang không ưng. Đừng hỏi họ dạy gì, hãy đưa bài và xem họ phản ứng thế nào. Danh sách dưới là những thứ cần kiểm trong đúng buổi đó, còn bộ câu hỏi đầy đủ để lọc người dạy thì nằm trong bài <a href="blog-gia-su-blender.html">gia sư Blender</a>.</p>

<ul>
<li><strong style="color:#fff;">Họ chỉ ra được vấn đề bạn chưa tự thấy.</strong> Nếu họ chỉ nhắc lại những lỗi bạn đã biết, buổi học sẽ không đưa bạn đi đâu.</li>
<li><strong style="color:#fff;">Giải thích dựa trên nguyên lý, không phải cảm tính.</strong> Nghe được câu vì sao, không chỉ câu hãy kéo thông số này lên.</li>
<li><strong style="color:#fff;">Dám nói bài bạn chưa được.</strong> Người chỉ khen là người dễ chịu, không phải người giúp bạn khá lên.</li>
<li><strong style="color:#fff;">Có mở file của bạn và sửa trực tiếp.</strong> Người chỉ nhìn ảnh rồi mô tả bằng lời thường không nắm được phần quy trình.</li>
<li><strong style="color:#fff;">Cho xem bài của học viên cũ, không chỉ bài của chính họ.</strong> Người làm giỏi và người dạy giỏi là hai việc khác nhau.</li>
<li><strong style="color:#fff;">Nói rõ số buổi, thời lượng, có ghi hình hay không, có nhận xét giữa hai buổi hay không.</strong> Bốn điểm này quyết định giá trị thật của cùng một mức học phí.</li>
</ul>

<h2>Chi phí và cách tính cho hợp lý</h2>

<p>Đừng so kèm riêng với lớp nhóm theo giá mỗi giờ, vì hai thứ giải quyết hai việc khác nhau. Cách tính đúng hơn là hỏi: nếu tự mò, bạn mất bao nhiêu tháng để nhận ra cùng một điều, và mấy tháng đó đáng bao nhiêu với bạn. Với người đang cần portfolio để đổi việc, vài tháng rút ngắn thường đáng hơn khoản học phí.</p>

<p>Một cách tiết kiệm mà vẫn hiệu quả là học nền bằng tài liệu miễn phí hoặc lớp nhóm, rồi dùng kèm riêng cho giai đoạn hoàn thiện portfolio, lúc mỗi nhận xét đều đắt giá. Nếu bạn đang so lớp nhóm với kèm riêng theo mức tiền, bài <a href="blog-khoa-hoc-blender-3d-o-viet-nam.html">khoá học Blender 3D ở Việt Nam</a> có bảng đối chiếu bốn loại khoá và các khoản học phí thường gặp.</p>

<h2>Mặt bất lợi của học kèm 1 kèm 1</h2>

<p>Phần này ít ai nói nên nói ở đây. Thứ nhất, kèm riêng không có bạn học, mà nhìn bài của người cùng trình độ là một kênh học rất mạnh, nhất là để biết mình đang ở đâu. Thứ hai, nó dễ tạo thói quen dựa dẫm: có người soi sẵn thì bạn bớt tập kỹ năng tự chẩn đoán, và kỹ năng đó mới là thứ theo bạn đi làm.</p>

<p>Thứ ba, chất lượng phụ thuộc gần như hoàn toàn vào một người: chọn nhầm thì mất cả tiền và cả hướng. Thứ tư, chi phí khiến phần lớn người học chỉ đi được vài chặng ngắn, và không có lộ trình rõ thì mấy chặng đó rời rạc.</p>

<p>Cách giảm bốn nhược điểm này khá đơn giản: dùng kèm riêng theo từng chặng có mục tiêu đóng, giữa các chặng tự làm bài một mình để tập chẩn đoán, và vẫn tham gia một nhóm nào đó để có người cùng trình độ mà đối chiếu. Nếu bạn còn phân vân ngay ở bước đầu, bài <a href="blog-tu-hoc-blender-hay-hoc-kem.html">tự học hay học kèm</a> đi sâu hơn vào lựa chọn này.</p>

<h2>Hỏi đáp nhanh</h2>

<p class="faq-q">Học kèm 1 kèm 1 Blender giá khoảng bao nhiêu?</p>
<p>Chúng tôi không nêu một con số cố định vì nó phụ thuộc số buổi, thời lượng và mức người kèm. Cách đọc giá hợp lý hơn là hỏi mỗi buổi gồm bao nhiêu phút sửa bài trực tiếp, có ghi hình buổi học không và có được nhận xét giữa hai buổi không. Hai lớp cùng giá mà khác ba điểm đó thì giá trị thật khác nhau rất xa.</p>

<p class="faq-q">Người chưa từng mở Blender có nên học kèm 1 kèm 1 luôn không?</p>
<p>Thường là không nên. Giai đoạn làm quen giao diện và phím tắt thì video miễn phí dạy tốt và rẻ hơn. Hợp hơn là học nền bằng một khoá cho người mới hoặc lớp nhóm, rồi dùng kèm riêng khi đã có bài nộp và bắt đầu bị mắc kẹt.</p>

<p class="faq-q">Học kèm 1 kèm 1 online có kém hơn ngồi cạnh nhau không?</p>
<p>Với đồ hoạ 3D thì khác biệt nhỏ, vì bài nộp là file và ảnh, gửi đi rất nhanh. Phần quan trọng là người kèm có mở được file của bạn và sửa trực tiếp trong đó hay không, cùng với việc buổi học có được ghi hình để bạn xem lại.</p>

<p class="faq-q">Cần bao nhiêu buổi kèm riêng thì thấy tiến bộ?</p>
<p>Ước lượng khoảng bốn tới sáu buổi là đủ để thấy khác biệt, với điều kiện giữa hai buổi bạn có làm bài mới. Nếu sau sáu buổi mà bạn vẫn không tự chẩn đoán được lỗi của chính mình, vấn đề nằm ở cách dạy hoặc ở lượng bài bạn làm, không nằm ở số buổi.</p>

<p class="faq-q">Kèm riêng có giúp làm portfolio 3D nhanh hơn không?</p>
<p>Có, và đây là chặng kèm riêng phát huy rõ nhất. Nhưng người kèm chỉ nên chỉ ra vấn đề, không làm hộ, vì portfolio có bàn tay người khác trong đó sẽ lộ ngay ở buổi phỏng vấn. Muốn thấy mức hoàn thiện mà khách thường yêu cầu, xem vài shot thật ở trang <a href="dich-vu.html">dịch vụ render 3D sản phẩm</a>.</p>

<hr class="hr">

<p>Bên mình nhận kèm riêng theo từng chặng, nội dung tuỳ mục tiêu của bạn. Trước khi chọn người kèm, đọc năm tiêu chí trong bài <a href="blog-hoc-kem-3d-blender.html">học kèm 3D Blender</a>. Xem trước hai hệ đào tạo ở trang <a href="khoa-hoc.html">khoá học Blender 3D</a>. Còn nếu muốn tự thử trước khi quyết định, tải <a href="cam-nang.html">cẩm nang miễn phí</a>, chọn một bài cũ của bạn và tự soi nó theo danh sách sáu điểm phía trên, bạn sẽ biết mình cần người kèm ở chặng nào.</p>
""",
    },
    {
        "slug": "hoc-do-hoa-3d-tu-con-so-0",
        "title": "Học đồ hoạ 3D từ con số 0: ba tháng đầu nên làm gì",
        "desc": "Kế hoạch ba tháng đầu cho người học đồ hoạ 3D từ con số 0 bằng Blender: học gì trước, bỏ qua gì, luyện bao nhiêu mỗi tuần và danh sách kiểm tra cuối chặng.",
        "tag": "Bắt đầu",
        "date": "2026-09-26",
        "date_vn": "26/09/2026",
        "updated": "2026-10-15",
        "updated_vn": "15/10/2026",
        "read": "13 phút đọc",
        "thumb": "assets/blog-thumb-hoc-do-hoa-3d-tu-con-so-0.webp",
        "faq": [
            ("Học đồ hoạ 3D từ con số 0 mất bao lâu mới làm được hình xem được?",
             "Theo nhịp bốn tới năm buổi mỗi tuần, mỗi buổi khoảng một tiếng, phần lớn người mới có tấm hình đầu tiên dám đăng công khai trong tám tới mười hai tuần. Đây là khoảng ước lượng từ chỗ chúng tôi quan sát học viên, không phải cam kết. Người học dồn vào cuối tuần thường mất gấp đôi thời gian đó vì tuần nào cũng phải làm quen lại phần mềm."),
            ("Không biết vẽ thì học đồ hoạ 3D được không?",
             "Được, nếu bạn nhắm hướng sản phẩm, hard-surface, nội thất hoặc phối cảnh. Những hướng này làm việc với khối, tỉ lệ và ánh sáng chứ không cần kỹ năng vẽ tay. Hướng cần vẽ là nhân vật và concept stylized, và đó chỉ là một nhánh của nghề."),
            ("Ba tháng đầu có cần mua máy mới không?",
             "Phần lớn là không. Máy có 16GB RAM và một card rời tầm phổ thông đủ cho cả ba tháng đầu, vì bài tập còn nhỏ và render thử ở chất lượng thấp. Để tiền đó cho lúc render thật sự chặn đường bạn, thường là từ tháng thứ tư trở đi khi cảnh đã nhiều vật và nhiều đèn."),
            ("Nên tự học ba tháng đầu hay có người kèm ngay từ đầu?",
             "Nếu bạn chưa biết mình có thích nghề này hay không, tự học một tới hai tháng là cách thử rẻ nhất. Khi đã có vài bài mà không tự biết bài nào yếu ở đâu, lúc đó người kèm mới đáng tiền, vì cái bạn thiếu là người chẩn đoán chứ không phải thêm bài giảng."),
            ("Học đồ hoạ 3D bằng Blender rồi có phải học lại phần mềm khác không?",
             "Chỉ khi nơi bạn vào làm bắt buộc dùng phần mềm khác. Nguyên lý khối, UV, vật liệu, ánh sáng và render chuyển được gần hết giữa các phần mềm, phần phải học lại chủ yếu là phím tắt và cách tổ chức scene, thường mất vài tuần."),
        ],
        "body": """
<p class="lead">Học đồ hoạ 3D từ con số 0 nên bắt đầu bằng ba tháng có thứ tự rõ ràng: tháng đầu làm quen phần mềm và giữ nhịp luyện, tháng hai tập ánh sáng và vật liệu, tháng ba làm trọn vẹn một sản phẩm từ khối thô tới hình cuối. Người mới thường hỏi nên học phần mềm nào, nhưng câu hỏi đó ít quan trọng hơn thứ tự học. Ba tháng đầu quyết định bạn ở lại hay bỏ cuộc.</p>

<h2>Chọn phần mềm trong năm phút</h2>

<p>Nếu bạn bắt đầu từ con số 0 và tự trả tiền cho mọi thứ, chọn Blender. Miễn phí, chạy được trên máy phổ thông, làm được cả model, dựng cảnh, ánh sáng, hoạt hình và hậu kỳ trong một chỗ. Khi đi làm cần phần mềm khác, bạn học thêm trong vài tuần vì nguyên lý giống nhau.</p>

<p>Máy móc cũng vậy, đừng nâng cấp vội. Chúng tôi đã viết riêng về <a href="blog-cau-hinh-may-hoc-blender.html">cấu hình máy học Blender</a> và khi nào máy thật sự là thứ đang cản bạn. Nếu vẫn đang cân nhắc giữa các công cụ, bài <a href="blog-blender-hay-3dsmax-c4d.html">so sánh Blender với 3ds Max và C4D</a> nói rõ phần kỹ năng nào chuyển được giữa chúng.</p>

<h2>Ba tháng đầu nhìn trên một bảng</h2>

<p>Bảng dưới là khung chúng tôi dùng khi tư vấn người mới. Thời lượng là ước lượng theo nhịp bốn tới năm buổi mỗi tuần, mỗi buổi khoảng một tiếng.</p>

<div class="table-wrap">
<table>
<thead><tr><th>Chặng</th><th>Việc chính</th><th>Thứ nên bỏ qua</th><th>Dấu hiệu đã qua chặng</th></tr></thead>
<tbody>
<tr><td>Tháng 1</td><td>Thao tác cơ bản, model khối đơn giản, một nguồn sáng</td><td>Add-on, vật liệu nhiều node, hoạt hình</td><td>Mở Blender không còn thấy sợ, dựng xong một vật trong một buổi</td></tr>
<tr><td>Tháng 2</td><td>Ánh sáng ba kiểu, vật liệu kim loại nhựa kính gỗ</td><td>Mô phỏng khói lửa vải, nhân vật</td><td>Nói được vì sao đặt đèn ở chỗ đó, không chỉ đặt theo mẫu</td></tr>
<tr><td>Tháng 3</td><td>Một sản phẩm trọn vẹn từ khối thô tới hình cuối</td><td>Làm thêm bài mới khi bài cũ chưa xong</td><td>Có một tấm hình dám đăng công khai và nghe người khác nhận xét</td></tr>
</tbody>
</table>
</div>

<h2>Tháng đầu: làm quen và giữ nhịp</h2>

<p>Mục tiêu tháng này không phải làm ra hình đẹp. Là ngồi xuống đều đặn và không sợ phần mềm nữa.</p>

<ul>
<li><strong style="color:#fff;">Thao tác cơ bản:</strong> xoay cảnh, di chuyển, phóng to, chọn đối tượng, lưu file cho gọn.</li>
<li><strong style="color:#fff;">Model khối đơn giản:</strong> cái ly, cái loa, cái điều khiển. Vật gì trên bàn cũng được.</li>
<li><strong style="color:#fff;">Một nguồn sáng duy nhất:</strong> tập nhìn bóng đổ trước khi nghĩ tới ba đèn.</li>
<li><strong style="color:#fff;">Nhịp luyện:</strong> bốn tới năm buổi mỗi tuần, mỗi buổi một tiếng, hơn hẳn ngồi tám tiếng vào chủ nhật.</li>
</ul>

<p>Một mẹo nhỏ: chọn đúng một vật thật trong nhà và dựng lại nó mỗi hai tuần trong cả ba tháng. Cùng một đề thì không có chỗ để tự lừa mình.</p>

<p>Riêng phần dựng hình của tháng này có một thứ tự nhỏ bên trong nó, từ nhìn khối tới dựng theo số đo thật. Năm bước đó kèm dấu hiệu nhận biết đã qua từng bước nằm ở bài <a href="blog-hoc-modeling-3d-tu-dau.html">học modeling 3D từ đâu</a>.</p>

<p>Nếu bạn đang cân nhắc trả tiền cho riêng chặng này thay vì tự đi, bài <a href="blog-khoa-hoc-blender-basic.html">khoá học Blender basic</a> so sánh thẳng tự học, học nhóm và kèm riêng ở đúng tháng đầu, kèm lý do vì sao đây là chặng đáng tự học nhất.</p>

<h2>Tháng hai: ánh sáng và vật liệu</h2>

<p>Đây là chỗ hình của bạn bắt đầu khác người mới khác. Đa số người tự học nhảy vào vật liệu phức tạp quá sớm, trong khi thứ quyết định cảm giác của khung hình là ánh sáng.</p>

<ul>
<li>Dựng lại cùng một vật với ba kiểu sáng khác nhau, so sánh cảm giác từng bản.</li>
<li>Học đủ vật liệu cơ bản: kim loại, nhựa, kính, gỗ. Chưa cần node phức tạp.</li>
<li>Chụp ảnh tham khảo ngoài đời rồi bắt chước đúng kiểu sáng đó.</li>
</ul>

<figure>
  <img src="assets/jhm-khoi-kinh-ky-thuat.webp" alt="Khối kính kỹ thuật dựng bằng Blender, nền lưới, ánh sáng studio tối giản" loading="lazy" width="1800" height="1012">
  <figcaption><strong>Một shot kỹ thuật dựng tối giản.</strong> Cảnh này gần như không có vật liệu cầu kỳ. Toàn bộ cảm giác đến từ ánh sáng và bố cục, hai thứ người mới hay để sau cùng.</figcaption>
</figure>

<p>Nếu tháng này bạn thấy hình vẫn trông giả mà không biết sửa đâu, bài <a href="blog-5-loi-lighting.html">học lighting trong Blender</a> điểm ra năm lỗi làm render rẻ tiền, phần lớn người mới mắc ít nhất ba trong số đó.</p>

<h2>Tháng ba: làm cho xong một sản phẩm</h2>

<p>Tháng này bạn chọn một vật, làm trọn vẹn từ model tới hình cuối, và bắt mình kết thúc nó. Làm xong một thứ tử tế dạy bạn nhiều hơn mười thứ dở dang. Tới đây mà thấy cần người soi bài, bài <a href="blog-khoa-hoc-blender-3d-cho-nguoi-moi.html">khoá học Blender 3D cho người mới</a> liệt kê những gì một khoá nền phải có.</p>

<ol>
<li>Chọn vật bạn có trong nhà, chụp ảnh tham khảo từ nhiều góc.</li>
<li>Dựng khối thô, chốt bố cục và góc máy trước khi làm chi tiết.</li>
<li>Làm vật liệu, đặt sáng, render thử ở chất lượng thấp cho nhanh.</li>
<li>Hậu kỳ nhẹ tay, xuất hai ba tỉ lệ khung.</li>
<li>Đăng công khai một chỗ nào đó và nghe người khác nhận xét, kể cả nhận xét khó nghe.</li>
</ol>

<blockquote><p>Ba tháng đầu không phải để giỏi. Là để biết mình có chịu nổi việc ngồi sửa một khung hình tới lần thứ mười lăm hay không.</p></blockquote>

<figure>
  <img src="assets/khoa-cua-thong-minh-tach-roi-linh-kien.webp" alt="Khoá cửa thông minh dựng 3D ở dạng tách rời linh kiện, nền tối, ánh sáng studio" loading="lazy" width="1800" height="1013">
  <figcaption><strong>Một vật trong nhà là đề bài đủ tốt.</strong> Khoá cửa, loa hay bình nước đều có đủ khối, vát cạnh và nhiều loại vật liệu để luyện cả ba tháng.</figcaption>
</figure>

<h2>Vì sao nhiều người mới dừng ở tuần thứ sáu</h2>

<p>Chúng tôi thấy bốn nguyên nhân lặp lại, và không nguyên nhân nào liên quan tới độ khó của phần mềm.</p>

<ul>
<li><strong style="color:#fff;">Học theo video dài, không có bài nộp.</strong> Xem ba tiếng rồi không mở Blender thì tay không nhớ gì.</li>
<li><strong style="color:#fff;">Đổi đề bài liên tục.</strong> Tuần nào cũng bắt đầu một vật mới nên không bao giờ đi tới phần khó, là hoàn thiện.</li>
<li><strong style="color:#fff;">Nhảy vào kỹ thuật vui trước.</strong> Khói lửa và vật lý cho cảm giác tiến bộ nhanh, nhưng không xây được nền nào.</li>
<li><strong style="color:#fff;">Không có ai nói mình sai ở đâu.</strong> Đây là nguyên nhân khó tự sửa nhất, vì bạn không thể thấy lỗi mà mắt mình chưa học cách thấy.</li>
</ul>

<p>Ba cái đầu bạn tự sửa được bằng kỷ luật. Cái thứ tư thì không.</p>

<h2>Học một mình, lớp nhóm hay có người kèm</h2>

<p>Không có lựa chọn nào đúng cho mọi người. Cách chọn hợp lý là nhìn vào thứ bạn đang thiếu nhất, tiền, thời gian hay người chẩn đoán.</p>

<div class="table-wrap">
<table>
<thead><tr><th>Tiêu chí</th><th>Tự học hoàn toàn</th><th>Lớp nhóm</th><th>Kèm riêng</th></tr></thead>
<tbody>
<tr><td>Chi phí tiền</td><td>Gần như bằng không</td><td>Vừa phải</td><td>Cao nhất, cần tính kỹ</td></tr>
<tr><td>Thời gian tới bài đầu tiên</td><td>Dài nhất, dễ lạc hướng</td><td>Trung bình, theo lịch lớp</td><td>Ngắn nhất nếu đã có nền</td></tr>
<tr><td>Mức độ được sửa bài</td><td>Không có, trừ khi tự xin</td><td>Có nhưng chia cho cả lớp</td><td>Toàn bộ buổi là bài của bạn</td></tr>
<tr><td>Kỷ luật đòi hỏi ở bạn</td><td>Rất cao</td><td>Vừa phải</td><td>Vừa phải</td></tr>
<tr><td>Hợp với chặng nào</td><td>Tháng 1 và 2, lúc còn đang thử</td><td>Từ tháng 2 trở đi</td><td>Khi đã có bài mà không biết bài yếu ở đâu</td></tr>
</tbody>
</table>
</div>

<p>Nếu bạn muốn so sánh kỹ hơn hai hướng đầu, bài <a href="blog-tu-hoc-blender-hay-hoc-kem.html">tự học Blender hay học kèm 3D</a> đi sâu vào chi phí và rủi ro của từng hướng. Còn nếu đang nghĩ tới hướng thứ ba, bài <a href="blog-gia-su-blender.html">gia sư Blender</a> nói rõ khi nào thật sự cần một người kèm riêng và cách thử người đó trước khi trả tiền, còn <a href="blog-hoc-blender-kem-1-1.html">học kèm 1 kèm 1 Blender</a> mô tả một buổi kèm tử tế diễn ra thế nào.</p>

<h2>Những thứ chưa cần trong ba tháng đầu</h2>

<ul>
<li><strong style="color:#fff;">Hoạt hình nhân vật.</strong> Một nhánh riêng, học sau khi vững cảnh tĩnh.</li>
<li><strong style="color:#fff;">Mô phỏng vật lý, khói lửa, vải.</strong> Vui nhưng không giúp bạn kiếm việc sớm.</li>
<li><strong style="color:#fff;">Sưu tầm add on.</strong> Cài mười add on không bằng hiểu một nguyên lý ánh sáng.</li>
<li><strong style="color:#fff;">Nâng cấp máy.</strong> Để tiền đó cho lúc thật sự bị render chặn đường.</li>
</ul>

<h2>Dấu hiệu bạn đang đi đúng</h2>

<p>Sau ba tháng, bạn nên nhìn lại bài tháng đầu và thấy nó xấu. Đó là dấu hiệu tốt nhất, vì mắt bạn đã đi trước tay. Ngược lại, nếu bài cũ vẫn thấy ổn, nhiều khả năng bạn đang xem nhiều mà làm ít.</p>

<p>Dấu hiệu tốt thứ hai là bạn bắt đầu nhìn ánh sáng ngoài đời theo kiểu khác: để ý nguồn sáng trong quán cà phê, bóng đổ trên vỉa hè. Nghề này bắt đầu từ chỗ đó.</p>

<p>Đến lúc có vài bài nộp mà vẫn không tự biết bài nào yếu ở đâu, học kèm là bước hợp lý tiếp theo.</p>

<h2>Danh sách kiểm tra cuối ba tháng</h2>

<p>Tự soát bằng bảy câu dưới. Trả lời được sáu câu là bạn đã qua chặng nền, dù hình chưa đẹp.</p>

<ul>
<li>Dựng xong một vật đơn giản trong một buổi, không cần xem lại hướng dẫn từng bước.</li>
<li>Giữ được nhịp ít nhất bốn buổi mỗi tuần trong tám tuần liên tiếp.</li>
<li>Giải thích được vì sao đặt đèn chính ở hướng đó, không chỉ sao chép theo mẫu.</li>
<li>Làm được bốn vật liệu cơ bản mà không cần tải sẵn từ thư viện.</li>
<li>Có đúng một sản phẩm hoàn thành từ khối thô tới hình xuất cuối.</li>
<li>Đã đăng công khai ít nhất một bài và đọc hết nhận xét, kể cả nhận xét khó nghe.</li>
<li>Nhìn lại bài tháng đầu và thấy rõ ba lỗi cụ thể của nó.</li>
</ul>

<h2>Sau ba tháng thì đi tiếp đường nào</h2>

<p>Hết chặng nền, bạn phải chọn hướng, vì học rộng tiếp sẽ loãng. Ba hướng dễ bắt đầu nhất ở Việt Nam:</p>

<ul>
<li><strong style="color:#fff;">Hình sản phẩm.</strong> Nhu cầu đều, đề bài rõ, dễ làm portfolio. Bài <a href="blog-khoa-hoc-dung-hinh-san-pham.html">khoá học dựng hình sản phẩm</a> mô tả cần học gì để nhận việc.</li>
<li><strong style="color:#fff;">Modeling chuyên sâu.</strong> Nếu bạn thích phần khối và kỹ thuật hơn phần hình ảnh, xem <a href="blog-khoa-hoc-modeling-3d.html">khoá học modeling 3D</a> để biết thứ tự học.</li>
<li><strong style="color:#fff;">Ánh sáng và render.</strong> Hướng khó thấy tiến bộ nhưng được trả tiền tốt. Bài <a href="blog-khoa-hoc-render.html">khoá học render</a> nói rõ nên dạy gì và học bao lâu là đủ.</li>
</ul>

<p>Muốn nhìn toàn cảnh thứ tự bảy kỹ năng của nghề, đọc <a href="blog-lo-trinh-tu-hoc-blender.html">lộ trình tự học Blender</a>. Còn nếu bạn tò mò đầu ra của nghề trông thế nào trong thực tế, phần <a href="dich-vu.html">dịch vụ render 3D sản phẩm</a> của studio là các dạng đề bài khách hàng thật sự đặt hàng.</p>

<h2>Hỏi đáp nhanh</h2>

<p class="faq-q">Học đồ hoạ 3D từ con số 0 mất bao lâu mới làm được hình xem được?</p>
<p>Theo nhịp bốn tới năm buổi mỗi tuần, mỗi buổi khoảng một tiếng, phần lớn người mới có tấm hình đầu tiên dám đăng công khai trong tám tới mười hai tuần. Đây là khoảng ước lượng từ chỗ chúng tôi quan sát học viên, không phải cam kết. Người học dồn vào cuối tuần thường mất gấp đôi thời gian đó vì tuần nào cũng phải làm quen lại phần mềm. Bài <a href="blog-hoc-blender-3d-bao-lau.html">học Blender 3D bao lâu thì nhận job đầu tiên</a> tính tiếp quãng đường sau mốc này.</p>

<p class="faq-q">Không biết vẽ thì học đồ hoạ 3D được không?</p>
<p>Được, nếu bạn nhắm hướng sản phẩm, hard-surface, nội thất hoặc phối cảnh. Những hướng này làm việc với khối, tỉ lệ và ánh sáng chứ không cần kỹ năng vẽ tay. Hướng cần vẽ là nhân vật và concept stylized, và đó chỉ là một nhánh của nghề.</p>

<p class="faq-q">Ba tháng đầu có cần mua máy mới không?</p>
<p>Phần lớn là không. Máy có 16GB RAM và một card rời tầm phổ thông đủ cho cả ba tháng đầu, vì bài tập còn nhỏ và render thử ở chất lượng thấp. Để tiền đó cho lúc render thật sự chặn đường bạn, thường là từ tháng thứ tư trở đi khi cảnh đã nhiều vật và nhiều đèn.</p>

<p class="faq-q">Nên tự học ba tháng đầu hay có người kèm ngay từ đầu?</p>
<p>Nếu bạn chưa biết mình có thích nghề này hay không, tự học một tới hai tháng là cách thử rẻ nhất. Khi đã có vài bài mà không tự biết bài nào yếu ở đâu, lúc đó người kèm mới đáng tiền, vì cái bạn thiếu là người chẩn đoán chứ không phải thêm bài giảng. Trong lúc tự học, nguồn miễn phí đáng giá nhất là nhật ký sản xuất của các phim dựng bằng Blender, cách bóc một shot ra để học mình viết ở bài <a href="blog-kho-hau-truong-overgrown-blender-studio.html">kho hậu trường phim OVERGROWN</a>.</p>

<p class="faq-q">Học đồ hoạ 3D bằng Blender rồi có phải học lại phần mềm khác không?</p>
<p>Chỉ khi nơi bạn vào làm bắt buộc dùng phần mềm khác. Nguyên lý khối, UV, vật liệu, ánh sáng và render chuyển được gần hết giữa các phần mềm, phần phải học lại chủ yếu là phím tắt và cách tổ chức scene, thường mất vài tuần.</p>

<hr class="hr">

<p>Nếu muốn đi theo lộ trình có người chữa bài, xem <a href="khoa-hoc.html">khoá học Blender 3D</a> của LXAM Academy với hai hệ và mốc kiểm tra từng tuần. Muốn tự học trước thì tải <a href="cam-nang.html">cẩm nang miễn phí</a> rồi quay lại danh sách kiểm tra bảy câu sau tám tuần nữa. Trước khi bỏ vài chục giờ vào một cuốn sách bất kỳ, nên đọc bài <a href="blog-giao-trinh-blender-tieng-viet.html">giáo trình Blender tiếng Việt</a> để biết cách chấm tuổi một tài liệu theo phiên bản Blender mà nó viết cho.</p>
""",
    },
    {
        "slug": "khoa-hoc-blender-3d-cho-nguoi-moi",
        "title": "Khoá học Blender 3D cho người mới nên có những gì",
        "desc": "Khoá học Blender 3D cho người mới nên dạy gì trong tám tuần đầu, học phí gồm khoản nào, sáu câu cần hỏi và bảng tự chấm xem bạn đã cần lớp chưa.",
        "tag": "Định hướng",
        "date": "2026-09-28",
        "date_vn": "28/09/2026",
        "updated": "2026-12-01",
        "updated_vn": "01/12/2026",
        "read": "12 phút đọc",
        "thumb": "assets/blog-thumb-khoa-hoc-blender-3d-cho-nguoi-moi.webp",
        "faq": [
            ("Khoá học Blender 3D cho người mới nên kéo dài bao lâu?",
             "Tám tới mười hai tuần cho phần nền là hợp lý, với điều kiện tuần nào cũng có bài nộp và được sửa. Ngắn hơn thường chỉ kịp dạy nút bấm. Dài hơn mà không có bài nộp thì độ dài cũng không giúp được gì."),
            ("Chưa có máy mạnh thì học khoá Blender 3D cho người mới được không?",
             "Được. Dựng khối, bố cục, ánh sáng và vật liệu cơ bản chạy tốt trên máy phổ thông. Máy chỉ thành vấn đề khi bạn render cảnh lớn hoặc làm hoạt hình, và lúc đó bạn đã đủ hiểu để biết mình cần nâng cấp cái gì."),
            ("Không biết vẽ có học khoá Blender 3D cho người mới được không?",
             "Không sao. Mảng 3D sản phẩm, hard-surface và kiến trúc không đòi hỏi vẽ tay. Nếu tò mò công việc thật trông thế nào, xem qua vài shot bên trang dịch vụ render 3D sản phẩm để hình dung đích đến."),
            ("Mỗi tuần cần bao nhiêu giờ để theo được khoá nền?",
             "Ước lượng từ các lớp chúng tôi đang chữa bài: khoảng sáu tới mười giờ mỗi tuần. Buổi học chỉ chiếm một phần nhỏ trong số đó, phần còn lại là tự làm bài. Dưới bốn giờ mỗi tuần thì bạn vẫn theo được bài giảng nhưng bài nộp sẽ luôn trễ, và phần sửa bài, tức phần đắt nhất của khoá học, bị bỏ không dùng."),
            ("Học xong khoá cho người mới thì bước tiếp theo là gì?",
             "Làm trọn một dự án cá nhân từ đầu tới cuối, rồi mới tính chuyện chuyên sâu theo hướng sản phẩm, automotive hay sự kiện. Chọn hướng quá sớm khi chưa hoàn thành cái gì trọn vẹn là lỗi phổ biến nhất ở giai đoạn này. Nếu phần bạn còn yếu là dựng hình chứ không phải ánh sáng, bài khoá học modeling 3D mô tả ba giai đoạn nên đi qua theo đúng thứ tự."),
        ],
        "body": """
<p class="lead">Một khoá học Blender 3D cho người mới tử tế hay không, bạn biết được sau hai tuần. Nếu tới cuối tuần thứ hai bạn đã render xong một vật thật và nói được vì sao nó trông như vậy, khoá đó ổn. Còn nếu hai tuần đầu vẫn đang giới thiệu giao diện, bạn đang trả tiền cho phần YouTube cho không.</p>

<p>Bài này là bộ tiêu chí để soi một khoá học trước khi đóng tiền, viết từ chỗ đã ngồi sửa bài cho khá nhiều người bắt đầu từ con số 0. Nó không nói khoá nào tốt nhất, vì việc đó tuỳ mục tiêu của bạn. Nó chỉ giúp bạn hỏi đúng câu. Nếu bạn muốn xem bức tranh rộng hơn trước, bài tổng hợp <a href="blog-khoa-hoc-3d-blender.html">khoá học 3D Blender</a> đối chiếu cả bốn kiểu khoá và dẫn tới đúng bài hướng dẫn theo tình trạng của bạn.</p>

<h2>Khoá cho người mới khác khoá nâng cao ở chỗ nào</h2>

<p>Nhiều nơi gọi là lớp cơ bản nhưng thực chất chỉ là lớp nâng cao bị cắt ngắn. Ba khác biệt dưới đây mới là thứ phân định.</p>

<h3>Nó phải giảm số quyết định, không tăng</h3>
<p>Blender có hàng trăm cách làm một việc. Người mới không cần biết hết, họ cần một con đường duy nhất đi được tới đích. Khoá tốt dám nói thẳng rằng giai đoạn này bạn chỉ dùng ba modifier và một loại đèn, phần còn lại để sau.</p>

<h3>Nó phải có bài nộp mỗi tuần</h3>
<p>Không có bài nộp thì không có dữ liệu để biết bạn hiểu hay chỉ đang gật đầu. Bài nộp cũng là thứ duy nhất biến buổi học thành kỹ năng, vì tay bạn phải tự đi lại đoạn đường mà mắt vừa nhìn thấy.</p>

<h3>Nó phải chấp nhận máy yếu</h3>
<p>Người mới hay bị doạ nâng cấp máy ngay tuần đầu. Phần nền của nghề chạy được trên máy phổ thông, và bạn nên để tiền đó lại cho lúc thật sự bị render chặn đường. Tôi đã viết riêng về <a href="blog-cau-hinh-may-hoc-blender.html">cấu hình máy học Blender</a> và mốc nào thì nâng cấp mới có nghĩa.</p>

<figure>
  <img src="assets/khoa-cua-thong-minh-tach-roi-linh-kien.webp" alt="Hai mặt khoá cửa thông minh màu đen dựng 3D bằng Blender, đặt lơ lửng trên nền xám sáng với dòng chữ Digital Lock phía sau" loading="lazy" width="1800" height="1013">
  <figcaption><strong>Một shot sản phẩm dạng tách lớp trong dự án khoá cửa thông minh.</strong> Nhìn thì tưởng phải giỏi model mới làm được. Thực tế phần quyết định là bố cục, nền và hướng sáng, đều là thứ nằm trong tám tuần đầu của một khoá nền tử tế.</figcaption>
</figure>

<h2>Tám tuần đầu của một khoá học Blender 3D tử tế</h2>

<p>Đây không phải giáo trình chuẩn, mỗi nơi sắp xếp một kiểu. Nhưng nếu một khoá học cho người mới thiếu hẳn một trong các mốc dưới đây, bạn nên hỏi lại lý do.</p>

<p>Thứ tự tám tuần này bám theo đúng <a href="blog-lo-trinh-tu-hoc-blender.html">lộ trình tự học Blender</a> bảy bước: dựng hình trước, vật liệu và ánh sáng sau, render sau nữa. Khoá nào đảo thứ tự đó, hãy hỏi vì sao. Phần dựng hình ở hai tuần đầu được tách nhỏ thành năm bước trong bài <a href="blog-hoc-modeling-3d-tu-dau.html">học modeling 3D từ đâu</a>, dùng được để tự kiểm tra trước khi vào lớp.</p>

<div class="table-wrap">
<table>
<thead><tr><th>Giai đoạn</th><th>Học gì</th><th>Bài nộp nên có</th></tr></thead>
<tbody>
<tr><td>Tuần 1 đến 2</td><td>Di chuyển trong viewport, dựng khối cơ bản, giữ file gọn</td><td>Một vật đơn giản có trong nhà, render thô</td></tr>
<tr><td>Tuần 3 đến 4</td><td>Bố cục, góc máy, một nguồn sáng duy nhất</td><td>Cùng một vật, ba góc máy khác nhau</td></tr>
<tr><td>Tuần 5 đến 6</td><td>Vật liệu cơ bản: kim loại, nhựa, kính, gỗ</td><td>Một vật nhiều chất liệu, ví dụ tai nghe hoặc bình giữ nhiệt</td></tr>
<tr><td>Tuần 7 đến 8</td><td>Ánh sáng nhiều nguồn, hậu kỳ nhẹ, xuất file</td><td>Một shot sản phẩm hoàn chỉnh, xuất hai tỉ lệ khung</td></tr>
</tbody>
</table>
</div>

<p>Điểm chung của bốn mốc này là tuần nào cũng kết thúc bằng một tấm hình xem được. Người mới bỏ cuộc phần lớn không phải vì khó, mà vì học sáu tuần vẫn chưa có gì để khoe. Nếu bạn muốn đối chiếu với nhịp tự học, bài <a href="blog-hoc-do-hoa-3d-tu-con-so-0.html">học đồ hoạ 3D từ con số 0</a> mô tả cùng quãng đường nhưng không có người kèm.</p>

<p>Hai tuần đầu trong bảng trên chính là phần nền mà nhiều nơi gọi riêng thành một chặng. Nếu bạn chỉ muốn biết chặng đó gồm những gì và khi nào coi như xong, bài <a href="blog-khoa-hoc-blender-basic.html">khoá học Blender basic</a> mổ xẻ riêng tháng đầu kèm danh sách tự kiểm tra.</p>

<blockquote><p>Một khoá cho người mới nên đo bằng số bài bạn làm xong, không phải số giờ bạn ngồi nghe.</p></blockquote>

<h2>Khoá học 3D online hay lớp trực tiếp tại TPHCM</h2>

<p>Câu hỏi này bị đặt sai từ đầu. Thứ quyết định kết quả không phải bạn ngồi ở đâu, mà là bạn được nhận xét bao nhiêu lần. Một lớp trực tiếp mà thầy chỉ giảng rồi về cũng vô ích như một <a href="blog-khoa-hoc-3d-online.html">khoá học 3D online</a> chỉ có video, và ngược lại.</p>

<div class="table-wrap">
<table>
<thead><tr><th></th><th>Khoá học 3D online</th><th>Lớp trực tiếp tại TPHCM</th></tr></thead>
<tbody>
<tr><td>Điểm mạnh</td><td>Xem lại được, linh hoạt giờ giấc, không mất thời gian di chuyển</td><td>Được nhìn thao tác tận mắt, dễ hỏi ngay khi bí</td></tr>
<tr><td>Điểm yếu</td><td>Dễ bỏ giữa chừng nếu không có lịch nộp bài</td><td>Lịch cố định, nghỉ một buổi là hụt, phụ thuộc chỗ ở</td></tr>
<tr><td>Hợp với ai</td><td>Người đi làm, ở tỉnh, giờ giấc thất thường</td><td>Người mới hoàn toàn, cần không khí lớp để giữ kỷ luật</td></tr>
<tr><td>Điều kiện để hiệu quả</td><td>Có buổi sửa bài trực tiếp, có ghi hình lại</td><td>Có thời gian thực hành riêng mỗi buổi, sĩ số nhỏ</td></tr>
</tbody>
</table>
</div>

<p>Sau tám tuần nền, phần lớn người học đi tiếp theo hướng làm ảnh, lúc đó tiêu chí chọn lớp đổi khác và bài <a href="blog-khoa-hoc-render.html">khoá học render nên dạy gì</a> mô tả rõ bốn phần bắt buộc phải có. Bản đồ các nhánh đi tiếp và thứ tự nên đọc nằm ở trang <a href="blog-chon-khoa-hoc-3d-blender.html">chọn khoá học 3D Blender</a>.</p>

<p>Nói thẳng mặt bất lợi của hình thức online: tỉ lệ bỏ giữa chừng cao hơn hẳn, và phần lớn rơi vào tuần thứ ba tới thứ năm, lúc hứng thú ban đầu hết mà kết quả chưa đủ đẹp để tự động viên. Nếu bạn biết mình khó giữ kỷ luật một mình, hãy chọn nơi có lịch nộp bài cứng, hoặc cân nhắc <a href="blog-hoc-blender-kem-1-1.html">học Blender kèm một kèm một</a> cho giai đoạn đầu.</p>

<h2>Học phí khoá học Blender gồm những gì</h2>

<p>Mình không nêu con số vì giá mỗi nơi mỗi khác và thay đổi theo thời gian. Thứ đáng quan tâm hơn là báo giá đó gồm những khoản nào. Ba khoản dưới đây hay bị để ngoài và chỉ lộ ra khi bạn đã đóng tiền.</p>

<ul>
<li><strong style="color:#fff;">Số lần sửa bài.</strong> Có nơi tính không giới hạn, có nơi giới hạn theo buổi. Đây là khoản có giá trị thật nhất trong học phí, nên hỏi trước.</li>
<li><strong style="color:#fff;">Thời hạn xem lại bài giảng.</strong> Ba tháng và trọn đời là hai sản phẩm khác nhau, dù giá niêm yết giống nhau.</li>
<li><strong style="color:#fff;">Hỗ trợ sau khoá.</strong> Lúc bạn nhận job đầu tiên mới là lúc câu hỏi khó nhất xuất hiện, thường là vài tháng sau khi lớp kết thúc.</li>
</ul>

<p>Một cách so sánh công bằng hơn giá mỗi buổi: lấy học phí chia cho số lần bài của bạn được người có nghề xem tận nơi. Con số đó mới phản ánh thứ bạn thật sự mua. Bài <a href="blog-khoa-hoc-blender-3d-o-viet-nam.html">chọn khoá học Blender 3D ở Việt Nam</a> có bảng dịch các kiểu nói về học phí sang nghĩa thật của chúng, và bài <a href="blog-hoc-phi-khoa-hoc-blender.html">học phí khoá học Blender</a> có đủ bốn khoản phát sinh nằm ngoài hoá đơn.</p>

<h2>Sáu câu nên hỏi trước khi đóng tiền</h2>

<ol>
<li><strong style="color:#fff;">Cho tôi xem bài của học viên mới, không phải bài của giảng viên.</strong> Bài học viên cho biết khoá dạy được gì, bài giảng viên chỉ cho biết họ giỏi.</li>
<li><strong style="color:#fff;">Tuần đầu tiên tôi nộp gì?</strong> Không trả lời được cụ thể nghĩa là chưa có lịch bài nộp.</li>
<li><strong style="color:#fff;">Ai là người sửa bài của tôi?</strong> Người dạy và người sửa nhiều khi không phải một.</li>
<li><strong style="color:#fff;">Mỗi bài được nhận xét mấy lần?</strong> Nhận xét một lần rồi thôi khác hẳn nhận xét rồi sửa rồi nhận xét lại.</li>
<li><strong style="color:#fff;">Máy của tôi cấu hình này có theo nổi không?</strong> Câu trả lời tử tế sẽ nói rõ phần nào chạy được, phần nào phải giảm chất lượng.</li>
<li><strong style="color:#fff;">Nếu tôi bỏ giữa chừng thì sao?</strong> Chính sách bảo lưu hoặc hoàn phí nói nhiều về mức tự tin của nơi đó.</li>
</ol>

<p>Nếu bạn vẫn đang phân vân giữa việc mua một khoá và tự mò thêm vài tháng, đọc <a href="blog-tu-hoc-blender-hay-hoc-kem.html">tự học Blender hay học khoá có người kèm</a> trước khi quyết định. Có những trường hợp câu trả lời đúng là chưa nên học khoá nào cả.</p>

<h2>Dấu hiệu một khoá không dành cho người mới</h2>

<ul>
<li><strong style="color:#fff;">Buổi đầu đã nói về node phức tạp.</strong> Người mới cần thấy kết quả trước khi hiểu cơ chế.</li>
<li><strong style="color:#fff;">Không có bài nộp, chỉ có bài xem.</strong> Đây là khoá video trá hình.</li>
<li><strong style="color:#fff;">Hứa đi làm ngay sau khoá.</strong> Mốc thời gian thật dài hơn nhiều, bài <a href="blog-hoc-blender-3d-bao-lau.html">học Blender bao lâu thì nhận job đầu tiên</a> có con số theo từng giai đoạn.</li>
<li><strong style="color:#fff;">Học viên trong lớp chênh lệch trình độ quá xa.</strong> Người mới sẽ đuối, người khá sẽ chán.</li>
<li><strong style="color:#fff;">Chỉ dạy phần mềm, không dạy cách nhìn.</strong> Nút bấm tra được, mắt nhìn ánh sáng thì phải có người chỉ.</li>
</ul>


<h2>Tự chấm trước khi đóng tiền: bạn đang ở mức nào</h2>

<p>Phần lớn người nhắn hỏi khoá nào phù hợp thật ra chưa trả lời được câu dễ hơn: hiện tại tôi làm được tới đâu. Mười dòng dưới đây để bạn tự đánh dấu, mất khoảng hai phút.</p>

<p>Đúng dưới ba dòng thì bạn đang ở vạch xuất phát, một khoá nền là hợp lý. Đúng từ bảy dòng trở lên thì bạn không cần khoá cho người mới nữa, bạn cần người sửa bài.</p>

<ul>
<li>Dựng được một khối hộp, xoay, phóng to và canh lại gốc toạ độ mà không phải tra hướng dẫn.</li>
<li>Biết file của mình đang nặng vì cái gì, và xoá bớt được mà không làm hỏng cảnh.</li>
<li>Đặt được một đèn và nói được vì sao đặt ở hướng đó, thay vì chỉnh tới khi thấy sáng là thôi.</li>
<li>Phân biệt được kim loại trông như kim loại và kim loại trông như nhựa, chỉ bằng mắt.</li>
<li>Render ra một tấm, nhìn lại và chỉ được ba chỗ mình chưa hài lòng.</li>
<li>Sửa lại một tấm cũ theo góp ý, thay vì làm tấm mới từ đầu cho dễ.</li>
<li>Xuất file đúng tỉ lệ khung bên nhận yêu cầu, không phải cắt lại bằng tay.</li>
<li>Đã đi trọn một shot từ khối thô tới hình cuối, ít nhất một lần.</li>
<li>Giữ được nhịp ngồi máy đều đặn hằng tuần trong một tháng liền.</li>
<li>Nói được mình muốn làm mảng nào: sản phẩm, kiến trúc, automotive hay sự kiện.</li>
</ul>

<p>Đúng dưới ba dòng thì đừng vội tìm lớp. Tải <a href="cam-nang.html">cẩm nang Blender 3D tiếng Việt</a>, làm hết phần bài tập đầu rồi chấm lại, bạn mất ba tuần và không mất đồng nào. Đúng từ bảy dòng trở lên thì một lớp cho người mới sẽ khiến bạn sốt ruột vì phải chờ cả lớp, lúc đó <a href="blog-hoc-kem-3d.html">học kèm 3D</a> theo giờ gọn hơn, vì bạn chỉ trả tiền cho đúng chỗ mình đang mắc.</p>

<h2>Xong tám tuần nền rồi đi tiếp hướng nào</h2>

<p>Đây là chỗ nhiều người dừng lại dù đã học xong. Hết khoá là hết lịch nộp bài, và mốc tiếp theo thì mờ. Ba hướng dưới đây là ba hướng thực tế nhất. Chọn một rồi đi hết ba tháng, đừng chọn cả ba.</p>

<div class="table-wrap">
<table>
<thead><tr><th>Hướng đi</th><th>Việc cần làm trong ba tháng</th><th>Dấu hiệu đi đúng</th></tr></thead>
<tbody>
<tr><td>Làm ảnh sản phẩm</td><td>Bốn tới sáu shot, mỗi shot một chất liệu khó khác nhau</td><td>Người xem hiểu ngay đó là sản phẩm gì, không cần bạn giải thích</td></tr>
<tr><td>Dựng portfolio để xin việc</td><td>Ba dự án hoàn chỉnh, có mô tả quy trình và hình trước sau</td><td>Có người chủ động hỏi bạn có nhận job ngoài không</td></tr>
<tr><td>Nhận việc tự do sớm</td><td>Một hai shot nhỏ cho người quen, có hạn giao thật</td><td>Bạn giao đúng hạn và sửa lại hai ba lần mà không mất bình tĩnh</td></tr>
</tbody>
</table>
</div>

<p>Hướng nào thì thứ người ta đánh giá cũng là bộ hình bạn cầm đi. Trước khi chọn, xem <a href="blog-portfolio-3d-can-co-gi.html">portfolio 3D cần có gì</a> để biết người tuyển đang nhìn cái gì, và <a href="blog-nghe-3d-artist-luong-bao-nhieu.html">nghề 3D artist lương bao nhiêu</a> để đặt kỳ vọng đúng cho mười hai tháng đầu. Nếu bạn ở Sài Gòn và tính học tiếp bằng lớp trực tiếp, bài <a href="blog-khoa-hoc-3d-tai-tphcm.html">khoá học 3D tại TPHCM</a> đối chiếu thời gian đi lại với số giờ luyện tập bị mất.</p>

<p>Một thứ nên tập ngay từ giai đoạn nền thay vì đợi thành thạo: cách ghép công cụ AI vào khâu tìm tham chiếu và hậu kỳ. Nó không dựng hình thay bạn, nhưng rút ngắn phần thử bố cục. Bài <a href="blog-ai-ket-hop-3d-quy-trinh-lam-hinh.html">AI kết hợp 3D trong quy trình làm hình</a> chỉ rõ bảy khâu và chỗ nào AI vào được mà không làm hỏng hình.</p>

<h2>Hỏi đáp nhanh</h2>

<p class="faq-q">Khoá học Blender 3D cho người mới nên kéo dài bao lâu?</p>
<p>Tám tới mười hai tuần cho phần nền là hợp lý, với điều kiện tuần nào cũng có bài nộp và được sửa. Ngắn hơn thường chỉ kịp dạy nút bấm. Dài hơn mà không có bài nộp thì độ dài cũng không giúp được gì.</p>

<p class="faq-q">Chưa có máy mạnh thì học khoá Blender 3D cho người mới được không?</p>
<p>Được. Dựng khối, bố cục, ánh sáng và vật liệu cơ bản chạy tốt trên máy phổ thông. Máy chỉ thành vấn đề khi bạn render cảnh lớn hoặc làm hoạt hình, và lúc đó bạn đã đủ hiểu để biết mình cần nâng cấp cái gì.</p>

<p class="faq-q">Không biết vẽ có học khoá Blender 3D cho người mới được không?</p>
<p>Không sao. Mảng 3D sản phẩm, hard-surface và kiến trúc không đòi hỏi vẽ tay. Nếu tò mò công việc thật trông thế nào, xem qua vài shot bên trang <a href="dich-vu.html">dịch vụ render 3D sản phẩm</a> để hình dung đích đến.</p>

<p class="faq-q">Mỗi tuần cần bao nhiêu giờ để theo được khoá nền?</p>
<p>Ước lượng từ các lớp chúng tôi đang chữa bài: khoảng sáu tới mười giờ mỗi tuần. Buổi học chỉ chiếm một phần nhỏ trong số đó, phần còn lại là tự làm bài. Dưới bốn giờ mỗi tuần thì bạn vẫn theo được bài giảng nhưng bài nộp sẽ luôn trễ, và phần sửa bài, tức phần đắt nhất của khoá học, bị bỏ không dùng.</p>

<p class="faq-q">Học xong khoá cho người mới thì bước tiếp theo là gì?</p>
<p>Làm trọn một dự án cá nhân từ đầu tới cuối, rồi mới tính chuyện chuyên sâu theo hướng sản phẩm, automotive hay sự kiện. Chọn hướng quá sớm khi chưa hoàn thành cái gì trọn vẹn là lỗi phổ biến nhất ở giai đoạn này. Nếu phần bạn còn yếu là dựng hình chứ không phải ánh sáng, bài <a href="blog-khoa-hoc-modeling-3d.html">khoá học modeling 3D</a> mô tả ba giai đoạn nên đi qua theo đúng thứ tự.</p>

<hr class="hr">

<p>Nếu bạn đang tìm một khoá học Blender 3D cho người mới có lịch nộp bài rõ và người sửa bài thật, mở trang <a href="khoa-hoc.html">khoá học Blender 3D</a> và so hai hệ đào tạo theo đúng bốn mốc tám tuần ở trên, chỗ nào thiếu thì hỏi lại. Còn nếu muốn thử sức trước khi quyết định, tải <a href="cam-nang.html">cẩm nang miễn phí</a> và làm hết phần bài tập trong đó. Ba tuần sau, chấm lại mười dòng tự kiểm tra ở phần giữa bài, bạn sẽ tự biết mình cần một khoá nền hay chỉ cần thêm kỷ luật.</p>
""",
    },    {
        "slug": "khoa-hoc-render",
        "title": "Khoá học render: nên dạy gì và học bao lâu là đủ",
        "desc": "Khoá học render nên dạy gì ngoài nút bấm, nên học Cycles hay Eevee trước, học phí gồm khoản nào và năm dấu hiệu nhận ra một khoá chỉ dạy thao tác.",
        "tag": "Định hướng",
        "date": "2026-09-30",
        "date_vn": "30/09/2026",
        "read": "9 phút đọc",
        "thumb": "assets/blog-thumb-khoa-hoc-render.webp",
        "faq": [
            ("Khoá học render khác khoá học modeling 3D ở chỗ nào?",
             "Modeling dạy bạn tạo ra hình khối đúng. Render dạy bạn quyết định ánh sáng, vật liệu, góc máy và hậu kỳ để hình khối đó trông thật. Hai kỹ năng rời nhau, và người giỏi dựng hình vẫn có thể ra ảnh nhìn rẻ tiền nếu chưa học phần này."),
            ("Học render bao lâu thì ra ảnh xem được?",
             "Ước lượng khoảng sáu tới mười tuần nếu tuần nào bạn cũng hoàn thành và nộp một shot. Nhưng ra ảnh xem được và ra ảnh đủ chuẩn giao khách là hai mốc khác nhau, mốc sau thường cần thêm vài tháng làm dự án thật."),
            ("Khoá học 3D online có học render hiệu quả không?",
             "Có, nếu khoá đó có buổi sửa bài trực tiếp. Render đặc biệt hợp với hình thức online vì bài nộp là ảnh, gửi đi rất nhanh và người sửa nhìn ảnh là biết ngay vấn đề nằm ở đâu."),
            ("Học render xong thì làm được việc gì?",
             "Phổ biến nhất là ảnh sản phẩm, key visual cho chiến dịch, phối cảnh sự kiện và ảnh kiến trúc. Bạn có thể xem vài shot thật bên trang dịch vụ render 3D sản phẩm để hình dung mức hoàn thiện mà khách thường yêu cầu."),
            ("Máy yếu có học render được không?",
             "Được, nhưng bạn phải chấp nhận render thử ở độ phân giải thấp và ít mẫu. Phần khó của render nằm ở quyết định ánh sáng và vật liệu, không nằm ở tốc độ máy. Máy chỉ trở thành rào cản khi bạn nhận job có deadline, và lúc đó nên đọc bài cấu hình máy học Blender để biết nâng cái gì trước."),
        ],
        "body": """
<p class="lead">Một khoá học render tử tế không dạy bạn bấm nút nào để ảnh đẹp hơn, vì không có nút đó. Nó dạy bạn nhìn ra vì sao tấm hình hiện tại chưa ổn, rồi sửa đúng chỗ. Nếu sau khoá học bạn vẫn phải thử ngẫu nhiên từng thông số cho tới lúc trông tạm được, khoá đó chưa làm xong việc của nó.</p>

<p>Bài này mô tả nội dung một khoá học render nên có, viết từ chỗ ngồi sửa bài render cho người học và làm hình thương mại mỗi tuần. Nó không nói nơi nào tốt nhất, chỉ đưa bộ tiêu chí để bạn tự soi trước khi đóng tiền.</p>

<h2>Khoá học render dạy gì mà video miễn phí không dạy</h2>

<p>Video hướng dẫn trên mạng rất nhiều và phần lớn đều đúng. Vấn đề là chúng dạy một cảnh cụ thể, còn nghề thì luôn đưa bạn một cảnh khác. Ba thứ dưới đây là phần mà lớp có người sửa bài làm được còn video thì không.</p>

<h3>Chẩn đoán, không phải công thức</h3>
<p>Khi một tấm hình trông rẻ tiền, nguyên nhân có thể nằm ở độ tương phản, ở hướng sáng, ở vật liệu quá bóng, hoặc ở chỗ bạn đặt máy quá cao. Video sẽ đưa bạn một thiết lập đã chỉnh sẵn. Người kèm sẽ chỉ vào ảnh của bạn và nói đây là lỗi gì. Khác biệt này quyết định bạn có tự sửa được lần sau hay không.</p>

<h3>Tiêu chuẩn đủ tốt để giao</h3>
<p>Người tự học thường dừng quá sớm hoặc chỉnh mãi không dứt. Khoá học có người trong nghề sẽ cho bạn biết mức nào là đủ cho một shot thương mại, mức nào là đang phí thời gian. Đây là thứ hầu như không ai làm video, vì nó phụ thuộc bối cảnh dự án.</p>

<h3>Thứ tự sửa</h3>
<p>Render có một trình tự sửa khá cố định: bố cục trước, ánh sáng sau, vật liệu tiếp theo, hậu kỳ cuối cùng. Người mới hay làm ngược, kéo hậu kỳ để cứu ánh sáng hỏng. Năm lỗi hay gặp nhất trong nhóm này tôi đã viết riêng ở bài <a href="blog-5-loi-lighting.html">học lighting trong Blender</a>, kèm bảng ba kiểu setup đèn và danh sách kiểm tra trước khi render bản cuối. Thứ tự sửa này đặt trong một dự án thật thì thành chín bước, mô tả đầy đủ ở bài <a href="blog-quy-trinh-mot-shot-tvc.html">quy trình dựng TVC 3D</a>, kể cả cách tách pass để mỗi vòng sửa chỉ mất vài phút.</p>

<figure>
  <img src="assets/aston-dbx-goc-ben-dai-sang.webp" alt="Xe Aston Martin DBX màu xanh ngọc dựng và render 3D bằng Blender, chụp nghiêng trên nền vải xanh đậm với một dải sáng trắng chạy ngang sàn phía sau xe" loading="lazy" width="1800" height="1013">
  <figcaption><strong>Một key visual automotive dựng hoàn toàn bằng Blender.</strong> Thứ làm tấm này đứng được không phải model xe, mà là dải sáng chạy dọc thân và khoảng tối giữ cho nền không giành mất chú ý. Đó chính là phần một khoá học render phải dạy.</figcaption>
</figure>

<p>Nếu muốn xem tiêu chuẩn này trông thế nào trên bài thật, hai bộ hình xe dưới đây là ví dụ sát nhất: <a href="du-an-porsche-911.html">bộ hình Porsche 911 dựng bằng Blender</a> cho thấy cách xử lý sơn bóng và phản chiếu môi trường, còn <a href="du-an-volvo-s90.html">bộ hình Volvo S90 render trong Blender</a> cho thấy cách giữ chi tiết ở vùng tối mà không kéo sáng cả khung.</p>

<h2>Cycles hay Eevee: khoá học render nên bắt đầu từ đâu</h2>

<p>Câu hỏi này gần như luôn xuất hiện ở buổi đầu. Câu trả lời ngắn là học Cycles trước, nhưng lý do mới là phần đáng nhớ.</p>

<div class="table-wrap">
<table>
<thead><tr><th></th><th>Cycles</th><th>Eevee</th></tr></thead>
<tbody>
<tr><td>Cách tính sáng</td><td>Mô phỏng tia sáng, gần vật lý</td><td>Xấp xỉ theo thời gian thực</td></tr>
<tr><td>Điểm mạnh</td><td>Phản xạ, khúc xạ, đổ bóng đáng tin</td><td>Xem kết quả gần như tức thì, hợp làm nháp và hoạt hình dài</td></tr>
<tr><td>Điểm yếu</td><td>Chậm, cảnh nặng dễ nghẽn máy</td><td>Phải bù bằng thiết lập tay, dễ sai nếu không hiểu nguyên lý</td></tr>
<tr><td>Nên học khi nào</td><td>Ngay từ đầu, để hiểu ánh sáng thật hoạt động ra sao</td><td>Sau khi đã đọc được ảnh, dùng như công cụ tăng tốc</td></tr>
</tbody>
</table>
</div>

<p>Người học Eevee trước thường ra ảnh nhanh hơn trong tháng đầu, rồi chững lại vì không giải thích được vì sao ảnh sai. Người học Cycles trước chậm hơn lúc đầu nhưng sang tháng thứ ba thì tự sửa được. Ba chặng chuyển qua lại giữa hai engine, kèm bảng phân việc cho từng loại ảnh, nằm ở bài <a href="blog-hoc-render-cycles-va-eevee.html">học render Cycles và Eevee</a>. Nếu bạn đang thấy Cycles quá chậm để luyện tập, xem trước các cách <a href="blog-render-nhanh-hon-blender-cycles.html">render nhanh hơn trong Blender Cycles</a>, phần lớn không cần nâng cấp máy.</p>

<blockquote><p>Render không phải cuộc thi chỉnh thông số. Nó là việc quyết định người xem nên nhìn vào đâu trước, rồi dùng ánh sáng để ép mắt họ làm đúng như vậy.</p></blockquote>

<h2>Bốn phần một khoá học render phải có</h2>

<p>Nếu một khoá thiếu hẳn một trong bốn phần dưới, bạn nên hỏi lại lý do trước khi đóng tiền.</p>

<div class="table-wrap">
<table>
<thead><tr><th>Phần</th><th>Học được gì</th><th>Bài nộp nên có</th></tr></thead>
<tbody>
<tr><td>Ánh sáng</td><td>Một nguồn chính, vai trò của đèn phụ, cách tạo khoảng tối có chủ đích</td><td>Cùng một vật, ba phương án sáng khác nhau</td></tr>
<tr><td>Vật liệu</td><td>Kim loại, nhựa, kính, gỗ, vải và cách chúng phản ứng với đèn</td><td>Một vật nhiều chất liệu, ví dụ chai rượu hoặc tai nghe</td></tr>
<tr><td>Máy ảnh và bố cục</td><td>Tiêu cự, độ sâu trường ảnh, tỉ lệ khung cho từng kênh đăng</td><td>Một shot xuất hai tỉ lệ khung, ngang và dọc</td></tr>
<tr><td>Hậu kỳ</td><td>Đọc biểu đồ sáng, chỉnh màu vừa đủ, xuất file đúng chuẩn</td><td>So sánh ảnh trước và sau hậu kỳ, nói được đã sửa gì</td></tr>
</tbody>
</table>
</div>

<p>Bốn phần này áp dụng cho cả khoá học dựng hình sản phẩm lẫn khoá kiến trúc hay automotive, chỉ khác ở loại cảnh đem ra luyện. Nếu bạn còn đang phân vân giữa các kiểu lớp, bài tổng hợp <a href="blog-khoa-hoc-3d-blender.html">khoá học 3D Blender</a> đối chiếu bốn kiểu khoá đang có và nói rõ kiểu nào hợp với ai. Nếu bạn còn đang ở giai đoạn trước đó, nghĩa là chưa dựng được vật để render, thì bắt đầu từ <a href="blog-khoa-hoc-blender-3d-cho-nguoi-moi.html">khoá học Blender 3D cho người mới</a> hợp lý hơn là nhảy thẳng vào render.</p>

<h2>Học phí khoá học Blender phần render gồm những khoản nào</h2>

<p>Mình không nêu con số vì giá mỗi nơi mỗi khác và thay đổi theo thời gian. Thứ nên soi là báo giá đó gồm gì. Ba khoản dưới hay bị để ngoài.</p>

<ul>
<li><strong style="color:#fff;">Số lần sửa trên cùng một bài.</strong> Render là kỹ năng sửa nhiều vòng. Được nhận xét một lần rồi thôi khác hẳn nhận xét, sửa, rồi nhận xét lại. Đây là khoản có giá trị thật nhất.</li>
<li><strong style="color:#fff;">File cảnh mẫu.</strong> Có nơi giao file gốc để bạn mổ xẻ, có nơi chỉ cho xem. Mổ được file của người có nghề tiết kiệm cho bạn hàng tuần mò mẫm.</li>
<li><strong style="color:#fff;">Hỗ trợ khi máy không kham nổi.</strong> Lớp render dễ vướng giới hạn phần cứng hơn lớp modeling. Nên hỏi trước nơi đó xử lý ra sao với máy cấu hình thấp.</li>
</ul>

<p>Một cách so sánh công bằng hơn giá mỗi buổi: lấy học phí chia cho số lần bài của bạn được người trong nghề xem tận nơi. Bài <a href="blog-khoa-hoc-blender-3d-o-viet-nam.html">chọn khoá học Blender 3D ở Việt Nam</a> có bảng dịch các kiểu nói về học phí sang nghĩa thật của chúng, dùng lại được cho khoá render. Cách quy báo giá về đơn giá phản hồi nằm trong bài <a href="blog-hoc-phi-khoa-hoc-blender.html">học phí khoá học Blender</a>.</p>

<h2>Danh sách kiểm tra trước khi đóng tiền</h2>

<ol>
<li><strong style="color:#fff;">Xem bài render của học viên, không phải bài của giảng viên.</strong> Bài học viên cho biết khoá dạy được gì.</li>
<li><strong style="color:#fff;">Hỏi tuần đầu tiên nộp gì.</strong> Không trả lời cụ thể được nghĩa là chưa có lịch bài nộp.</li>
<li><strong style="color:#fff;">Hỏi ai sửa bài.</strong> Người dạy và người sửa nhiều khi không phải một người.</li>
<li><strong style="color:#fff;">Hỏi một bài được nhận xét mấy vòng.</strong> Với render, dưới hai vòng là gần như không đủ.</li>
<li><strong style="color:#fff;">Đưa cấu hình máy của bạn và hỏi thẳng.</strong> Câu trả lời tử tế sẽ nói rõ phần nào chạy được, phần nào phải giảm chất lượng khi luyện.</li>
<li><strong style="color:#fff;">Hỏi khoá dạy theo mảng nào.</strong> Sản phẩm, kiến trúc và automotive đòi hỏi cách sáng khác nhau, khoá dạy chung chung thường không đi sâu được mảng nào.</li>
</ol>

<p>Nếu bạn lo máy mình không theo nổi phần luyện render, đọc <a href="blog-cau-hinh-may-hoc-blender.html">cấu hình máy học Blender</a> trước, trong đó có mốc cụ thể cho biết khi nào nâng cấp mới thật sự có nghĩa. Còn nếu cảnh của bạn trông sai ngay từ khối chứ không phải từ ánh sáng, nên quay lại phần dựng hình trước đã, bài <a href="blog-khoa-hoc-modeling-3d.html">khoá học modeling 3D</a> chỉ ra ba giai đoạn và chỗ người học hay kẹt lâu nhất.</p>

<h2>Năm dấu hiệu một khoá học render chỉ dạy nút bấm</h2>

<ul>
<li><strong style="color:#fff;">Buổi nào cũng đưa thiết lập sẵn để bạn chép lại.</strong> Chép xong bạn có một tấm ảnh, không có kỹ năng.</li>
<li><strong style="color:#fff;">Không ai nói vì sao phương án sáng này bị loại.</strong> Chỉ nghe phương án đúng thì bạn không học được cách loại trừ.</li>
<li><strong style="color:#fff;">Chỉ luyện trên cảnh đã dọn sẵn.</strong> Cảnh thật luôn lộn xộn, và phần lớn thời gian làm nghề là dọn dẹp.</li>
<li><strong style="color:#fff;">Không dạy xuất file và không nhắc tới kênh đăng.</strong> Ảnh cho web, cho in và cho màn LED có yêu cầu khác nhau.</li>
<li><strong style="color:#fff;">Hứa ảnh đẹp như quảng cáo sau vài buổi.</strong> Ước lượng thực tế là vài tháng làm bài đều đặn, và điều đó không có gì đáng xấu hổ.</li>
</ul>

<p>Nói thẳng mặt bất lợi của việc học render trong lớp: nó tốn thời gian chờ. Bạn render thử, đợi, nhận xét, sửa, lại đợi. Người thiếu kiên nhẫn thường bỏ ở tuần thứ ba. Nếu bạn biết mình cần người đẩy, cân nhắc <a href="blog-hoc-blender-kem-1-1.html">học Blender kèm một kèm một</a> cho giai đoạn này, nhịp sửa bài dày hơn sẽ bù lại phần thời gian chờ.</p>

<h2>Hỏi đáp nhanh</h2>

<p class="faq-q">Khoá học render khác khoá học modeling 3D ở chỗ nào?</p>
<p>Modeling dạy bạn tạo ra hình khối đúng. Render dạy bạn quyết định ánh sáng, vật liệu, góc máy và hậu kỳ để hình khối đó trông thật. Hai kỹ năng rời nhau, và người giỏi dựng hình vẫn có thể ra ảnh nhìn rẻ tiền nếu chưa học phần này.</p>

<p class="faq-q">Học render bao lâu thì ra ảnh xem được?</p>
<p>Ước lượng khoảng sáu tới mười tuần nếu tuần nào bạn cũng hoàn thành và nộp một shot. Nhưng ra ảnh xem được và ra ảnh đủ chuẩn giao khách là hai mốc khác nhau, mốc sau thường cần thêm vài tháng làm dự án thật.</p>

<p class="faq-q">Khoá học 3D online có học render hiệu quả không?</p>
<p>Có, nếu khoá đó có buổi sửa bài trực tiếp. Render đặc biệt hợp với hình thức online vì bài nộp là ảnh, gửi đi rất nhanh và người sửa nhìn ảnh là biết ngay vấn đề nằm ở đâu.</p>

<p>Một bài tự kiểm tra miễn phí trước khi đóng tiền: làm thử bài 90 phút trong <a href="blog-sau-node-va-mot-hanh-lang.html">dựng không khí trong Blender</a>. Nếu bạn ra được một cảnh đọc được không gian mà không model gì, phần bạn còn thiếu là vật liệu và hậu kỳ chứ không phải dựng hình.</p>

<p class="faq-q">Học render xong thì làm được việc gì?</p>
<p>Phổ biến nhất là ảnh sản phẩm, key visual cho chiến dịch, phối cảnh sự kiện và ảnh kiến trúc. Bạn có thể xem vài shot thật bên trang <a href="dich-vu.html">dịch vụ render 3D sản phẩm</a> để hình dung mức hoàn thiện mà khách thường yêu cầu.</p>

<p class="faq-q">Máy yếu có học render được không?</p>
<p>Được, nhưng bạn phải chấp nhận render thử ở độ phân giải thấp và ít mẫu. Phần khó của render nằm ở quyết định ánh sáng và vật liệu, không nằm ở tốc độ máy. Máy chỉ trở thành rào cản khi bạn nhận job có deadline, và lúc đó nên đọc bài <a href="blog-cau-hinh-may-hoc-blender.html">cấu hình máy học Blender</a> để biết nâng cái gì trước.</p>

<hr class="hr">

<p>Nếu bạn đang tìm một khoá học render có lịch nộp bài rõ và người sửa bài thật, xem trước hai hệ đào tạo ở trang <a href="khoa-hoc.html">khoá học Blender 3D</a>. Còn nếu muốn tự thử trước khi quyết định, tải <a href="cam-nang.html">cẩm nang miễn phí</a>, chọn một vật trong nhà và làm đủ ba phương án ánh sáng cho nó, bạn sẽ tự biết mình đang thiếu phần nào.</p>
""",
    },

    {
        "slug": "khoa-hoc-3d-blender",
        "title": "Khoá học 3D Blender: chọn hệ nào, học ở đâu, tốn gì",
        "desc": "Khoá học 3D Blender có mấy loại, nên học online hay tại TPHCM, học phí gồm những khoản nào, và ba bài hướng dẫn chi tiết cho từng nhóm người học.",
        "tag": "Định hướng",
        "date": "2026-09-30",
        "date_vn": "30/09/2026",
        "read": "10 phút đọc",
        "thumb": "assets/blog-thumb-khoa-hoc-3d-blender.webp",
        "faq": [
            ("Khoá học 3D Blender có cần biết vẽ không?",
             "Không, với mảng sản phẩm, hard-surface và kiến trúc. Vẽ tay chỉ thành lợi thế rõ rệt khi bạn làm nhân vật hoặc tạo hình sáng tạo. Phần lớn công việc thương mại ở Việt Nam hiện nay không đòi hỏi kỹ năng đó."),
            ("Đang đi làm trái ngành, mỗi tuần được khoảng sáu tiếng, có theo nổi không?",
             "Theo nổi, nhưng phải chấp nhận tiến độ chậm hơn lịch chuẩn. Sáu tiếng một tuần đủ để hoàn thành một bài nhỏ, không đủ để vừa học vừa làm dự án lớn. Nhóm này thường hợp với hình thức kèm riêng hơn, vì lịch linh hoạt và mỗi buổi đi thẳng vào bài của bạn, chi tiết trong bài học Blender kèm một kèm một."),
            ("Học xong khoá là nhận được job luôn chứ?",
             "Không nên kỳ vọng như vậy. Mốc thực tế là sau khoá bạn có quy trình làm việc và vài bài đủ tốt, rồi cần thêm một giai đoạn làm dự án tự đặt đề bài trước khi có khách trả tiền. Các mốc thời gian cụ thể mình viết trong bài học Blender 3D bao lâu thì nhận được job đầu tiên."),
            ("Có nên học nhiều phần mềm cùng lúc cho chắc không?",
             "Không. Học một phần mềm tới mức làm được việc rồi mới tính chuyện thứ hai. Người rải đều ba phần mềm trong năm đầu thường không dùng tốt cái nào, và thị trường tuyển người làm được việc chứ không tuyển người biết nhiều tên phần mềm."),
            ("Chưa có máy mạnh thì có nên đăng ký khoá học 3D Blender không?",
             "Nên, nếu bạn bắt đầu từ dựng hình và bố cục. Hai phần đó chạy tốt trên máy phổ thông. Máy chỉ trở thành rào cản khi bạn render cảnh nặng hoặc làm hoạt hình, và lúc đó bạn đã đủ hiểu để biết cần nâng cấp cái gì. Phép thử mười phút để biết nên nâng GPU hay RAM trước nằm ở bài cấu hình máy học Blender."),
        ],
        "body": """
<p class="lead">Khoá học 3D Blender ở Việt Nam hiện chia làm bốn kiểu, và chúng khác nhau ở một điểm duy nhất đáng quan tâm: bài của bạn được người trong nghề xem bao nhiêu lần. Mọi thứ còn lại, từ số buổi tới tên gọi lộ trình, đều là chi tiết phụ. Bài này là trang tổng hợp, dẫn bạn tới đúng bài hướng dẫn chi tiết theo tình trạng hiện tại của bạn.</p>

<p>Viết từ chỗ ngồi sửa bài cho người học và làm hình thương mại mỗi tuần. Không có tên nơi nào tốt nhất trong bài, chỉ có bộ tiêu chí và ba bài đọc sâu để bạn tự quyết định.</p>

<h2>Khoá học 3D Blender đang có mấy loại</h2>

<p>Bốn kiểu dưới đây bao gần hết thị trường. Chúng không xếp theo tốt xấu, mà theo việc chúng hợp với ai.</p>

<div class="table-wrap">
<table>
<thead><tr><th>Kiểu</th><th>Hợp với ai</th><th>Rủi ro lớn nhất</th></tr></thead>
<tbody>
<tr><td>Khoá quay sẵn, học theo video</td><td>Người kỷ luật, đã biết mình cần gì</td><td>Không ai nói bài bạn sai chỗ nào</td></tr>
<tr><td>Lớp nhóm theo lịch cố định</td><td>Người mới, cần nhịp và bạn học</td><td>Sĩ số đông thì mỗi bài chỉ được nhìn lướt</td></tr>
<tr><td>Kèm riêng một kèm một</td><td>Người đi làm, ít thời gian, có mục tiêu rõ</td><td>Đắt, và phụ thuộc hoàn toàn vào người kèm</td></tr>
<tr><td>Khoá chuyên mảng: sản phẩm, kiến trúc, automotive</td><td>Người đã dựng được hình, muốn đi sâu</td><td>Vào sớm quá thì không theo nổi</td></tr>
</tbody>
</table>
</div>

<p>Nếu bạn chưa mở Blender bao giờ, ba kiểu đầu đều dùng được, kiểu thứ tư thì chưa. Còn nếu bạn đã dựng được vài vật nhưng ảnh ra vẫn nhìn rẻ tiền, vấn đề của bạn nằm ở ánh sáng và vật liệu chứ không nằm ở dựng hình. Thử đối chiếu với bài <a href="blog-5-loi-lighting.html">học lighting trong Blender</a> trước, còn nếu muốn có người chữa bài thì một <a href="blog-khoa-hoc-render.html">khoá học render</a> đúng nghĩa sẽ hiệu quả hơn là học lại từ đầu.</p>

<h2>Khoá học 3D online hay khoá học 3D tại TPHCM</h2>

<p>Câu hỏi này bị hỏi nhiều hơn mức nó đáng. Hình thức lớp không quyết định bạn giỏi hay không. Thứ quyết định là số vòng bài của bạn được sửa và mức độ thẳng thắn của người sửa.</p>

<h3>Khi nào online là lựa chọn tốt hơn</h3>
<p>Bài nộp trong nghề này là file và ảnh, gửi đi trong vài giây. Người sửa mở file của bạn ra là thấy ngay bạn dựng sai ở đâu, không cần ngồi cạnh. Nếu bạn đã có máy chạy được và tự ngồi vào bàn được, khoá học 3D online tiết kiệm cho bạn hàng giờ đi lại mỗi tuần, và thời gian đó đổ vào luyện tập thì có lợi hơn nhiều.</p>

<h3>Khi nào nên chịu khó tới lớp</h3>
<p>Nếu bạn từng mua hai ba khoá online rồi bỏ dở, đừng mua khoá thứ tư. Vấn đề của bạn không phải nội dung mà là sự có mặt. Một lớp có địa điểm cụ thể ở TPHCM, có giờ cố định và có người nhìn thấy bạn vắng, giải quyết đúng chỗ đó. Đây là lý do duy nhất đáng để chọn học trực tiếp, và nó là lý do chính đáng.</p>

<p>Phần so sánh đầy đủ giữa hai hình thức, gồm cả chi phí đi lại và bảy câu nên hỏi, nằm trong bài <a href="blog-khoa-hoc-3d-tai-tphcm.html">khoá học 3D tại TPHCM</a>. Nếu bạn muốn xem cả bản đồ trước khi quyết, trang <a href="blog-chon-khoa-hoc-3d-blender.html">chọn khoá học 3D Blender</a> gom bốn trục so sánh và tám bài hướng dẫn về một chỗ.</p>

<figure>
  <img src="assets/mercedes-g63-khung-gam-va-doi-ky-thuat.webp" alt="Khung gầm xe Mercedes G63 dựng 3D bằng Blender với nhóm kỹ thuật viên đứng quanh trong xưởng, một cảnh trích từ dự án TVC" loading="lazy" width="1800" height="1013">
  <figcaption><strong>Một cảnh trong dự án TVC dựng bằng Blender.</strong> Phần khó của cảnh này không nằm ở nút bấm mà ở việc sắp xếp thứ tự công việc: dựng khối, chia vật liệu, đặt sáng, rồi mới tới render. Một khoá học 3D Blender tử tế dạy đúng cái thứ tự đó.</figcaption>
</figure>

<h2>Học phí khoá học Blender gồm những khoản nào</h2>

<p>Mình không nêu con số vì giá mỗi nơi mỗi khác và thay đổi theo thời gian. Thứ nên soi là báo giá đó gồm gì. Bốn khoản dưới hay bị nói lướt qua.</p>

<ul>
<li><strong style="color:#fff;">Số vòng sửa trên cùng một bài.</strong> Được nhận xét một lần rồi thôi khác hẳn nhận xét, sửa, rồi nhận xét lại. Đây là khoản có giá trị thật nhất và cũng hay bị để mờ nhất.</li>
<li><strong style="color:#fff;">Ai là người sửa bài.</strong> Người đứng lớp và người chấm bài nhiều khi không phải một người. Nên hỏi thẳng.</li>
<li><strong style="color:#fff;">File gốc và tài liệu.</strong> Có nơi giao file cảnh để bạn mổ xẻ, có nơi chỉ cho xem. Mổ được file của người có nghề tiết kiệm cho bạn hàng tuần mò mẫm.</li>
<li><strong style="color:#fff;">Thời gian được hỏi sau khoá.</strong> Phần lớn vướng mắc thật xuất hiện sau khi khoá kết thúc, lúc bạn làm dự án của riêng mình.</li>
</ul>

<p>Một cách so sánh công bằng hơn giá mỗi buổi: lấy học phí chia cho số lần bài của bạn được người trong nghề xem tận nơi. Cách đọc các kiểu nói về học phí, kể cả những lời hứa nên bỏ qua, mình viết kỹ trong bài <a href="blog-khoa-hoc-blender-3d-o-viet-nam.html">khoá học Blender 3D ở Việt Nam</a>, còn cách quy mọi báo giá về một con số so được thì nằm trong bài <a href="blog-hoc-phi-khoa-hoc-blender.html">học phí khoá học Blender</a>.</p>

<blockquote><p>Bạn không mua số buổi học. Bạn mua số lần có người nhìn vào bài của bạn và nói thẳng nó sai ở đâu. Mọi con số khác trên tờ báo giá đều là phụ.</p></blockquote>

<h2>Bốn bài nên đọc trước khi chọn khoá học 3D Blender</h2>

<p>Tuỳ bạn đang đứng ở đâu, một trong bốn bài dưới sẽ hợp hơn ba bài còn lại. Đọc đúng bài rồi hãy quyết định.</p>

<h3>Nếu bạn chưa từng mở Blender</h3>
<p>Đọc <a href="blog-khoa-hoc-blender-3d-cho-nguoi-moi.html">khoá học Blender 3D cho người mới</a>. Bài đó mô tả tám tuần đầu nên dạy gì, tuần nào nộp bài gì, và sáu câu nên hỏi trước khi đóng tiền. Nó cũng nói rõ những thứ một khoá cho người mới không nên nhồi vào, ví dụ hoạt hình nhân vật hay mô phỏng vải, vì đưa vào sớm chỉ làm bạn rối.</p>

<h3>Nếu bạn dựng được hình nhưng ảnh chưa đẹp</h3>
<p>Đọc <a href="blog-khoa-hoc-render.html">khoá học render</a>. Bài đó phân tích một khoá render phải có bốn phần nào, nên học Cycles hay Eevee trước, và năm dấu hiệu nhận ra một khoá chỉ dạy thao tác chứ không dạy cách chẩn đoán. Đây là giai đoạn nhiều người kẹt lâu nhất mà lại hay chọn sai khoá nhất.</p>

<h3>Nếu bạn muốn chắc phần dựng hình trước đã</h3>
<p>Đọc <a href="blog-khoa-hoc-modeling-3d.html">khoá học modeling 3D</a>. Bài đó nêu bốn phần một khoá dựng hình phải có, thứ tự ba giai đoạn nên đi qua, và sáu dấu hiệu nhận ra một khoá dựng hình sản phẩm làm được việc. Phù hợp với người thấy mình bấm được nút nhưng gặp món đồ mới là tắc.</p>

<h3>Nếu bạn đã chắc muốn làm mảng hàng hoá và thiết bị</h3>
<p>Đọc <a href="blog-khoa-hoc-dung-hinh-san-pham.html">khoá học dựng hình sản phẩm</a>. Bài đó nói rõ mảng này khác lớp modeling chung ở chỗ nào, bốn kỹ năng bắt buộc, lộ trình tám tuần và bảy câu hỏi lọc lớp. Hợp với người muốn đi thẳng vào nhánh dễ nhận việc nhất của 3D tại Việt Nam.</p>

<h3>Nếu bạn ở TPHCM và chưa chốt được hình thức học</h3>
<p>Đọc <a href="blog-khoa-hoc-3d-tai-tphcm.html">khoá học 3D tại TPHCM</a>. Bài đó so sánh học trực tiếp và học online theo độ trễ khi gặp lỗi, thời gian di chuyển và các khoản nằm ngoài học phí, kèm bảy câu nên hỏi trước khi chuyển khoản. Phù hợp với người đã biết mình muốn học gì nhưng còn do dự giữa hai hình thức.</p>

<h3>Nếu bạn học từ xa</h3>
<p>Đọc <a href="blog-khoa-hoc-3d-online.html">khoá học 3D online</a>. Bài đó phân biệt ba kiểu lớp từ xa, nêu bốn tiêu chí chọn lớp và cách dựng nhịp học hằng tuần, phần làm hỏng nhiều khoá online hơn cả chất lượng bài giảng.</p>

<h3>Nếu bạn đang so nhiều nơi và sợ mất tiền oan</h3>
<p>Đọc <a href="blog-khoa-hoc-blender-3d-o-viet-nam.html">khoá học Blender 3D ở Việt Nam</a>. Bài đó chia thị trường thành bốn loại, dịch các cách nói về học phí sang nghĩa thật, và đưa bảy câu hỏi mà một nơi làm ăn tử tế sẽ trả lời được ngay.</p>

<p>Ngoài ba bài trên, nếu bạn còn phân vân giữa việc bỏ tiền và tự mò, bài <a href="blog-tu-hoc-blender-hay-hoc-kem.html">tự học Blender hay học kèm</a> so sánh thẳng hai con đường, kể cả trường hợp tự học là lựa chọn đúng.</p>

<h2>Danh sách kiểm tra trước khi đóng tiền</h2>

<ol>
<li><strong style="color:#fff;">Xem bài của học viên, không xem bài của giảng viên.</strong> Bài học viên cho biết khoá dạy được gì, bài giảng viên chỉ cho biết người đó giỏi gì.</li>
<li><strong style="color:#fff;">Hỏi tuần đầu tiên nộp gì.</strong> Không trả lời cụ thể được nghĩa là chưa có lịch bài nộp.</li>
<li><strong style="color:#fff;">Hỏi một bài được nhận xét mấy vòng.</strong> Dưới hai vòng thì bạn gần như chỉ nghe giảng.</li>
<li><strong style="color:#fff;">Hỏi ai chấm bài và người đó đang làm nghề gì.</strong> Người còn làm job thật sẽ sửa khác người chỉ đi dạy.</li>
<li><strong style="color:#fff;">Đưa cấu hình máy của bạn và hỏi thẳng.</strong> Câu trả lời tử tế sẽ nói rõ phần nào chạy được, phần nào phải giảm chất lượng khi luyện.</li>
<li><strong style="color:#fff;">Hỏi khoá đi theo mảng nào.</strong> Sản phẩm, kiến trúc và automotive đòi hỏi cách làm khác nhau, khoá dạy chung chung thường không đi sâu được mảng nào.</li>
<li><strong style="color:#fff;">Hỏi sau khoá còn được hỏi bài không, trong bao lâu.</strong> Đây là khoản chênh lệch lớn giữa các nơi mà ít ai để ý.</li>
</ol>

<p>Nếu câu hỏi số năm làm bạn lo, đọc <a href="blog-cau-hinh-may-hoc-blender.html">cấu hình máy học Blender</a> trước. Trong đó có mốc cụ thể cho biết khi nào nâng cấp máy mới thật sự có nghĩa, và vì sao máy yếu hiếm khi là thứ đang cản bạn ở giai đoạn đầu.</p>

<h2>Khoá học không làm thay bạn những gì</h2>

<p>Phần này nói mặt bất lợi, vì gần như không nơi nào tự nói ra.</p>

<p>Khoá học rút ngắn thời gian mò mẫm, nó không rút ngắn thời gian luyện tay. Số giờ bạn ngồi làm vẫn phải đủ, và không ai làm hộ được. Một người học khoá tốt nhưng mỗi tuần chỉ động vào Blender một buổi sẽ đi chậm hơn người tự học mà làm đều bốn buổi.</p>

<p>Khoá học cũng không tạo ra portfolio cho bạn. Bài tập trong khoá là bài tập, người tuyển dụng nhìn ra ngay. Bộ hình đi xin việc phải có ít nhất vài dự án bạn tự đặt đề bài và tự làm trọn, kể cả phần chán như dọn file và xuất nhiều tỉ lệ khung.</p>

<p>Và khoá học không thay được việc chọn hướng. Sớm hay muộn bạn phải quyết định mình đi theo sản phẩm, kiến trúc, automotive hay sự kiện. Muốn biết mỗi hướng dẫn tới công việc gì, xem qua vài shot bên trang <a href="dich-vu.html">dịch vụ render 3D sản phẩm</a>, đó là mức hoàn thiện khách thường yêu cầu.</p>

<p>Còn nếu bạn chưa chắc nên gắn với Blender hay một phần mềm khác, đọc phần <a href="blog-blender-hay-3dsmax-c4d.html">so sánh Blender, 3ds Max và Cinema 4D</a> trước khi đóng tiền bất cứ khoá nào, vì chọn sai công cụ tốn nhiều thời gian hơn chọn sai khoá.</p>

<h2>Hỏi đáp nhanh</h2>

<p class="faq-q">Khoá học 3D Blender có cần biết vẽ không?</p>
<p>Không, với mảng sản phẩm, hard-surface và kiến trúc. Vẽ tay chỉ thành lợi thế rõ rệt khi bạn làm nhân vật hoặc tạo hình sáng tạo. Phần lớn công việc thương mại ở Việt Nam hiện nay không đòi hỏi kỹ năng đó.</p>

<p class="faq-q">Đang đi làm trái ngành, mỗi tuần được khoảng sáu tiếng, có theo nổi không?</p>
<p>Theo nổi, nhưng phải chấp nhận tiến độ chậm hơn lịch chuẩn. Sáu tiếng một tuần đủ để hoàn thành một bài nhỏ, không đủ để vừa học vừa làm dự án lớn. Nhóm này thường hợp với hình thức kèm riêng hơn, vì lịch linh hoạt và mỗi buổi đi thẳng vào bài của bạn, chi tiết trong bài <a href="blog-hoc-blender-kem-1-1.html">học Blender kèm một kèm một</a>. Cách xếp sáu giờ đó vào một tuần đi làm, kèm phương án cho tuần bận, nằm ở bài <a href="blog-khoa-hoc-3d-blender-cho-nguoi-di-lam.html">khoá học 3D Blender cho người đi làm</a>.</p>

<p class="faq-q">Học xong khoá là nhận được job luôn chứ?</p>
<p>Không nên kỳ vọng như vậy. Mốc thực tế là sau khoá bạn có quy trình làm việc và vài bài đủ tốt, rồi cần thêm một giai đoạn làm dự án tự đặt đề bài trước khi có khách trả tiền. Các mốc thời gian cụ thể mình viết trong bài <a href="blog-hoc-blender-3d-bao-lau.html">học Blender 3D bao lâu thì nhận được job đầu tiên</a>.</p>

<p class="faq-q">Có nên học nhiều phần mềm cùng lúc cho chắc không?</p>
<p>Không. Học một phần mềm tới mức làm được việc rồi mới tính chuyện thứ hai. Người rải đều ba phần mềm trong năm đầu thường không dùng tốt cái nào, và thị trường tuyển người làm được việc chứ không tuyển người biết nhiều tên phần mềm.</p>

<p class="faq-q">Chưa có máy mạnh thì có nên đăng ký khoá học 3D Blender không?</p>
<p>Nên, nếu bạn bắt đầu từ dựng hình và bố cục. Hai phần đó chạy tốt trên máy phổ thông. Máy chỉ trở thành rào cản khi bạn render cảnh nặng hoặc làm hoạt hình, và lúc đó bạn đã đủ hiểu để biết cần nâng cấp cái gì. Phép thử mười phút để biết nên nâng GPU hay RAM trước nằm ở bài <a href="blog-cau-hinh-may-hoc-blender.html">cấu hình máy học Blender</a>.</p>

<hr class="hr">

<p>Nếu bạn nhắm hẳn mảng xe, bài <a href="blog-khoa-hoc-3d-automotive.html">khoá học 3D automotive</a> mô tả riêng lộ trình đó, gồm thời gian thật và phép thử một tuần để biết mình có hợp hay không.</p>

<p>Nếu sau khi đọc bạn đã biết mình thuộc nhóm nào, xem trước hai hệ đào tạo ở trang <a href="khoa-hoc.html">khoá học Blender 3D</a>, trong đó ghi rõ lịch nộp bài và cách sửa bài. Còn nếu muốn tự thử trước khi quyết định, tải <a href="cam-nang.html">cẩm nang miễn phí</a> và làm hết phần bài tập trong đó. Ba tuần sau bạn sẽ tự biết mình cần một khoá học 3D Blender, hay chỉ cần thêm kỷ luật.</p>
""",
    },
    {
        "slug": "khoa-hoc-modeling-3d",
        "title": "Khoá học modeling 3D: học gì, theo thứ tự nào",
        "desc": "Khoá học modeling 3D nên dạy gì, theo thứ tự nào, bốn mảng dựng hình khác nhau ra sao, kèm bảng tự chấm file để biết bài của bạn đã đạt hay chưa.",
        "tag": "Định hướng",
        "date": "2026-10-02",
        "date_vn": "02/10/2026",
        "updated": "2026-12-03",
        "updated_vn": "03/12/2026",
        "read": "12 phút đọc",
        "thumb": "assets/blog-thumb-khoa-hoc-modeling-3d.webp",
        "faq": [
            ("Khoá học modeling 3D có cần biết vẽ tay không?",
             "Không, với mảng sản phẩm và hard surface. Thứ cần là khả năng nhìn ra khối và đọc tỉ lệ, hai thứ này luyện bằng cách đo và dựng chứ không phải bằng bút chì. Vẽ tay chỉ thành lợi thế rõ khi bạn làm nhân vật hoặc tạo hình sáng tạo."),
            ("Máy cấu hình phổ thông có học modeling được không?",
             "Được, và đây là giai đoạn dễ chịu nhất với máy yếu. Dựng khối và chỉnh lưới gần như không dùng tới card đồ hoạ mạnh. Máy chỉ thành rào cản ở bước render cảnh nặng, lúc đó bạn đã đủ hiểu để biết nên nâng cấp cái gì."),
            ("Học modeling bao lâu thì dựng được món đồ phức tạp?",
             "Ước lượng từ các nhóm học viên đã đi qua, khoảng hai tới bốn tháng làm đều để dựng gọn một món đồ gia dụng nhiều chi tiết. Con số này phụ thuộc số giờ thật sự ngồi dựng mỗi tuần nhiều hơn phụ thuộc khoá học."),
            ("Nên học modeling trước hay học render trước?",
             "Modeling trước, vì không có hình thì không có gì để chiếu sáng. Nhưng đừng đợi dựng thật giỏi mới học render. Khi bạn dựng xong được ba bốn món đồ đơn giản mà tỉ lệ đúng, đó là lúc hợp lý để bắt đầu học ánh sáng song song."),
            ("Một khoá học modeling 3D thường kéo dài bao nhiêu buổi?",
             "Các lớp dựng hình trên thị trường hay nằm trong khoảng tám tới mười sáu buổi, đây là ước lượng từ mô tả khoá chứ không phải con số chuẩn. Số buổi ít nói lên chất lượng. Thứ đáng hỏi là mỗi bài của bạn được sửa mấy vòng và có được mở file ra soi lưới hay chỉ xem ảnh kết quả."),
            ("Học modeling bằng Blender rồi chuyển sang phần mềm khác có mất thời gian không?",
             "Phần tư duy khối, dòng cạnh và tỉ lệ đi theo bạn nguyên vẹn, chỉ phần phím tắt và tên công cụ phải học lại, thường mất vài tuần làm quen. Người đã dựng chắc tay đổi phần mềm nhanh hơn người thuộc thao tác mà chưa hiểu vì sao làm vậy."),
        ],
        "body": """
<p class="lead">Một khoá học modeling 3D làm được việc dạy bạn thứ tự dựng hình trước khi dạy nút bấm: đọc khối lớn của vật thật, dựng khối đó cho đúng tỉ lệ, rồi mới cắt chi tiết và chỉ chia nhỏ lưới ở chỗ bắt buộc. Khoá nào mở đầu bằng danh sách công cụ, bạn sẽ thuộc thao tác mà vẫn đứng hình khi gặp một món đồ chưa ai dựng mẫu sẵn.</p>

<p>Bài này viết từ chỗ ngồi dựng hình sản phẩm cho khách và sửa bài cho người học mỗi tuần. Không có tên nơi nào tốt nhất, chỉ có nội dung một khoá dựng hình nên có, thứ tự học hợp lý, và những chỗ các khoá hay cắt bớt vì khó quay thành video đẹp.</p>

<h2>Khoá học modeling 3D thật ra dạy cái gì</h2>

<p>Modeling là việc biến một vật có thật, hoặc một bản vẽ, thành khối ba chiều có tỉ lệ đúng và bề mặt sạch. Nghe đơn giản nhưng phần lớn người mới hiểu sai trọng tâm: họ nghĩ mình đang học phần mềm, trong khi thứ phải học là cách nhìn.</p>

<p>Trước khi chạm chuột, người dựng hình giỏi đã tách được món đồ trước mặt thành bốn tới bảy khối cơ bản, biết khối nào là gốc và khối nào chỉ là chi tiết gắn thêm. Kỹ năng đó không nằm trong bất kỳ phím tắt nào, và nó là thứ phân biệt người dựng được mọi món đồ với người chỉ làm lại được bài giảng.</p>

<p>Nội dung tối thiểu của một khoá dựng hình nghiêm túc gồm bốn phần: đọc hình và chia khối, dựng khối chuẩn tỉ lệ, kiểm soát lưới và dòng cạnh, và dọn file để giao cho người khác dùng tiếp. Phần thứ tư hay bị bỏ, và nó là phần khiến bài của bạn bị trả lại khi đi làm thật.</p>

<p>Hai dự án sau cho thấy mức độ sạch của lưới mà một bài giao khách cần: <a href="du-an-vplas.html">dựng hình sản phẩm VPlas bằng Blender</a> với bản vẽ kỹ thuật làm gốc, và <a href="du-an-khoa-cua-thong-minh.html">bộ hình khoá cửa thông minh tách rời linh kiện</a>, nơi mỗi chi tiết bên trong đều phải dựng đủ vì ảnh tách rời không giấu được gì.</p>

<h2>Học modeling từ đâu cho đỡ mất thời gian</h2>

<p>Nếu bạn chưa vào khoá nào và muốn tự chạy thử trước, năm bước đầu kèm bài tập cho từng bước nằm ở bài <a href="blog-hoc-modeling-3d-tu-dau.html">học modeling 3D từ đâu</a>, làm hết là đủ nền để theo một lớp mà không bị tụt lại.</p>

<p>Thứ tự dưới đây là thứ tự mình thấy ít gây tắc nhất. Nó không phải thứ tự duy nhất đúng, nhưng nó tránh được cái bẫy phổ biến nhất là nhảy vào chi tiết khi khối còn sai.</p>

<h3>Giai đoạn một, dựng khối và tỉ lệ</h3>
<p>Hai tới ba tuần đầu nên chỉ làm việc với khối hộp, khối trụ và vài phép cắt cơ bản. Đề bài tốt ở giai đoạn này là những món đồ bạn cầm được trong tay: hộp đựng, cái cốc, remote điều hoà, ổ cắm. Mục tiêu không phải đẹp, mà là tỉ lệ đo được và đúng.</p>

<p>Nếu bạn đang bắt đầu từ con số không và chưa chắc nên học gì trước, bài <a href="blog-khoa-hoc-blender-3d-cho-nguoi-moi.html">khoá học Blender 3D cho người mới</a> mô tả tám tuần đầu tiên nên dạy gì và tuần nào nộp bài gì, đọc trước sẽ đỡ chọn nhầm lớp.</p>

<h3>Giai đoạn hai, dòng cạnh và bề mặt sạch</h3>
<p>Đây là chỗ nhiều người kẹt lâu nhất. Một khối trông ổn trong chế độ xem nhanh có thể vỡ hoàn toàn khi bật làm mịn, vì các cạnh chạy sai hướng. Giai đoạn này phải học cách đặt cạnh đỡ, xử lý giao tuyến giữa hai khối, và chấp nhận dựng lại từ đầu khi lưới đã rối quá mức cứu chữa.</p>

<h3>Giai đoạn ba, chi tiết và quy trình nhanh</h3>
<p>Khi khối và lưới đã chắc, lúc đó mới nói chuyện công cụ hỗ trợ. Các bộ add-on cho hard surface tiết kiệm được nhiều giờ, nhưng chúng khuếch đại cả cái đúng lẫn cái sai. Mình viết riêng về chuyện chọn và dùng chúng trong bài <a href="blog-add-on-hard-surface-blender.html">add-on hard surface cho Blender</a>, kèm cả mặt trái của việc lệ thuộc quá sớm.</p>

<figure>
  <img src="assets/khoa-cua-thong-minh-tach-roi-linh-kien.webp" alt="Hình tách rời các linh kiện của ổ khoá cửa thông minh dựng bằng Blender, từng chi tiết bung ra theo trục thẳng đứng trên nền tối" loading="lazy" width="1800" height="1013">
  <figcaption><strong>Một hình tách rời linh kiện từ dự án khoá cửa thông minh.</strong> Kiểu hình này chỉ làm được khi từng bộ phận được dựng rời và đặt gốc toạ độ đúng ngay từ đầu. Dựng dính liền một khối thì tới bước này phải làm lại toàn bộ, và đó là lý do phần dọn file nên được dạy từ sớm chứ không để cuối khoá.</figcaption>
</figure>

<h2>Khoá học modeling 3D cho mảng nào, bốn hướng đi khác nhau</h2>

<p>Cụm từ khoá học modeling 3D đang gom chung bốn nghề. Chúng dùng chung vài phím tắt, nhưng tiêu chuẩn chấm bài và thói quen làm việc thì khác hẳn nhau. Chọn nhầm mảng không làm bạn dốt đi, chỉ làm bạn mất thêm vài tháng đi vòng.</p>

<div class="table-wrap">
<table>
<thead><tr><th>Mảng</th><th>Thứ phải giỏi nhất</th><th>Bài tập điển hình</th><th>Hợp với ai</th></tr></thead>
<tbody>
<tr><td>Sản phẩm và hard surface</td><td>Tỉ lệ đo được, dòng cạnh sạch, dọn file</td><td>Dựng lại một món đồ cầm trong tay theo số đo thật</td><td>Người thích sự chính xác, nhắm hướng hình quảng cáo</td></tr>
<tr><td>Nhân vật và sinh vật</td><td>Giải phẫu, khối mềm, rút lưới sau điêu khắc</td><td>Tượng bán thân, sau đó đưa về lưới dùng được</td><td>Người có nền vẽ hoặc thích tạo hình</td></tr>
<tr><td>Kiến trúc và nội thất</td><td>Đọc bản vẽ, dựng theo lớp, quản lý thư viện</td><td>Dựng một căn phòng đúng kích thước từ mặt bằng</td><td>Người đã quen bản vẽ kỹ thuật</td></tr>
<tr><td>Automotive</td><td>Bề mặt liền mạch, phản chiếu không gãy</td><td>Dựng một mảng thân xe rồi soi bằng dải sọc phản chiếu</td><td>Người kiên nhẫn, chịu được việc dựng lại nhiều lần</td></tr>
</tbody>
</table>
</div>

<p>Mảng sản phẩm thường là chỗ vào dễ nhất, vì đề bài nằm ngay trong nhà bạn và đúng sai đo được bằng thước. Mảng automotive ngược lại, đẹp nhất nhìn từ ngoài và nản nhất khi ngồi vào, nên nếu bạn nhắm hướng này thì xem trước <a href="lo-trinh-3d-automotive.html">lộ trình 3D automotive</a> để biết mình sắp bước vào cái gì.</p>

<figure>
  <img src="assets/jhm-chi-tiet-lo-bat.webp" alt="Cận cảnh góc một chi tiết gá thép sơn đen dựng bằng Blender, thấy rõ lỗ bắt vít khoét chìm, rãnh dài và các cạnh gấp của tấm thép trên nền xám tối" loading="lazy" width="1800" height="1012">
  <figcaption><strong>Một góc chi tiết gá thép trong dự án JHM.</strong> Ở cỡ cận này, mọi thứ đều lộ: lỗ khoét chìm có tròn đều không, cạnh gấp có dày đúng tôn không, dòng cạnh quanh lỗ có bị kéo méo khi bật làm mịn không. Đây là mức soi mà một khoá dựng hình sản phẩm nên tập cho bạn quen, vì khách duyệt hình cũng phóng to đúng kiểu này.</figcaption>
</figure>

<h2>Bốn kiểu khoá học modeling 3D trên thị trường</h2>

<p>Chúng khác nhau chủ yếu ở chỗ bài của bạn được nhìn kỹ bao nhiêu lần, không phải ở số buổi.</p>

<div class="table-wrap">
<table>
<thead><tr><th>Kiểu</th><th>Mạnh ở</th><th>Yếu ở</th></tr></thead>
<tbody>
<tr><td>Video quay sẵn theo bài mẫu</td><td>Rẻ, học lại được nhiều lần</td><td>Làm theo thì ra, đổi đề bài là tắc</td></tr>
<tr><td>Lớp nhóm có bài nộp hàng tuần</td><td>Có nhịp, thấy bài người khác để so</td><td>Lớp đông thì lưới của bạn không ai soi kỹ</td></tr>
<tr><td>Kèm riêng theo dự án của bạn</td><td>Sửa đúng lỗi của bạn, đi rất nhanh</td><td>Chi phí cao, phụ thuộc người kèm</td></tr>
<tr><td>Khoá chuyên dựng hình sản phẩm</td><td>Sát việc thật, có chuẩn giao file</td><td>Vào khi chưa vững khối thì đuối</td></tr>
</tbody>
</table>
</div>

<p>Người đi làm trái ngành, mỗi tuần được vài tiếng, thường hợp kiểu thứ ba hơn cả, vì mỗi buổi đi thẳng vào bài đang làm dở. Cách thức và những trường hợp không nên chọn hình thức này, mình nói kỹ trong bài <a href="blog-hoc-blender-kem-1-1.html">học Blender kèm một kèm một</a>.</p>

<blockquote><p>Dựng hình không khó vì phần mềm phức tạp. Nó khó vì bạn phải quyết định bỏ bớt cái gì. Một khoá học modeling 3D tốt dạy bạn cách quyết định đó, chứ không dạy bạn làm cho đủ mọi chi tiết.</p></blockquote>

<h2>Dấu hiệu một khoá học dựng hình sản phẩm làm được việc</h2>

<p>Danh sách này dùng để soi trước khi đóng tiền. Không cần đủ hết, nhưng thiếu quá ba mục thì nên cân nhắc lại. Phần lộ trình tám tuần và bảy câu hỏi lọc lớp nằm riêng trong bài <a href="blog-khoa-hoc-dung-hinh-san-pham.html">khoá học dựng hình sản phẩm</a>.</p>

<ul>
<li><strong style="color:#fff;">Có bài dựng từ ảnh tham chiếu thật, không chỉ từ bản vẽ sạch.</strong> Việc thật hiếm khi có bản vẽ kỹ thuật, phần lớn chỉ có vài tấm ảnh chụp lệch góc.</li>
<li><strong style="color:#fff;">Có dạy đo và khớp tỉ lệ theo đơn vị thật.</strong> Hình sai kích thước thì mọi thứ phía sau đều sai, kể cả ánh sáng.</li>
<li><strong style="color:#fff;">Có buổi riêng về dòng cạnh và làm mịn.</strong> Nếu không có, khoá đó chỉ dạy tới mức nhìn xa thì ổn.</li>
<li><strong style="color:#fff;">Có chuẩn đặt tên, gom nhóm và đặt gốc toạ độ.</strong> Đây là phần khiến file của bạn dùng được cho người khác.</li>
<li><strong style="color:#fff;">Bài được sửa nhiều vòng trên cùng một file.</strong> Nhận xét một lần rồi chuyển bài mới là cách học chậm nhất.</li>
<li><strong style="color:#fff;">Người sửa bài có hình thương mại để bạn xem.</strong> Không phải để khoe, mà để bạn biết chuẩn họ đang nhắm tới là gì.</li>
</ul>

<p>Mục cuối đáng được nhấn thêm. Bạn có quyền xem sản phẩm của nơi dạy trước khi học, giống như xem vài shot bên trang <a href="dich-vu.html">dịch vụ render 3D sản phẩm</a> để biết mức hoàn thiện mà khách hàng thường yêu cầu, rồi tự đối chiếu với bài mẫu trong khoá.</p>

<h2>Bảng tự chấm một file dựng hình trước khi nộp</h2>

<p>Khoá nào cũng nói bài của bạn chưa đạt, nhưng ít khoá nói rõ đạt nghĩa là gì. Bảng dưới là thứ chúng tôi soi khi nhận một file từ học viên hoặc từ cộng tác viên. Bạn tự chấm được trước khi nộp, và nếu một khoá học không dạy tới sáu dòng này thì phần thiếu nằm ở đó chứ không nằm ở số buổi.</p>

<div class="table-wrap">
<table>
<thead><tr><th>Hạng mục</th><th>Đạt</th><th>Chưa đạt</th></tr></thead>
<tbody>
<tr><td>Tỉ lệ</td><td>Khớp số đo thật trong sai số nhỏ, đo lại được</td><td>Nhìn thì giống, không ai kiểm tra được bằng số</td></tr>
<tr><td>Dòng cạnh</td><td>Bật làm mịn vẫn giữ nguyên hình khối</td><td>Vỡ ở giao tuyến, phải tắt làm mịn mới chụp được</td></tr>
<tr><td>Mật độ lưới</td><td>Chỉ chia nhỏ ở chỗ bắt buộc</td><td>Chia đều toàn bộ cho chắc ăn, file nặng vô ích</td></tr>
<tr><td>Gốc toạ độ</td><td>Nằm đúng chỗ vật thật xoay quanh</td><td>Nằm ở gốc cảnh, không xoay hay ráp được</td></tr>
<tr><td>Tên và nhóm</td><td>Người khác mở file là hiểu ngay bộ phận nào</td><td>Một dãy tên mặc định đánh số tới hàng chục</td></tr>
<tr><td>Nhìn từ góc khác</td><td>Góc nào cũng đứng được</td><td>Chỉ đẹp ở đúng góc trong video bài mẫu</td></tr>
</tbody>
</table>
</div>

<p>Dòng cuối đáng để tự kiểm tra ngay hôm nay. Xoay file cũ của bạn sang một góc chưa từng chụp, nếu nó sụp thì thứ bạn đang thiếu là thói quen dựng đủ, không phải một khoá học mới. Cách đưa những file đã đạt vào một bộ hồ sơ có thứ tự nằm ở bài <a href="blog-portfolio-3d-can-co-gi.html">portfolio 3D cần có gì</a>.</p>

<h2>Nên đi hết phần miễn phí trước khi đóng tiền</h2>

<p>Lời khuyên này đi ngược với lợi ích của nơi bán khoá học, nhưng nó đúng: phần đầu của modeling là phần được dạy miễn phí nhiều nhất và đầy đủ nhất. Dựng khối, cắt gọt cơ bản, đo đạc, bạn tìm được hết trên các kênh hướng dẫn công khai.</p>

<p>Mức mà con đường miễn phí đưa bạn tới đâu, và chỗ nó dừng lại, chúng tôi viết riêng trong bài <a href="blog-khoa-hoc-blender-mien-phi.html">khoá học Blender miễn phí</a>. Tóm tắt một câu: nó cho bạn kiến thức, nó không cho bạn phản hồi và thứ tự. Khi nào nên chuyển sang trả tiền thì đọc thêm <a href="blog-tu-hoc-blender-hay-hoc-kem.html">tự học Blender hay học kèm</a>, và phần tiền bạc nằm ở bài <a href="blog-hoc-phi-khoa-hoc-blender.html">học phí khoá học Blender</a>.</p>

<p>Dấu hiệu rõ nhất để biết mình đã hết phần miễn phí: bạn làm xong bài mà không biết nó sai ở đâu, hoặc bạn dừng quá ba tuần vì không biết dựng gì tiếp. Hai thứ đó tiền mua được, phần còn lại thì không.</p>

<h2>Modeling xong rồi thì sao</h2>

<p>Dựng hình chỉ là chặng đầu. Rất nhiều người dựng khá nhưng ảnh xuất ra vẫn nhìn rẻ, và họ tưởng mình cần học dựng thêm. Thực ra vấn đề đã chuyển sang ánh sáng, vật liệu và cách xử lý ảnh cuối.</p>

<p>Nếu bạn đang ở đúng chỗ đó, học thêm modeling là phí thời gian. Bài <a href="blog-khoa-hoc-render.html">khoá học render</a> phân tích bốn phần một khoá render phải có và năm dấu hiệu nhận ra khoá chỉ dạy thao tác. Còn nếu bạn muốn nhìn toàn cảnh các loại khoá trước khi chọn, bài tổng hợp <a href="blog-khoa-hoc-3d-blender.html">khoá học 3D Blender</a> chia thị trường thành bốn nhóm và chỉ ra nhóm nào hợp với tình trạng nào.</p>

<h2>Những thứ khoá học modeling 3D không làm thay bạn</h2>

<p>Khoá học rút ngắn thời gian mò mẫm, không rút ngắn thời gian luyện tay. Số giờ ngồi dựng vẫn phải đủ. Một người học khoá tốt mà mỗi tuần chỉ mở máy một buổi sẽ đi chậm hơn người tự học nhưng làm đều.</p>

<p>Khoá học cũng không tạo portfolio cho bạn. Bài trong khoá là bài tập, người tuyển dụng nhận ra ngay vì ai học cùng khoá cũng nộp món đồ đó. Bộ hình đi xin việc cần vài món bạn tự chọn, tự đo, tự dựng trọn, kể cả phần chán như dọn lưới và xuất nhiều tỉ lệ khung.</p>

<p>Và khoá học không chọn hướng hộ bạn. Dựng hình sản phẩm, kiến trúc, automotive hay sự kiện đòi hỏi những thói quen khác nhau. Nếu chưa rõ mình hợp hướng nào, <a href="blog-lo-trinh-tu-hoc-blender.html">lộ trình tự học Blender</a> mô tả từng nhánh và các mốc kiểm tra để bạn tự đo tiến độ.</p>

<h2>Hỏi đáp nhanh</h2>

<p class="faq-q">Khoá học modeling 3D có cần biết vẽ tay không?</p>
<p>Không, với mảng sản phẩm và hard surface. Thứ cần là khả năng nhìn ra khối và đọc tỉ lệ, hai thứ này luyện bằng cách đo và dựng chứ không phải bằng bút chì. Vẽ tay chỉ thành lợi thế rõ khi bạn làm nhân vật hoặc tạo hình sáng tạo.</p>

<p class="faq-q">Máy cấu hình phổ thông có học modeling được không?</p>
<p>Được, và đây là giai đoạn dễ chịu nhất với máy yếu. Dựng khối và chỉnh lưới gần như không dùng tới card đồ hoạ mạnh. Máy chỉ thành rào cản ở bước render cảnh nặng, lúc đó bạn đã đủ hiểu để biết nên nâng cấp cái gì, chi tiết trong bài <a href="blog-cau-hinh-may-hoc-blender.html">cấu hình máy học Blender</a>.</p>

<p class="faq-q">Học modeling bao lâu thì dựng được món đồ phức tạp?</p>
<p>Ước lượng từ các nhóm học viên đã đi qua, khoảng hai tới bốn tháng làm đều để dựng gọn một món đồ gia dụng nhiều chi tiết. Con số này phụ thuộc số giờ thật sự ngồi dựng mỗi tuần nhiều hơn phụ thuộc khoá học.</p>

<p class="faq-q">Nên học modeling trước hay học render trước?</p>
<p>Modeling trước, vì không có hình thì không có gì để chiếu sáng. Nhưng đừng đợi dựng thật giỏi mới học render. Khi bạn dựng xong được ba bốn món đồ đơn giản mà tỉ lệ đúng, đó là lúc hợp lý để bắt đầu học ánh sáng song song.</p>

<p class="faq-q">Một khoá học modeling 3D thường kéo dài bao nhiêu buổi?</p>
<p>Các lớp dựng hình trên thị trường hay nằm trong khoảng tám tới mười sáu buổi, đây là ước lượng từ mô tả khoá chứ không phải con số chuẩn. Số buổi ít nói lên chất lượng. Thứ đáng hỏi là mỗi bài của bạn được sửa mấy vòng, và người sửa có mở file ra soi lưới hay chỉ xem ảnh kết quả.</p>

<p class="faq-q">Học modeling bằng Blender rồi chuyển sang phần mềm khác có mất thời gian không?</p>
<p>Phần tư duy khối, dòng cạnh và tỉ lệ đi theo bạn nguyên vẹn, chỉ phím tắt và tên công cụ phải học lại, thường mất vài tuần làm quen. Chiều ngược lại cũng vậy, mình mô tả kỹ trong bài <a href="blog-chuyen-tu-3ds-max-sang-blender.html">chuyển từ 3ds Max sang Blender</a>.</p>

<hr class="hr">

<p>Với người nhắm mảng xe, phần dựng hình chỉ là chặng đầu và yêu cầu về bề mặt sẽ cao hơn hẳn, chi tiết trong bài <a href="blog-khoa-hoc-3d-automotive.html">khoá học 3D automotive</a>.</p>

<p>Nếu bạn đã xác định được mình đang ở giai đoạn nào trong ba giai đoạn phía trên, xem trước hai hệ đào tạo ở trang <a href="khoa-hoc.html">khoá học Blender 3D</a>, trong đó ghi rõ bài nộp từng tuần và cách sửa bài. Còn nếu muốn tự kiểm tra trước khi quyết định, tải <a href="cam-nang.html">cẩm nang miễn phí</a> và dựng hết phần bài tập trong đó, đối chiếu với thứ tự học trong bài <a href="blog-giao-trinh-modeling-trong-blender.html">giáo trình modeling trong Blender</a>. Làm xong bạn sẽ tự biết mình cần một khoá học modeling 3D, hay chỉ cần ngồi vào bàn đều hơn.</p>
""",
    },
    {
        "slug": "khoa-hoc-3d-tai-tphcm",
        "title": "Khoá học 3D tại TPHCM: chọn offline hay online",
        "desc": "Khoá học 3D tại TPHCM học trực tiếp có thật sự hơn học online? So sánh thời gian đi lại, tốc độ sửa bài, học phí và cách kiểm tra một lớp trước khi đóng tiền.",
        "tag": "Định hướng",
        "date": "2026-10-05",
        "date_vn": "05/10/2026",
        "read": "9 phút đọc",
        "thumb": "assets/blog-thumb-khoa-hoc-3d-tai-tphcm.webp",
        "faq": [
            ('Khoá học 3D tại TPHCM có bắt buộc phải học trực tiếp không?',
             'Không. Nhiều nơi, gồm cả LXAM Academy, dạy cả online và trực tiếp tại TPHCM với cùng nội dung. Điều cần hỏi là lớp online có chữa bài riêng hay chỉ phát video, vì đó mới là phần tạo ra khác biệt.'),
            ('Người đi làm toàn thời gian học được không?',
             'Được, nhưng phải tính thật số giờ rảnh mỗi tuần. Ước lượng từ các nhóm đã đi qua, cần khoảng sáu tới mười giờ mỗi tuần để theo kịp một chương trình có nộp bài. Dưới mức đó, nên chọn lớp cho phép giãn tiến độ thay vì lớp có lịch cứng.'),
            ('Chưa biết vẽ thì học khoá 3D được không?',
             'Được. Dựng hình sản phẩm và phối cảnh dựa vào quan sát tỉ lệ và hình khối, không dựa vào kỹ năng vẽ tay. Bài khoá học Blender 3D cho người mới nói rõ phần nền tối thiểu thật sự cần.'),
            ('Học bao lâu thì nhận được việc?',
             'Tuỳ vào việc bạn có được sửa bài đều hay không, và tuỳ mảng bạn nhắm. Khoảng ước lượng cùng các mốc cụ thể nằm trong bài học Blender 3D bao lâu, kèm phần nói thẳng về những trường hợp lâu hơn trung bình.'),
            ('Học phí chênh nhau nhiều thì nên chọn rẻ hay đắt?',
             'Chọn theo đơn giá mỗi lần bài của bạn được chữa, không theo tổng học phí. Một khoá đắt gấp đôi nhưng chữa bài hằng tuần thường rẻ hơn tính theo giá trị thật so với một khoá rẻ chỉ phát video.'),
        ],
        "body": """
<p class="lead">Nếu bạn đang tìm khoá học 3D tại TPHCM, câu hỏi thật sự không phải trung tâm nào nổi tiếng hơn, mà là bạn có cần ngồi cùng phòng với người sửa bài hay không. Với phần lớn người mới, học trực tiếp giúp ba tháng đầu đỡ hoang mang. Từ tháng thứ tư trở đi, cái quyết định tiến độ là tần suất bài được chữa, không phải chỗ ngồi.</p>

<p>Bài này không xếp hạng trung tâm. Nó mô tả những khác biệt thật giữa hai hình thức, các khoản tiền và thời gian ít ai tính trước, và một danh sách câu hỏi bạn nên hỏi trước khi chuyển khoản. Ở LXAM Studio, chúng tôi dạy cả hai hình thức, nên bài viết cố gắng nói cả mặt bất lợi của từng bên.</p>

<h2>Khoá học 3D tại TPHCM: học trực tiếp được gì</h2>

<p>Lợi thế lớn nhất của một lớp 3D offline ở Sài Gòn không phải máy phòng lab, mà là độ trễ khi bạn gặp lỗi. Người mới thường kẹt ở những chỗ rất nhỏ: một modifier bật sai thứ tự, một scale chưa apply, một đèn đặt ngoài vùng ảnh hưởng. Tự tìm có thể mất một buổi. Người ngồi cạnh nhìn màn hình thì mất ba mươi giây.</p>

<h3>Thứ hai: nhịp học bị ép</h3>
<p>Có lịch tới lớp nghĩa là mỗi tuần bạn buộc phải mở Blender ít nhất một lần, dù tuần đó công việc có bận. Nghe đơn giản nhưng đây mới là lý do nhiều người học offline đi xa hơn người học online, chứ không phải vì bài giảng hay hơn.</p>

<h3>Thứ ba: thấy người khác làm</h3>
<p>Ngồi trong lớp, bạn thấy cách bạn bên cạnh xoay viewport, gán vật liệu, sửa topology. Những thao tác đó không ai dạy thành bài, nhưng chúng là phần lớn tốc độ làm việc về sau.</p>

<p>Phần lớn job 3D ở TPHCM đi theo mùa sự kiện và mùa ra mắt sản phẩm. <a href="du-an-chivas-15-trung-bay.html">Bộ phối cảnh kệ trưng bày Chivas 15</a> là dạng việc hay gặp nhất: dựng nhiều phương án cho cùng một hạng mục để bên thi công chọn, chứ không phải một tấm hình đẹp duy nhất.</p>

<h2>Học online được gì mà offline không có</h2>

<p>Mặt ngược lại cũng thật. Một khoá học 3D online chấm bài đều đặn có ba thứ mà lớp trực tiếp khó bù.</p>

<p><strong style="color:#fff;">Bạn học trên máy của mình.</strong> Đây là điểm bị coi nhẹ nhất. Học trên máy phòng lab rồi về nhà mở máy yếu hơn là lúc nhiều người bỏ cuộc, vì cảnh render ở lớp mượt mà ở nhà thì treo. Nếu chưa rõ máy mình đủ hay không, xem trước phần <a href="blog-cau-hinh-may-hoc-blender.html">cấu hình máy học Blender</a> rồi hãy tính chuyện đăng ký.</p>

<p><strong style="color:#fff;">Bạn xem lại được.</strong> Lighting và render là hai khâu phải nghe lại nhiều lần mới ngấm. Lớp trực tiếp giảng một lần, bạn ghi được bao nhiêu thì còn bấy nhiêu.</p>

<p>Ba lợi thế trên chỉ thành hiện thực khi khoá từ xa có chữa bài và có hạn nộp. Cách phân biệt ba kiểu lớp và danh sách câu hỏi trước khi đăng ký nằm trong bài <a href="blog-khoa-hoc-3d-online.html">khoá học 3D online</a>.</p>

<p><strong style="color:#fff;">Bạn không mất thời gian đi lại.</strong> Ở TPHCM, hai buổi mỗi tuần vào giờ tan tầm thường tốn một tiếng rưỡi tới hai tiếng di chuyển cho mỗi buổi. Một khoá bốn tháng là khoảng năm mươi tới sáu mươi giờ ngồi xe. Số giờ đó, nếu đổ vào dựng hình, đủ để làm xong hai ba món trong portfolio.</p>

<blockquote><p>Lớp trực tiếp bán cho bạn sự tập trung. Lớp online bán cho bạn thời gian. Cái nào đáng hơn phụ thuộc vào thứ bạn đang thiếu.</p></blockquote>

<h2>Bảng so sánh hai hình thức</h2>

<div class="table-wrap">
<table>
<thead><tr><th>Tiêu chí</th><th>Học trực tiếp tại TPHCM</th><th>Học online có chữa bài</th></tr></thead>
<tbody>
<tr><td>Độ trễ khi gặp lỗi</td><td>Gần như tức thì trong buổi học</td><td>Vài giờ tới một ngày, tuỳ cam kết của lớp</td></tr>
<tr><td>Thời gian di chuyển</td><td>Ước lượng 50 đến 60 giờ cho khoá 4 tháng</td><td>Không</td></tr>
<tr><td>Máy thực hành</td><td>Máy lớp, có thể khác máy ở nhà</td><td>Máy của bạn, đúng điều kiện thật</td></tr>
<tr><td>Xem lại bài</td><td>Phụ thuộc ghi chú của bạn</td><td>Xem lại không giới hạn nếu có bản ghi</td></tr>
<tr><td>Nhịp học</td><td>Bị ép theo lịch, dễ giữ đều</td><td>Tự giữ, dễ trôi nếu không có deadline nộp bài</td></tr>
<tr><td>Chi phí ngoài học phí</td><td>Đi lại, ăn uống, đôi khi gửi xe</td><td>Internet, có thể phải nâng cấp máy</td></tr>
<tr><td>Phù hợp nhất với</td><td>Người mới hoàn toàn, người khó tự kỷ luật</td><td>Người đi làm, người ở xa, người đã biết cơ bản</td></tr>
</tbody>
</table>
</div>

<p>Nhìn bảng này sẽ thấy hai hình thức không hơn kém nhau tuyệt đối. Chúng phục vụ hai loại vấn đề khác nhau. Nếu bạn còn chưa chắc mình thuộc loại nào, bài <a href="blog-tu-hoc-blender-hay-hoc-kem.html">tự học Blender hay học kèm</a> mô tả dấu hiệu nhận biết cụ thể hơn.</p>

<figure>
  <img src="assets/mercedes-g63-khung-gam-va-doi-ky-thuat.webp" alt="Khung gầm và cụm chi tiết kỹ thuật xe Mercedes G63 dựng bằng Blender, hiển thị dạng wireframe trên nền tối" loading="lazy" width="1800" height="1013">
  <figcaption><strong>Một cụm kỹ thuật trong dự án Mercedes G63 của LXAM Studio.</strong> Những bài như thế này là lúc khác biệt giữa có người chữa bài và không có hiện rõ nhất, vì lỗi nằm ở cách tổ chức khối chứ không ở thao tác.</figcaption>
</figure>

<h2>Học phí và những khoản ít ai tính trước</h2>

<p>Chúng tôi không nêu con số cụ thể của các đơn vị khác, vì học phí thay đổi theo thời điểm và theo việc lớp có chữa bài hay không. Thay vào đây là cách tính cho đủ, để bạn so sánh táo với táo.</p>

<p>Cách tính đầy đủ, kèm bốn khoản nằm ngoài hoá đơn, mình viết riêng trong bài <a href="blog-hoc-phi-khoa-hoc-blender.html">học phí khoá học Blender</a>. Rút gọn lại: khi hỏi học phí, hãy quy về ba con số: tổng tiền, số buổi có người sửa bài trực tiếp cho bài của bạn, và số bài bạn phải nộp. Một khoá rẻ mà chỉ chiếu video rồi hỏi đáp chung thì đơn giá mỗi lần được chữa bài cao hơn nhiều so với một khoá đắt hơn nhưng sửa bài hằng tuần.</p>

<h3>Các khoản nằm ngoài hoá đơn</h3>
<ul>
<li>Thời gian đi lại, nếu học offline. Quy ra giờ rồi tự định giá giờ của bạn.</li>
<li>Nâng cấp máy, nếu cấu hình hiện tại không kham được khâu render.</li>
<li>Ổ cứng và sao lưu. File 3D phình nhanh hơn người mới tưởng.</li>
<li>Thời gian làm bài ở nhà. Phần này luôn lớn hơn số giờ trên lớp, bất kể hình thức nào.</li>
</ul>

<p>Nếu bạn muốn tự ước lượng trước khi tốn tiền, tải <a href="cam-nang.html">cẩm nang Blender miễn phí</a> và làm hết phần bài tập trong đó. Làm xong, bạn sẽ biết mình thiếu bài giảng hay chỉ thiếu thời gian ngồi vào bàn. Hai thứ đó cần hai giải pháp khác nhau.</p>

<h2>Danh sách kiểm tra trước khi đóng tiền</h2>

<p>Dùng được cho cả lớp offline ở TPHCM và lớp online. Hỏi thẳng, nơi dạy tử tế sẽ trả lời thẳng.</p>

<ul>
<li>Mỗi tuần tôi nộp mấy bài, và bài của tôi được chữa riêng hay nhận xét chung cho cả lớp?</li>
<li>Người chữa bài có đang làm dự án thật không, và tôi xem được dự án đó ở đâu?</li>
<li>Kết thúc khoá, tôi có bao nhiêu món hoàn chỉnh đủ đưa vào portfolio?</li>
<li>Nếu nghỉ một buổi thì học bù thế nào, có bản ghi hay không?</li>
<li>Lớp dạy cả khâu render và hậu kỳ, hay dừng ở dựng hình?</li>
<li>Có yêu cầu cấu hình máy tối thiểu nào không?</li>
<li>Xem được một bài đã chữa của học viên cũ không, kèm phần nhận xét?</li>
</ul>

<p>Câu cuối là câu lọc mạnh nhất. Một nơi có chữa bài thật thì luôn có sẵn ví dụ để đưa bạn xem. Trang <a href="hoc-vien.html">bài tập học viên</a> của chúng tôi là ví dụ về dạng bằng chứng bạn nên đòi ở bất cứ đâu bạn định học.</p>

<h2>Ai nên học offline, ai nên học online</h2>

<p>Chọn lớp trực tiếp nếu bạn chưa từng mở Blender, nếu bạn biết rõ mình hay bỏ giữa đường khi không có lịch, hoặc nếu bạn ở trong bán kính di chuyển dưới bốn mươi phút. Ba tháng đầu, việc có người ngồi cạnh tiết kiệm rất nhiều buổi loay hoay vô ích.</p>

<p>Chọn lớp online nếu bạn đang đi làm với giờ không cố định, nếu bạn ở xa trung tâm, hoặc nếu bạn đã dựng được vài món và cái đang thiếu là người chẩn đoán chỗ kẹt. Giai đoạn này, hình thức <a href="blog-hoc-blender-kem-1-1.html">học kèm 1 kèm 1 Blender</a> thường hiệu quả hơn cả lớp đông, dù online hay offline.</p>

<p>Và một lựa chọn ít người nghĩ tới: học trực tiếp giai đoạn đầu để lấy nền và nhịp, rồi chuyển sang online khi đã tự đi được. Cách này giữ được ưu điểm của cả hai mà không phải trả giá cho nhược điểm của bên nào quá lâu.</p>

<h2>Lộ trình gợi ý nếu bạn đang ở TPHCM</h2>

<p>Bốn bước, theo đúng thứ tự này.</p>

<p><strong style="color:#fff;">Một.</strong> Xác định mục tiêu nghề trước khi chọn lớp. Dựng hình sản phẩm, phối cảnh sự kiện và TVC ô tô đòi ba bộ kỹ năng khác nhau. Chọn lớp trước khi chọn mục tiêu là cách chắc chắn nhất để học xong vẫn không biết nộp portfolio đi đâu.</p>

<p><strong style="color:#fff;">Hai.</strong> Làm hết phần bài tập trong cẩm nang. Mất một đến hai tuần, và nó loại bỏ phần lớn rủi ro chọn sai.</p>

<p><strong style="color:#fff;">Ba.</strong> Đi qua danh sách bảy câu hỏi ở trên với hai hoặc ba nơi bạn đang nhắm. So tổng tiền chia cho số lần được chữa bài, không so học phí thuần.</p>

<p><strong style="color:#fff;">Bốn.</strong> Chốt hình thức theo hoàn cảnh thật của bạn, không theo lời khuyên chung. Người ở Thủ Đức đi học ở quận 1 vào giờ cao điểm sẽ bỏ lớp sau tháng thứ hai, bất kể lớp đó tốt cỡ nào.</p>

<p>Nếu bạn muốn xem một ví dụ cụ thể về cách một chương trình được chia theo tuần, xem hai hệ ở trang <a href="khoa-hoc.html">khoá học 3D Blender</a>, trong đó ghi rõ bài nộp từng tuần và cách chữa bài. Còn nếu bạn đang nhắm khâu kết xuất là điểm yếu lớn nhất, đọc thêm bài <a href="blog-khoa-hoc-render.html">khoá học render</a> trước khi quyết định.</p>

<h2>Hỏi đáp</h2>

<p class="faq-q">Khoá học 3D tại TPHCM có bắt buộc phải học trực tiếp không?</p>
<p>Không. Nhiều nơi, gồm cả LXAM Academy, dạy cả online và trực tiếp tại TPHCM với cùng nội dung. Điều cần hỏi là lớp online có chữa bài riêng hay chỉ phát video, vì đó mới là phần tạo ra khác biệt.</p>

<p class="faq-q">Người đi làm toàn thời gian học được không?</p>
<p>Được, nhưng phải tính thật số giờ rảnh mỗi tuần. Ước lượng từ các nhóm đã đi qua, cần khoảng sáu tới mười giờ mỗi tuần để theo kịp một chương trình có nộp bài. Dưới mức đó, nên chọn lớp cho phép giãn tiến độ thay vì lớp có lịch cứng.</p>

<p class="faq-q">Chưa biết vẽ thì học khoá 3D được không?</p>
<p>Được. Dựng hình sản phẩm và phối cảnh dựa vào quan sát tỉ lệ và hình khối, không dựa vào kỹ năng vẽ tay. Bài <a href="blog-khoa-hoc-blender-3d-cho-nguoi-moi.html">khoá học Blender 3D cho người mới</a> nói rõ phần nền tối thiểu thật sự cần.</p>

<p class="faq-q">Học bao lâu thì nhận được việc?</p>
<p>Tuỳ vào việc bạn có được sửa bài đều hay không, và tuỳ mảng bạn nhắm. Khoảng ước lượng cùng các mốc cụ thể nằm trong bài <a href="blog-hoc-blender-3d-bao-lau.html">học Blender 3D bao lâu</a>, kèm phần nói thẳng về những trường hợp lâu hơn trung bình.</p>

<p class="faq-q">Học phí chênh nhau nhiều thì nên chọn rẻ hay đắt?</p>
<p>Chọn theo đơn giá mỗi lần bài của bạn được chữa, không theo tổng học phí. Một khoá đắt gấp đôi nhưng chữa bài hằng tuần thường rẻ hơn tính theo giá trị thật so với một khoá rẻ chỉ phát video.</p>

<hr class="hr">

<p>Nếu bạn đang ở TPHCM và chưa chốt được hình thức, cứ nhắn mô tả hoàn cảnh của bạn: giờ rảnh mỗi tuần, khoảng cách di chuyển, máy đang dùng và mảng bạn nhắm. Chúng tôi nói thẳng là nên học trực tiếp, học online, hay chưa nên đóng tiền cho khoá nào cả mà cứ tải <a href="cam-nang.html">cẩm nang</a> làm trước một tháng. Không cần đăng ký gì.</p>
""",
    },
    {
        "slug": "hoc-phi-khoa-hoc-blender",
        "title": "Học phí khoá học Blender: tính sao cho đúng",
        "desc": "Học phí khoá học Blender chênh nhau rất xa. Cách quy mọi báo giá về đơn giá mỗi lần được chữa bài, bốn khoản nằm ngoài hoá đơn và câu hỏi lọc lớp kém.",
        "tag": "Định hướng",
        "date": "2026-10-07",
        "date_vn": "07/10/2026",
        "read": "9 phút đọc",
        "thumb": "assets/blog-thumb-hoc-phi-khoa-hoc-blender.webp",
        "faq": [
            ('Học phí khoá học Blender khoảng bao nhiêu là hợp lý?',
             'Không có mức chung, vì một khoá phát video và một khoá chữa bài hằng tuần là hai sản phẩm khác nhau. Thay vì tìm mức hợp lý, hãy lấy tổng học phí chia cho số lần bài của bạn được chữa riêng, rồi so các báo giá bằng con số đó.'),
            ('Blender miễn phí thì sao vẫn phải trả học phí?',
             'Vì bạn trả cho thời gian của người chữa bài và cho cơ chế buộc bạn nộp bài đều, không trả cho phần mềm. Nếu bạn đã có khả năng tự kỷ luật và tự chẩn đoán lỗi, tài liệu miễn phí hoàn toàn đủ.'),
            ('Khoá đắt có chắc tốt hơn khoá rẻ không?',
             'Không chắc. Giá cao chỉ hợp lý khi nó mua được thời lượng dành riêng cho bạn. Một khoá đắt mà vẫn bốn mươi người một lớp và nhận xét chung thì chỉ là khoá rẻ bán giá cao.'),
            ('Có nên trả góp hoặc đóng theo từng phần?',
             'Nếu nơi dạy cho đóng theo chặng, đó thường là dấu hiệu tốt vì họ chịu rủi ro cùng bạn. Hỏi rõ điều kiện dừng giữa khoá trước khi ký, và đọc kỹ phần hoàn tiền.'),
            ('Học xong khoá là làm được việc ngay chứ?',
             'Thường là không ngay. Khoảng thời gian thực tế tới mức nhận được việc, cùng các mốc cụ thể, nằm trong bài học Blender 3D bao lâu. Bất cứ nơi nào cam kết có việc ngay sau khoá đều nên bị hỏi lại rất kỹ.'),
        ],
        "body": """
<p class="lead">Học phí khoá học Blender ở Việt Nam chênh nhau tới vài lần cho những lớp nghe mô tả gần giống nhau, nên so tổng tiền là cách so sai. Con số đáng nhìn là đơn giá mỗi lần bài của bạn được chữa riêng, cộng với số món hoàn chỉnh bạn mang ra khỏi khoá. Tính theo hai chỉ số đó, một lớp đắt gấp đôi thường lại rẻ hơn.</p>

<p>Bài này không nêu học phí của bất kỳ đơn vị nào, kể cả của chúng tôi, vì giá thay đổi theo thời điểm và theo việc lớp có chữa bài hay không. Thứ bài viết cung cấp là một cách tính bạn có thể áp lên mọi báo giá bạn nhận được, kèm bốn khoản chi phí hầu như không ai nhắc trước khi bạn chuyển khoản.</p>

<h2>Vì sao học phí khoá học Blender chênh nhau quá xa</h2>

<p>Blender miễn phí, nên toàn bộ tiền bạn trả là tiền mua thời gian của người dạy và cơ chế phản hồi. Trước khi tính tới học phí, nên đi hết phần không mất đồng nào: bài <a href="blog-khoa-hoc-blender-mien-phi.html">khoá học Blender miễn phí</a> tách năm loại tài nguyên và chỗ mỗi loại hết tác dụng. Ba mô hình dưới đây có cấu trúc chi phí hoàn toàn khác nhau, và đó là nguồn gốc của mọi khoảng cách giá.</p>

<h3>Lớp phát video, hỏi đáp chung</h3>
<p>Chi phí biên gần như bằng không, thêm một học viên không làm người dạy mất thêm giờ nào. Giá rẻ là hợp lý. Đổi lại, không ai xem cụ thể file của bạn.</p>

<h3>Lớp đông có chữa bài theo nhóm</h3>
<p>Người dạy phải mở bài thật, nhưng nhận xét được phát cho cả lớp. Giá trung bình. Phần bạn nhận được phụ thuộc vào việc bài của bạn có được chọn làm ví dụ hay không.</p>

<h3>Kèm riêng hoặc lớp rất nhỏ</h3>
<p>Mỗi giờ của người dạy chỉ phục vụ một hoặc vài người, nên giá cao nhất và đó là mức giá đúng. Mô hình này giải quyết được chỗ kẹt riêng của bạn, thứ mà video không bao giờ chạm tới. Phần so sánh chi tiết nằm trong bài <a href="blog-tu-hoc-blender-hay-hoc-kem.html">tự học Blender hay học kèm</a>.</p>

<blockquote><p>Bạn không mua bài giảng. Bài giảng về Blender trên mạng đã đủ nhiều và phần lớn là miễn phí. Bạn mua việc có người nhìn vào file của bạn và nói đúng chỗ sai.</p></blockquote>

<h2>Cách quy mọi báo giá về một con số so được</h2>

<p>Khi nhận báo giá, đừng ghi lại tổng tiền. Ghi lại bốn thứ: tổng học phí, số lần bài của chính bạn được chữa riêng trong cả khoá, số bài bắt buộc phải nộp, và số món hoàn chỉnh dự kiến có sau khoá. Rồi lấy tổng học phí chia cho số lần được chữa bài.</p>

<p>Con số đó là đơn giá phản hồi. Nó cho thấy vì sao hai lớp cùng giá có thể khác nhau hoàn toàn: một lớp mười hai tuần chữa bài hằng tuần cho đơn giá bằng một phần sáu so với một lớp cùng giá chỉ chữa bài hai lần ở giữa và cuối khoá.</p>

<h3>Chỉ số thứ hai: số món hoàn chỉnh</h3>
<p>Thứ xin việc được là portfolio, không phải chứng chỉ. Một khoá cho ra ba món hoàn chỉnh đủ đăng, kể cả khi đắt hơn, vẫn đáng hơn một khoá cho ra mười hai bài tập dở dang. Hỏi thẳng câu này trước khi đóng tiền, và đòi xem ví dụ thật. Trang <a href="hoc-vien.html">bài tập học viên</a> của chúng tôi là dạng bằng chứng bạn nên yêu cầu ở bất cứ nơi nào bạn định học.</p>

<h2>Bảng so sánh ba mô hình theo chi phí thật</h2>

<div class="table-wrap">
<table>
<thead><tr><th>Tiêu chí</th><th>Khoá video, hỏi đáp chung</th><th>Lớp đông có chữa bài nhóm</th><th>Kèm riêng hoặc lớp rất nhỏ</th></tr></thead>
<tbody>
<tr><td>Mức học phí tương đối</td><td>Thấp nhất</td><td>Trung bình</td><td>Cao nhất</td></tr>
<tr><td>Bài của bạn được xem riêng</td><td>Không, hoặc rất hạn chế</td><td>Có, nhưng nhận xét chung cho lớp</td><td>Có, từng bài</td></tr>
<tr><td>Đơn giá mỗi lần được chữa bài</td><td>Rất cao vì số lần gần bằng không</td><td>Trung bình</td><td>Thường thấp nhất tính theo giá trị</td></tr>
<tr><td>Rủi ro bỏ giữa đường</td><td>Cao nhất, không ai nhắc bạn nộp bài</td><td>Trung bình</td><td>Thấp nhất</td></tr>
<tr><td>Phù hợp khi</td><td>Bạn đã có nền và chỉ cần tài liệu</td><td>Bạn mới bắt đầu, cần nhịp và bạn học</td><td>Bạn đang kẹt ở một khâu cụ thể</td></tr>
<tr><td>Thứ thường thiếu</td><td>Chẩn đoán chỗ sai của riêng bạn</td><td>Thời lượng dành riêng cho bạn</td><td>Môi trường có người cùng học</td></tr>
</tbody>
</table>
</div>

<p>Bảng này không nói mô hình nào tốt nhất. Nó nói rằng mức giá phản ánh thứ bạn nhận được, và sai lầm phổ biến nhất là trả tiền cho mô hình rẻ khi vấn đề của bạn chỉ mô hình đắt mới giải được. Nếu bạn còn chưa rõ mình đang thiếu gì, hai bài <a href="blog-khoa-hoc-blender-3d-cho-nguoi-moi.html">khoá học Blender 3D cho người mới</a> và <a href="blog-khoa-hoc-modeling-3d.html">khoá học modeling 3D</a> mô tả cụ thể phần nền và thứ tự học tối thiểu.</p>

<figure>
  <img src="assets/jhm-chu-thich-thep-ma-kem.webp" alt="Render kỹ thuật chi tiết giá treo xây dựng JHM với các đường chú thích mô tả lớp thép mạ kẽm" loading="lazy" width="1800" height="1012">
  <figcaption><strong>Một bản chú thích kỹ thuật trong dự án JHM của LXAM Studio.</strong> Dạng bài này là lý do học phí có người chữa bài khác học phí xem video: lỗi nằm ở cách đọc bản vẽ và tổ chức khối, không ở thao tác nào có thể chiếu lên màn hình.</figcaption>
</figure>

<h2>Bốn khoản nằm ngoài hoá đơn</h2>

<p>Đây là phần làm vỡ ngân sách của nhiều người, vì không nơi nào ghi vào báo giá.</p>

<p><strong style="color:#fff;">Máy tính.</strong> Khoản lớn nhất và dễ bị bỏ sót nhất. Nếu máy hiện tại không kham được khâu kết xuất, bạn sẽ phải nâng cấp giữa khoá, đúng lúc đang tốn học phí. Kiểm tra trước bằng bài <a href="blog-cau-hinh-may-hoc-blender.html">cấu hình máy học Blender</a>, trong đó có phần nói rõ mức nào đủ và mức nào chỉ là mong muốn.</p>

<p><strong style="color:#fff;">Thời gian của bạn.</strong> Số giờ làm bài ở nhà luôn lớn hơn số giờ trên lớp. Ước lượng từ các nhóm đã đi qua là khoảng sáu tới mười giờ mỗi tuần để theo kịp một chương trình có nộp bài. Quy số giờ đó ra giá trị giờ của bạn rồi cộng vào, bạn sẽ thấy học phí thường là phần nhỏ trong tổng đầu tư.</p>

<p><strong style="color:#fff;">Lưu trữ và sao lưu.</strong> File 3D phình nhanh. Một dự án sản phẩm có texture độ phân giải cao dễ chiếm vài chục gigabyte. Mất file giữa khoá là mất cả tiền và tinh thần.</p>

<p>Nếu bạn định học từ xa để cắt khoản đi lại, lưu ý rằng khoản tiết kiệm đó chỉ có giá trị khi bạn đi hết khoá. Phần rủi ro bỏ giữa chừng và cách phòng được viết trong bài <a href="blog-khoa-hoc-3d-online.html">khoá học 3D online</a>.</p>

<p><strong style="color:#fff;">Chi phí đi lại, nếu học trực tiếp.</strong> Ở TPHCM, hai buổi mỗi tuần vào giờ tan tầm là khoảng năm mươi tới sáu mươi giờ ngồi xe cho một khoá bốn tháng. Phần tính chi tiết nằm trong bài <a href="blog-khoa-hoc-3d-tai-tphcm.html">khoá học 3D tại TPHCM</a>.</p>

<h2>Danh sách kiểm tra trước khi chuyển khoản</h2>

<p>Mười câu, dùng được cho mọi mức giá. Nơi dạy tử tế trả lời thẳng cả những câu bất lợi cho họ.</p>

<ul>
<li>Tổng học phí gồm những gì, có khoản nào phát sinh sau không?</li>
<li>Trong cả khoá, bài của riêng tôi được chữa bao nhiêu lần?</li>
<li>Chữa bài là nhận xét riêng cho file của tôi, hay nhận xét chung trước lớp?</li>
<li>Kết thúc khoá tôi có bao nhiêu món hoàn chỉnh đủ đưa vào portfolio?</li>
<li>Người chữa bài có đang làm dự án thật không, xem dự án đó ở đâu?</li>
<li>Lớp có bao nhiêu người, và tỉ lệ một người dạy trên bao nhiêu học viên?</li>
<li>Nghỉ một buổi thì học bù thế nào, có bản ghi hay không?</li>
<li>Khoá dạy tới đâu: dừng ở dựng hình, hay có cả vật liệu, ánh sáng và kết xuất?</li>
<li>Yêu cầu cấu hình máy tối thiểu là gì?</li>
<li>Có chính sách hoàn tiền hoặc đổi lớp nếu tôi thấy không phù hợp sau vài buổi đầu không?</li>
</ul>

<p>Câu thứ tư và câu thứ năm là hai câu lọc mạnh nhất. Một nơi dạy có kết quả thật thì luôn sẵn ví dụ để đưa bạn xem, cả bài tốt lẫn bài còn yếu kèm phần nhận xét.</p>

<h2>Khi nào chưa nên đóng học phí cho bất kỳ khoá nào</h2>

<p>Nói thẳng, có những trường hợp đóng tiền lúc này là lãng phí.</p>

<p>Nếu bạn chưa mở Blender lần nào và chưa chắc mình thật sự thích công việc này, hãy tải <a href="cam-nang.html">cẩm nang Blender miễn phí</a> và làm hết phần bài tập trong đó trước. Mất một đến hai tuần, không tốn đồng nào, và nó loại bỏ phần lớn rủi ro chọn sai khoá.</p>

<p>Nếu bạn đã dựng được vài món nhưng không biết chúng yếu ở đâu, vấn đề của bạn là chẩn đoán, không phải bài giảng. Một khoá đại trà sẽ dạy lại thứ bạn đã biết. Hình thức <a href="blog-hoc-blender-kem-1-1.html">học kèm 1 kèm 1 Blender</a> hợp hơn, và tính theo đơn giá phản hồi thì thường còn rẻ hơn.</p>

<p>Nếu bạn chưa biết mình đang đứng ở đâu trong chuỗi kỹ năng, soi lại <a href="blog-lo-trinh-tu-hoc-blender.html">lộ trình tự học Blender</a> bảy bước trước đã. Biết mình kẹt ở bước nào thì mới chọn đúng loại khoá, và đôi khi hoá ra bạn chỉ cần thêm một tháng tự luyện chứ chưa cần đóng tiền.</p>

<p>Nếu tuần nào bạn cũng chỉ còn dưới ba giờ rảnh, hãy để dành tiền. Không có mức học phí nào bù được việc không ngồi vào bàn. Đợi tới giai đoạn đời sống cho phép sáu tới mười giờ mỗi tuần rồi hãy đăng ký.</p>

<p>Khi đã sẵn sàng đóng tiền, đối chiếu thêm ba trục ngoài học phí ở trang <a href="blog-chon-khoa-hoc-3d-blender.html">chọn khoá học 3D Blender</a>, vì giá chỉ là trục thứ tư và thường không phải trục quyết định.</p>

<h2>Học phí khoá học Blender nên được nhìn như một khoản đầu tư có kỳ hạn</h2>

<p>Cách lành mạnh nhất để quyết định là đặt câu hỏi ngược: sau sáu tháng, thứ gì chứng minh khoản tiền này đáng. Nếu câu trả lời là một tấm chứng chỉ, bạn đang trả tiền cho thứ thị trường không chấm. Nếu câu trả lời là ba món trong portfolio, một quy trình làm việc lặp lại được và khả năng tự chẩn đoán lỗi, thì mức học phí cao hơn hoàn toàn chính đáng.</p>

<p>Mức lương và nhu cầu tuyển của mảng này ở Việt Nam được mô tả theo khoảng trong trang <a href="nghe-nghiep.html">nghề 3D artist</a>, kèm phần nói rõ đó là ước lượng chứ không phải số liệu chính thức. Phần khoảng thu nhập chia theo từng cấp nằm trong bài <a href="blog-nghe-3d-artist-luong-bao-nhieu.html">nghề 3D artist lương bao nhiêu</a>. Đọc hai thứ đó cùng với bài này sẽ cho bạn một bài toán hoàn chỉnh hơn, thay vì chỉ nhìn con số học phí trần trụi.</p>

<h2>Hỏi đáp</h2>

<p class="faq-q">Học phí khoá học Blender khoảng bao nhiêu là hợp lý?</p>
<p>Không có mức chung, vì một khoá phát video và một khoá chữa bài hằng tuần là hai sản phẩm khác nhau. Thay vì tìm mức hợp lý, hãy lấy tổng học phí chia cho số lần bài của bạn được chữa riêng, rồi so các báo giá bằng con số đó.</p>

<p class="faq-q">Blender miễn phí thì sao vẫn phải trả học phí?</p>
<p>Vì bạn trả cho thời gian của người chữa bài và cho cơ chế buộc bạn nộp bài đều, không trả cho phần mềm. Nếu bạn đã có khả năng tự kỷ luật và tự chẩn đoán lỗi, tài liệu miễn phí hoàn toàn đủ.</p>

<p class="faq-q">Khoá đắt có chắc tốt hơn khoá rẻ không?</p>
<p>Không chắc. Giá cao chỉ hợp lý khi nó mua được thời lượng dành riêng cho bạn. Một khoá đắt mà vẫn bốn mươi người một lớp và nhận xét chung thì chỉ là khoá rẻ bán giá cao.</p>

<p class="faq-q">Có nên trả góp hoặc đóng theo từng phần?</p>
<p>Nếu nơi dạy cho đóng theo chặng, đó thường là dấu hiệu tốt vì họ chịu rủi ro cùng bạn. Hỏi rõ điều kiện dừng giữa khoá trước khi ký, và đọc kỹ phần hoàn tiền.</p>

<p class="faq-q">Học xong khoá là làm được việc ngay chứ?</p>
<p>Thường là không ngay. Khoảng thời gian thực tế tới mức nhận được việc, cùng các mốc cụ thể, nằm trong bài <a href="blog-hoc-blender-3d-bao-lau.html">học Blender 3D bao lâu</a>. Bất cứ nơi nào cam kết có việc ngay sau khoá đều nên bị hỏi lại rất kỹ.</p>

<hr class="hr">

<p>Nếu bạn đang cầm hai ba báo giá và không biết chọn cái nào, cứ gửi cho chúng tôi mô tả từng lớp: số buổi, số người, số lần chữa bài và số bài nộp. Chúng tôi sẽ nói thẳng cái nào có đơn giá phản hồi tốt hơn, kể cả khi câu trả lời là không nên học ở đâu cả mà cứ tải <a href="cam-nang.html">cẩm nang</a> làm trước một tháng. Muốn xem cách một chương trình chia bài theo tuần trông thế nào, hai hệ ở trang <a href="khoa-hoc.html">khoá học 3D Blender</a> ghi rõ bài nộp và cách chữa bài từng tuần.</p>
""",
    },
    {
        "slug": "khoa-hoc-3d-online",
        "title": "Khoá học 3D online: chọn và theo tới cùng",
        "desc": "Khoá học 3D online tiện nhưng tỉ lệ bỏ giữa chừng rất cao. Bốn tiêu chí chọn lớp từ xa, cách dựng nhịp học mỗi tuần và danh sách kiểm tra trước khi đóng tiền.",
        "tag": "Định hướng",
        "date": "2026-10-09",
        "date_vn": "09/10/2026",
        "read": "9 phút đọc",
        "thumb": "assets/blog-thumb-khoa-hoc-3d-online.webp",
        "faq": [
            ('Khoá học 3D online có hiệu quả bằng học trực tiếp không?',
             'Hiệu quả tương đương nếu khoá đó có người chữa bài riêng và có hạn nộp. Nếu chỉ là thư viện video, hiệu quả thấp hơn rõ rệt, không phải vì nội dung kém mà vì phần lớn người học dừng lại trước khi hết khoá.'),
            ('Tôi ở tỉnh, đường truyền không mạnh thì học được không?',
             'Được. Phần nặng là kết xuất chạy trên máy bạn chứ không qua mạng. Thứ cần đủ chỉ là gọi video và chia sẻ màn hình. Hỏi trước xem lớp có bản ghi lại để xem lại khi mạng chập chờn không.'),
            ('Máy yếu có nên đăng ký khoá online trước rồi nâng cấp sau?',
             'Không nên. Nâng cấp giữa khoá là lúc tốn kém và mất mạch nhất. Kiểm tra cấu hình trước, và nếu chưa đủ thì lùi lịch học lại một tháng thay vì vừa học vừa chờ máy.'),
            ('Học online bao lâu thì nhận được việc?',
             'Không khác học trực tiếp, vì thị trường chấm portfolio chứ không chấm hình thức học. Các mốc thời gian thực tế nằm trong bài học Blender 3D bao lâu. Nơi nào cam kết có việc ngay sau khoá đều nên bị hỏi lại rất kỹ.'),
            ('Nên chọn lớp trực tuyến hay kèm riêng qua màn hình?',
             'Nếu bạn mới bắt đầu và cần nhịp, chọn lớp trực tuyến theo lịch. Nếu bạn đã làm được vài món và đang kẹt ở một khâu, kèm riêng kết thúc nhanh hơn và tính theo số lần được chữa bài thì thường rẻ hơn.'),
        ],
        "body": """
<p class="lead">Một khoá học 3D online tốt hay dở không nằm ở chất lượng video, mà nằm ở việc có người mở file của bạn ra xem hay không. Học từ xa làm mất hai thứ mà lớp trực tiếp cho sẵn: nhịp đi học cố định và ánh mắt người ngồi cạnh. Chọn đúng khoá online nghĩa là chọn khoá có cơ chế bù lại đúng hai thứ đó, chứ không phải khoá nhiều bài giảng nhất.</p>

<p>Bài này viết cho người ở xa TPHCM, người đi làm giờ giấc thất thường, hoặc người đã thử một khoá online rồi bỏ dở và không hiểu vì sao. Chúng tôi nói cả phần bất lợi, kể cả khi phần bất lợi đó nằm ở hình thức mà chúng tôi cũng đang dạy.</p>

<p>Nếu bạn đã chọn xong nơi học và cần biết cách chạy cho tới nơi, bài <a href="blog-hoc-blender-online.html">học Blender online</a> đưa lịch một tuần làm được thật và danh sách tự chấm bài khi không có ai ngồi cạnh.</p>

<h2>Khoá học 3D online khác khoá trực tiếp ở chỗ nào</h2>

<p>Khác biệt thật không nằm ở màn hình. Nội dung Blender dạy qua webcam hay dạy trong phòng đều giống nhau. Ba thứ dưới đây mới là chỗ hai hình thức tách khỏi nhau.</p>

<h3>Nhịp học biến mất</h3>
<p>Lớp trực tiếp có giờ cố định và quãng đường đi lại, hai thứ đó tạo ra cam kết. Khoá online bỏ cả hai, nên buổi học trở thành thứ dễ dời nhất trong tuần. Dời ba lần là mất mạch, mất mạch thường là bỏ hẳn.</p>

<h3>Phản hồi bị chậm một nhịp</h3>
<p>Trong phòng, người dạy liếc qua màn hình của bạn là thấy ngay topology đang hỏng. Học từ xa, bạn phải tự nhận ra có gì đó sai, chụp lại, mô tả, gửi đi, rồi chờ. Khoảng chờ đó là nơi người mới nản nhất.</p>

<h3>Đổi lại, bạn được ba thứ thật</h3>
<p>Không mất giờ đi lại, chọn được người dạy ngoài thành phố mình sống, và xem lại được bản ghi lúc làm bài lúc nửa đêm. Với người đi làm, ba thứ này thường đủ nặng để bù phần thiệt ở trên, miễn là khoá có cơ chế chữa bài.</p>

<blockquote><p>Học online không khó hơn học trực tiếp. Nó chỉ chuyển phần kỷ luật từ nhà trường sang bạn, và phần lớn người bỏ giữa chừng là vì không ai nói trước điều đó.</p></blockquote>

<h2>Bốn tiêu chí chọn một khoá học 3D online</h2>

<p>Bỏ qua số giờ video và số bài giảng. Bốn thứ sau quyết định bạn có đi hết khoá hay không.</p>

<p><strong style="color:#fff;">Một, bài của bạn được mở ra xem bao nhiêu lần.</strong> Đây là tiêu chí số một và nó lọc được hơn nửa thị trường. Hỏi thẳng: trong cả khoá, file của riêng tôi được người dạy mở ra và nhận xét bao nhiêu lần? Nếu câu trả lời là hỏi đáp trong nhóm chat, đó là thư viện video có kèm diễn đàn, không phải lớp học. Cách quy đổi học phí theo số lần chữa bài nằm trong bài <a href="blog-hoc-phi-khoa-hoc-blender.html">học phí khoá học Blender</a>.</p>

<p><strong style="color:#fff;">Hai, buổi học có người thật ở đầu bên kia không.</strong> Lớp trực tuyến có mặt người dạy theo lịch cố định giữ được phần nhịp. Khoá chỉ gồm video dựng sẵn thì không. Cả hai đều gọi là khoá học 3D online, nhưng tỉ lệ đi hết khoá chênh nhau rất xa.</p>

<p><strong style="color:#fff;">Ba, có bài nộp bắt buộc và có hạn không.</strong> Khoá nào cũng nói học viên tự giác là được. Thực tế thì hạn nộp mới là thứ kéo người ta ngồi vào bàn. Hỏi xem nộp trễ thì sao, có ai nhắc không, và lớp có loại người không nộp bài ra khỏi phần chữa bài không.</p>

<p><strong style="color:#fff;">Bốn, kết thúc khoá bạn cầm được gì.</strong> Không phải chứng chỉ. Là số món hoàn chỉnh đủ đăng lên portfolio. Hỏi con số đó và đòi xem ví dụ thật, cả bài tốt lẫn bài còn yếu. Trang <a href="hoc-vien.html">bài tập học viên</a> là dạng bằng chứng bạn nên yêu cầu ở bất cứ nơi nào.</p>

<h2>Bảng so sánh ba kiểu khoá học 3D online</h2>

<div class="table-wrap">
<table>
<thead><tr><th>Tiêu chí</th><th>Thư viện video tự học</th><th>Lớp trực tuyến theo lịch</th><th>Kèm riêng qua màn hình</th></tr></thead>
<tbody>
<tr><td>Nhịp học</td><td>Bạn tự tạo hoàn toàn</td><td>Có lịch cố định hằng tuần</td><td>Hẹn theo lịch của bạn</td></tr>
<tr><td>Bài của bạn được xem riêng</td><td>Hầu như không</td><td>Có, thường theo lượt</td><td>Có, mỗi buổi</td></tr>
<tr><td>Tốc độ nhận phản hồi</td><td>Chậm hoặc không có</td><td>Theo tuần</td><td>Ngay trong buổi</td></tr>
<tr><td>Rủi ro bỏ giữa chừng</td><td>Cao nhất</td><td>Trung bình</td><td>Thấp nhất</td></tr>
<tr><td>Chi phí tương đối</td><td>Thấp nhất</td><td>Trung bình</td><td>Cao nhất</td></tr>
<tr><td>Hợp với ai</td><td>Người đã có nền, cần tra cứu</td><td>Người mới, cần nhịp và bạn học</td><td>Người đang kẹt ở một khâu cụ thể</td></tr>
<tr><td>Thứ thường thiếu</td><td>Chẩn đoán lỗi của riêng bạn</td><td>Thời lượng dành riêng cho bạn</td><td>Môi trường có người cùng học</td></tr>
</tbody>
</table>
</div>

<p>Bảng này không chỉ ra kiểu nào tốt nhất. Nó chỉ ra rằng chọn sai kiểu là lý do phổ biến nhất khiến tiền học bay đi: mua thư viện video trong khi vấn đề thật là không biết mình sai ở đâu. Phần so sánh sâu hơn giữa tự học và có người kèm nằm trong bài <a href="blog-tu-hoc-blender-hay-hoc-kem.html">tự học Blender hay học kèm</a>.</p>

<figure>
  <img src="assets/vplas-che-do-auto.webp" alt="Render bút plasma VPLAS trên nền đen, màn hình hiển thị phát sáng xanh ở chế độ auto" loading="lazy" width="1800" height="1012">
  <figcaption><strong>Một shot sản phẩm trong dự án VPLAS của LXAM Studio.</strong> Dạng hình này là lý do khoá online cần chữa bài: lỗi nằm ở cách đọc phản xạ trên kim loại và cách đặt đèn viền, hai thứ không thể sửa bằng cách xem lại video lần thứ ba.</figcaption>
</figure>

<h2>Dựng nhịp học khi không ai ngồi cạnh</h2>

<p>Đây là phần hầu như không khoá nào dạy, nhưng nó quyết định bạn thuộc nhóm đi hết khoá hay nhóm dừng ở tuần thứ tư.</p>

<h3>Đặt hai khung giờ cố định, đừng đặt mục tiêu theo số giờ</h3>
<p>Thứ hoạt động là hai khung giờ có tên trong lịch, ví dụ tối thứ ba và sáng chủ nhật. Thứ không hoạt động là lời hứa học sáu giờ mỗi tuần vào lúc nào rảnh. Ước lượng từ các nhóm chúng tôi đã theo là khoảng sáu tới mười giờ mỗi tuần để theo kịp một chương trình có nộp bài, nhưng con số đó chỉ có ý nghĩa khi nó nằm trong khung giờ cụ thể.</p>

<h3>Mỗi buổi kết thúc bằng một file lưu lại, không phải một đoạn video đã xem</h3>
<p>Xem hết bài giảng cho cảm giác tiến bộ mà không tạo ra tiến bộ. Quy ước đơn giản: buổi nào cũng phải có một file blend mới hoặc một bản render mới, dù xấu. Tiến độ đo bằng file, không đo bằng phút xem.</p>

<h3>Chuẩn bị máy trước khi bắt đầu, không phải giữa khoá</h3>
<p>Lỗi thường gặp của người học từ xa là phát hiện máy không kham nổi khâu kết xuất vào đúng tuần đang bận nhất. Kiểm tra trước bằng bài <a href="blog-cau-hinh-may-hoc-blender.html">cấu hình máy học Blender</a>, trong đó có phần nói rõ mức nào là đủ và mức nào chỉ là mong muốn.</p>

<h3>Gửi bài kể cả khi bài chưa xong</h3>
<p>Người học online hay giấu bài vì thấy chưa đẹp. Đó là cách nhanh nhất để lãng phí học phí. Bài dở gửi đúng hạn nhận được nhiều chỉnh sửa hơn bài đẹp gửi muộn hai tuần.</p>

<h2>Danh sách kiểm tra trước khi đăng ký</h2>

<p>Mười câu, dùng được cho mọi khoá từ xa. Nơi dạy tử tế trả lời thẳng cả những câu bất lợi cho họ.</p>

<ul>
<li>Trong cả khoá, file của riêng tôi được mở ra chữa bao nhiêu lần?</li>
<li>Chữa bài là nhận xét riêng cho file của tôi hay nhận xét chung trước lớp?</li>
<li>Buổi học có người dạy trực tiếp theo lịch, hay chỉ là video dựng sẵn?</li>
<li>Có bản ghi lại buổi học không, và lưu trong bao lâu?</li>
<li>Nghỉ một buổi thì học bù thế nào?</li>
<li>Có bài nộp bắt buộc kèm hạn không, nộp trễ thì xử lý ra sao?</li>
<li>Kết thúc khoá tôi có bao nhiêu món hoàn chỉnh đủ đưa vào portfolio?</li>
<li>Người chữa bài có đang làm dự án thật không, xem dự án đó ở đâu?</li>
<li>Khoá dạy tới đâu: dừng ở dựng hình, hay có cả vật liệu, ánh sáng và kết xuất?</li>
<li>Yêu cầu cấu hình máy tối thiểu là gì, và đường truyền cần bao nhiêu?</li>
</ul>

<p>Câu đầu tiên và câu thứ bảy lọc mạnh nhất. Một nơi dạy có kết quả thật luôn sẵn ví dụ để đưa bạn xem ngay trong buổi tư vấn. Nếu bạn chưa rõ mình cần học tới đâu, thứ tự kỹ năng tối thiểu nằm trong bài <a href="blog-khoa-hoc-blender-3d-cho-nguoi-moi.html">khoá học Blender 3D cho người mới</a>.</p>

<h2>Khi nào khoá học 3D online là lựa chọn sai</h2>

<p>Nói thẳng, có ba trường hợp nên chọn hình thức khác.</p>

<p>Nếu bạn ở TPHCM và lịch làm việc đều đặn, lớp trực tiếp vẫn hơn ở phần nhịp học và phần nhìn bài trực tiếp. Phần tính toán thời gian đi lại và các lựa chọn trong thành phố nằm trong bài <a href="blog-khoa-hoc-3d-tai-tphcm.html">khoá học 3D tại TPHCM</a>.</p>

<p>Nếu bạn đã dựng được vài món nhưng không biết chúng yếu ở đâu, vấn đề là chẩn đoán chứ không phải bài giảng. Một lớp đại trà, dù online hay offline, sẽ dạy lại thứ bạn đã biết. Hình thức <a href="blog-hoc-blender-kem-1-1.html">học kèm 1 kèm 1 Blender</a> hợp hơn và thường kết thúc nhanh hơn.</p>

<p>Nếu tuần nào bạn cũng chỉ còn dưới ba giờ rảnh, hãy để dành tiền. Không có định dạng nào bù được việc không ngồi vào bàn. Trong lúc chờ giai đoạn đời sống dễ thở hơn, tải <a href="cam-nang.html">cẩm nang Blender miễn phí</a> và làm phần bài tập trong đó là đủ để giữ tay. Còn nếu bạn có được năm tới sáu giờ nhưng lịch làm thất thường, bài <a href="blog-khoa-hoc-3d-blender-cho-nguoi-di-lam.html">khoá học 3D Blender cho người đi làm</a> có bảng quy đổi số giờ mỗi tuần ra tiến độ sau mười hai tuần.</p>

<h2>Khoá học 3D online hợp lý khi bạn biết mình đang mua gì</h2>

<p>Thứ đáng trả tiền trong một khoá học 3D online không phải là quyền xem video, mà là thời gian của người chữa bài cộng với cơ chế buộc bạn nộp bài đều. Nhìn theo đó thì câu hỏi chọn lớp trở nên đơn giản: khoá này cho tôi bao nhiêu lần được chữa bài, và có gì giữ tôi lại khi tuần nào cũng có lý do để hoãn.</p>

<p>Nếu bạn muốn đối chiếu với một chương trình cụ thể, hai hệ ở trang <a href="khoa-hoc.html">khoá học 3D Blender</a> ghi rõ bài nộp từng tuần và cách chữa bài, còn <a href="blog-lo-trinh-tu-hoc-blender.html">lộ trình tự học Blender</a> bảy bước giúp bạn xác định mình đang đứng ở đâu trước khi đóng tiền. Mức lương và nhu cầu tuyển của mảng này được mô tả theo khoảng trong trang <a href="nghe-nghiep.html">nghề 3D artist</a> và trong bài <a href="blog-nghe-3d-artist-luong-bao-nhieu.html">nghề 3D artist lương bao nhiêu</a>, kèm ghi chú rõ đó là ước lượng.</p>

<h2>Hỏi đáp</h2>

<p class="faq-q">Khoá học 3D online có hiệu quả bằng học trực tiếp không?</p>
<p>Hiệu quả tương đương nếu khoá đó có người chữa bài riêng và có hạn nộp. Nếu chỉ là thư viện video, hiệu quả thấp hơn rõ rệt, không phải vì nội dung kém mà vì phần lớn người học dừng lại trước khi hết khoá.</p>

<p class="faq-q">Tôi ở tỉnh, đường truyền không mạnh thì học được không?</p>
<p>Được. Phần nặng là kết xuất chạy trên máy bạn chứ không qua mạng. Thứ cần đủ chỉ là gọi video và chia sẻ màn hình. Hỏi trước xem lớp có bản ghi lại để xem lại khi mạng chập chờn không.</p>

<p class="faq-q">Máy yếu có nên đăng ký khoá online trước rồi nâng cấp sau?</p>
<p>Không nên. Nâng cấp giữa khoá là lúc tốn kém và mất mạch nhất. Kiểm tra cấu hình trước, và nếu chưa đủ thì lùi lịch học lại một tháng thay vì vừa học vừa chờ máy.</p>

<p class="faq-q">Học online bao lâu thì nhận được việc?</p>
<p>Không khác học trực tiếp, vì thị trường chấm portfolio chứ không chấm hình thức học. Các mốc thời gian thực tế nằm trong bài <a href="blog-hoc-blender-3d-bao-lau.html">học Blender 3D bao lâu</a>. Nơi nào cam kết có việc ngay sau khoá đều nên bị hỏi lại rất kỹ.</p>

<p class="faq-q">Nên chọn lớp trực tuyến hay kèm riêng qua màn hình?</p>
<p>Nếu bạn mới bắt đầu và cần nhịp, chọn lớp trực tuyến theo lịch. Nếu bạn đã làm được vài món và đang kẹt ở một khâu, kèm riêng kết thúc nhanh hơn và tính theo số lần được chữa bài thì thường rẻ hơn.</p>

<hr class="hr">

<p>Nếu bạn đang phân vân giữa vài khoá từ xa, gửi cho chúng tôi mô tả từng lớp: số buổi, số người, số lần chữa bài và số bài nộp. Chúng tôi sẽ nói thẳng cái nào giữ chân bạn tốt hơn, kể cả khi câu trả lời là chưa nên học ở đâu cả. Muốn xem trước cách một chương trình chia bài theo tuần trông thế nào, mở trang <a href="khoa-hoc.html">khoá học 3D Blender</a>, còn nếu bạn tới đây vì cần làm hình cho sản phẩm chứ không phải để học, phần <a href="dich-vu.html">dịch vụ render 3D sản phẩm</a> mô tả cách chúng tôi nhận việc.</p>
""",
    },
    {
    "slug": "khoa-hoc-dung-hinh-san-pham",
    "title": "Khoá học dựng hình sản phẩm: học gì để nhận việc",
    "desc": "Khoá học dựng hình sản phẩm nên dạy gì, khác lớp modeling chung ở đâu, và bảy câu lọc lớp trước khi đóng tiền. Kèm bảng so sánh và lộ trình tám tuần.",
    "tag": "Định hướng",
    "date": "2026-10-12",
    "date_vn": "12/10/2026",
    "read": "10 phút đọc",
    "thumb": "assets/blog-thumb-khoa-hoc-dung-hinh-san-pham.webp",
    "faq": [
        ("Khoá học dựng hình sản phẩm có cần biết phần mềm CAD không?",
         "Không bắt buộc. Phần lớn việc thương mại bắt đầu từ ảnh chụp, bản vẽ kích thước hoặc mẫu thật, và bạn dựng lại trong Blender. Biết mở được file bước từ bên kỹ thuật là lợi thế, nhưng đó là kỹ năng thêm chứ không phải điều kiện vào nghề."),
        ("Học dựng hình sản phẩm bao lâu thì dựng được một món hoàn chỉnh?",
         "Ước lượng từ các nhóm chúng tôi đã kèm là khoảng sáu tới mười tuần với nhịp sáu tới mười giờ mỗi tuần, để dựng xong một món vừa phải và render ra ảnh đăng được. Con số này dao động mạnh theo độ phức tạp của món bạn chọn."),
        ("Máy yếu có học dựng hình sản phẩm được không?",
         "Được, vì khâu dựng khối và chỉnh lưới gần như không cần card đồ hoạ mạnh. Máy chỉ thành rào cản ở bước kết xuất. Nên kiểm tra cấu hình trước khi vào khoá thay vì nâng cấp giữa chừng."),
        ("Dựng hình sản phẩm và dựng hình nhân vật khác nhau nhiều không?",
         "Khác gần như toàn bộ phần kỹ thuật. Sản phẩm đòi bề mặt cứng, cạnh sắc, tỉ lệ đúng tới milimet và lưới sạch để đổ bóng không gợn. Nhân vật đòi lưới chảy theo chuyển động và kỹ năng điêu khắc. Chọn một hướng trước, học chéo sau."),
        ("Khoá học dựng hình sản phẩm có dạy luôn render không?",
         "Tuỳ nơi, và đây là chỗ nên hỏi kỹ. Một khoá chỉ dừng ở lưới sẽ để bạn cầm file không ai nhìn ra là đẹp hay xấu. Tối thiểu khoá nên dạy tới mức vật liệu cơ bản, một bộ đèn studio và một bản kết xuất đủ sạch để đưa vào portfolio."),
    ],
    "body": """
<p class="lead">Khoá học dựng hình sản phẩm khác lớp modeling chung ở một điểm quyết định: nó dạy bạn dựng theo một bản vẽ có kích thước thật, với sai số nhìn thấy được, chứ không phải dựng cho giống ảnh tham khảo. Đây là mảng dễ nhận việc nhất trong 3D tại Việt Nam, vì nhãn hàng nào cũng cần hình sản phẩm, và cũng là mảng bị dạy hời hợt nhiều nhất.</p>

<p>Bài này mô tả thứ một khoá dựng hình sản phẩm cần dạy, thứ tự học hợp lý, và cách hỏi để biết lớp bạn đang nhắm tới có làm được việc hay không. Chúng tôi nói cả phần bất lợi, kể cả phần bất lợi của mảng mà chính studio này đang làm.</p>

<h2>Khoá học dựng hình sản phẩm khác lớp modeling chung ở chỗ nào</h2>

<p>Nhiều người đăng ký một lớp modeling tổng quát rồi nhận ra nó không phục vụ được việc mình muốn làm. Khác biệt nằm ở ba chỗ, và cả ba đều là chỗ khách hàng soi.</p>

<h3>Tỉ lệ phải đúng, không phải trông giống</h3>
<p>Khi dựng một chai rượu hay một thiết bị điện tử, bạn đang dựng lại một vật đã tồn tại. Khách có món thật trong tay. Lệch tỉ lệ nắp, lệch độ dày vỏ, sai bán kính bo góc, tất cả đều bị phát hiện ngay trong vòng duyệt đầu tiên. Lớp modeling chung ít khi đặt bạn vào tình huống này vì bài tập của họ thường là vật tự nghĩ ra.</p>

<h3>Lưới phải sạch vì ánh sáng sẽ tố cáo</h3>
<p>Bề mặt cứng phản xạ gần như toàn bộ môi trường quanh nó. Một đoạn lưới xấu không lộ ra ở chế độ xem thường, nhưng lộ rõ thành vệt gợn khi bạn bật kết xuất và đặt một dải đèn dài. Đây là lý do phần lớn bài tập dựng hình sản phẩm của người mới trông sai mà không chỉ ra được sai ở đâu.</p>

<h3>Đầu ra là ảnh, không phải file</h3>
<p>Khách không mua file blend. Họ mua một tấm hình dùng được cho bao bì, sàn thương mại điện tử hoặc quảng cáo. Nghĩa là khoá nào dừng lại ở lúc lưới xong thì mới đi được nửa đường. Phần còn lại nằm ở vật liệu, đèn và kết xuất, và bạn có thể đối chiếu yêu cầu đó với bài <a href="blog-khoa-hoc-render.html">khoá học render</a>.</p>

<blockquote><p>Dựng hình sản phẩm không khó vì nó phức tạp. Nó khó vì sai số được nhìn thấy, và người nhìn là người đã cầm món đồ đó hằng ngày.</p></blockquote>

<h2>Bốn kỹ năng một khoá học dựng hình sản phẩm phải dạy</h2>

<p>Nếu chương trình thiếu một trong bốn phần này, bạn sẽ phải tự học bù sau khi đóng tiền.</p>

<h3>Một, đọc bản vẽ và dựng theo số đo</h3>
<p>Phần này nghe chán nhưng là phần phân biệt người làm được việc với người làm cho vui. Bạn cần quen với việc nhận một bản vẽ kích thước hoặc một bộ ảnh chụp sáu mặt, rồi dựng lại đúng tỉ lệ. Khoá tốt bắt bạn đo và đối chiếu, khoá yếu đưa sẵn ảnh tham chiếu đã căn chỉnh.</p>

<h3>Hai, topology cho bề mặt cứng</h3>
<p>Trọng tâm là kiểm soát cạnh và đổ bóng: khi nào dùng bộ chia mặt, khi nào bo cạnh thẳng, cách xử lý chỗ ba cạnh gặp nhau, cách tránh vệt gợn trên mặt cong. Đây là phần kỹ thuật dày nhất của mảng này. Một số công cụ rút ngắn được thao tác, xem phần đánh giá trong bài <a href="blog-add-on-hard-surface-blender.html">add-on hard surface cho Blender</a>, nhưng công cụ chỉ nhanh hơn khi bạn đã hiểu nguyên tắc bên dưới.</p>

<h3>Ba, chuẩn bị file để chịu được ánh sáng</h3>
<p>Gồm đặt gốc toạ độ, chuẩn tỉ lệ theo đơn vị thật, tách nhóm theo vật liệu, đặt tên có quy ước. Nghe như việc hành chính, nhưng chính nó quyết định bạn sửa một yêu cầu của khách trong mười phút hay trong ba tiếng. Mức độ tách nhóm cần tới đâu thì nhìn <a href="du-an-khoa-cua-thong-minh.html">bộ hình khoá cửa thông minh tách rời linh kiện</a> là rõ nhất: ảnh tách rời chỉ dựng được khi từng chi tiết đã nằm đúng nhóm ngay từ lúc modeling.</p>

<h3>Bốn, một quy trình ra ảnh tối thiểu</h3>
<p>Vật liệu cơ bản, một bộ đèn studio ba nguồn, một góc máy chuẩn và một bản kết xuất sạch. Không cần dạy sâu, nhưng phải dạy tới mức bạn tự ra được tấm hình để người khác đánh giá. Mức hoàn thiện mà một bài giao khách cần thì xem <a href="du-an-locphuc-10-nam.html">bộ hình kỷ niệm mười năm Lộc Phúc</a>, nơi cùng một món phải ra nhiều phương án ánh sáng cho bên duyệt chọn. Cách các khâu này nối vào nhau có mô tả trong trang <a href="khoa-hoc.html">khoá học 3D Blender</a> theo từng tuần. Còn muốn thấy khâu ra ảnh này nằm ở đâu trong một dự án có khách duyệt, xem <a href="blog-quy-trinh-mot-shot-tvc.html">quy trình dựng TVC 3D một shot sản phẩm</a>, trong đó bước ra ảnh chỉ là một trong chín bước.</p>

<h2>Bảng so sánh ba kiểu lớp dạy dựng hình sản phẩm</h2>

<div class="table-wrap">
<table>
<thead><tr><th>Tiêu chí</th><th>Lớp modeling tổng quát</th><th>Khoá dựng hình sản phẩm chuyên sâu</th><th>Kèm riêng theo một món</th></tr></thead>
<tbody>
<tr><td>Bài tập dựa trên</td><td>Vật tự chọn, không có số đo</td><td>Bản vẽ và ảnh sản phẩm thật</td><td>Món bạn đang cần cho portfolio</td></tr>
<tr><td>Dạy topology bề mặt cứng</td><td>Chạm qua</td><td>Dạy thành chương riêng</td><td>Dạy đúng chỗ bạn đang sai</td></tr>
<tr><td>Có dạy tới bản kết xuất</td><td>Thường không</td><td>Có, ở mức tối thiểu dùng được</td><td>Có, theo yêu cầu của bạn</td></tr>
<tr><td>Số lần bài của bạn được chữa</td><td>Thấp, thường theo lượt</td><td>Trung bình, theo tuần</td><td>Cao nhất, mỗi buổi</td></tr>
<tr><td>Thời gian tới món hoàn chỉnh đầu tiên</td><td>Khó ước lượng</td><td>Khoảng sáu tới mười tuần</td><td>Khoảng ba tới sáu tuần</td></tr>
<tr><td>Chi phí tương đối</td><td>Thấp</td><td>Trung bình</td><td>Cao</td></tr>
<tr><td>Hợp với ai</td><td>Người chưa chọn hướng</td><td>Người đã chắc muốn làm sản phẩm</td><td>Người đang kẹt ở một khâu cụ thể</td></tr>
</tbody>
</table>
</div>

<p>Bảng này không nói kiểu nào tốt hơn. Nó chỉ ra lỗi chọn lớp phổ biến nhất: đăng ký một lớp tổng quát trong khi mục tiêu thật là đi làm mảng sản phẩm, rồi mất thêm vài tháng học bù. Nếu bạn còn đang phân vân giữa các hướng, bài <a href="blog-khoa-hoc-modeling-3d.html">khoá học modeling 3D</a> mô tả bức tranh rộng hơn trước khi bạn thu hẹp lại. Còn nếu bạn chỉ cần đi sâu đúng một hai món và muốn người chữa file từng tuần, cột thứ ba của bảng được nói kỹ trong bài <a href="blog-kem-rieng-dung-hinh-san-pham.html">kèm riêng dựng hình sản phẩm</a>.</p>

<figure>
  <img src="assets/khoa-cua-thong-minh-tach-roi-linh-kien.webp" alt="Hình tách rời các linh kiện khoá cửa thông minh dựng bằng Blender, thân khoá, bàn phím cảm ứng và tay nắm xếp theo trục dọc" loading="lazy" width="1800" height="1013">
  <figcaption><strong>Hình tách rời linh kiện trong dự án khoá cửa thông minh của LXAM Studio.</strong> Dạng hình này chỉ dựng được khi từng chi tiết đúng tỉ lệ và lưới đủ sạch, vì mọi khe hở và bo góc đều bị nhìn rõ ở cự ly gần.</figcaption>
</figure>

<h2>Lộ trình tám tuần hợp lý cho người mới</h2>

<p>Đây là thứ tự chúng tôi thấy ít gây nản nhất. Mỗi tuần kết thúc bằng một file lưu lại, không phải bằng một bài giảng đã xem.</p>

<h3>Tuần một và hai, làm chủ thao tác và dựng khối thô</h3>
<p>Mục tiêu không phải là đẹp, mà là dựng xong một món đơn giản có số đo đúng, ví dụ một hộp đựng hoặc một chai nước. Người mới hay bỏ qua giai đoạn này để nhảy vào món phức tạp, và đó là lý do họ kẹt ở tuần thứ năm. Nền tảng tối thiểu nằm trong bài <a href="blog-khoa-hoc-blender-3d-cho-nguoi-moi.html">khoá học Blender 3D cho người mới</a>.</p>

<h3>Tuần ba và bốn, cạnh sắc và đổ bóng</h3>
<p>Giai đoạn khó chịu nhất. Bạn sẽ dựng lại cùng một chi tiết nhiều lần chỉ để hết vệt gợn. Dấu hiệu bạn đang đi đúng là tự nhìn ra chỗ hỏng trước khi người dạy chỉ ra.</p>

<h3>Tuần năm và sáu, một món thật có nhiều bộ phận</h3>
<p>Chọn một món có vỏ, nút bấm, chi tiết kim loại và một phần trong suốt. Đây là lúc quy ước đặt tên và tách nhóm bắt đầu trả công cho bạn.</p>

<h3>Tuần bảy và tám, ra ảnh và dựng hồ sơ</h3>
<p>Vật liệu, đèn, kết xuất, và chọn ba góc máy. Kết thúc tám tuần bạn nên cầm được một món hoàn chỉnh đủ đăng. Dạng bài tập ở mức này trông ra sao thì xem trang <a href="hoc-vien.html">bài tập học viên</a>, còn mức thương mại thì xem <a href="du-an-san-pham.html">dự án dựng hình sản phẩm</a> của studio.</p>

<h2>Bảy câu hỏi lọc lớp trước khi đóng tiền</h2>

<p>Dùng được cho mọi nơi dạy. Chỗ tử tế trả lời thẳng cả những câu bất lợi cho họ.</p>

<ul>
<li>Bài tập dựa trên bản vẽ có kích thước thật hay chỉ dựa trên ảnh tham khảo?</li>
<li>Khoá có chương riêng về topology bề mặt cứng và xử lý đổ bóng không?</li>
<li>Trong cả khoá, file của riêng tôi được mở ra chữa bao nhiêu lần?</li>
<li>Khoá dừng ở lưới, hay dạy tới vật liệu, đèn và một bản kết xuất hoàn chỉnh?</li>
<li>Kết thúc khoá tôi cầm được bao nhiêu món đủ đưa vào portfolio?</li>
<li>Người chữa bài có đang làm dự án sản phẩm thật không, xem ở đâu?</li>
<li>Có dạy phần đặt tên, tách nhóm và chuẩn đơn vị để file bàn giao được không?</li>
</ul>

<p>Câu một và câu bốn lọc mạnh nhất. Nếu câu trả lời cho câu bốn là khoá chỉ dạy dựng hình, bạn vẫn có thể học, nhưng hãy tính luôn chi phí và thời gian học phần còn lại. Cách quy đổi học phí theo số lần được chữa bài nằm trong bài <a href="blog-hoc-phi-khoa-hoc-blender.html">học phí khoá học Blender</a>.</p>

<h2>Khi nào khoá học dựng hình sản phẩm là lựa chọn sai</h2>

<p>Ba trường hợp nên chọn hướng khác, nói thẳng.</p>

<p>Nếu bạn muốn làm nhân vật, hoạt hình hoặc dựng cảnh phim, mảng này dạy gần như toàn bộ kỹ năng không dùng tới. Chọn nhầm hướng ở giai đoạn đầu tốn nhiều tháng. Bức tranh nghề và các nhánh có mô tả trong trang <a href="nghe-nghiep.html">nghề 3D artist</a>, còn phần <a href="blog-nghe-3d-artist-luong-bao-nhieu.html">nghề 3D artist lương bao nhiêu</a> chia khoảng thu nhập theo từng cấp, kèm ghi chú rằng đó chỉ là ước lượng.</p>

<p>Nếu máy của bạn chưa chạy nổi khâu kết xuất, hãy kiểm tra trước thay vì nâng cấp giữa khoá, dùng bài <a href="blog-cau-hinh-may-hoc-blender.html">cấu hình máy học Blender</a> để biết mức nào là đủ.</p>

<p>Nếu mỗi tuần bạn chỉ còn dưới ba giờ rảnh, chưa nên đóng tiền. Không định dạng nào bù được việc không ngồi vào bàn. Trong lúc chờ, tải <a href="cam-nang.html">cẩm nang Blender miễn phí</a> và làm phần bài tập trong đó là đủ để giữ tay.</p>

<p>Nếu bạn đã dựng được vài món và chỉ kẹt ở một khâu cụ thể, một khoá dài là thừa. Trường hợp đó thuê <a href="blog-gia-su-blender.html">gia sư Blender</a> theo buổi gỡ nhanh hơn và tính ra thường rẻ hơn.</p>

<h2>Chọn khoá học dựng hình sản phẩm theo thứ bạn cầm được sau khoá</h2>

<p>Thứ đáng trả tiền trong một khoá học dựng hình sản phẩm không phải là số giờ bài giảng, mà là số lần bài của bạn được mở ra chữa, cộng với việc khoá có đưa bạn tới tận tấm ảnh hoàn chỉnh hay không. Nhìn theo đó thì việc chọn lớp gọn lại thành hai câu: lớp này bắt tôi dựng theo số đo thật chứ, và hết khoá tôi cầm được mấy món đăng lên được.</p>

<p>Nếu bạn muốn đối chiếu với một chương trình cụ thể, hai hệ ở trang <a href="khoa-hoc.html">khoá học 3D Blender</a> ghi rõ bài nộp từng tuần và cách chữa bài. Còn nếu bạn tới đây vì cần hình cho sản phẩm của mình chứ không phải để học, phần <a href="dich-vu.html">dịch vụ render 3D sản phẩm</a> mô tả cách chúng tôi nhận việc và cần gì từ phía bạn.</p>

<h2>Hỏi đáp</h2>

<p class="faq-q">Khoá học dựng hình sản phẩm có cần biết phần mềm CAD không?</p>
<p>Không bắt buộc. Phần lớn việc thương mại bắt đầu từ ảnh chụp, bản vẽ kích thước hoặc mẫu thật, và bạn dựng lại trong Blender. Biết mở được file bước từ bên kỹ thuật là lợi thế, nhưng đó là kỹ năng thêm chứ không phải điều kiện vào nghề.</p>

<p class="faq-q">Học dựng hình sản phẩm bao lâu thì dựng được một món hoàn chỉnh?</p>
<p>Ước lượng từ các nhóm chúng tôi đã kèm là khoảng sáu tới mười tuần với nhịp sáu tới mười giờ mỗi tuần, để dựng xong một món vừa phải và render ra ảnh đăng được. Con số này dao động mạnh theo độ phức tạp của món bạn chọn. Các mốc dài hơn có trong bài <a href="blog-hoc-blender-3d-bao-lau.html">học Blender 3D bao lâu</a>.</p>

<p class="faq-q">Máy yếu có học dựng hình sản phẩm được không?</p>
<p>Được, vì khâu dựng khối và chỉnh lưới gần như không cần card đồ hoạ mạnh. Máy chỉ thành rào cản ở bước kết xuất. Nên kiểm tra cấu hình trước khi vào khoá thay vì nâng cấp giữa chừng.</p>

<p class="faq-q">Dựng hình sản phẩm và dựng hình nhân vật khác nhau nhiều không?</p>
<p>Khác gần như toàn bộ phần kỹ thuật. Sản phẩm đòi bề mặt cứng, cạnh sắc, tỉ lệ đúng tới milimet và lưới sạch để đổ bóng không gợn. Nhân vật đòi lưới chảy theo chuyển động và kỹ năng điêu khắc. Chọn một hướng trước, học chéo sau.</p>

<p class="faq-q">Khoá học dựng hình sản phẩm có dạy luôn render không?</p>
<p>Tuỳ nơi, và đây là chỗ nên hỏi kỹ. Một khoá chỉ dừng ở lưới sẽ để bạn cầm file không ai nhìn ra là đẹp hay xấu. Tối thiểu khoá nên dạy tới mức vật liệu cơ bản, một bộ đèn studio và một bản kết xuất đủ sạch để đưa vào portfolio.</p>

<hr class="hr">

<p>Còn nếu đích cuối của bạn không phải món đồ nhỏ mà là một chiếc xe, nền dựng hình ở đây vẫn là bước bắt buộc, nhưng phần bề mặt sẽ khắt khe hơn nhiều. Khác biệt cụ thể nằm ở bài <a href="blog-khoa-hoc-3d-automotive.html">khoá học 3D automotive</a>.</p>

<p>Nếu bạn đang so vài lớp với nhau, gửi cho chúng tôi mô tả từng lớp: bài tập dựa trên gì, số buổi, số lần chữa bài và đầu ra cuối khoá. Chúng tôi sẽ nói thẳng lớp nào đưa bạn tới một món đăng được nhanh hơn, kể cả khi câu trả lời là chưa nên học ở đâu cả. Muốn xem trước cách một chương trình chia bài theo tuần, mở trang <a href="khoa-hoc.html">khoá học 3D Blender</a>; muốn tự đi trước một đoạn, xem <a href="blog-lo-trinh-tu-hoc-blender.html">lộ trình tự học Blender</a> bảy bước. Còn nếu bạn đã dựng được vài món và chỉ cần gom chúng thành hồ sơ nộp được, đọc bài <a href="blog-kem-1-1-lam-portfolio-3d.html">kèm 1 kèm 1 làm portfolio 3D</a>. Nếu bạn đang ở phía đi thuê chứ không phải phía đi học, bài <a href="blog-studio-3d-chon-the-nao.html">studio 3D là gì và chọn thế nào</a> nói rõ cách đọc portfolio và các câu cần hỏi trước khi chốt.</p>
""",
    },
    {
        "slug": "gia-su-blender",
        "title": "Gia sư Blender: khi nào cần và chọn thế nào",
        "desc": "Gia sư Blender khác lớp đông ở đâu, khi nào kèm riêng là đúng tiền, cách kiểm tra người dạy và năm câu hỏi lọc trước buổi đầu. Kèm bảng so sánh thẳng thắn.",
        "tag": "Định hướng",
        "date": "2026-10-14",
        "date_vn": "14/10/2026",
        "read": "10 phút đọc",
        "thumb": "assets/blog-thumb-gia-su-blender.webp",
        "faq": [
            ('Gia sư Blender và lớp học kèm nhóm nhỏ khác nhau thế nào?',
             'Gia sư là một người dạy cho một người, toàn bộ buổi xoay quanh file của bạn. Nhóm nhỏ vẫn chạy theo một giáo trình chung, bạn được chữa bài nhiều hơn lớp đông nhưng vẫn phải chờ lượt. Nếu bạn đang kẹt ở một khâu rất riêng thì gia sư kết thúc nhanh hơn, còn nếu bạn mới bắt đầu và cần nhịp thì nhóm nhỏ hợp hơn.'),
            ('Mới học Blender hoàn toàn có nên thuê gia sư ngay không?',
             'Thường là chưa. Vài tuần đầu bạn chỉ cần làm quen giao diện và dựng vài khối đơn giản, phần đó tài liệu miễn phí dạy tốt và trả tiền cho nó là lãng phí. Gia sư phát huy tác dụng khi bạn đã có file của riêng mình và không hiểu vì sao nó chưa đẹp.'),
            ('Học với gia sư Blender bao nhiêu buổi là đủ?',
             'Ước lượng từ các nhóm chúng tôi đã kèm là sáu tới mười buổi cho một mục tiêu cụ thể, ví dụ hoàn thiện một món sản phẩm từ khối thô tới ảnh đăng được. Nếu quá mười lăm buổi mà chưa ra món nào hoàn chỉnh, vấn đề thường nằm ở mục tiêu quá rộng chứ không ở người dạy.'),
            ('Làm sao biết một gia sư Blender có thật sự làm nghề hay không?',
             'Hỏi xem một file gốc chứ không chỉ ảnh đã kết xuất. Người làm nghề mở file ra được, chỉ cho bạn cách đặt tên, cách gom bộ sưu tập và chỗ họ đã phải sửa lại. Ảnh đẹp có thể tải về từ bất cứ đâu, còn cấu trúc file thì không giả được.'),
            ('Học kèm riêng qua mạng có kém học trực tiếp không?',
             'Không kém, vì phần lớn thời gian là hai người cùng nhìn một màn hình. Điều kiện cần chỉ là gọi video ổn định và quyền điều khiển màn hình khi cần sửa trực tiếp. Phần nặng là kết xuất chạy trên máy bạn chứ không qua đường truyền.'),
        ],
        "body": """
<p class="lead">Gia sư Blender là hình thức một người dạy kèm riêng một người học, toàn bộ buổi học xoay quanh file bạn đang làm dở chứ không theo giáo trình chung. Nó đáng tiền khi bạn đã dựng được vài món nhưng không tự chỉ ra được chúng sai ở đâu. Nó lãng phí khi bạn mới mở phần mềm lần đầu, vì giai đoạn đó tài liệu miễn phí đã đủ.</p>

<p>Bài này nói rõ ranh giới giữa hai trường hợp đó, kèm cách kiểm tra một người dạy trước khi trả buổi đầu tiên. Chúng tôi không nêu mức giá của bất kỳ ai, kể cả của mình, vì giá thay đổi theo thời điểm và theo việc buổi học có chữa file thật hay không.</p>

<h2>Gia sư Blender khác lớp đông ở chỗ nào</h2>

<p>Khác biệt không nằm ở kiến thức. Phần lớn nội dung một gia sư nói ra, bạn đều tìm được trên mạng. Khác biệt nằm ở thứ tự: lớp đông đi theo thứ tự của giáo trình, gia sư đi theo thứ tự của chỗ bạn đang kẹt.</p>

<h3>Lớp đông dạy cái đa số cần</h3>
<p>Giáo trình được thiết kế cho người học trung bình. Nếu bạn đã mạnh phần dựng khối nhưng yếu ánh sáng, bạn vẫn ngồi hết các buổi dựng khối. Thời gian mất đi ở đó không nhỏ.</p>

<h3>Gia sư dạy cái riêng bạn thiếu</h3>
<p>Buổi học bắt đầu bằng việc mở file của bạn. Người dạy nhìn cấu trúc lưới, cách bạn đặt đèn, cách bạn tổ chức bộ sưu tập, rồi chỉ ra ba bốn chỗ làm hình xấu đi. Đó là việc không video nào làm được, vì video không biết bạn đã làm gì.</p>

<p>Trước khi chốt gia sư, nên xem qua bài <a href="blog-hoc-kem-3d.html">học kèm 3D</a>: nó tách năm hình thức kèm đang phổ biến và chỉ ra hình thức nào giải đúng bài toán của bạn, vì gia sư chỉ là một trong năm.</p>

<p>Nếu mục tiêu của bạn không phải học thêm kỹ thuật mà là ra được bộ hồ sơ đem đi xin việc, hình thức <a href="blog-kem-1-1-lam-portfolio-3d.html">kèm 1 kèm 1 làm portfolio 3D</a> đi theo một nhịp khác: chốt danh sách món trước, rồi mỗi buổi đẩy một món tiến thêm một bước.</p>

<p>Còn nếu bạn chưa chốt được mình muốn đi nhánh nào trong ngành, nên lùi lại một bước: bài <a href="blog-hoc-kem-1-1-do-hoa.html">học kèm 1 kèm 1 đồ hoạ</a> chia ngành thành bốn nhánh và chỉ ra chặng nào trong mỗi nhánh thì thuê kèm riêng mới đáng tiền.</p>

<blockquote><p>Thứ bạn mua ở một gia sư không phải bài giảng. Bài giảng Blender trên mạng đã quá nhiều và hầu hết miễn phí. Bạn mua khả năng chẩn đoán: có người nhìn file của bạn và nói đúng chỗ sai trong mười phút thay vì để bạn mò ba tuần.</p></blockquote>

<h2>Khi nào bạn thật sự cần một gia sư Blender</h2>

<p>Bốn tình huống dưới đây là lúc kèm riêng cho hiệu quả rõ rệt nhất, dựa trên các nhóm chúng tôi đã làm việc cùng. Bộ tiêu chí để kiểm tra một người kèm trước khi trả buổi đầu nằm trong bài <a href="blog-hoc-kem-3d-blender.html">học kèm 3D Blender</a>.</p>

<p><strong style="color:#fff;">Bạn làm xong một món nhưng nó trông vẫn rẻ tiền.</strong> Đây là tình huống phổ biến nhất. Lưới đúng, vật liệu có vẻ ổn, nhưng ảnh cuối cùng thiếu sức nặng. Nguyên nhân thường nằm ở ánh sáng và bố cục, hai thứ rất khó tự thấy. Một buổi kèm có thể tiết kiệm cho bạn cả tháng thử sai.</p>

<p><strong style="color:#fff;">Bạn có hạn nộp thật và không được phép hỏng.</strong> Một khách hàng đầu tiên, một bài dự tuyển, một món cho hồ sơ xin việc. Lúc này thứ bạn cần là người đi cùng từng bước chứ không phải một khoá mười hai tuần.</p>

<p><strong style="color:#fff;">Bạn đã quen phần mềm khác và muốn chuyển sang.</strong> Người từng làm 3ds Max hoặc Cinema 4D không cần học lại tư duy 3D, chỉ cần ánh xạ thao tác và hiểu khác biệt về bộ kết xuất. Ngồi lớp người mới là phí thời gian rõ ràng.</p>

<p><strong style="color:#fff;">Bạn cần dựng đúng một loại món cho công việc.</strong> Ví dụ chỉ cần dựng được sản phẩm của chính công ty mình. Trường hợp này phần kèm riêng bám sát thực tế hơn hẳn, và nếu bạn muốn xem một chương trình bài bản hơn cho hướng này thì bài <a href="blog-khoa-hoc-dung-hinh-san-pham.html">khoá học dựng hình sản phẩm</a> mô tả đủ các khâu cần có, còn cách kèm theo đúng một món thì nằm ở bài <a href="blog-kem-rieng-dung-hinh-san-pham.html">kèm riêng dựng hình sản phẩm</a>.</p>

<h2>Khi nào chưa nên thuê gia sư, nói thẳng</h2>

<p>Phần này đi ngược lợi ích của một nơi vừa dạy vừa nhận kèm riêng như chúng tôi, nhưng nói trước thì bạn đỡ mất tiền.</p>

<p>Nếu bạn chưa mở Blender lần nào, hãy dành hai tuần tự làm quen trước. Tải <a href="cam-nang.html">cẩm nang Blender miễn phí</a> và làm hết phần bài tập trong đó. Hai tuần này không tốn đồng nào và nó quyết định việc bạn có thật sự thích công việc này hay không. Kế hoạch chi tiết cho chặng này nằm trong bài <a href="blog-hoc-do-hoa-3d-tu-con-so-0.html">học đồ hoạ 3D từ con số 0</a>, gồm cả danh sách kiểm tra để tự biết đã qua chặng nền hay chưa.</p>

<p>Nếu mỗi tuần bạn chỉ còn dưới ba giờ rảnh, kèm riêng sẽ thành buổi nhắc bài. Người dạy giao việc, bạn không kịp làm, buổi sau lại ôn lại. Tiền chảy đi mà kỹ năng đứng yên.</p>

<p>Nếu bạn cần một môi trường có người cùng học để không bỏ cuộc, lớp mới là thứ bạn cần chứ không phải gia sư. Phần so sánh đầy đủ giữa hai lựa chọn nằm trong bài <a href="blog-tu-hoc-blender-hay-hoc-kem.html">tự học Blender hay học kèm</a>.</p>

<p>Nếu máy của bạn chưa kham nổi khâu kết xuất, hãy xử lý phần cứng trước. Học kèm trên một máy dựng xong không render được là trả tiền để nhìn vòng xoay chờ. Mức cấu hình đủ cho từng giai đoạn nằm trong bài <a href="blog-cau-hinh-may-hoc-blender.html">cấu hình máy học Blender</a>.</p>

<h2>Bảng so sánh ba hình thức học theo thứ bạn thật sự nhận được</h2>

<div class="table-wrap">
<table>
<thead><tr><th>Tiêu chí</th><th>Tự học qua video</th><th>Lớp có chữa bài nhóm</th><th>Gia sư kèm riêng</th></tr></thead>
<tbody>
<tr><td>Nội dung bám theo</td><td>Giáo trình của người quay</td><td>Giáo trình chung của lớp</td><td>File và mục tiêu của bạn</td></tr>
<tr><td>Tốc độ gỡ một chỗ kẹt cụ thể</td><td>Chậm, phụ thuộc may mắn tìm kiếm</td><td>Trung bình, phải chờ lượt</td><td>Nhanh nhất</td></tr>
<tr><td>Chi phí tính theo buổi</td><td>Gần bằng không</td><td>Trung bình</td><td>Cao nhất</td></tr>
<tr><td>Chi phí tính theo một lần được chữa file</td><td>Rất cao vì gần như không có</td><td>Trung bình</td><td>Thường thấp nhất</td></tr>
<tr><td>Rủi ro bỏ giữa chừng</td><td>Cao nhất</td><td>Trung bình</td><td>Thấp, vì có lịch hẹn riêng</td></tr>
<tr><td>Môi trường có bạn học</td><td>Không</td><td>Có</td><td>Không</td></tr>
<tr><td>Hợp nhất khi</td><td>Bạn đang làm quen giai đoạn đầu</td><td>Bạn cần nhịp và nền tảng</td><td>Bạn kẹt ở một khâu hoặc có hạn nộp</td></tr>
</tbody>
</table>
</div>

<p>Bảng này không chọn hộ bạn. Nó chỉ ra rằng ba hình thức giải ba bài toán khác nhau, và lỗi hay gặp là trả tiền cho hình thức đắt khi vấn đề chỉ cần hình thức rẻ, hoặc ngược lại. Cách quy mọi báo giá về một con số so sánh được nằm trong bài <a href="blog-hoc-phi-khoa-hoc-blender.html">học phí khoá học Blender</a>.</p>

<figure>
  <img src="assets/insta360-gimbal-hoc-vien-loc.jpg" alt="Render máy quay gimbal cầm tay chia đôi, nửa trái là bản kết xuất hoàn chỉnh, nửa phải là lưới wireframe xám của cùng mẫu" loading="lazy" width="1600" height="900">
  <figcaption><strong>Một bài học viên dựng trong quá trình kèm riêng tại LXAM Studio.</strong> Nửa lưới và nửa đã kết xuất đặt cạnh nhau là cách buổi kèm thường diễn ra: người dạy xem cấu trúc lưới trước, vì phần lớn lỗi ở ảnh cuối bắt nguồn từ chỗ không nhìn thấy.</figcaption>
</figure>

<h2>Cách kiểm tra một gia sư Blender trước khi trả buổi đầu</h2>

<p>Đây là danh sách bạn nên chạy qua với bất kỳ ai nhận kèm, kể cả với chúng tôi. Người làm nghề thật trả lời được hết, kể cả những câu bất lợi cho họ.</p>

<ul>
<li>Cho tôi xem một file gốc chứ không chỉ ảnh đã kết xuất, để tôi nhìn cách bạn tổ chức lưới và bộ sưu tập.</li>
<li>Bạn đang làm dự án thật nào trong sáu tháng qua, xem ở đâu?</li>
<li>Buổi học diễn ra thế nào: tôi làm và bạn sửa, hay bạn làm và tôi xem?</li>
<li>Giữa hai buổi tôi phải nộp gì, và bạn phản hồi trong bao lâu?</li>
<li>Sau sáu buổi, thứ cụ thể tôi cầm trong tay là gì?</li>
<li>Bạn có nhận chỉnh trực tiếp vào file của tôi không, hay chỉ hướng dẫn bằng lời?</li>
<li>Nếu tôi thấy không hợp sau hai buổi thì dừng thế nào?</li>
</ul>

<p>Câu đầu và câu áp chót là hai câu lọc mạnh nhất. Ảnh đẹp tải ở đâu cũng có, nhưng một file sạch thì không giả được. Còn người không dám đụng vào file của bạn thường là người chưa đủ tự tin với chính thao tác của mình. Dạng bằng chứng bạn nên đòi hỏi trông như trang <a href="hoc-vien.html">bài tập học viên</a> của chúng tôi, có cả bài tốt lẫn bài còn yếu kèm nhận xét.</p>

<h2>Một chu kỳ kèm riêng tám buổi trông như thế nào</h2>

<p>Đây là khung chúng tôi hay dùng khi người học đã có nền cơ bản và muốn ra một món sản phẩm hoàn chỉnh. Nó không phải chuẩn mực, chỉ là một ví dụ để bạn biết nên đòi hỏi mức rõ ràng nào.</p>

<p>Hai buổi đầu dành cho chẩn đoán và dựng khối. Người dạy xem lại toàn bộ thứ bạn đã làm, chốt một món để theo tới cùng, rồi cùng bạn dựng khối thô và kiểm tra tỉ lệ. Hai buổi tiếp là chỉnh lưới và cạnh, khâu quyết định việc đổ bóng có gợn hay không.</p>

<p>Buổi năm và sáu làm vật liệu và ánh sáng, thường là chỗ tiến bộ nhìn thấy rõ nhất. Hai buổi cuối dành cho kết xuất, hậu kỳ nhẹ và dựng trang trình bày món đó cho hồ sơ. Kết thúc chu kỳ bạn cầm một món đăng được, không phải tám bài tập rời rạc.</p>

<p>Nếu bạn muốn tự đi trước một đoạn rồi mới thuê kèm cho phần khó, thứ tự bảy kỹ năng trong bài <a href="blog-lo-trinh-tu-hoc-blender.html">lộ trình tự học Blender</a> cho biết bạn đang đứng ở đâu và còn thiếu bước nào.</p>

<h2>Gia sư Blender không thay được số giờ bạn ngồi vào bàn</h2>

<p>Đây là phần nhiều người không muốn nghe. Kèm riêng rút ngắn quãng mò mẫm, nó không rút ngắn quãng luyện tay. Một người dạy giỏi có thể chỉ cho bạn trong mười lăm phút thứ bạn tự tìm mất ba tuần, nhưng sau đó vẫn phải là bạn ngồi dựng lại cho tới khi thao tác thành phản xạ.</p>

<p>Cách dùng gia sư hiệu quả nhất, theo quan sát của chúng tôi, là xen kẽ chứ không liên tục. Học kèm một đợt ngắn để gỡ chỗ kẹt và nhận một bộ tiêu chuẩn, rồi tự làm vài tháng, rồi quay lại khi gặp bức tường mới. Chi phí thấp hơn nhiều so với kèm đều đặn, và kỹ năng bền hơn vì bạn tự giải quyết phần lớn vấn đề.</p>

<p>Nếu bạn đang cân nhắc giữa kèm riêng và một chương trình dài hơi, bài <a href="blog-hoc-blender-kem-1-1.html">học kèm 1 kèm 1 Blender</a> phân tích kỹ hơn từng kiểu người học, còn mức thu nhập và nhu cầu tuyển của mảng này được mô tả theo khoảng trong trang <a href="nghe-nghiep.html">nghề 3D artist</a>, kèm ghi chú rõ đó là ước lượng chứ không phải số liệu chính thức.</p>

<h2>Hỏi đáp</h2>

<p class="faq-q">Gia sư Blender và lớp học kèm nhóm nhỏ khác nhau thế nào?</p>
<p>Gia sư là một người dạy cho một người, toàn bộ buổi xoay quanh file của bạn. Nhóm nhỏ vẫn chạy theo một giáo trình chung, bạn được chữa bài nhiều hơn lớp đông nhưng vẫn phải chờ lượt. Nếu bạn đang kẹt ở một khâu rất riêng thì gia sư kết thúc nhanh hơn, còn nếu bạn mới bắt đầu và cần nhịp thì nhóm nhỏ hợp hơn.</p>

<p class="faq-q">Mới học Blender hoàn toàn có nên thuê gia sư ngay không?</p>
<p>Thường là chưa. Vài tuần đầu bạn chỉ cần làm quen giao diện và dựng vài khối đơn giản, phần đó tài liệu miễn phí dạy tốt và trả tiền cho nó là lãng phí. Gia sư phát huy tác dụng khi bạn đã có file của riêng mình và không hiểu vì sao nó chưa đẹp.</p>

<p class="faq-q">Học với gia sư Blender bao nhiêu buổi là đủ?</p>
<p>Ước lượng từ các nhóm chúng tôi đã kèm là sáu tới mười buổi cho một mục tiêu cụ thể, ví dụ hoàn thiện một món sản phẩm từ khối thô tới ảnh đăng được. Nếu quá mười lăm buổi mà chưa ra món nào hoàn chỉnh, vấn đề thường nằm ở mục tiêu quá rộng chứ không ở người dạy.</p>

<p class="faq-q">Làm sao biết một gia sư Blender có thật sự làm nghề hay không?</p>
<p>Hỏi xem một file gốc chứ không chỉ ảnh đã kết xuất. Người làm nghề mở file ra được, chỉ cho bạn cách đặt tên, cách gom bộ sưu tập và chỗ họ đã phải sửa lại. Ảnh đẹp có thể tải về từ bất cứ đâu, còn cấu trúc file thì không giả được.</p>

<p class="faq-q">Học kèm riêng qua mạng có kém học trực tiếp không?</p>
<p>Không kém, vì phần lớn thời gian là hai người cùng nhìn một màn hình. Điều kiện cần chỉ là gọi video ổn định và quyền điều khiển màn hình khi cần sửa trực tiếp. Phần nặng là kết xuất chạy trên máy bạn chứ không qua đường truyền.</p>

<hr class="hr">

<p>Nếu bạn không chắc mình thuộc nhóm nên thuê kèm hay nên tự đi thêm một đoạn, gửi cho chúng tôi hai ba món bạn đã làm và một câu mô tả chỗ bạn thấy bí. Chúng tôi sẽ nói thẳng bạn đang thiếu gì, kể cả khi câu trả lời là chưa cần trả tiền cho ai cả. Muốn xem cách một chương trình chia bài và chữa bài theo tuần, hai hệ ở trang <a href="khoa-hoc.html">khoá học 3D Blender</a> ghi rõ đầu ra từng tuần.</p>
""",
    },
    {
        "slug": "kem-1-1-lam-portfolio-3d",
        "title": "Kèm 1 kèm 1 làm portfolio 3D: lộ trình sáu món",
        "desc": "Kèm 1 kèm 1 làm portfolio 3D khác lớp thường ở đâu, bộ hồ sơ cần mấy món, kèm bao lâu là đủ và khi nào chưa nên trả tiền. Kèm bảng so sánh thẳng thắn.",
        "tag": "Định hướng",
        "date": "2026-10-21",
        "date_vn": "21/10/2026",
        "read": "11 phút đọc",
        "thumb": "assets/blog-thumb-kem-1-1-lam-portfolio-3d.webp",
        "faq": [
            ('Kèm 1 kèm 1 làm portfolio 3D khác lớp học 3D thường ở đâu?',
             'Lớp thường dạy kỹ năng theo giáo trình, bài tập là bài tập chung của lớp. Kèm riêng theo hồ sơ lấy đích đến là bộ món bạn sẽ đem đi xin việc, nên mọi buổi đều xoay quanh một món cụ thể trong bộ đó. Hệ quả là bạn học ít kỹ thuật hơn nhưng ra sản phẩm hoàn chỉnh nhanh hơn.'),
            ('Portfolio 3D cần mấy món thì đủ để nộp?',
             'Bốn tới sáu món hoàn chỉnh là khoảng hợp lý. Dưới bốn thì người xem không phân biệt được bạn làm được hay chỉ may mắn một lần. Trên tám thì gần như chắc chắn có món yếu kéo cả bộ xuống, vì người tuyển thường đánh giá theo món tệ nhất chứ không theo món đẹp nhất.'),
            ('Kèm 1 kèm 1 làm portfolio 3D mất bao lâu?',
             'Ước lượng từ các nhóm chúng tôi đã kèm là khoảng mười tới mười sáu tuần cho một bộ bốn tới sáu món, với nhịp tám tới mười hai giờ tự làm mỗi tuần. Con số dao động mạnh theo độ phức tạp món bạn chọn và theo việc bạn có nộp bài đúng hạn giữa hai buổi hay không.'),
            ('Chưa biết gì về Blender có nên kèm riêng để làm portfolio luôn không?',
             'Không nên. Giai đoạn làm quen giao diện và dựng khối cơ bản không cần người kèm, tài liệu miễn phí đủ dùng và trả tiền cho nó là lãng phí. Mốc hợp lý để bắt đầu kèm theo hồ sơ là khi bạn đã tự dựng xong ít nhất một món và tự thấy nó chưa đẹp nhưng không chỉ ra được vì sao.'),
            ('Portfolio 3D nên đưa ảnh kết xuất hay cả file gốc?',
             'Đưa ảnh trước, nhưng luôn chuẩn bị sẵn file gốc để mở khi được hỏi. Nhiều studio hỏi xem lưới và cách tổ chức bộ sưu tập ngay trong buổi phỏng vấn, vì ảnh đẹp có thể đến từ nhiều nguồn còn cấu trúc file thì không giả được.'),
        ],
        "body": """
<p class="lead">Kèm 1 kèm 1 làm portfolio 3D là hình thức học kèm riêng lấy đích đến là bộ hồ sơ bạn sẽ đem đi xin việc, chứ không phải lấy đích đến là học hết một giáo trình. Mỗi buổi xoay quanh một món trong bộ đó: chọn món, dựng, sửa, kết xuất, rồi đóng gói thành trang trình bày. Nó đáng tiền khi bạn đã dựng được vài thứ nhưng chưa có món nào đủ sạch để nộp.</p>

<p>Bài này nói rõ bộ hồ sơ cần mấy món, một chu kỳ kèm theo hồ sơ chia theo tuần trông thế nào, và ba tình huống mà chúng tôi khuyên bạn chưa nên trả tiền cho ai cả. Chúng tôi không nêu mức giá, vì giá thay đổi theo thời điểm và theo việc buổi học có chữa file thật hay không.</p>

<h2>Kèm 1 kèm 1 làm portfolio 3D là gì</h2>

<p>Khác biệt lớn nhất không nằm ở số người trong lớp. Nó nằm ở thứ được coi là đầu ra.</p>

<h3>Lớp thường lấy kỹ năng làm đầu ra</h3>
<p>Một khoá học 3D bình thường kết thúc khi bạn đi hết các chương: dựng khối, vật liệu, ánh sáng, kết xuất. Bài tập là bài tập của lớp, ai cũng làm giống nhau. Bạn ra khỏi khoá với nhiều kỹ năng rời và thường là không có món nào hoàn chỉnh của riêng mình.</p>

<h3>Kèm theo hồ sơ lấy bộ món làm đầu ra</h3>
<p>Buổi đầu không dạy gì. Buổi đầu là ngồi chọn bốn tới sáu món, dựa trên loại việc bạn muốn nhận. Từ buổi hai trở đi, mỗi buổi đều mở file của bạn và đẩy một món tiến thêm một bước. Kỹ thuật được dạy khi món đó cần tới, không dạy trước.</p>

<p>Nếu bạn muốn hiểu hình thức kèm riêng nói chung trước khi đọc tiếp, bài <a href="blog-hoc-blender-kem-1-1.html">học kèm 1 kèm 1 Blender</a> mô tả cách một buổi diễn ra, còn bài <a href="blog-gia-su-blender.html">gia sư Blender</a> nói về cách kiểm tra người dạy. Bài này giả định bạn đã quyết định học kèm và chỉ bàn phần hồ sơ.</p>

<blockquote><p>Thị trường không chấm số giờ bạn học. Nó mở bốn năm hình, xem trong khoảng một phút, rồi quyết định. Mọi thứ bạn làm trong lúc kèm riêng nên được tính theo việc nó có làm một trong bốn năm hình đó tốt hơn hay không.</p></blockquote>

<h2>Portfolio 3D cần có gì</h2>

<p>Bốn tới sáu món hoàn chỉnh. Hoàn chỉnh nghĩa là có ảnh kết xuất sạch, có vài góc, có một ảnh lưới và một dòng mô tả bạn đã làm gì. Một món dở dang không tính, kể cả khi phần đã làm rất ấn tượng.</p>

<p>Bộ nên trải ra theo loại việc, không nên là bốn món cùng kiểu. Cấu hình chúng tôi thường dùng khi kèm:</p>

<ul>
<li>Một món sản phẩm cứng có nhiều chi tiết cơ khí, để chứng minh bạn kiểm soát được lưới và cạnh.</li>
<li>Một món sản phẩm mềm hoặc trong suốt, ví dụ chai, bao bì, vải, để chứng minh bạn hiểu vật liệu.</li>
<li>Một bối cảnh nhỏ có nhiều vật thể, để chứng minh bạn biết bố cục và quản lý tệp.</li>
<li>Một món chạy theo ảnh tham chiếu thật, dựng lại gần đúng, để chứng minh bạn làm được việc theo yêu cầu.</li>
<li>Tuỳ chọn thêm: một đoạn chuyển động ngắn vài giây, hoặc một ảnh tách lớp kỹ thuật.</li>
</ul>

<p>Phần mỗi món phải chứng minh điều gì, thứ tự ảnh bên trong một món và những lỗi trình bày làm mất điểm nhanh nhất được tách riêng trong bài <a href="blog-portfolio-3d-can-co-gi.html">portfolio 3D cần có gì</a>.</p>

<p>Đếm ngược cũng quan trọng. Trên tám món thì gần như chắc chắn có món yếu, và người xem hồ sơ thường nhớ món tệ nhất. Cắt bớt là việc khó nhưng thường nâng chất bộ hồ sơ nhanh hơn làm thêm.</p>

<figure>
  <img src="assets/vplas-exploded-view-blender.jpg" alt="Ảnh tách rời linh kiện của một thiết bị điện tử dựng bằng Blender, các bộ phận treo lơ lửng theo trục dọc trên nền tối" loading="lazy" width="1600" height="900">
  <figcaption><strong>Một ảnh tách lớp kỹ thuật trong dự án VPLAS của LXAM Studio.</strong> Dạng hình này nặng về tổ chức tệp hơn là về thẩm mỹ, nên nó là món chứng minh rất tốt trong hồ sơ: người xem biết ngay bạn có đặt tên và gom bộ sưu tập tử tế hay không.</figcaption>
</figure>

<h2>Lộ trình sáu món khi kèm riêng, chia theo tuần</h2>

<p>Đây là nhịp chúng tôi dùng cho phần lớn người học đi làm, giả định tám tới mười hai giờ tự làm mỗi tuần và một buổi kèm mỗi tuần hoặc mỗi hai tuần.</p>

<h3>Tuần một tới hai: chọn món và dựng khối món đầu</h3>
<p>Không mở phần mềm trong nửa buổi đầu. Việc của hai tuần này là chốt danh sách món và tìm ảnh tham chiếu cho từng món. Rất nhiều hồ sơ thất bại ở đây chứ không ở khâu kỹ thuật, vì chọn món quá khó rồi bỏ giữa chừng.</p>

<h3>Tuần ba tới sáu: hai món sản phẩm đầu tiên</h3>
<p>Mỗi món khoảng hai tuần. Buổi kèm tập trung vào lưới và cạnh ở món một, vào vật liệu ở món hai. Nếu bạn còn yếu khâu dựng hình, phần nền tảng trong bài <a href="blog-khoa-hoc-modeling-3d.html">khoá học modeling 3D</a> là chỗ bù trước khi vào giai đoạn này.</p>

<h3>Tuần bảy tới mười: bối cảnh và ánh sáng</h3>
<p>Giai đoạn này đổi tính chất. Bạn không thêm chi tiết nữa mà học cách làm hình có sức nặng. Phần lớn chỗ kẹt ở đây là ánh sáng, và nó đáng được đọc trước: bài <a href="blog-5-loi-lighting.html">năm lỗi lighting</a> liệt kê đúng những lỗi hay xuất hiện trong hồ sơ người mới.</p>

<h3>Tuần mười một tới mười sáu: món theo yêu cầu và đóng gói</h3>
<p>Món cuối nên là một món dựng lại theo ảnh tham chiếu do người kèm đưa, không do bạn chọn. Đó là bài kiểm tra gần nhất với việc thật. Sau đó là hai tuần đóng gói: chọn góc, dựng trang trình bày, viết mô tả từng món.</p>

<p>Khâu đóng gói bị coi nhẹ nhiều nhất và lại là khâu đổi kết quả nhiều nhất. Cùng một bộ file, cách trình bày tốt hay tệ chênh nhau rất xa ở vòng lọc hồ sơ.</p>

<h2>Bảng so sánh ba cách làm portfolio 3D</h2>

<div class="table-wrap">
<table>
<thead><tr><th>Tiêu chí</th><th>Tự làm theo video</th><th>Khoá học có bài tập</th><th>Kèm 1 kèm 1 theo hồ sơ</th></tr></thead>
<tbody>
<tr><td>Món trong hồ sơ là của ai</td><td>Thường trùng bài của video</td><td>Trùng bài tập của lớp</td><td>Do bạn chọn, không trùng ai</td></tr>
<tr><td>Số lần được chữa file</td><td>Gần như không</td><td>Có, phải chờ lượt</td><td>Nhiều nhất</td></tr>
<tr><td>Nguy cơ bỏ giữa chừng</td><td>Cao nhất</td><td>Trung bình</td><td>Thấp, vì có hạn nộp riêng</td></tr>
<tr><td>Thời gian ra bộ bốn tới sáu món</td><td>Rất khó dự đoán</td><td>Thường dài hơn một khoá</td><td>Ước lượng mười tới mười sáu tuần</td></tr>
<tr><td>Chi phí theo buổi</td><td>Gần bằng không</td><td>Trung bình</td><td>Cao nhất</td></tr>
<tr><td>Chi phí theo một món hoàn chỉnh</td><td>Rất cao nếu không ra món nào</td><td>Trung bình</td><td>Thường thấp nhất</td></tr>
<tr><td>Dạy kỹ năng rộng</td><td>Trung bình</td><td>Tốt nhất</td><td>Hẹp, chỉ dạy cái món cần</td></tr>
<tr><td>Hợp nhất khi</td><td>Bạn mới làm quen phần mềm</td><td>Bạn cần nền tảng và nhịp</td><td>Bạn có hạn nộp hoặc đã kẹt lâu</td></tr>
</tbody>
</table>
</div>

<p>Bảng này không chọn hộ bạn. Nó chỉ ra một điều: kèm riêng theo hồ sơ hẹp về kiến thức và đó là nhược điểm thật. Nếu bạn chưa có nền, học kèm theo hồ sơ sẽ cho bạn bốn món đẹp nhưng nhiều lỗ hổng kỹ thuật. Muốn xem cách hai hệ chia bài theo tuần và đầu ra từng tuần, mở trang <a href="khoa-hoc.html">khoá học 3D Blender</a>.</p>

<h2>Kèm riêng dựng hình sản phẩm ra việc nhanh nhất</h2>

<p>Trong các nhóm chúng tôi từng kèm, người chọn hướng sản phẩm thường nhận việc đầu tiên sớm hơn người chọn hướng nhân vật hoặc hướng phim. Lý do không phải vì sản phẩm dễ hơn, mà vì thị trường Việt Nam mua dạng hình này nhiều hơn.</p>

<p>Nhu cầu thật nằm ở ảnh bán hàng, ảnh bao bì, ảnh thiết bị và phối cảnh trưng bày. Đó là lý do chúng tôi hay khuyên người cần việc sớm nhắm hướng này trước, kể cả khi sở thích của họ là hướng khác. Nội dung một lớp hướng sản phẩm được mô tả trong bài <a href="blog-khoa-hoc-dung-hinh-san-pham.html">khoá học dựng hình sản phẩm</a>, còn dạng việc thật mà studio nhận thì nằm ở trang <a href="dich-vu.html">dịch vụ render 3D sản phẩm</a>. Nếu bạn chỉ cần đi sâu một hai món thay vì cả bộ hồ sơ, hình thức <a href="blog-kem-rieng-dung-hinh-san-pham.html">kèm riêng dựng hình sản phẩm</a> sát hơn.</p>

<h2>Danh sách kiểm tra trước buổi kèm đầu tiên</h2>

<p>Chạy qua danh sách này với bất kỳ ai nhận kèm hồ sơ, kể cả với chúng tôi. Người làm nghề trả lời được hết, kể cả câu bất lợi cho họ.</p>

<ul>
<li>Buổi đầu có chốt danh sách món không, hay bắt đầu dạy kỹ thuật ngay?</li>
<li>Người kèm cho xem một file gốc của chính họ chứ không chỉ ảnh đã kết xuất?</li>
<li>Giữa hai buổi tôi nộp gì, và nhận phản hồi trong bao lâu?</li>
<li>Có được quyền hỏi lại sau khi khoá kết thúc không, trong bao lâu?</li>
<li>Khâu đóng gói và viết mô tả món có nằm trong phạm vi kèm không?</li>
<li>Nếu tới buổi cuối mà tôi chưa xong bộ món thì xử lý thế nào?</li>
</ul>

<p>Câu cuối là câu quan trọng nhất và cũng là câu hay bị trả lời vòng vo. Một chương trình tử tế nói rõ trước rằng kết quả phụ thuộc vào số giờ bạn tự làm, và nói luôn cơ chế khi bạn trượt tiến độ.</p>

<h2>Khi nào chưa nên thuê kèm 1 kèm 1, nói thẳng</h2>

<p>Ba tình huống dưới đây, trả tiền bây giờ là lãng phí.</p>

<p><strong style="color:#fff;">Bạn chưa dựng xong món nào.</strong> Giai đoạn làm quen giao diện không cần người kèm. Hãy tự đi một tháng theo một lộ trình có thứ tự, ví dụ bảy bước trong bài <a href="blog-lo-trinh-tu-hoc-blender.html">lộ trình tự học Blender</a>, rồi mới tính chuyện thuê kèm.</p>

<p><strong style="color:#fff;">Bạn không có tám giờ mỗi tuần để tự làm.</strong> Kèm riêng không thay được số giờ ngồi vào bàn. Nếu lịch của bạn chỉ cho hai ba giờ một tuần, buổi kèm sẽ thành buổi nghe lại cùng một lời nhắc, và tiền đó nên để dành tới lúc rảnh hơn.</p>

<p><strong style="color:#fff;">Bạn chưa biết mình muốn nhận loại việc nào.</strong> Hồ sơ phải nhắm một hướng mới có sức. Nếu bạn còn phân vân giữa sản phẩm, nội thất, nhân vật và phim, hãy đọc phần hướng nghề trong <a href="cam-nang.html">cẩm nang học Blender</a> và chốt hướng trước, vì chọn sai hướng làm hỏng cả bộ món chứ không chỉ một món.</p>

<h2>Kèm 1 kèm 1 làm portfolio 3D không thay được số giờ của bạn</h2>

<p>Điều này cần nói thẳng ở cuối. Người kèm rút ngắn thời gian bạn đi sai đường, chỉ ra trong mười phút chỗ bạn có thể mò ba tuần. Nhưng toàn bộ số giờ dựng, sửa và kết xuất vẫn là của bạn. Mốc thời gian thực tế cho từng chặng nằm trong bài <a href="blog-hoc-blender-3d-bao-lau.html">học Blender 3D bao lâu</a>.</p>

<p>Nếu có ai hứa với bạn một bộ hồ sơ hoàn chỉnh mà không cần bạn bỏ ra hàng trăm giờ, đó là lời nên bị hỏi lại rất kỹ. Hồ sơ là bằng chứng về số giờ, nên nó không thể được mua tách khỏi số giờ đó.</p>

<h2>Hỏi đáp</h2>

<p class="faq-q">Kèm 1 kèm 1 làm portfolio 3D khác lớp học 3D thường ở đâu?</p>
<p>Lớp thường dạy kỹ năng theo giáo trình, bài tập là bài tập chung của lớp. Kèm riêng theo hồ sơ lấy đích đến là bộ món bạn sẽ đem đi xin việc, nên mọi buổi đều xoay quanh một món cụ thể trong bộ đó. Hệ quả là bạn học ít kỹ thuật hơn nhưng ra sản phẩm hoàn chỉnh nhanh hơn.</p>

<p class="faq-q">Portfolio 3D cần mấy món thì đủ để nộp?</p>
<p>Bốn tới sáu món hoàn chỉnh là khoảng hợp lý. Dưới bốn thì người xem không phân biệt được bạn làm được hay chỉ may mắn một lần. Trên tám thì gần như chắc chắn có món yếu kéo cả bộ xuống, vì người tuyển thường đánh giá theo món tệ nhất chứ không theo món đẹp nhất.</p>

<p class="faq-q">Kèm 1 kèm 1 làm portfolio 3D mất bao lâu?</p>
<p>Ước lượng từ các nhóm chúng tôi đã kèm là khoảng mười tới mười sáu tuần cho một bộ bốn tới sáu món, với nhịp tám tới mười hai giờ tự làm mỗi tuần. Con số dao động mạnh theo độ phức tạp món bạn chọn và theo việc bạn có nộp bài đúng hạn giữa hai buổi hay không.</p>

<p class="faq-q">Chưa biết gì về Blender có nên kèm riêng để làm portfolio luôn không?</p>
<p>Không nên. Giai đoạn làm quen giao diện và dựng khối cơ bản không cần người kèm, tài liệu miễn phí đủ dùng và trả tiền cho nó là lãng phí. Mốc hợp lý để bắt đầu kèm theo hồ sơ là khi bạn đã tự dựng xong ít nhất một món và tự thấy nó chưa đẹp nhưng không chỉ ra được vì sao.</p>

<p class="faq-q">Portfolio 3D nên đưa ảnh kết xuất hay cả file gốc?</p>
<p>Đưa ảnh trước, nhưng luôn chuẩn bị sẵn file gốc để mở khi được hỏi. Nhiều studio hỏi xem lưới và cách tổ chức bộ sưu tập ngay trong buổi phỏng vấn, vì ảnh đẹp có thể đến từ nhiều nguồn còn cấu trúc file thì không giả được.</p>

<hr class="hr">

<p>Nếu bạn muốn biết bộ món hiện tại của mình còn thiếu gì, gửi cho chúng tôi ba bốn hình bạn đang có và một câu nói rõ bạn muốn nhận loại việc nào. Chúng tôi sẽ nói thẳng nên bỏ món nào và thêm món nào, kể cả khi câu trả lời là bạn chưa cần thuê kèm. Nếu bạn quyết định thuê, bản tổng hợp <a href="blog-hoc-kem-3d-blender.html">học kèm 3D Blender</a> có danh sách kiểm tra trước khi đóng tiền buổi đầu. Muốn xem cách hai hệ chia bài và chữa bài theo tuần, trang <a href="khoa-hoc.html">khoá học 3D Blender</a> ghi rõ đầu ra từng tuần.</p>
""",
    },
    {
        "slug": "hoc-kem-1-1-do-hoa",
        "title": "Học kèm 1 kèm 1 đồ hoạ: chọn nhánh nào trước",
        "desc": "Học kèm 1 kèm 1 đồ hoạ hợp với nhánh nào, một buổi kèm tử tế gồm những gì, cách thử người dạy trước khi trả tiền và ba lúc chưa nên thuê kèm riêng.",
        "tag": "Định hướng",
        "date": "2026-10-23",
        "date_vn": "23/10/2026",
        "read": "11 phút đọc",
        "thumb": "assets/blog-thumb-hoc-kem-1-1-do-hoa.webp",
        "faq": [
            ('Học kèm 1 kèm 1 đồ hoạ khác học lớp nhóm ở điểm nào?',
             'Lớp nhóm chạy theo giáo trình cố định, bài tập giống nhau cho cả lớp, và bạn phải chờ lượt để được chữa bài. Kèm riêng chạy theo file của bạn: người dạy mở đúng file bạn đang kẹt, sửa ngay trong buổi và giao bài tiếp theo dựa trên lỗi vừa thấy. Đổi lại, kèm riêng hẹp về kiến thức nền và đắt hơn theo giờ.'),
            ('Nên chọn nhánh đồ hoạ nào nếu muốn kèm riêng để sớm nhận việc?',
             'Theo những nhóm chúng tôi đã kèm, nhánh dựng hình sản phẩm 3D và nhánh thiết kế bao bì thường có đơn đều hơn ở thị trường Việt Nam, nên người cần thu nhập sớm hay chọn hai nhánh này. Nhánh minh hoạ và nhánh nhân vật thú vị hơn nhưng đường ra việc dài hơn và cạnh tranh rộng hơn.'),
            ('Chưa biết gì về đồ hoạ có nên học kèm 1 kèm 1 luôn không?',
             'Không nên. Giai đoạn làm quen công cụ, học phím tắt và dựng vài món đầu tiên có đủ tài liệu miễn phí, trả tiền theo giờ cho phần đó là lãng phí. Mốc hợp lý để bắt đầu kèm riêng là khi bạn đã tự làm xong ít nhất một món và tự thấy nó chưa đạt nhưng không chỉ ra được vì sao.'),
            ('Học kèm 1 kèm 1 đồ hoạ cần mỗi tuần bao nhiêu giờ tự làm?',
             'Ước lượng từ các nhóm chúng tôi kèm là khoảng tám tới mười hai giờ tự làm cho mỗi buổi kèm một tuần. Dưới bốn giờ thì buổi kèm sau thường biến thành buổi nhắc lại buổi trước, và tiền đó nên để dành tới lúc lịch của bạn rộng hơn.'),
            ('Học kèm online có kém hơn kèm trực tiếp không?',
             'Với đồ hoạ thì gần như không, vì phần lớn thời gian là hai người cùng nhìn một màn hình. Điều kiện cần chỉ là gọi video ổn định và quyền điều khiển màn hình khi người dạy cần sửa trực tiếp trong file. Phần nặng là kết xuất vẫn chạy trên máy bạn chứ không qua đường truyền.'),
        ],
        "body": """
<p class="lead">Học kèm 1 kèm 1 đồ hoạ là trả tiền theo giờ để một người làm nghề mở đúng file bạn đang kẹt và sửa ngay trong buổi. Nó đáng tiền khi bạn đã tự làm được vài món nhưng không tự chỉ ra được vì sao chúng chưa đạt. Việc khó nhất không phải tìm người dạy, mà là chốt trước xem bạn muốn kèm nhánh nào trong đồ hoạ.</p>

<p>Đồ hoạ là một cái tên rất rộng. Người kèm giỏi nhánh thiết kế nhận diện có thể không giúp được gì cho một người muốn dựng hình sản phẩm, và ngược lại. Bài này chia đồ hoạ thành bốn nhánh thường gặp ở Việt Nam, nói rõ kèm riêng hợp với nhánh nào, một buổi kèm tử tế gồm những gì, và ba tình huống chúng tôi khuyên bạn chưa nên trả tiền.</p>

<p>Chúng tôi không nêu mức giá trong bài, vì giá thay đổi theo thời điểm, theo nhánh và theo việc buổi học có chữa file thật hay chỉ giảng lý thuyết.</p>

<h2>Học kèm 1 kèm 1 đồ hoạ thật ra mua cái gì</h2>

<p>Bạn không mua kiến thức. Kiến thức đồ hoạ gần như đã miễn phí hết trên mạng, bằng cả tiếng Việt lẫn tiếng Anh, và nhiều hơn số bạn kịp xem.</p>

<p>Thứ bạn mua là ba món khác: thứ tự học, phản hồi trên đúng file của bạn, và thời gian không bị mò. Một người làm nghề nhìn file của bạn vài phút là biết bạn đang sai ở khâu nào, trong khi bạn có thể mất ba tuần để tự đoán ra.</p>

<blockquote><p>Người kèm không làm bạn giỏi nhanh hơn. Người kèm làm bạn đi sai đường ít hơn. Đó là hai việc khác nhau, và chỉ việc thứ hai mới đáng trả tiền theo giờ.</p></blockquote>

<h3>Phần kèm riêng không mua được</h3>
<p>Số giờ ngồi vào bàn vẫn là của bạn, không ai thay được. Nếu tuần nào bạn cũng tới buổi kèm với đúng file của tuần trước, buổi kèm sẽ thành buổi nghe lại một lời nhắc cũ. Hình thức kèm riêng nói chung được mô tả kỹ hơn trong bài <a href="blog-hoc-blender-kem-1-1.html">học kèm 1 kèm 1 Blender</a>, còn bài này tập trung vào phần chọn nhánh.</p>

<h2>Bốn nhánh đồ hoạ và nhánh nào hợp với kèm riêng</h2>

<p>Chia nhánh theo thứ thị trường mua, không theo tên phần mềm.</p>

<h3>Nhánh thiết kế hai chiều</h3>
<p>Nhận diện thương hiệu, ấn phẩm, bao bì, giao diện. Nhánh này nặng về tư duy bố cục và chữ, nhẹ về kỹ thuật phần mềm. Kèm riêng ở đây chủ yếu là chữa mắt nhìn, nên hiệu quả rất phụ thuộc vào việc người kèm có chịu nói thẳng hay không.</p>

<h3>Nhánh dựng hình sản phẩm ba chiều</h3>
<p>Ảnh bán hàng, ảnh bao bì, ảnh thiết bị, phối cảnh trưng bày. Nhánh này kỹ thuật nhiều hơn, nên kèm riêng cho kết quả rõ nhất vì lỗi thường cụ thể và sửa được ngay trong buổi: lưới sai, cạnh gãy, vật liệu sai, ánh sáng phẳng. Cách một chu kỳ kèm cho nhánh này chia theo tuần nằm trong bài <a href="blog-kem-rieng-dung-hinh-san-pham.html">kèm riêng dựng hình sản phẩm</a>.</p>

<h3>Nhánh chuyển động</h3>
<p>Đồ hoạ chuyển động, dựng TVC ngắn, hiệu ứng. Kèm riêng hiệu quả ở khâu nhịp và dựng cảnh, nhưng tốn thời gian hơn vì mỗi lần sửa đều phải kết xuất lại mới thấy.</p>

<h3>Nhánh minh hoạ và nhân vật</h3>
<p>Vẽ minh hoạ, dựng nhân vật, tạo hình. Nhánh này cần nhiều giờ luyện tay nhất và phần kèm riêng khó đẩy nhanh được, vì cái thiếu thường là số giờ chứ không phải kiến thức.</p>

<p>Nếu bạn chưa chốt được nhánh, đừng thuê kèm vội. Đọc phần hướng nghề trong <a href="cam-nang.html">cẩm nang học Blender</a> và chốt hướng trước, vì chọn sai nhánh làm hỏng cả một quý chứ không chỉ một buổi học.</p>

<h2>Bảng so sánh bốn nhánh đồ hoạ khi học kèm riêng</h2>

<div class="table-wrap">
<table>
<thead><tr><th>Tiêu chí</th><th>Thiết kế 2D</th><th>Dựng hình sản phẩm 3D</th><th>Chuyển động</th><th>Minh hoạ, nhân vật</th></tr></thead>
<tbody>
<tr><td>Lỗi có sửa ngay trong buổi được không</td><td>Một phần</td><td>Gần như luôn được</td><td>Chậm, phải kết xuất lại</td><td>Khó, phụ thuộc tay nghề</td></tr>
<tr><td>Phần kèm riêng giúp nhiều nhất</td><td>Mắt nhìn bố cục</td><td>Lưới, vật liệu, ánh sáng</td><td>Nhịp và dựng cảnh</td><td>Sửa hình khối</td></tr>
<tr><td>Số giờ tự làm mỗi tuần nên có</td><td>Sáu tới tám giờ</td><td>Tám tới mười hai giờ</td><td>Mười giờ trở lên</td><td>Mười giờ trở lên</td></tr>
<tr><td>Độ đều của đơn ở thị trường Việt Nam</td><td>Đều</td><td>Đều</td><td>Theo mùa chiến dịch</td><td>Thưa hơn</td></tr>
<tr><td>Thời gian ước lượng để có món đầu nộp được</td><td>Bốn tới tám tuần</td><td>Tám tới mười hai tuần</td><td>Mười tới mười sáu tuần</td><td>Rất khó dự đoán</td></tr>
<tr><td>Kèm riêng đáng tiền nhất ở chặng</td><td>Khi đã có vài bản thiết kế</td><td>Khi đã dựng xong món đầu</td><td>Khi đã làm được một đoạn ngắn</td><td>Sau vài trăm giờ luyện</td></tr>
</tbody>
</table>
</div>

<p>Bảng này không nói nhánh nào hay hơn. Nó nói một điều: kèm riêng trả về kết quả nhanh nhất ở nhánh mà lỗi cụ thể và sửa được ngay, và chậm nhất ở nhánh mà cái thiếu là số giờ luyện tay. Hai cột giữa là lý do phần lớn người tìm tới chúng tôi đều nằm ở nhánh ba chiều.</p>

<h2>Một buổi học kèm 1 kèm 1 đồ hoạ nên diễn ra thế nào</h2>

<p>Nếu buổi kèm của bạn chỉ là nghe giảng rồi xem người dạy thao tác, bạn đang trả giá theo giờ cho thứ một video miễn phí làm được. Một buổi tử tế có bốn phần.</p>

<figure>
  <img src="assets/volvo-s90-render-blender.jpg" alt="Ảnh kết xuất xe Volvo S90 màu bạc trong không gian tối, đèn pha xanh sáng và một mảng đèn ấm hắt từ bên phải" loading="lazy" width="1600" height="900">
  <figcaption><strong>Một bài chữa ánh sáng điển hình trong dự án Volvo S90 của LXAM Studio.</strong> Dạng hình này là ví dụ rõ cho việc kèm riêng làm được gì: cùng một file, chỉ đổi hướng nguồn sáng chính và độ lớn tấm hắt là hình chuyển hẳn chất, và đó là thứ rất khó tự nhận ra khi ngồi một mình.</figcaption>
</figure>

<p>Mười lăm phút đầu là soát bài cũ: mở file bạn làm giữa hai buổi, nói rõ chỗ nào đạt, chỗ nào chưa. Phần giữa là sửa trực tiếp trong file của bạn, không phải trong file mẫu của người dạy. Phần ba là một mẩu kỹ thuật mới, chỉ dạy khi món đang làm cần tới nó. Phần cuối là giao bài có hạn nộp cụ thể.</p>

<p>Thiếu phần cuối là lỗi hay gặp nhất. Không có bài giao và hạn nộp thì tuần sau bạn quay lại với đúng file cũ, và cả hai bên cùng mất buổi. Cách người dạy kiểm soát phần này là thứ nên hỏi ngay từ buổi tư vấn, cùng với các câu trong bài <a href="blog-gia-su-blender.html">gia sư Blender</a>.</p>

<h2>Danh sách kiểm tra trước khi chọn người kèm</h2>

<p>Chạy qua danh sách này với bất kỳ ai nhận kèm, kể cả với chúng tôi. Người làm nghề trả lời được hết, kể cả câu bất lợi cho họ.</p>

<ul>
<li>Người dạy cho xem một file gốc của chính họ chứ không chỉ ảnh đã kết xuất?</li>
<li>Buổi kèm có mở file của tôi và sửa trực tiếp, hay chỉ giảng rồi tôi tự về làm?</li>
<li>Giữa hai buổi tôi nộp gì, và bao lâu thì nhận được phản hồi?</li>
<li>Người dạy có làm việc thật trong nhánh tôi chọn, hay chỉ dạy nhánh đó?</li>
<li>Nếu sau bốn buổi tôi thấy không hợp thì dừng được không, cơ chế thế nào?</li>
<li>Sau khi hết buổi, tôi còn được hỏi lại trong bao lâu?</li>
</ul>

<p>Câu thứ tư quan trọng hơn vẻ ngoài của nó. Trong đồ hoạ, người đang nhận việc thật biết thị trường trả tiền cho cái gì, còn người chỉ dạy thì dễ truyền lại tiêu chuẩn của một cuộc thi hoặc của một bài tập trường lớp. Dạng việc thật mà một studio nhận được liệt kê ở trang <a href="dich-vu.html">dịch vụ render 3D sản phẩm</a>, bạn có thể dùng đó làm thước đo khi hỏi.</p>

<h2>Khi nào chưa nên học kèm 1 kèm 1 đồ hoạ, nói thẳng</h2>

<p>Ba tình huống dưới đây, trả tiền bây giờ là lãng phí.</p>

<p><strong style="color:#fff;">Bạn chưa làm xong món nào.</strong> Giai đoạn làm quen giao diện không cần người kèm. Hãy tự đi một tháng theo một lộ trình có thứ tự, ví dụ bảy bước trong bài <a href="blog-lo-trinh-tu-hoc-blender.html">lộ trình tự học Blender</a>, rồi mới tính chuyện thuê kèm.</p>

<p><strong style="color:#fff;">Bạn chưa chốt nhánh.</strong> Kèm riêng là hình thức hẹp. Nếu còn phân vân giữa bốn nhánh ở trên, mỗi buổi kèm sẽ bị kéo sang một hướng khác và bạn trả tiền cho sự lan man. Ba tháng đầu nên đi thế nào thì bài <a href="blog-hoc-do-hoa-3d-tu-con-so-0.html">học đồ hoạ 3D từ con số 0</a> có mô tả thứ tự cụ thể.</p>

<p><strong style="color:#fff;">Bạn không có tám giờ mỗi tuần.</strong> Số giờ tự làm là phần kèm riêng không thay thế được. Nếu lịch hiện tại chỉ cho hai ba giờ, một lớp có nhịp và bài tập sẽ hợp hơn, và phần so sánh trong bài <a href="blog-tu-hoc-blender-hay-hoc-kem.html">tự học Blender hay học kèm 3D</a> nói rõ khi nào nên chọn hướng nào.</p>

<h2>Nếu bạn chọn nhánh ba chiều, đi tiếp đường nào</h2>

<p>Với người chọn nhánh dựng hình sản phẩm, thứ tự chúng tôi thường khuyên là nền trước, hồ sơ sau. Nền là dựng khối, vật liệu, ánh sáng và kết xuất, học theo lớp có bài tập thì rẻ và chắc hơn kèm riêng. Hồ sơ là bốn tới sáu món hoàn chỉnh, và đó mới là chặng kèm riêng phát huy nhiều nhất.</p>

<p>Chặng hồ sơ được mô tả theo tuần trong bài <a href="blog-kem-1-1-lam-portfolio-3d.html">kèm 1 kèm 1 làm portfolio 3D</a>, còn nội dung phần nền của một lớp hướng sản phẩm nằm trong bài <a href="blog-khoa-hoc-dung-hinh-san-pham.html">khoá học dựng hình sản phẩm</a>. Đi đúng thứ tự này thường rẻ hơn đáng kể so với thuê kèm ngay từ buổi đầu.</p>

<h2>Học kèm 1 kèm 1 đồ hoạ chỉ rút ngắn đoạn đi lạc</h2>

<p>Nói lại một lần nữa cho rõ. Kèm riêng rút ngắn đoạn bạn đi lạc, chỉ trong mười phút ra chỗ bạn có thể mò ba tuần. Nhưng toàn bộ số giờ dựng, sửa và kết xuất vẫn là của bạn, và không có hình thức học nào mua được phần đó.</p>

<p>Nếu ai hứa với bạn một bộ kỹ năng đồ hoạ dùng được mà không cần bạn bỏ ra hàng trăm giờ, đó là lời nên bị hỏi lại rất kỹ. Mốc thời gian thực tế cho từng chặng nằm trong bài <a href="blog-hoc-blender-3d-bao-lau.html">học Blender 3D bao lâu</a>.</p>

<h2>Hỏi đáp</h2>

<p class="faq-q">Học kèm 1 kèm 1 đồ hoạ khác học lớp nhóm ở điểm nào?</p>
<p>Lớp nhóm chạy theo giáo trình cố định, bài tập giống nhau cho cả lớp, và bạn phải chờ lượt để được chữa bài. Kèm riêng chạy theo file của bạn: người dạy mở đúng file bạn đang kẹt, sửa ngay trong buổi và giao bài tiếp theo dựa trên lỗi vừa thấy. Đổi lại, kèm riêng hẹp về kiến thức nền và đắt hơn theo giờ.</p>

<p class="faq-q">Nên chọn nhánh đồ hoạ nào nếu muốn kèm riêng để sớm nhận việc?</p>
<p>Theo những nhóm chúng tôi đã kèm, nhánh dựng hình sản phẩm 3D và nhánh thiết kế bao bì thường có đơn đều hơn ở thị trường Việt Nam, nên người cần thu nhập sớm hay chọn hai nhánh này. Nhánh minh hoạ và nhánh nhân vật thú vị hơn nhưng đường ra việc dài hơn và cạnh tranh rộng hơn.</p>

<p class="faq-q">Chưa biết gì về đồ hoạ có nên học kèm 1 kèm 1 luôn không?</p>
<p>Không nên. Giai đoạn làm quen công cụ, học phím tắt và dựng vài món đầu tiên có đủ tài liệu miễn phí, trả tiền theo giờ cho phần đó là lãng phí. Mốc hợp lý để bắt đầu kèm riêng là khi bạn đã tự làm xong ít nhất một món và tự thấy nó chưa đạt nhưng không chỉ ra được vì sao.</p>

<p class="faq-q">Học kèm 1 kèm 1 đồ hoạ cần mỗi tuần bao nhiêu giờ tự làm?</p>
<p>Ước lượng từ các nhóm chúng tôi kèm là khoảng tám tới mười hai giờ tự làm cho mỗi buổi kèm một tuần. Dưới bốn giờ thì buổi kèm sau thường biến thành buổi nhắc lại buổi trước, và tiền đó nên để dành tới lúc lịch của bạn rộng hơn.</p>

<p class="faq-q">Học kèm online có kém hơn kèm trực tiếp không?</p>
<p>Với đồ hoạ thì gần như không, vì phần lớn thời gian là hai người cùng nhìn một màn hình. Điều kiện cần chỉ là gọi video ổn định và quyền điều khiển màn hình khi người dạy cần sửa trực tiếp trong file. Phần nặng là kết xuất vẫn chạy trên máy bạn chứ không qua đường truyền.</p>

<hr class="hr">

<p>Nếu bạn chưa chắc mình nên vào nhánh nào, gửi cho chúng tôi hai ba món bạn đã làm và một câu nói rõ bạn muốn nhận loại việc gì. Chúng tôi sẽ nói thẳng bạn hợp nhánh nào và đang thiếu gì, kể cả khi câu trả lời là bạn chưa cần thuê kèm. Chọn xong nhánh thì phần chọn người kèm nằm ở bài <a href="blog-hoc-kem-3d-blender.html">học kèm 3D Blender</a>. Muốn xem cách một chương trình chia bài và chữa bài theo tuần, hai hệ ở trang <a href="khoa-hoc.html">khoá học 3D Blender</a> ghi rõ đầu ra từng tuần.</p>
""",
    },
    {
        "slug": "kem-rieng-dung-hinh-san-pham",
        "title": "Kèm riêng dựng hình sản phẩm: học gì, bao lâu",
        "desc": "Kèm riêng dựng hình sản phẩm dạy gì, một chu kỳ kèm chia theo tuần ra sao, bao lâu thì ra ảnh dùng được và ba lúc chưa nên trả tiền. Có bảng so sánh.",
        "tag": "Định hướng",
        "date": "2026-10-26",
        "date_vn": "26/10/2026",
        "read": "11 phút đọc",
        "thumb": "assets/blog-thumb-kem-rieng-dung-hinh-san-pham.webp",
        "faq": [
            ('Kèm riêng dựng hình sản phẩm khác lớp nhóm ở điểm nào?',
             'Lớp nhóm dạy theo giáo trình chung, ai cũng dựng cùng một mẫu tập. Kèm riêng lấy chính sản phẩm bạn cần dựng làm bài học, nên mỗi buổi đều mở file của bạn và sửa trực tiếp trên đó. Đổi lại, kèm riêng hẹp hơn về kiến thức: người kèm chỉ dạy phần mà món đang dựng cần tới.'),
            ('Kèm riêng dựng hình sản phẩm mất bao lâu thì ra ảnh dùng được?',
             'Ước lượng từ các nhóm chúng tôi đã kèm là khoảng sáu tới mười tuần cho hai tới ba món hoàn chỉnh, với nhịp tám tới mười hai giờ tự làm mỗi tuần. Người đã quen giao diện Blender thường rơi vào đầu khoảng, người vừa học xong phần cơ bản thì rơi vào cuối khoảng.'),
            ('Chưa biết Blender có nên thuê kèm riêng luôn không?',
             'Không nên. Phần làm quen giao diện, phím tắt và dựng khối cơ bản không cần người kèm, tài liệu miễn phí đủ dùng. Mốc hợp lý để bắt đầu kèm là khi bạn đã tự dựng xong ít nhất một sản phẩm đơn giản và tự thấy nó chưa giống ảnh thật nhưng không chỉ ra được vì sao.'),
            ('Kèm riêng dựng hình sản phẩm có cần máy mạnh không?',
             'Cần ít hơn nhiều người tưởng. Phần dựng khối, vật liệu và bố cục chạy được trên máy tầm trung. Chỉ khâu kết xuất cuối là chịu ảnh hưởng của card đồ hoạ, và khâu đó có thể để chạy qua đêm. Máy yếu làm bạn chậm hơn chứ không làm bạn học sai.'),
            ('Học kèm online có kém hơn kèm trực tiếp không?',
             'Với dựng hình sản phẩm thì gần như không, vì phần lớn buổi kèm là hai người cùng nhìn một màn hình và sửa trong cùng một file. Điều kiện cần là gọi video ổn định và quyền điều khiển màn hình khi người dạy cần chỉnh trực tiếp. Phần nặng là kết xuất vẫn chạy trên máy bạn.'),
        ],
        "body": """
<p class="lead">Kèm riêng dựng hình sản phẩm là hình thức học kèm một thầy một học viên, lấy đích đến là một ảnh sản phẩm dùng được chứ không phải lấy đích đến là học hết một giáo trình. Mỗi buổi mở đúng file bạn đang dựng, sửa chỗ sai ngay trong file đó, rồi giao việc cho tuần sau. Nó đáng tiền khi bạn đã dựng được vài thứ nhưng ảnh ra vẫn nhìn ra là hình 3D.</p>

<p>Bài này nói rõ một chương trình kèm riêng dạy những gì, chu kỳ kèm chia theo tuần trông thế nào, cách kiểm tra người nhận kèm trước khi trả tiền, và ba tình huống chúng tôi khuyên bạn chưa nên thuê ai cả. Chúng tôi không nêu mức giá cụ thể, vì giá thay đổi theo thời điểm và theo việc buổi học có chữa file thật hay chỉ xem bài giảng.</p>

<h2>Kèm riêng dựng hình sản phẩm là gì</h2>

<p>Điểm khác biệt không nằm ở số người trong lớp. Nó nằm ở thứ được coi là đầu ra của buổi học. Cách phân biệt hình thức này với bốn hình thức <a href="blog-hoc-kem-3d.html">học kèm 3D</a> còn lại nằm trong bảng so sánh ở bài tổng hợp.</p>

<h3>Lớp nhóm lấy giáo trình làm đầu ra</h3>
<p>Một lớp dựng hình sản phẩm bình thường kết thúc khi đi hết các chương: khối, vật liệu, ánh sáng, kết xuất. Mẫu tập là mẫu chung, ai cũng dựng cùng một chai nước hoặc cùng một hộp bao bì. Bạn ra khỏi lớp với nhiều kỹ năng rời và thường chưa có ảnh nào của riêng mình đủ sạch để đưa cho khách.</p>

<h3>Kèm riêng lấy món bạn đang dựng làm đầu ra</h3>
<p>Buổi đầu thường không dạy gì. Buổi đầu là ngồi chọn món và chốt góc ảnh. Từ buổi hai trở đi, mỗi buổi đều đẩy món đó tiến một bước: hôm nay sửa tỉ lệ, tuần sau sửa bề mặt kim loại, tuần sau nữa sửa hướng đèn. Kỹ thuật được dạy khi món cần tới, không dạy trước.</p>

<p>Đây cũng là nhược điểm thật của hình thức này, cần nói ngay: bạn học hẹp. Nếu muốn nền tảng rộng và có nhịp lớp, một chương trình có bài tập theo tuần phục vụ bạn tốt hơn, và hai hệ ở trang <a href="khoa-hoc.html">khoá học 3D Blender</a> ghi rõ đầu ra từng tuần để bạn tự so.</p>

<figure>
  <img src="assets/vplas-cong-sac-chi-tiet.webp" alt="Ảnh chi tiết cổng sạc của một thiết bị dựng 3D bằng Blender, bề mặt nhựa nhám và viền kim loại" loading="lazy" width="1800" height="1012">
  <figcaption><strong>Chi tiết quyết định ảnh sản phẩm.</strong> Người mới thường nghĩ phần khó là dựng hình. Thực tế phần khó là độ nhám của bề mặt, bán kính các góc bo và hướng đèn làm lộ chất liệu, và đó đúng là những thứ dễ chỉ nhất khi ngồi cạnh nhau.</figcaption>
</figure>

<h2>Một chương trình kèm riêng dựng hình sản phẩm dạy gì</h2>

<p>Nội dung thay đổi theo món bạn chọn, nhưng bốn khối dưới đây gần như luôn có. Thứ tự này cũng là thứ tự nên đi, vì sai ở khối trước thì khối sau càng làm càng phải quay lại.</p>

<h3>Khối thô và tỉ lệ</h3>
<p>Dựng lại sản phẩm bằng hình khối đơn giản, đúng kích thước thật, trước khi làm bất cứ chi tiết nào. Khâu này bị bỏ qua nhiều nhất và lại là khâu quyết định nhiều nhất. Một món sai tỉ lệ thì vật liệu và ánh sáng đẹp cỡ nào cũng không cứu được.</p>

<h3>Bề mặt và vật liệu</h3>
<p>Phần lớn thời gian ở đây là chỉnh độ nhám, chứ không phải chọn màu. Nhựa nhám, nhựa bóng, kim loại xước và kính đều có cách phản chiếu riêng, và người xem nhận ra ngay khi sai, kể cả khi họ không gọi tên được lỗi.</p>

<h3>Ánh sáng và bố cục</h3>
<p>Một nguồn sáng chính đủ lớn, một nguồn phụ để tách sản phẩm khỏi nền, và các mảng phản chiếu để vẽ đường viền trên thân sản phẩm. Đây là khối mà một buổi kèm tiết kiệm cho bạn nhiều thời gian nhất, vì người kèm chỉ cần kéo đèn vài lần là bạn thấy khác biệt.</p>

<h3>Kết xuất và hậu kỳ</h3>
<p>Chọn độ nhiễu dừng lại ở đâu, khử nhiễu thế nào, rồi chỉnh tương phản và màu ở bước cuối. Đây là khối ngắn nhất nhưng hay bị làm quá tay, dẫn tới ảnh nhìn gắt và mất chi tiết ở vùng sáng.</p>

<p>Bốn khối này cũng là xương sống của một lớp theo giáo trình, bạn có thể đối chiếu với nội dung trong bài <a href="blog-khoa-hoc-dung-hinh-san-pham.html">khoá học dựng hình sản phẩm</a> để thấy phần nào trùng và phần nào chỉ kèm riêng mới làm được.</p>

<p>Ở khối dựng hình, câu hỏi hay được mang tới buổi kèm nhất là có nên cài thêm công cụ cho nhanh hay không. Bài <a href="blog-add-on-hard-surface-blender.html">add-on hard-surface Blender</a> trả lời theo từng giai đoạn, kèm mốc nên dựng tay tới đâu rồi mới cài.</p>

<h2>Một chu kỳ kèm riêng chia theo tuần</h2>

<p>Mốc dưới đây là ước lượng từ các nhóm chúng tôi đã kèm, với nhịp một buổi mỗi tuần và tám tới mười hai giờ tự làm giữa hai buổi. Số giờ tự làm là biến quyết định, không phải số buổi.</p>

<h3>Tuần một tới tuần ba: một món đơn giản, làm cho xong</h3>
<p>Chọn một sản phẩm có hình khối rõ ràng, ít chi tiết nhỏ. Mục tiêu của ba tuần này không phải ảnh đẹp, mà là đi hết một lượt từ khối thô tới ảnh cuối. Nhiều người học hai năm vẫn chưa làm xong một lượt trọn vẹn nào.</p>

<h3>Tuần bốn tới tuần bảy: một món có chất liệu khó</h3>
<p>Thêm kính, kim loại xước hoặc nhãn in. Đây là chặng mà kỹ thuật thực sự được dạy, vì món đã đủ phức tạp để cần tới. Cũng là chặng dễ bỏ giữa đường nhất, nên hạn nộp giữa hai buổi cần rõ ràng.</p>

<h3>Tuần tám tới tuần mười: một món theo yêu cầu</h3>
<p>Món cuối nên do người kèm đưa ảnh tham chiếu, không do bạn chọn. Đó là bài kiểm tra gần nhất với việc thật, vì khách cũng đưa ảnh tham chiếu rồi yêu cầu bạn làm ra đúng cái đó.</p>

<blockquote><p>Sửa tỉ lệ ở giai đoạn khối thô mất của bạn mười phút. Sửa tỉ lệ sau khi đã làm vật liệu và ánh sáng mất của bạn cả buổi.</p></blockquote>

<h2>Bảng so sánh ba cách học dựng hình sản phẩm</h2>

<div class="table-wrap">
<table>
<thead><tr><th>Tiêu chí</th><th>Tự học theo video</th><th>Lớp nhóm có bài tập</th><th>Kèm riêng dựng hình sản phẩm</th></tr></thead>
<tbody>
<tr><td>Món được dựng là của ai</td><td>Thường trùng bài của video</td><td>Trùng mẫu tập của lớp</td><td>Do bạn chọn</td></tr>
<tr><td>Số lần được chữa file</td><td>Gần như không</td><td>Có, phải chờ lượt</td><td>Nhiều nhất</td></tr>
<tr><td>Độ rộng kiến thức</td><td>Rời rạc</td><td>Rộng nhất</td><td>Hẹp, chỉ dạy cái món cần</td></tr>
<tr><td>Thời gian ra hai tới ba món</td><td>Rất khó dự đoán</td><td>Thường dài hơn một khoá</td><td>Ước lượng sáu tới mười tuần</td></tr>
<tr><td>Chi phí theo buổi</td><td>Gần bằng không</td><td>Trung bình</td><td>Cao nhất</td></tr>
<tr><td>Nguy cơ bỏ giữa chừng</td><td>Cao nhất</td><td>Trung bình</td><td>Thấp, vì có hạn nộp riêng</td></tr>
<tr><td>Hợp nhất khi</td><td>Bạn mới làm quen phần mềm</td><td>Bạn cần nền tảng và nhịp học</td><td>Bạn đã kẹt lâu hoặc có hạn nộp</td></tr>
</tbody>
</table>
</div>

<p>Bảng này không chọn hộ bạn. Nó chỉ nói một điều: kèm riêng mua thời gian, lớp nhóm mua nền tảng. Nếu bạn còn phân vân giữa hai hướng, phần so sánh trong bài <a href="blog-tu-hoc-blender-hay-hoc-kem.html">tự học Blender hay học kèm</a> đi sâu hơn vào chi phí cơ hội của từng cách.</p>

<h2>Danh sách kiểm tra trước khi chọn người kèm</h2>

<p>Chạy qua danh sách này với bất kỳ ai nhận kèm riêng, kể cả với chúng tôi. Người làm nghề trả lời được hết, kể cả câu bất lợi cho họ.</p>

<ul>
<li>Buổi đầu có chốt món và góc ảnh không, hay bắt đầu dạy kỹ thuật ngay?</li>
<li>Người kèm cho xem một file gốc của chính họ chứ không chỉ ảnh đã kết xuất?</li>
<li>Giữa hai buổi tôi nộp gì, và nhận phản hồi trong bao lâu?</li>
<li>Buổi kèm có sửa trực tiếp trong file của tôi, hay chỉ nhận xét bằng lời?</li>
<li>Khâu kết xuất cuối và chỉnh màu có nằm trong phạm vi kèm không?</li>
<li>Nếu tới buổi cuối mà món vẫn chưa xong thì xử lý thế nào?</li>
</ul>

<p>Câu cuối hay bị trả lời vòng vo nhất. Một chương trình tử tế nói trước rằng kết quả phụ thuộc vào số giờ bạn tự làm, và nói luôn cơ chế khi bạn trượt tiến độ. Nếu bạn muốn xem dạng ảnh mà việc thật đòi hỏi, các món trên trang <a href="dich-vu.html">dịch vụ render 3D sản phẩm</a> là mức mà khách trả tiền để nhận. Phía đi thuê đánh giá người làm theo tiêu chí nào thì bài <a href="blog-studio-3d-chon-the-nao.html">studio 3D là gì và chọn thế nào</a> liệt kê đủ, và các dạng ảnh khách thường đặt thì ở bài <a href="blog-dich-vu-render-3d-san-pham.html">dịch vụ render 3D sản phẩm</a>.</p>

<h2>Khi nào chưa nên thuê kèm riêng, nói thẳng</h2>

<p>Ba tình huống dưới đây, trả tiền bây giờ là lãng phí.</p>

<p><strong style="color:#fff;">Bạn chưa dựng xong món nào.</strong> Giai đoạn làm quen giao diện không cần người kèm. Hãy tự đi một tháng theo một thứ tự có sẵn, ví dụ bảy bước trong bài <a href="blog-lo-trinh-tu-hoc-blender.html">lộ trình tự học Blender</a>, rồi mới tính chuyện thuê.</p>

<p><strong style="color:#fff;">Bạn không có tám giờ mỗi tuần để tự làm.</strong> Kèm riêng không thay được số giờ ngồi vào bàn. Nếu lịch của bạn chỉ cho hai ba giờ một tuần, buổi kèm sau sẽ thành buổi nhắc lại buổi trước.</p>

<p><strong style="color:#fff;">Bạn cần một bộ hồ sơ, không phải một món.</strong> Nếu đích đến là bốn tới sáu món để đi xin việc, hình thức phù hợp hơn là kèm theo hồ sơ, mô tả trong bài <a href="blog-kem-1-1-lam-portfolio-3d.html">kèm 1 kèm 1 làm portfolio 3D</a>. Kèm riêng theo món mạnh ở chiều sâu một món, không mạnh ở việc dàn đều cả bộ.</p>

<figure>
  <img src="assets/khoa-cua-thong-minh-than-khoa-mat-trong.webp" alt="Mặt trong thân khoá cửa thông minh dựng 3D, thấy rõ gân nhựa và chi tiết lắp ghép" loading="lazy" width="1800" height="1800">
  <figcaption><strong>Món có chi tiết lắp ghép là bài tập tốt ở chặng giữa.</strong> Nó buộc bạn giữ tỉ lệ đúng trong khi thêm chi tiết, đó là kỹ năng khó luyện một mình vì sai số nhỏ chỉ lộ ra khi đã kết xuất.</figcaption>
</figure>

<h2>Kèm riêng dựng hình sản phẩm không thay được số giờ của bạn</h2>

<p>Điều này cần nói thẳng ở cuối. Người kèm rút ngắn thời gian bạn đi sai đường, chỉ ra trong mười phút chỗ bạn có thể mò ba tuần. Nhưng toàn bộ số giờ dựng, sửa và kết xuất vẫn là của bạn. Mốc thời gian thực tế cho từng chặng nằm trong bài <a href="blog-hoc-blender-3d-bao-lau.html">học Blender 3D bao lâu</a>, và các hình thức kèm khác được so trong bài <a href="blog-hoc-blender-kem-1-1.html">học kèm 1 kèm 1 Blender</a>.</p>

<p>Nếu có ai hứa với bạn ảnh sản phẩm dùng được mà không cần bạn bỏ ra hàng trăm giờ, đó là lời nên bị hỏi lại rất kỹ. Ảnh tốt là bằng chứng về số giờ, nên nó không mua tách khỏi số giờ đó được.</p>

<h2>Câu hỏi thường gặp về kèm riêng dựng hình sản phẩm</h2>

<p class="faq-q">Kèm riêng dựng hình sản phẩm khác lớp nhóm ở điểm nào?</p>
<p>Lớp nhóm dạy theo giáo trình chung, ai cũng dựng cùng một mẫu tập. Kèm riêng lấy chính sản phẩm bạn cần dựng làm bài học, nên mỗi buổi đều mở file của bạn và sửa trực tiếp trên đó. Đổi lại, kèm riêng hẹp hơn về kiến thức.</p>

<p class="faq-q">Kèm riêng dựng hình sản phẩm mất bao lâu thì ra ảnh dùng được?</p>
<p>Ước lượng từ các nhóm chúng tôi đã kèm là khoảng sáu tới mười tuần cho hai tới ba món hoàn chỉnh, với nhịp tám tới mười hai giờ tự làm mỗi tuần. Người đã quen giao diện rơi vào đầu khoảng, người vừa học xong phần cơ bản rơi vào cuối khoảng.</p>

<p class="faq-q">Chưa biết Blender có nên thuê kèm riêng luôn không?</p>
<p>Không nên. Phần làm quen giao diện và dựng khối cơ bản không cần người kèm. Mốc hợp lý để bắt đầu là khi bạn đã tự dựng xong một sản phẩm đơn giản và tự thấy nó chưa giống ảnh thật nhưng không chỉ ra được vì sao. Nếu cần người chữa bài theo giờ thay vì theo khoá, hình thức <a href="blog-gia-su-blender.html">gia sư Blender</a> linh hoạt hơn.</p>

<p class="faq-q">Kèm riêng dựng hình sản phẩm có cần máy mạnh không?</p>
<p>Cần ít hơn nhiều người tưởng. Dựng khối, vật liệu và bố cục chạy được trên máy tầm trung. Chỉ khâu kết xuất cuối chịu ảnh hưởng của card đồ hoạ, và khâu đó có thể để chạy qua đêm. Máy yếu làm bạn chậm hơn chứ không làm bạn học sai.</p>

<p class="faq-q">Học kèm online có kém hơn kèm trực tiếp không?</p>
<p>Với dựng hình sản phẩm thì gần như không, vì phần lớn buổi kèm là hai người cùng nhìn một màn hình và sửa trong cùng một file. Điều kiện cần là gọi video ổn định và quyền điều khiển màn hình khi người dạy cần chỉnh trực tiếp. Phần nặng là kết xuất vẫn chạy trên máy bạn.</p>

<hr class="hr">

<p>Nếu bạn chưa chắc mình nên thuê kèm riêng hay vào lớp nhóm, gửi cho chúng tôi một hai món bạn đã dựng và một câu mô tả chỗ bạn thấy bí. Chúng tôi sẽ nói thẳng bạn đang thiếu gì, kể cả khi câu trả lời là chưa cần trả tiền cho ai cả. Muốn tự đọc trước thì phần chọn hướng và chọn món trong <a href="cam-nang.html">cẩm nang học Blender</a> là chỗ nên bắt đầu.</p>
""",
    },
    {
        "slug": "studio-3d-chon-the-nao",
        "title": "Studio 3D là gì và cách chọn cho đúng việc",
        "desc": "Studio 3D nhận những việc gì, khác freelancer và agency ở đâu, cách đọc portfolio và sáu câu cần hỏi trước khi chốt hợp đồng. Có bảng so sánh ba cách làm.",
        "tag": "Dịch vụ",
        "date": "2026-10-28",
        "date_vn": "28/10/2026",
        "read": "12 phút đọc",
        "thumb": "assets/blog-thumb-studio-3d-chon-the-nao.webp",
        "faq": [
            ('Studio 3D là gì, nói ngắn gọn?',
             'Studio 3D là đơn vị làm ra hình ảnh và video bằng phần mềm ba chiều thay cho việc chụp hoặc quay thật. Đầu ra thường là ảnh sản phẩm độ phân giải cao, phim quảng cáo ngắn, phối cảnh sự kiện và triển lãm, hoặc key visual cho một chiến dịch. Đầu vào là bản vẽ kỹ thuật, mẫu thật, ảnh tham chiếu và một brief nói rõ hình sẽ dùng ở đâu.'),
            ('Thuê studio 3D hay chụp ảnh thật thì hợp hơn?',
             'Chụp thật hợp hơn khi sản phẩm đã có mẫu hoàn thiện, bối cảnh đơn giản và bạn chỉ cần một vài ảnh. Studio 3D hợp hơn khi món chưa sản xuất xong, khi cần nhiều phiên bản màu hoặc nhiều tỉ lệ khung cho từng kênh, khi bối cảnh dựng thật quá tốn, hoặc khi hình phải sửa nhiều vòng mà không thể dựng lại set.'),
            ('Một studio 3D tại Việt Nam cần bao lâu cho một bộ ảnh sản phẩm?',
             'Ước lượng từ các dự án chúng tôi đã làm là khoảng một tới hai tuần cho một bộ ba tới năm ảnh của món có hình khối rõ ràng, tính từ lúc nhận đủ bản vẽ và mẫu. Món nhiều chi tiết nhỏ, nhiều chất liệu trong suốt hoặc cần hoạt hoá thì dài hơn, và phần khó dự đoán nhất luôn là số vòng duyệt nội bộ bên phía khách.'),
            ('Chi phí thuê studio 3D phụ thuộc vào những gì?',
             'Bốn yếu tố đẩy giá lên rõ nhất là số shot cuối cùng, độ phức tạp của bề mặt, việc hình tĩnh hay hình động, và số vòng sửa được bao gồm trong báo giá. Chúng tôi không nêu số ở đây vì giá đổi theo từng dự án, nhưng một báo giá tử tế luôn tách riêng bốn mục này để bạn biết mình đang trả cho cái gì.'),
            ('Bản quyền file gốc thuộc về ai?',
             'Điều này phải ghi trong hợp đồng chứ không mặc định. Thực tế phổ biến là khách nhận quyền sử dụng hình ảnh đầu ra, còn file gốc và thư viện vật liệu thuộc về studio, trừ khi hai bên thoả thuận mua riêng. Nếu bạn dự định sửa hình trong tương lai bằng một đơn vị khác, hãy đặt câu hỏi này ngay từ vòng báo giá.'),
        ],
        "body": """
<p class="lead">Studio 3D là đơn vị làm ra hình ảnh và video bằng phần mềm ba chiều thay cho việc chụp và quay thật: ảnh sản phẩm, phim quảng cáo ngắn, phối cảnh sự kiện và key visual cho chiến dịch. Bạn thuê một studio 3D khi món cần chụp chưa tồn tại, khi bối cảnh dựng thật quá tốn, hoặc khi hình phải sửa nhiều vòng mà không thể dựng lại set mỗi lần. Nếu sản phẩm đã có mẫu hoàn thiện và bạn chỉ cần vài ảnh nền trắng, chụp thật thường nhanh hơn và rẻ hơn.</p>

<p>Bài này nói rõ một studio 3D nhận những nhóm việc gì, khác freelancer và agency ở đâu, cách đọc portfolio để biết họ tự làm hay làm hộ, sáu câu nên hỏi trước khi chốt, và những lúc bạn chưa cần thuê ai cả. Chúng tôi không nêu mức giá cụ thể vì giá đổi theo số shot và độ phức tạp bề mặt, nhưng sẽ nói thẳng những yếu tố làm giá tăng.</p>

<h2>Studio 3D là gì và nhận những việc gì</h2>

<p>Tên gọi nghe rộng, nhưng phần lớn công việc thực tế rơi vào bốn nhóm. Biết món của bạn thuộc nhóm nào giúp bạn hỏi đúng câu ngay từ email đầu tiên.</p>

<h3>Render sản phẩm tĩnh</h3>
<p>Ảnh một món hàng ở độ phân giải cao, dùng cho trang bán, bao bì, hồ sơ sản phẩm hoặc quảng cáo in. Đây là nhóm việc có tiêu chuẩn rõ nhất: hoặc bề mặt nhìn ra đúng chất liệu, hoặc không. Người xem nhận ra ngay khi nhựa trông như cao su, kể cả khi họ không gọi tên được lỗi.</p>

<h3>Phim quảng cáo và hình động</h3>
<p>Một shot hoặc một chuỗi shot có chuyển động camera, thường kèm hoạt hoá cơ cấu hoặc hiệu ứng vật liệu. Khối lượng công việc nhảy bậc so với ảnh tĩnh, vì mỗi giây là hai mươi tư tới ba mươi khung và mỗi lần sửa bố cục phải kết xuất lại cả đoạn. Các bước duyệt của một shot được mô tả cụ thể trong bài <a href="blog-quy-trinh-mot-shot-tvc.html">quy trình dựng TVC 3D</a>.</p>

<h3>Phối cảnh sự kiện và triển lãm</h3>
<p>Dựng trước không gian để duyệt với khách hàng hoặc với ban tổ chức: vị trí gian hàng, hướng đi của khách, chiều cao màn hình, ánh sáng buổi tối. Giá trị lớn nhất của nhóm này không phải ảnh đẹp mà là phát hiện sai sót trước khi thi công. Một dạng kết quả cụ thể nằm ở trang <a href="du-an-event.html">dự án phối cảnh sự kiện 3D</a>, còn cách đặt và nghiệm thu nhóm việc này thì bài <a href="blog-phoi-canh-su-kien-3d.html">phối cảnh sự kiện 3D cần gì</a> nói chi tiết hơn.</p>

<h3>Key visual cho chiến dịch</h3>
<p>Một hình chủ đạo dùng lại trên nhiều kênh, kéo theo nhiều tỉ lệ khung và nhiều phiên bản chữ. Đây là lúc 3D có lợi thế rõ rệt so với chụp: đổi tỉ lệ khung, đổi màu nền hoặc đổi góc nhẹ đều làm được từ cùng một bối cảnh đã dựng.</p>

<h2>Studio 3D khác freelancer và agency ở chỗ nào</h2>

<p>Khác biệt không nằm ở chất lượng hình, vì cả ba đều có người giỏi và người dở. Nó nằm ở ai chịu trách nhiệm khi hình chưa đạt và ai lo phần việc không ai muốn làm.</p>

<p>Một freelancer bán giờ làm của chính họ, nên bạn trả ít hơn và đổi lại bạn phải tự làm vai trò điều phối: gom bản vẽ, chốt tham chiếu, nhắc tiến độ. Một agency đầy đủ bán giải pháp trọn gói, lo cả ý tưởng và truyền thông, nên giá cao hơn và vòng phản hồi dài hơn. Một studio 3D nằm giữa: nhận trách nhiệm toàn bộ phần hình, có quy trình duyệt theo chặng, nhưng không nhận phần chiến lược truyền thông.</p>

<div class="table-wrap">
<table>
<thead><tr><th>Tiêu chí</th><th>Freelancer</th><th>Studio 3D</th><th>Agency trọn gói</th></tr></thead>
<tbody>
<tr><td>Ai chịu trách nhiệm phần hình</td><td>Một người</td><td>Studio, có người phụ trách dự án</td><td>Studio thầu lại, agency đối soát</td></tr>
<tr><td>Phạm vi thường nhận</td><td>Một tới vài shot</td><td>Cả bộ hình của một món hoặc một sự kiện</td><td>Từ ý tưởng tới triển khai kênh</td></tr>
<tr><td>Quy trình duyệt theo chặng</td><td>Thường không có</td><td>Có, chia theo khối thô, vật liệu, kết xuất</td><td>Có, thêm vòng duyệt nội bộ</td></tr>
<tr><td>Rủi ro khi người làm biến mất</td><td>Cao nhất</td><td>Thấp, file nằm ở studio</td><td>Thấp</td></tr>
<tr><td>Thời gian phản hồi sửa</td><td>Phụ thuộc lịch một người</td><td>Trong ngày tới vài ngày</td><td>Dài nhất, qua nhiều lớp</td></tr>
<tr><td>Chi phí tương đối</td><td>Thấp nhất</td><td>Trung bình</td><td>Cao nhất</td></tr>
<tr><td>Hợp nhất khi</td><td>Bạn đã biết rõ mình muốn gì</td><td>Bạn cần cả bộ hình và một người chịu trách nhiệm</td><td>Bạn cần cả ý tưởng và kênh phân phối</td></tr>
</tbody>
</table>
</div>

<p>Bảng này không chọn hộ bạn. Nó chỉ nói một điều: freelancer bán giờ, studio bán trách nhiệm trên phần hình, agency bán việc điều phối toàn chiến dịch. Chọn sai lớp thì bạn trả tiền cho thứ mình không dùng tới. Nếu bạn còn đang phân vân giữa thuê trong nước và thuê nước ngoài, phần so sánh theo múi giờ, ngôn ngữ và sản phẩm mẫu nằm ở bài <a href="blog-studio-3d-tai-viet-nam.html">studio 3D tại Việt Nam</a>.</p>

<figure>
  <img src="assets/aston-dbx-goc-cao-key-visual.webp" alt="Key visual góc cao của một mẫu xe dựng và render 3D bằng Blender, ánh sáng dải dài trên nắp capo" loading="lazy" width="1800" height="1013">
  <figcaption><strong>Cùng một bối cảnh đã dựng cho ra nhiều tỉ lệ khung.</strong> Đây là lợi thế thực tế của 3D so với chụp: đổi khung ngang sang khung dọc, đổi màu nền hoặc xoay góc nhẹ đều không phải dựng lại set, chỉ phải kết xuất lại.</figcaption>
</figure>

<h2>Cách đọc portfolio của một studio 3D tại Việt Nam</h2>

<p>Portfolio nào cũng chỉ trưng ảnh đẹp nhất, nên nhìn ảnh đẹp không nói lên gì nhiều. Ba cách dưới đây tốn của bạn mười phút và lọc được phần lớn rủi ro.</p>

<h3>Xem cùng một món ở nhiều góc</h3>
<p>Một món được trưng ở bốn năm góc khác nhau là bằng chứng rằng hình được dựng thật trong không gian ba chiều, không phải ghép từ ảnh có sẵn. Studio làm thật luôn có sẵn nhiều góc của cùng một dự án, vì đó là đầu ra bình thường của quy trình.</p>

<h3>Xem phối cảnh có vật tham chiếu</h3>
<p>Trong phối cảnh sự kiện, hãy tìm người, cửa, bậc thang hoặc bàn trong hình. Những thứ đó khoá tỉ lệ lại. Phối cảnh không có vật tham chiếu nào rất dễ nhìn hoành tráng trên màn hình rồi nhỏ bất ngờ khi thi công.</p>

<h3>Hỏi một file gốc, không chỉ xem ảnh cuối</h3>
<p>Câu hỏi đơn giản nhất và hiệu quả nhất: cho tôi xem ảnh chụp màn hình file gốc của một dự án. Người làm thật đưa được ngay. Cách đặt câu hỏi này giống cách chúng tôi khuyên người học kiểm tra nơi dạy, mô tả trong bài <a href="blog-khoa-hoc-dung-hinh-san-pham.html">khoá học dựng hình sản phẩm</a>.</p>

<blockquote><p>Ảnh cuối cho bạn biết studio làm được gì một lần. File gốc cho bạn biết họ làm lại được bao nhiêu lần mà không phải dựng lại từ đầu.</p></blockquote>

<h2>Danh sách kiểm tra trước khi chốt studio 3D</h2>

<p>Chạy qua danh sách này với bất kỳ đơn vị nào, kể cả với chúng tôi. Người làm nghề trả lời được hết, kể cả câu bất lợi cho họ.</p>

<ul>
<li>Báo giá có tách riêng số shot, phần hình động và số vòng sửa không?</li>
<li>Một vòng sửa được định nghĩa thế nào, và vòng thứ bao nhiêu thì tính thêm?</li>
<li>Các chặng duyệt là gì, và tôi được xem gì ở mỗi chặng?</li>
<li>Đầu vào tối thiểu các anh cần từ tôi là gì: bản vẽ, mẫu thật, mã màu?</li>
<li>Bàn giao gồm những định dạng nào, ở độ phân giải nào?</li>
<li>File gốc và quyền sử dụng hình ảnh thuộc về ai, ghi ở đâu trong hợp đồng?</li>
<li>Nếu trễ hạn do phía các anh thì xử lý thế nào?</li>
</ul>

<p>Câu về định nghĩa một vòng sửa hay bị trả lời vòng vo nhất, và nó cũng là nguồn tranh chấp phổ biến nhất. Một báo giá tử tế ghi rõ số vòng kèm trong giá và mức tính thêm từ vòng tiếp theo. Dạng đầu ra mà khách trả tiền để nhận được liệt kê ở trang <a href="dich-vu.html">dịch vụ render 3D sản phẩm</a>.</p>

<h2>Quy trình làm việc với một studio 3D, từ brief tới file cuối</h2>

<p>Quy trình tử tế chia việc thành các chặng có điểm duyệt, để sai sót bị bắt ở chặng rẻ chứ không ở chặng đắt.</p>

<h3>Brief và tham chiếu</h3>
<p>Nói rõ hình dùng ở đâu, khung nào, và ba ảnh tham chiếu mà bạn thấy đúng hướng. Một brief một trang có ba ảnh tham chiếu còn hữu dụng hơn một brief mười trang không có ảnh nào.</p>

<h3>Khối thô và duyệt bố cục</h3>
<p>Chặng này cho bạn thấy tỉ lệ, góc camera và vị trí các thành phần, chưa có vật liệu. Đây là chặng bạn nên khó tính nhất, vì sửa bố cục ở đây mất vài giờ, còn sửa sau khi đã làm vật liệu và ánh sáng mất vài ngày.</p>

<h3>Vật liệu, ánh sáng và kết xuất thử</h3>
<p>Bề mặt được gán chất liệu, đèn được đặt, và studio gửi bản kết xuất thử ở độ phân giải thấp. Phần lớn thời gian ở chặng này là chỉnh độ nhám và hướng đèn, không phải chọn màu.</p>

<h3>Kết xuất cuối, hậu kỳ và bàn giao</h3>
<p>Kết xuất ở độ phân giải thật, chỉnh tương phản và màu, rồi xuất đủ các tỉ lệ khung đã thống nhất. Hãy chốt danh sách tỉ lệ khung ngay từ brief, vì thêm một khung mới ở cuối nghe nhỏ nhưng kéo theo cả một vòng kết xuất.</p>

<figure>
  <img src="assets/axehibition-loi-vao-trien-lam.webp" alt="Phối cảnh 3D lối vào một triển lãm, có người và cửa làm vật tham chiếu tỉ lệ" loading="lazy" width="1800" height="1200">
  <figcaption><strong>Phối cảnh có người trong hình đáng tin hơn.</strong> Người, cửa và bậc thang khoá tỉ lệ lại, nên ban tổ chức duyệt được chiều cao thật của vách và màn hình trước khi đội thi công bắt tay vào làm.</figcaption>
</figure>

<h2>Chi phí và thời gian, nói theo khoảng</h2>

<p>Chúng tôi không nêu con số cụ thể ở đây vì giá đổi theo từng dự án và sẽ nhanh chóng lạc hậu. Nhưng bốn yếu tố dưới đây đẩy chi phí lên rõ nhất, và bạn kiểm soát được phần lớn chúng từ phía mình.</p>

<p><strong style="color:#fff;">Số shot cuối cùng.</strong> Không phải số ảnh bạn muốn xem, mà số ảnh bạn thật sự sẽ dùng. Cắt danh sách này xuống là cách giảm chi phí hiệu quả nhất.</p>

<p><strong style="color:#fff;">Độ phức tạp bề mặt.</strong> Kính, chất lỏng, kim loại xước và nhãn in trong suốt đều tốn thời gian hơn nhựa nhám nhiều lần.</p>

<p><strong style="color:#fff;">Tĩnh hay động.</strong> Một shot hình động tốn nhiều hơn một ảnh tĩnh ở cả khâu dựng và khâu kết xuất, nên hãy quyết sớm chứ đừng thêm vào giữa dự án.</p>

<p><strong style="color:#fff;">Số vòng sửa.</strong> Yếu tố này phụ thuộc vào phía bạn nhiều nhất. Gom phản hồi của mọi người liên quan thành một lần, thay vì gửi nhỏ giọt, là cách rút ngắn dự án mà không tốn thêm đồng nào.</p>

<p>Nếu bạn đang chuẩn bị đi hỏi giá ở vài nơi, bài <a href="blog-bao-gia-dung-3d-san-pham.html">báo giá dựng 3D sản phẩm cần gửi gì</a> nói rõ cách đặt hai báo giá lên cùng một danh sách hạng mục để so được với nhau.</p>

<p>Về thời gian, ước lượng từ các dự án chúng tôi đã làm là khoảng một tới hai tuần cho một bộ ba tới năm ảnh của món có hình khối rõ ràng, tính từ lúc nhận đủ bản vẽ và mẫu. Đây là ước lượng, không phải cam kết, và biến số lớn nhất luôn là số vòng duyệt nội bộ bên phía khách.</p>

<h2>Thuê studio 3D hay dựng đội nội bộ</h2>

<p>Nếu mỗi năm bạn cần vài bộ ảnh, thuê ngoài gần như luôn hợp hơn. Một đội nội bộ chỉ bắt đầu có lý khi khối lượng đủ đều để người làm không ngồi không, và khi bạn chấp nhận trả cả phần chi phí học của họ.</p>

<p>Có một hướng trung gian mà nhiều đội marketing chọn: giữ một người trong nhà làm được phần dựng khối và chỉnh sửa nhỏ, còn phần hình cuối thì thuê ngoài. Người đó không cần học hai năm, chỉ cần đi hết phần nền tảng, và hai hệ ở trang <a href="khoa-hoc.html">khoá học 3D Blender</a> ghi rõ đầu ra từng tuần để bạn tự so với nhu cầu của mình. Phần chọn hướng trong <a href="cam-nang.html">cẩm nang học Blender</a> cũng nói thẳng những việc một người tự học làm được và những việc chưa nên nhận.</p>

<p>Dù chọn hướng nào, điều cần nhớ là hình tốt không mua tách khỏi thời gian. Một studio 3D rút ngắn thời gian bạn đi sai đường và nhận trách nhiệm trên kết quả, nhưng vẫn cần bạn đưa đủ đầu vào và phản hồi đúng chặng.</p>

<h2>Câu hỏi thường gặp về studio 3D</h2>

<p class="faq-q">Studio 3D là gì, nói ngắn gọn?</p>
<p>Là đơn vị làm ra hình ảnh và video bằng phần mềm ba chiều thay cho việc chụp hoặc quay thật. Đầu ra thường là ảnh sản phẩm độ phân giải cao, phim quảng cáo ngắn, phối cảnh sự kiện hoặc key visual cho một chiến dịch. Đầu vào là bản vẽ kỹ thuật, mẫu thật, ảnh tham chiếu và một brief nói rõ hình sẽ dùng ở đâu.</p>

<p class="faq-q">Thuê studio 3D hay chụp ảnh thật thì hợp hơn?</p>
<p>Chụp thật hợp hơn khi sản phẩm đã có mẫu hoàn thiện, bối cảnh đơn giản và bạn chỉ cần vài ảnh. Studio 3D hợp hơn khi món chưa sản xuất xong, khi cần nhiều phiên bản màu hoặc nhiều tỉ lệ khung cho từng kênh, khi bối cảnh dựng thật quá tốn, hoặc khi hình phải sửa nhiều vòng.</p>

<p class="faq-q">Một studio 3D tại Việt Nam cần bao lâu cho một bộ ảnh sản phẩm?</p>
<p>Ước lượng từ các dự án chúng tôi đã làm là khoảng một tới hai tuần cho một bộ ba tới năm ảnh của món có hình khối rõ ràng, tính từ lúc nhận đủ bản vẽ và mẫu. Món nhiều chi tiết nhỏ hoặc cần hoạt hoá thì dài hơn, và phần khó dự đoán nhất luôn là số vòng duyệt bên phía khách. Các dự án tĩnh ở trang <a href="du-an-san-pham.html">dự án render sản phẩm</a> là dạng đầu ra tương ứng.</p>

<p class="faq-q">Chi phí thuê studio 3D phụ thuộc vào những gì?</p>
<p>Bốn yếu tố đẩy giá lên rõ nhất là số shot cuối cùng, độ phức tạp của bề mặt, việc hình tĩnh hay hình động, và số vòng sửa được bao gồm trong báo giá. Một báo giá tử tế luôn tách riêng bốn mục này để bạn biết mình đang trả cho cái gì.</p>

<p class="faq-q">Bản quyền file gốc thuộc về ai?</p>
<p>Điều này phải ghi trong hợp đồng chứ không mặc định. Thực tế phổ biến là khách nhận quyền sử dụng hình ảnh đầu ra, còn file gốc và thư viện vật liệu thuộc về studio, trừ khi hai bên thoả thuận mua riêng. Nếu bạn dự định sửa hình sau này bằng một đơn vị khác, hãy hỏi ngay từ vòng báo giá.</p>

<hr class="hr">

<p>Nếu bạn đang có một món cần ra hình, gửi cho chúng tôi bản vẽ hoặc vài ảnh mẫu kèm một câu nói rõ hình sẽ dùng ở đâu. Chúng tôi sẽ nói thẳng nên làm 3D hay nên chụp thật, kể cả khi câu trả lời là bạn chưa cần thuê ai cả. Muốn xem cách chúng tôi làm việc trước khi hỏi giá thì trang <a href="ve-chung-toi.html">studio visual 3D LXAM</a> và các bộ ảnh ở <a href="du-an-automotive.html">dự án automotive</a> là chỗ nên bắt đầu. Cần biết trước phải gửi gì và mất bao lâu thì đọc bài <a href="blog-dich-vu-render-3d-san-pham.html">dịch vụ render 3D sản phẩm</a>.</p>
""",
    },
    {
        "slug": "dich-vu-render-3d-san-pham",
        "title": "Dịch vụ render 3D sản phẩm: cần gì, mất bao lâu",
        "desc": "Dịch vụ render 3D sản phẩm nhận những dạng ảnh nào, bạn cần gửi gì để có báo giá, mất bao lâu và điều gì làm giá tăng. Kèm bảng so chụp thật với render.",
        "tag": "Dịch vụ",
        "date": "2026-10-29",
        "date_vn": "29/10/2026",
        "read": "12 phút đọc",
        "thumb": "assets/blog-thumb-dich-vu-render-3d-san-pham.webp",
        "faq": [
            ('Dịch vụ render 3D sản phẩm cần tôi gửi những gì?',
             'Tối thiểu là bản vẽ kỹ thuật hoặc file CAD, ảnh chụp mẫu thật ở nhiều mặt, mã màu và thông tin vật liệu, file nhãn ở dạng vector, và một câu nói rõ ảnh sẽ dùng ở đâu. Thiếu bản vẽ thì vẫn làm được từ ảnh chụp kèm số đo, nhưng thời gian dài hơn và sai số tỉ lệ cao hơn đáng kể.'),
            ('Render 3D sản phẩm có rẻ hơn chụp ảnh thật không?',
             'Không phải lúc nào cũng rẻ hơn. Một hai ảnh nền trắng của món đã có mẫu hoàn thiện thì chụp thật thường nhanh và rẻ hơn. Render 3D có lợi khi món chưa sản xuất xong, khi cần nhiều phiên bản màu hoặc nhiều tỉ lệ khung, khi cần ảnh nổ linh kiện và ảnh cắt lớp, hoặc khi hình phải sửa nhiều vòng.'),
            ('Một bộ ảnh render sản phẩm mất bao lâu?',
             'Ước lượng từ các dự án chúng tôi đã làm là khoảng một tới hai tuần cho ba tới năm ảnh của món có hình khối rõ ràng, tính từ lúc nhận đủ bản vẽ và mẫu. Món nhiều chi tiết nhỏ, nhiều chất liệu trong suốt, hoặc cần hình động thì dài hơn. Biến số khó đoán nhất là số vòng duyệt bên phía khách.'),
            ('Báo giá dựng 3D sản phẩm thường tính theo gì?',
             'Cách phổ biến là tính theo số shot cuối cùng, kèm ghi rõ số vòng sửa được bao gồm. Bốn thứ đẩy giá lên là số shot, độ phức tạp bề mặt, hình tĩnh hay hình động, và số vòng sửa. Một báo giá tử tế tách riêng từng mục thay vì gộp thành một con số duy nhất.'),
            ('Ảnh render có bị coi là quảng cáo không trung thực không?',
             'Chỉ khi hình thể hiện sai sản phẩm thật. Nguyên tắc chúng tôi giữ là hình phải khớp với món sẽ giao tới tay người mua: đúng tỉ lệ, đúng màu theo mã, đúng chất liệu. Làm bề mặt bóng hơn thực tế hoặc bỏ bớt chi tiết gây xấu là chỗ dễ vượt ranh giới, nên cần chốt bằng ảnh mẫu thật ở vòng duyệt.'),
        ],
        "body": """
<p class="lead">Dịch vụ render 3D sản phẩm là việc dựng lại món hàng trong phần mềm ba chiều rồi kết xuất ra ảnh hoặc video dùng được cho trang bán, bao bì, hồ sơ kỹ thuật và quảng cáo. Bạn đặt dịch vụ này khi món chưa sản xuất xong, khi cần nhiều phiên bản màu và nhiều tỉ lệ khung từ cùng một bối cảnh, hoặc khi cần những dạng ảnh mà máy ảnh không chụp được như ảnh nổ linh kiện và ảnh cắt lớp. Nếu món đã có mẫu hoàn thiện và bạn chỉ cần một hai ảnh nền trắng, chụp thật vẫn nhanh hơn và rẻ hơn.</p>

<p>Bài này nói rõ các dạng ảnh thường được đặt, bạn cần gửi gì để nhận một báo giá dựng 3D sản phẩm có cơ sở, quy trình đi qua những mốc duyệt nào, mất bao lâu, điều gì làm giá tăng và cách cắt bớt phần không cần thiết. Chúng tôi không nêu con số cụ thể vì giá đổi theo từng dự án, nhưng sẽ nói thẳng các yếu tố cấu thành.</p>

<h2>Dịch vụ render 3D sản phẩm nhận những dạng ảnh nào</h2>

<p>Gọi tên đúng dạng ảnh bạn cần là cách rút ngắn vòng báo giá nhanh nhất. Năm dạng dưới đây chiếm phần lớn yêu cầu thực tế.</p>

<h3>Ảnh nền trắng và nền đơn sắc</h3>
<p>Dạng cơ bản nhất, dùng cho trang bán và sàn thương mại điện tử. Yêu cầu khó nhất ở đây không phải bố cục mà là bề mặt: nhựa phải ra nhựa, kim loại phải ra kim loại. Nền trắng không che được lỗi vật liệu, nó phơi ra hết.</p>

<h3>Ảnh bối cảnh</h3>
<p>Món được đặt trong một khung cảnh có chất liệu nền, bóng đổ và đạo cụ. Dạng này bán cảm giác sử dụng chứ không bán thông số, nên tốn thời gian ở khâu dựng bối cảnh nhiều hơn khâu dựng chính món.</p>

<h3>Ảnh nổ linh kiện và ảnh cắt lớp</h3>
<p>Các bộ phận được tách rời trong không gian hoặc thân sản phẩm được cắt để thấy bên trong. Đây là dạng máy ảnh không chụp được, nên cũng là lúc 3D không có đối thủ. Dạng này đòi bản vẽ kỹ thuật đầy đủ, vì mỗi chi tiết bên trong đều phải đúng.</p>

<h3>Ảnh có chú thích kỹ thuật</h3>
<p>Ảnh kèm đường chỉ và nhãn tên bộ phận, dùng cho hồ sơ sản phẩm, catalogue công nghiệp và tài liệu đấu thầu. Phần hình chỉ là một nửa công việc, nửa còn lại là chốt đúng tên gọi và đơn vị đo với phía kỹ thuật của bạn.</p>

<h3>Hình động ngắn</h3>
<p>Một shot quay quanh món, một đoạn mở nắp hoặc một cơ cấu hoạt động. Khối lượng công việc nhảy bậc so với ảnh tĩnh vì mỗi giây là hai mươi tư tới ba mươi khung. Các mốc duyệt của một shot nằm trong bài <a href="blog-quy-trinh-mot-shot-tvc.html">quy trình dựng TVC 3D</a>.</p>

<figure>
  <img src="assets/khoa-cua-thong-minh-tach-roi-linh-kien.webp" alt="Ảnh nổ linh kiện của một khoá cửa thông minh dựng 3D, các bộ phận tách rời theo trục" loading="lazy" width="1800" height="1013">
  <figcaption><strong>Ảnh nổ linh kiện là dạng máy ảnh không chụp được.</strong> Mỗi bộ phận phải đúng hình và đúng vị trí lắp, nên dạng này đòi bản vẽ kỹ thuật đầy đủ chứ không làm được từ ảnh chụp bên ngoài.</figcaption>
</figure>

<h2>Khi nào render 3D hợp hơn chụp thật</h2>

<p>Câu trả lời thật thà là tuỳ món và tuỳ số lượng ảnh. Bảng dưới đây là cách chúng tôi tự so trước khi nhận việc, kể cả khi kết luận là khách nên đi chụp.</p>

<div class="table-wrap">
<table>
<thead><tr><th>Tình huống</th><th>Chụp ảnh thật</th><th>Render 3D</th><th>Kết hợp hai cách</th></tr></thead>
<tbody>
<tr><td>Món chưa có mẫu hoàn thiện</td><td>Không làm được</td><td>Làm được từ bản vẽ</td><td>Không cần thiết</td></tr>
<tr><td>Một tới hai ảnh nền trắng</td><td>Nhanh và rẻ hơn</td><td>Tốn hơn vì phải dựng từ đầu</td><td>Không cần thiết</td></tr>
<tr><td>Nhiều phiên bản màu</td><td>Phải chụp lại từng màu</td><td>Đổi màu trên cùng bối cảnh</td><td>Chụp một màu, render các màu còn lại</td></tr>
<tr><td>Nhiều tỉ lệ khung cho từng kênh</td><td>Phải chụp lại hoặc cắt ảnh</td><td>Kết xuất lại từ cùng cảnh</td><td>Hợp khi đã có sẵn ảnh chụp tốt</td></tr>
<tr><td>Ảnh nổ linh kiện, ảnh cắt lớp</td><td>Gần như không làm được</td><td>Đúng việc của 3D</td><td>Không cần thiết</td></tr>
<tr><td>Cần người thật tương tác với món</td><td>Đúng việc của chụp</td><td>Tốn và dễ ra hình giả</td><td>Chụp người, ghép món dựng 3D</td></tr>
<tr><td>Sửa hình nhiều vòng sau khi chốt</td><td>Phải dựng lại set</td><td>Sửa trong file, kết xuất lại</td><td>Hợp khi phần sửa chỉ ở món</td></tr>
</tbody>
</table>
</div>

<p>Dòng cuối là lý do phổ biến nhất khiến các đội marketing chuyển sang 3D, và nó cũng là dòng dễ bị đánh giá thấp nhất khi so giá lần đầu. Cách so giữa freelancer, studio và agency cho phần việc này nằm trong bài <a href="blog-studio-3d-chon-the-nao.html">studio 3D là gì và chọn thế nào</a>, còn lý do nên chọn một <a href="blog-studio-3d-tai-viet-nam.html">studio 3D tại Việt Nam</a> khi bạn cần nhiều vòng duyệt trong ngày thì nằm ở bài riêng.</p>

<blockquote><p>Chụp thật bán cho bạn một lần bấm máy. Render 3D bán cho bạn một bối cảnh đã dựng, dùng lại được cho mọi màu, mọi khung và mọi vòng sửa về sau.</p></blockquote>

<h2>Bạn cần gửi gì để nhận báo giá dựng 3D sản phẩm</h2>

<p>Một báo giá có cơ sở cần đủ đầu vào. Gửi thiếu thì bên nhận việc phải báo giá theo trường hợp xấu nhất, và bạn là người chịu phần dự phòng đó.</p>

<ul>
<li>Bản vẽ kỹ thuật hoặc file CAD, nếu có, ở định dạng bất kỳ mà bên bạn đang dùng.</li>
<li>Ảnh chụp mẫu thật ở mặt trước, mặt sau, hai cạnh và mặt đáy, kể cả ảnh điện thoại.</li>
<li>Số đo chính của món, tối thiểu là dài, rộng, cao và đường kính các phần tròn.</li>
<li>Mã màu và tên vật liệu từng bộ phận, không chỉ nói nhựa đen hay kim loại.</li>
<li>File nhãn và logo ở dạng vector, kèm vị trí dán trên thân.</li>
<li>Danh sách ảnh cần giao, mỗi ảnh một dòng, kèm tỉ lệ khung của từng ảnh.</li>
<li>Một câu nói rõ ảnh dùng ở đâu: sàn bán, bao bì in, màn hình LED hay hồ sơ kỹ thuật.</li>
</ul>

<p>Dòng cuối quan trọng hơn vẻ ngoài của nó. Ảnh cho bao bì in cần độ phân giải và không gian màu khác ảnh cho trang bán, và biết trước thì không phải kết xuất lại lần hai. Các dạng đầu ra tương ứng được liệt kê ở trang <a href="dich-vu.html">dịch vụ render 3D sản phẩm</a>, còn dạng bộ ảnh hoàn chỉnh thì xem ở <a href="du-an-san-pham.html">dự án render sản phẩm</a>.</p>

<h2>Quy trình và các mốc duyệt</h2>

<p>Quy trình tử tế chia việc thành chặng có điểm duyệt, để sai sót bị bắt ở chặng rẻ chứ không ở chặng đắt.</p>

<h3>Chặng một: khối thô và góc máy</h3>
<p>Bạn nhận hình khối xám chưa có vật liệu, đủ để duyệt tỉ lệ và góc nhìn. Hãy khó tính nhất ở đây. Sửa góc máy tại chặng này mất vài giờ, sửa sau khi đã làm vật liệu và ánh sáng mất vài ngày.</p>

<h3>Chặng hai: vật liệu và ánh sáng</h3>
<p>Bề mặt được gán chất liệu, đèn được đặt, bạn nhận bản kết xuất thử ở độ phân giải thấp. Việc của bạn ở chặng này là so với mẫu thật trong tay, nhất là màu và độ bóng.</p>

<h3>Chặng ba: kết xuất cuối và hậu kỳ</h3>
<p>Kết xuất ở độ phân giải thật, chỉnh tương phản và màu, xuất đủ các tỉ lệ khung đã thống nhất. Chặng này gần như không nên có yêu cầu sửa về bố cục nữa, vì mọi thay đổi bố cục đều kéo theo kết xuất lại.</p>

<p>Nếu bạn muốn hiểu phía trong mỗi chặng người làm đang làm gì, nội dung từng khâu được mô tả theo góc người học trong bài <a href="blog-khoa-hoc-dung-hinh-san-pham.html">khoá học dựng hình sản phẩm</a>. Riêng trường hợp ảnh phải làm hình chủ đạo của chiến dịch, các mốc duyệt chặt hơn và brief cần thêm vài nhóm thông tin, viết riêng ở bài <a href="blog-thue-studio-3d-lam-key-visual.html">thuê studio 3D làm key visual</a>.</p>

<figure>
  <img src="assets/jhm-chu-thich-lo-vua.webp" alt="Ảnh render 3D một chi tiết cơ khí kèm đường chỉ và chú thích tên bộ phận" loading="lazy" width="1800" height="1012">
  <figcaption><strong>Ảnh có chú thích kỹ thuật là hai phần việc.</strong> Phần hình do bên dựng lo, phần tên gọi và đơn vị đo phải do kỹ thuật phía bạn chốt, nếu không thì ảnh đẹp mà tài liệu vẫn phải làm lại.</figcaption>
</figure>

<h2>Mất bao lâu, nói theo khoảng</h2>

<p>Ước lượng từ các dự án chúng tôi đã làm, với điều kiện đã nhận đủ bản vẽ và mẫu ngay từ đầu.</p>

<p><strong style="color:#fff;">Món hình khối rõ ràng, ba tới năm ảnh tĩnh:</strong> khoảng một tới hai tuần. Ví dụ là món vỏ nhựa hoặc kim loại ít chi tiết nhỏ.</p>

<p><strong style="color:#fff;">Món nhiều chi tiết hoặc nhiều chất liệu trong suốt:</strong> dài hơn đáng kể, vì kính và chất lỏng tốn cả thời gian dựng lẫn thời gian kết xuất. Trang sức là ví dụ rõ nhất, xem các bộ ở <a href="du-an-jewelry.html">dự án render trang sức</a>.</p>

<p><strong style="color:#fff;">Thêm một shot hình động ngắn:</strong> cộng thêm ít nhất một tuần nữa so với bộ ảnh tĩnh tương ứng, và nên quyết ngay từ đầu chứ đừng thêm vào giữa dự án.</p>

<p>Đây là ước lượng, không phải cam kết. Biến số khó đoán nhất không nằm ở phía kỹ thuật mà ở số vòng duyệt nội bộ bên phía bạn. Gom phản hồi của mọi người liên quan thành một lần thay vì gửi nhỏ giọt là cách rút ngắn dự án mà không tốn thêm đồng nào.</p>

<h2>Điều gì làm báo giá tăng lên</h2>

<p>Bốn yếu tố dưới đây quyết định phần lớn chi phí, và bạn kiểm soát được ba trong số đó.</p>

<p><strong style="color:#fff;">Số shot cuối cùng.</strong> Không phải số ảnh bạn muốn xem thử, mà số ảnh bạn thật sự sẽ dùng. Cắt danh sách này là cách giảm chi phí hiệu quả nhất và hầu như không ai làm trước khi hỏi giá.</p>

<p><strong style="color:#fff;">Độ phức tạp bề mặt.</strong> Kính, chất lỏng, kim loại xước và nhãn in trong suốt tốn hơn nhựa nhám nhiều lần, cả ở khâu dựng lẫn khâu kết xuất.</p>

<p><strong style="color:#fff;">Chất lượng đầu vào.</strong> Có file CAD thì khâu dựng khối ngắn lại rất nhiều. Chỉ có ảnh chụp và vài số đo thì phần dựng phải suy luận, và suy luận luôn tốn thời gian hơn đọc bản vẽ.</p>

<p><strong style="color:#fff;">Số vòng sửa.</strong> Hãy hỏi thẳng một vòng sửa được định nghĩa thế nào và vòng thứ bao nhiêu thì tính thêm. Đây là nguồn tranh chấp phổ biến nhất trong loại việc này.</p>

<p>Cách đọc từng dòng của một tờ báo giá, gồm cả dấu hiệu nhận ra một con số được báo vội, nằm trong bài <a href="blog-bao-gia-dung-3d-san-pham.html">báo giá dựng 3D sản phẩm tính theo gì</a>.</p>

<h2>Những lúc chưa nên đặt dịch vụ render 3D sản phẩm</h2>

<p>Ba tình huống dưới đây, trả tiền bây giờ là lãng phí, và chúng tôi nói điều này cả khi người hỏi đang muốn đặt hàng.</p>

<p><strong style="color:#fff;">Thiết kế còn đang đổi.</strong> Nếu hình dáng món còn sửa trong vài tuần tới, hãy chờ. Dựng theo bản chưa chốt nghĩa là trả tiền hai lần cho cùng một việc.</p>

<p><strong style="color:#fff;">Bạn chỉ cần một ảnh nền trắng của món đã có sẵn.</strong> Thuê chụp là lựa chọn đúng. Một studio tử tế sẽ nói với bạn điều này thay vì nhận việc.</p>

<p><strong style="color:#fff;">Chưa biết ảnh dùng ở đâu.</strong> Chưa rõ kênh và tỉ lệ khung thì danh sách ảnh sẽ phình ra trong lúc làm, và mỗi lần phình là một lần phát sinh. Chốt mục đích trước, đặt hàng sau.</p>

<p>Nếu bạn muốn giữ một người trong nhà làm được phần dựng khối và sửa nhỏ, còn phần hình cuối thuê ngoài, hai hệ ở trang <a href="khoa-hoc.html">khoá học 3D Blender</a> ghi rõ đầu ra từng tuần, và phần chọn hướng trong <a href="cam-nang.html">cẩm nang học Blender</a> nói thẳng những việc một người tự học làm được và chưa nên nhận.</p>

<h2>Câu hỏi thường gặp về dịch vụ render 3D sản phẩm</h2>

<p class="faq-q">Dịch vụ render 3D sản phẩm cần tôi gửi những gì?</p>
<p>Tối thiểu là bản vẽ kỹ thuật hoặc file CAD, ảnh chụp mẫu thật ở nhiều mặt, mã màu và thông tin vật liệu, file nhãn ở dạng vector, và một câu nói rõ ảnh sẽ dùng ở đâu. Thiếu bản vẽ thì vẫn làm được từ ảnh chụp kèm số đo, nhưng thời gian dài hơn và sai số tỉ lệ cao hơn.</p>

<p class="faq-q">Render 3D sản phẩm có rẻ hơn chụp ảnh thật không?</p>
<p>Không phải lúc nào cũng rẻ hơn. Một hai ảnh nền trắng của món đã có mẫu hoàn thiện thì chụp thật thường nhanh và rẻ hơn. Render 3D có lợi khi món chưa sản xuất xong, khi cần nhiều phiên bản màu hoặc nhiều tỉ lệ khung, khi cần ảnh nổ linh kiện, hoặc khi hình phải sửa nhiều vòng.</p>

<p class="faq-q">Một bộ ảnh render sản phẩm mất bao lâu?</p>
<p>Ước lượng là khoảng một tới hai tuần cho ba tới năm ảnh của món có hình khối rõ ràng, tính từ lúc nhận đủ bản vẽ và mẫu. Món nhiều chi tiết nhỏ hoặc cần hình động thì dài hơn, và biến số khó đoán nhất là số vòng duyệt bên phía khách.</p>

<p class="faq-q">Báo giá dựng 3D sản phẩm thường tính theo gì?</p>
<p>Cách phổ biến là tính theo số shot cuối cùng, kèm ghi rõ số vòng sửa được bao gồm. Bốn thứ đẩy giá lên là số shot, độ phức tạp bề mặt, hình tĩnh hay hình động, và số vòng sửa. Một báo giá tử tế tách riêng từng mục thay vì gộp thành một con số duy nhất.</p>

<p class="faq-q">Ảnh render có bị coi là quảng cáo không trung thực không?</p>
<p>Chỉ khi hình thể hiện sai sản phẩm thật. Nguyên tắc chúng tôi giữ là hình phải khớp với món sẽ giao tới tay người mua: đúng tỉ lệ, đúng màu theo mã, đúng chất liệu. Làm bề mặt bóng hơn thực tế hoặc bỏ bớt chi tiết gây xấu là chỗ dễ vượt ranh giới, nên cần chốt bằng mẫu thật ở vòng duyệt.</p>

<hr class="hr">

<p>Nếu bạn đang có một món cần ra hình, gửi cho chúng tôi bản vẽ hoặc vài ảnh mẫu kèm danh sách ảnh cần giao và nơi ảnh sẽ xuất hiện. Chúng tôi báo lại thời gian và chi phí, và nói thẳng nếu chụp thật là lựa chọn hợp hơn cho trường hợp của bạn. Muốn xem cách chọn nơi làm trước khi hỏi giá thì đọc bài <a href="blog-studio-3d-chon-the-nao.html">studio 3D là gì và chọn thế nào</a>. Nếu việc của bạn là một chương trình chứ không phải một món hàng, bài <a href="blog-phoi-canh-su-kien-3d.html">phối cảnh sự kiện 3D cần gì</a> đi đúng vào nhóm đó.</p>
""",
    },
    {
        "slug": "phoi-canh-su-kien-3d",
        "title": "Phối cảnh sự kiện 3D: dùng để làm gì, cần gì",
        "desc": "Phối cảnh sự kiện 3D giúp chốt mặt bằng và key visual trước khi dựng thật. Bài này nói rõ các dạng hình, bạn cần gửi gì, mất bao lâu, giá phụ thuộc đâu.",
        "tag": "Dịch vụ",
        "date": "2026-10-30",
        "date_vn": "30/10/2026",
        "read": "12 phút đọc",
        "thumb": "assets/blog-thumb-phoi-canh-su-kien-3d.webp",
        "faq": [
            ('Phối cảnh sự kiện 3D khác gì bản vẽ 2D của đơn vị thi công?',
             'Bản vẽ 2D trả lời câu hỏi kích thước và vị trí, phối cảnh 3D trả lời câu hỏi người đứng trong đó nhìn thấy gì. Hai thứ không thay thế nhau. Bản vẽ kỹ thuật vẫn là tài liệu để thi công và để bóc khối lượng, còn phối cảnh là tài liệu để duyệt ý tưởng, để thuyết trình với nhà tài trợ và để làm hình truyền thông trước ngày khai mạc.'),
            ('Cần gửi gì để nhận báo giá dựng phối cảnh sự kiện?',
             'Tối thiểu là mặt bằng khu vực kèm số đo và chiều cao trần, danh sách hạng mục cần dựng, bộ nhận diện của chương trình ở dạng vector, và một câu nói rõ hình sẽ dùng để duyệt nội bộ hay để làm key visual. Có thêm ảnh hiện trạng mặt bằng và ảnh tham chiếu phong cách thì vòng duyệt đầu tiên rút ngắn đáng kể.'),
            ('Một bộ phối cảnh sự kiện 3D mất bao lâu?',
             'Ước lượng từ các dự án chúng tôi đã làm là khoảng một tới hai tuần cho ba tới năm góc của một khu vực có mặt bằng đã chốt, tính từ lúc nhận đủ bản vẽ và nhận diện. Triển lãm nhiều khu, sân khấu có màn LED lớn hoặc chương trình còn đang đổi concept thì dài hơn. Biến số khó đoán nhất vẫn là số vòng duyệt bên phía khách.'),
            ('Phối cảnh 3D có bắt buộc giống y hệt sự kiện thật không?',
             'Phải giống ở những thứ đo được: tỉ lệ, kích thước hạng mục, vị trí và chiều cao. Không thể giống tuyệt đối ở ánh sáng và vật liệu, vì đèn thật tại hiện trường và bề mặt in thật luôn lệch ít nhiều so với hình kết xuất. Chỗ nên cảnh giác là hình đẹp hơn mức thi công có thể làm được trong ngân sách đã duyệt.'),
            ('Chương trình nhỏ có cần phối cảnh 3D không?',
             'Thường là không cần nhiều. Một chương trình nội bộ dùng lại backdrop và sân khấu có sẵn thì một mặt bằng 2D cộng ảnh tham chiếu là đủ. Phối cảnh 3D đáng tiền khi hạng mục phải đóng mới, khi cần thuyết phục người chưa từng thấy mặt bằng, hoặc khi hình còn phải dùng tiếp cho truyền thông.'),
        ],
        "body": """
<p class="lead">Phối cảnh sự kiện 3D là hình dựng lại toàn bộ không gian của một chương trình trước khi nó được thi công: sân khấu, gian hàng, lối đi, khu trưng bày, màn LED và ánh sáng. Bạn đặt loại hình này khi cần chốt mặt bằng với các bên liên quan, khi cần thuyết trình cho khách hoặc nhà tài trợ, và khi cần hình truyền thông cho chương trình trước ngày khai mạc. Nếu sự kiện chỉ dùng lại thiết bị có sẵn và không ai cần duyệt gì, một mặt bằng 2D kèm ảnh tham chiếu đã đủ.</p>

<p>Bài này nói rõ phối cảnh sự kiện 3D giải quyết những việc gì, các dạng hình thường được đặt, khác biệt so với bản vẽ 2D và ảnh ghép, bạn cần gửi gì để nhận một báo giá có cơ sở, quy trình đi qua những mốc duyệt nào, mất bao lâu và điều gì đẩy chi phí lên. Chúng tôi không nêu con số cụ thể vì giá đổi theo quy mô từng chương trình, nhưng sẽ nói thẳng các yếu tố cấu thành và những chỗ bạn cắt được.</p>

<h2>Phối cảnh sự kiện 3D giải quyết việc gì</h2>

<p>Giá trị của loại hình này không nằm ở chỗ đẹp, mà nằm ở chỗ nó giúp ba nhóm người khác nhau cùng nhìn vào một thứ và đồng ý với nhau trước khi ai đó bắt đầu cắt vật liệu.</p>

<h3>Chốt mặt bằng trước khi bóc khối lượng</h3>
<p>Đọc bản vẽ mặt bằng là một kỹ năng, và phần lớn người ra quyết định trong một chương trình không có kỹ năng đó. Khi mọi thứ đã dựng ba chiều, câu hỏi về lối đi quá hẹp, bục cao chắn tầm nhìn hay cụm trưng bày đặt sai hướng xuất hiện ngay ở bàn họp, chứ không xuất hiện vào đêm dựng.</p>

<h3>Thuyết trình cho khách và nhà tài trợ</h3>
<p>Đây là lý do phổ biến nhất khiến các đơn vị tổ chức đặt phối cảnh. Một bộ hình ba tới năm góc nói thay cho ba mươi phút giải thích, và quan trọng hơn, nó cho thấy logo nhà tài trợ nằm ở đâu, lớn bao nhiêu, người đi qua có thấy không. Những câu hỏi đó rất khó trả lời bằng lời.</p>

<h3>Làm hình truyền thông trước ngày khai mạc</h3>
<p>Trước khi sự kiện diễn ra thì không có ảnh thật nào để đăng. Phối cảnh 3D lấp đúng khoảng đó: ảnh mời, ảnh giới thiệu khu, ảnh cho bộ bài đăng đếm ngược. Phần này gần với cách làm key visual hơn là cách làm bản vẽ, nên tiêu chuẩn về bố cục và ánh sáng cũng khắt khe hơn.</p>

<figure>
  <img src="assets/chivas18-vcca-toan-canh-khoi-trung-tam.webp" alt="Phối cảnh sự kiện 3D toàn cảnh khối trưng bày trung tâm trong triển lãm Chivas 18 tại VCCA" loading="lazy" width="1800" height="810">
  <figcaption><strong>Một góc toàn cảnh làm việc của cả ba nhóm người cùng lúc.</strong> Người thi công đọc được kích thước và vị trí, người tổ chức thấy được luồng di chuyển, còn bộ phận truyền thông có ngay một hình dùng được. Xem trọn bộ ở <a href="du-an-chivas-18.html">phối cảnh triển lãm Chivas 18</a>.</figcaption>
</figure>

<h2>Các dạng hình phối cảnh sự kiện thường được đặt</h2>

<p>Gọi đúng tên dạng hình mình cần là cách rút ngắn vòng báo giá nhanh nhất, vì mỗi dạng tốn công ở một khâu khác nhau.</p>

<h3>Mặt bằng isometric</h3>
<p>Góc nhìn chéo từ trên xuống, thấy toàn bộ khu vực và quan hệ giữa các hạng mục. Đây là hình để họp và để chốt luồng di chuyển. Nó ít tốn công ánh sáng nhưng đòi mặt bằng phải đúng từng mét, vì sai lệch tỉ lệ ở dạng này lộ ra ngay.</p>

<h3>Phối cảnh góc mắt người</h3>
<p>Camera đặt ở độ cao khoảng một mét sáu, mô phỏng đúng những gì khách tham quan thấy khi bước vào. Dạng này tốn công nhất ở khâu ánh sáng và vật liệu, và cũng là dạng thuyết phục nhất khi đưa cho người chưa từng tới mặt bằng.</p>

<h3>Chi tiết hạng mục</h3>
<p>Một quầy bar, một tủ trưng bày, một cụm glorifier, một tường chiếu. Dạng này phục vụ cả thi công lẫn duyệt thiết kế, và thường kèm nhiều phương án để chọn. Cách chúng tôi dựng từng hạng mục nhỏ không khác nhiều so với <a href="blog-dich-vu-render-3d-san-pham.html">dịch vụ render 3D sản phẩm</a>, chỉ là bối cảnh xung quanh phức tạp hơn.</p>

<h3>Hình động ngắn</h3>
<p>Một đoạn camera đi dọc lối vào, hoặc một vòng quanh sân khấu. Khối lượng công việc nhảy bậc so với ảnh tĩnh vì mỗi giây là hai mươi tư tới ba mươi khung, và mọi lỗi nhỏ ở vật liệu đều bị nhân lên theo thời lượng. Các mốc duyệt của một shot động nằm trong bài <a href="blog-quy-trinh-mot-shot-tvc.html">quy trình dựng TVC 3D</a>.</p>

<h2>Phối cảnh 3D so với bản vẽ 2D và ảnh ghép</h2>

<p>Ba cách này hay bị đặt cạnh nhau như ba lựa chọn thay thế, trong khi thực tế chúng trả lời ba câu hỏi khác nhau. Bảng dưới đây là cách chúng tôi tự so trước khi nhận việc, kể cả khi kết luận là khách chưa cần dựng 3D.</p>

<div class="table-wrap">
<table>
<thead><tr><th>Tiêu chí</th><th>Bản vẽ 2D</th><th>Ảnh ghép từ ảnh thật</th><th>Phối cảnh 3D</th></tr></thead>
<tbody>
<tr><td>Dùng để thi công</td><td>Đúng việc của nó</td><td>Không dùng được</td><td>Cần xuất kèm bản vẽ</td></tr>
<tr><td>Thuyết trình cho người ngoài ngành</td><td>Khó hình dung</td><td>Dễ hiểu nếu đúng góc</td><td>Dễ hiểu ở mọi góc</td></tr>
<tr><td>Mặt bằng chưa có hiện trạng</td><td>Làm được</td><td>Không làm được</td><td>Làm được từ bản vẽ</td></tr>
<tr><td>Đổi phương án nhiều lần</td><td>Nhanh</td><td>Phải ghép lại từ đầu</td><td>Sửa trong file, kết xuất lại</td></tr>
<tr><td>Nhiều góc của cùng một khu</td><td>Phải vẽ thêm từng góc</td><td>Phụ thuộc ảnh gốc có sẵn</td><td>Thêm camera trong cùng cảnh</td></tr>
<tr><td>Dùng tiếp cho truyền thông</td><td>Gần như không</td><td>Dùng được</td><td>Dùng được, nhiều tỉ lệ khung</td></tr>
<tr><td>Thời gian cho một phương án đầu</td><td>Ngắn nhất</td><td>Trung bình</td><td>Dài nhất</td></tr>
<tr><td>Chi phí khi chỉ cần một hình</td><td>Thấp nhất</td><td>Trung bình</td><td>Cao nhất</td></tr>
</tbody>
</table>
</div>

<p>Hai dòng cuối là chỗ cần đọc thẳng: nếu bạn chỉ cần đúng một hình cho một khu nhỏ, dựng 3D là cách đắt nhất. Lợi thế của nó chỉ xuất hiện từ hình thứ ba trở đi, và xuất hiện rất rõ khi phương án còn phải đổi. Cách so giữa freelancer, studio và agency cho phần việc này nằm trong bài <a href="blog-studio-3d-chon-the-nao.html">studio 3D là gì và chọn thế nào</a>, và bộ câu hỏi nên hỏi trước khi ký với một <a href="blog-studio-3d-tai-viet-nam.html">studio 3D tại Việt Nam</a> nằm ở bài riêng.</p>

<blockquote><p>Bản vẽ 2D trả lời câu hỏi cái gì nằm ở đâu. Phối cảnh 3D trả lời câu hỏi người đứng trong đó nhìn thấy gì. Đội thi công cần câu thứ nhất, người duyệt ngân sách cần câu thứ hai.</p></blockquote>

<h2>Bạn cần gửi gì để nhận báo giá</h2>

<p>Một báo giá có cơ sở cần đủ đầu vào. Gửi thiếu thì bên nhận việc phải báo theo trường hợp xấu nhất, và bạn là người chịu phần dự phòng đó. Danh sách dưới đây là bộ tối thiểu chúng tôi hỏi trước khi báo lại.</p>

<ul>
<li>Mặt bằng khu vực kèm số đo, ở định dạng bất kỳ mà bên bạn đang dùng, kể cả ảnh chụp bản vẽ giấy.</li>
<li>Chiều cao trần hoặc chiều cao giới hạn của khu vực, và vị trí các cột, cửa, thang.</li>
<li>Ảnh hiện trạng mặt bằng nếu địa điểm đã có, chụp từ nhiều góc, ảnh điện thoại là đủ.</li>
<li>Danh sách hạng mục cần dựng, ghi rõ hạng mục nào đóng mới và hạng mục nào dùng lại.</li>
<li>Bộ nhận diện chương trình ở dạng vector, kèm mã màu và font.</li>
<li>Ảnh tham chiếu phong cách, ba tới năm ảnh là đủ, kèm một câu nói rõ bạn thích điểm nào ở mỗi ảnh.</li>
<li>Số góc cần giao và tỉ lệ khung cho từng kênh sử dụng.</li>
<li>Mốc thời gian thật của chương trình, gồm cả ngày duyệt nội bộ chứ không chỉ ngày khai mạc.</li>
</ul>

<p>Thiếu bản vẽ mặt bằng thì vẫn làm được từ ảnh hiện trạng kèm số đo tay, nhưng sai số tỉ lệ cao hơn và số vòng sửa thường tăng. Nếu bạn muốn xem trước cách chúng tôi trình bày một bộ phối cảnh hoàn chỉnh, các bộ ở <a href="du-an-event.html">dự án phối cảnh sự kiện 3D</a> là chỗ nên bắt đầu, trong đó <a href="du-an-locphuc-10-nam.html">gian hàng kỷ niệm 10 năm Lộc Phúc</a> là ví dụ của một chương trình nhiều concept song song.</p>

<h2>Quy trình và thời gian thực tế</h2>

<p>Chúng tôi chia việc theo bốn mốc duyệt. Mỗi mốc đóng lại một nhóm quyết định, để vòng sau không phải mở lại vòng trước.</p>

<p><strong style="color:#fff;">Mốc một, khối và mặt bằng.</strong> Dựng hình khối thô đúng tỉ lệ, chưa có vật liệu, chưa có ánh sáng. Đây là lúc đổi vị trí hạng mục và chiều rộng lối đi gần như không mất phí. Bỏ qua mốc này là nguyên nhân phổ biến nhất của phát sinh về sau.</p>

<p><strong style="color:#fff;">Mốc hai, góc máy.</strong> Chốt từng góc sẽ giao, dưới dạng hình kết xuất nháp. Chốt góc trước khi làm chi tiết là cách tiết kiệm lớn nhất, vì mọi công làm bề mặt ở vùng camera không thấy đều là công bỏ đi.</p>

<p><strong style="color:#fff;">Mốc ba, vật liệu và ánh sáng.</strong> Bề mặt in, kim loại, kính, gỗ, và hệ đèn của khu. Đây là mốc tốn thời gian nhất và cũng là mốc quyết định hình trông thật hay trông giả.</p>

<p><strong style="color:#fff;">Mốc bốn, kết xuất và hậu kỳ.</strong> Ra hình độ phân giải cao, chỉnh màu, xuất các tỉ lệ khung cho từng kênh. Phần sửa ở mốc này nên chỉ còn là sửa nhỏ, nếu còn sửa khối thì nghĩa là một mốc trước đó đã bị bỏ qua.</p>

<p>Về thời gian, ước lượng từ các dự án chúng tôi đã làm là khoảng một tới hai tuần cho ba tới năm góc của một khu vực có mặt bằng đã chốt. Triển lãm nhiều khu như <a href="du-an-trien-lam-axe.html">phối cảnh triển lãm Axehibition</a> thì dài hơn, vì mỗi khu gần như là một đề bài riêng. Đây là ước lượng, không phải cam kết, và biến số khó đoán nhất luôn là số vòng duyệt bên phía khách.</p>

<h2>Điều gì đẩy giá lên và chỗ nào cắt được</h2>

<p>Bốn yếu tố quyết định phần lớn chi phí. Biết chúng thì bạn đọc được một báo giá và biết nên hỏi lại chỗ nào.</p>

<p><strong style="color:#fff;">Số góc giao cuối.</strong> Yếu tố ảnh hưởng mạnh nhất và cũng dễ cắt nhất. Hai góc chọn đúng thường làm được việc của bốn góc chọn tuỳ hứng.</p>

<p><strong style="color:#fff;">Số hạng mục đóng mới.</strong> Hạng mục dùng lại thiết bị có sẵn thì dựng nhanh. Hạng mục thiết kế riêng, nhất là loại có cấu trúc phức tạp hoặc nhiều lớp vật liệu, tốn công gấp nhiều lần.</p>

<p><strong style="color:#fff;">Hình tĩnh hay hình động.</strong> Đây là bước nhảy bậc, không phải bước tăng dần. Nếu ngân sách có hạn, giữ hình tĩnh và tăng số góc thường có lợi hơn là đổi sang hình động.</p>

<p><strong style="color:#fff;">Số vòng sửa.</strong> Hãy hỏi thẳng một vòng sửa được định nghĩa thế nào và vòng thứ bao nhiêu thì tính thêm. Đây là nguồn tranh chấp phổ biến nhất trong loại việc này, và một báo giá tử tế ghi rõ nó thay vì để ngỏ.</p>

<p>Phần này ở nhóm việc sản phẩm được bóc chi tiết hơn trong bài <a href="blog-bao-gia-dung-3d-san-pham.html">báo giá dựng 3D sản phẩm</a>, cách bóc hạng mục ở đó dùng lại được cho một chương trình.</p>

<p>Chỗ cắt được nhiều nhất thường không phải là mặc cả đơn giá, mà là rút danh sách góc giao và chốt mặt bằng sớm hơn. Phạm vi công việc chúng tôi nhận cho phần này ghi ở trang <a href="dich-vu.html">dịch vụ dựng hình 3D</a>.</p>

<h2>Những điểm bất lợi cần biết trước</h2>

<p>Ba điều dưới đây ít được nói ra trong lúc chào việc, nhưng biết trước thì bạn đỡ thất vọng.</p>

<p><strong style="color:#fff;">Hình luôn đẹp hơn hiện trường một chút.</strong> Đèn thật có tản sáng, bề mặt in thật có sai màu, sàn thật có vết. Cách xử lý đúng là chốt mẫu in và thông số đèn thật ở mốc ba, chứ không phải làm hình xấu đi cho giống.</p>

<p><strong style="color:#fff;">Phối cảnh không thay được bản vẽ thi công.</strong> Nếu đơn vị thi công cần số liệu, phải có bản vẽ kỹ thuật đi kèm. Đưa một bộ ảnh đẹp cho xưởng rồi mong họ tự suy ra kích thước là cách chắc chắn dẫn tới sai.</p>

<p><strong style="color:#fff;">Concept còn đổi thì chưa nên dựng.</strong> Nếu ý tưởng chính còn có thể thay trong vài tuần tới, hãy chờ. Dựng theo bản chưa chốt nghĩa là trả tiền hai lần cho cùng một việc, và chúng tôi nói điều này cả khi người hỏi đang muốn đặt hàng.</p>

<p>Nếu bạn muốn giữ một người trong nhà làm được phần dựng khối và sửa phương án nhanh, còn phần hình cuối thuê ngoài, hai hệ ở trang <a href="khoa-hoc.html">khoá học 3D Blender</a> ghi rõ đầu ra từng tuần, và phần chọn hướng trong <a href="cam-nang.html">cẩm nang học Blender</a> nói thẳng những việc một người tự học làm được và chưa nên nhận.</p>

<h2>Câu hỏi thường gặp về phối cảnh sự kiện 3D</h2>

<p class="faq-q">Phối cảnh sự kiện 3D khác gì bản vẽ 2D của đơn vị thi công?</p>
<p>Bản vẽ 2D trả lời câu hỏi kích thước và vị trí, phối cảnh 3D trả lời câu hỏi người đứng trong đó nhìn thấy gì. Hai thứ không thay thế nhau. Bản vẽ kỹ thuật vẫn là tài liệu để thi công và để bóc khối lượng, còn phối cảnh là tài liệu để duyệt ý tưởng, để thuyết trình với nhà tài trợ và để làm hình truyền thông trước ngày khai mạc.</p>

<p class="faq-q">Cần gửi gì để nhận báo giá dựng phối cảnh sự kiện?</p>
<p>Tối thiểu là mặt bằng khu vực kèm số đo và chiều cao trần, danh sách hạng mục cần dựng, bộ nhận diện của chương trình ở dạng vector, và một câu nói rõ hình sẽ dùng để duyệt nội bộ hay để làm key visual. Có thêm ảnh hiện trạng mặt bằng và ảnh tham chiếu phong cách thì vòng duyệt đầu tiên rút ngắn đáng kể.</p>

<p class="faq-q">Một bộ phối cảnh sự kiện 3D mất bao lâu?</p>
<p>Ước lượng từ các dự án chúng tôi đã làm là khoảng một tới hai tuần cho ba tới năm góc của một khu vực có mặt bằng đã chốt, tính từ lúc nhận đủ bản vẽ và nhận diện. Triển lãm nhiều khu, sân khấu có màn LED lớn hoặc chương trình còn đang đổi concept thì dài hơn. Biến số khó đoán nhất vẫn là số vòng duyệt bên phía khách.</p>

<p>Riêng phần bối cảnh phụ như hành lang dẫn vào, khu chờ hay vách ngăn lặp lại, chúng tôi hiếm khi dựng thủ công. Cách <a href="blog-sau-node-va-mot-hanh-lang.html">dựng không khí trong Blender</a> bằng vài cụm node cho ra đúng cảm giác không gian mà tốn ít thời gian hơn nhiều.</p>

<p class="faq-q">Phối cảnh 3D có bắt buộc giống y hệt sự kiện thật không?</p>
<p>Phải giống ở những thứ đo được: tỉ lệ, kích thước hạng mục, vị trí và chiều cao. Không thể giống tuyệt đối ở ánh sáng và vật liệu, vì đèn thật tại hiện trường và bề mặt in thật luôn lệch ít nhiều so với hình kết xuất. Chỗ nên cảnh giác là hình đẹp hơn mức thi công có thể làm được trong ngân sách đã duyệt.</p>

<p class="faq-q">Chương trình nhỏ có cần phối cảnh 3D không?</p>
<p>Thường là không cần nhiều. Một chương trình nội bộ dùng lại backdrop và sân khấu có sẵn thì một mặt bằng 2D cộng ảnh tham chiếu là đủ. Phối cảnh 3D đáng tiền khi hạng mục phải đóng mới, khi cần thuyết phục người chưa từng thấy mặt bằng, hoặc khi hình còn phải dùng tiếp cho truyền thông.</p>

<hr class="hr">

<p>Nếu bạn đang có một chương trình cần ra hình, gửi cho chúng tôi mặt bằng kèm danh sách hạng mục và ngày duyệt nội bộ. Chúng tôi báo lại thời gian và chi phí, và nói thẳng nếu một bộ mặt bằng 2D là lựa chọn hợp hơn cho quy mô của bạn. Muốn xem cách chúng tôi làm việc trước khi hỏi giá thì trang <a href="ve-chung-toi.html">studio visual 3D LXAM</a> và các bộ hình ở <a href="du-an-event.html">dự án phối cảnh sự kiện 3D</a> là chỗ nên bắt đầu.</p>
""",
    },
    {
        "slug": "bao-gia-dung-3d-san-pham",
        "title": "Báo giá dựng 3D sản phẩm: tính theo gì, cần gửi gì",
        "desc": "Báo giá dựng 3D sản phẩm bóc theo số hình giao, độ phức tạp của món và số vòng sửa. Bài này nói rõ bạn cần gửi gì và chỗ nào cắt được chi phí.",
        "tag": "Dịch vụ",
        "date": "2026-11-02",
        "date_vn": "02/11/2026",
        "read": "12 phút đọc",
        "thumb": "assets/blog-thumb-bao-gia-dung-3d-san-pham.webp",
        "faq": [
            ('Báo giá dựng 3D sản phẩm thường tính theo hình hay theo sản phẩm?',
             'Phổ biến nhất là tính theo hai phần cộng lại: một phần cho việc dựng món hàng, trả một lần vì mô hình dùng lại được cho mọi góc, và một phần cho từng hình giao. Vì vậy ảnh thứ nhất luôn đắt nhất và ảnh thứ năm rẻ hơn nhiều. Một báo giá chỉ đưa một con số gọn cho cả gói thì bạn nên hỏi tách hai phần này ra.'),
            ('Chưa có bản vẽ kỹ thuật thì có báo giá được không?',
             'Được, nhưng con số sẽ rộng hơn và thường kèm phần dự phòng. Thay cho bản vẽ, bạn gửi ảnh chụp món thật từ sáu hướng kèm số đo ba chiều và ảnh cận các chi tiết nhỏ. Ảnh điện thoại là đủ, miễn là thấy rõ đường nối giữa các mảng và chất liệu bề mặt.'),
            ('Vì sao hai nơi báo giá lệch nhau nhiều lần cho cùng một món?',
             'Thường vì hai báo giá đang nói về hai khối lượng khác nhau chứ không phải hai mức giá khác nhau. Một bên tính ba góc nền trắng với một vòng sửa, bên kia tính năm góc có bối cảnh, ba vòng sửa và giao kèm file gốc. Muốn so được thì phải đặt hai báo giá trên cùng một danh sách hạng mục.'),
            ('Giá dựng 3D rẻ hơn chụp ảnh thật không?',
             'Không phải luôn. Một món hàng đã có sản phẩm mẫu trong tay, chỉ cần vài ảnh nền trắng thì chụp thật thường nhanh và rẻ hơn. Dựng 3D thắng ở nhóm việc khác: món chưa sản xuất, cần nhiều phiên bản màu, cần hình cắt lộ bên trong, hoặc cần dùng lại mô hình cho nhiều chiến dịch sau đó.'),
            ('Thỏa thuận về số vòng sửa nên ghi thế nào?',
             'Ghi rõ bao nhiêu vòng, mỗi vòng gồm những gì, và việc gì tính là việc mới. Sửa màu, sửa cường độ đèn và sửa bố cục nhỏ nền nằm trong vòng sửa. Đổi góc camera, thêm phiên bản bao bì hay đổi thiết kế sản phẩm là việc mới. Không ghi ra thì chính chỗ này là nơi hai bên mất lòng nhau.'),
        ],
        "body": """
<p class="lead">Báo giá dựng 3D sản phẩm không có một con số chung, vì nó được bóc theo bốn thứ đo được: số hình phải giao, độ phức tạp của món hàng, mức hoàn thiện của hình cuối, và số vòng sửa hai bên chấp nhận trước khi dừng. Ai đưa ra con số ngay sau khi nghe tên sản phẩm là đang đoán, và phần đoán đó luôn được cộng vào giá bạn trả.</p>

<p>Bài này viết cho người sắp đi hỏi giá: cách một báo giá dựng hình 3D được bóc ra thành hạng mục, bạn cần gửi gì để nhận một con số có cơ sở, vì sao hai nơi báo lệch nhau nhiều lần, chỗ nào cắt được chi phí và chỗ nào cắt vào là hỏng việc. Chúng tôi không nêu con số cho một món cụ thể, vì giá đổi theo từng trường hợp, nhưng sẽ nói thật các thành phần tạo nên nó.</p>

<h2>Báo giá dựng 3D sản phẩm được bóc theo những phần nào</h2>

<p>Một báo giá đáng tin gần như luôn tách ít nhất hai khối: tiền dựng món hàng, trả một lần, và tiền cho từng hình giao. Hiểu đúng hai khối này là bạn đã đọc được phần lớn báo giá.</p>

<h3>Số hình giao và tỉ lệ khung</h3>
<p>Một góc chính diện nền trắng khác hẳn năm góc có bối cảnh, và cùng một góc xuất ba tỉ lệ khung cho website, sàn thương mại điện tử và bài đăng dọc thì vẫn là ba lần dựng bố cục, không phải một. Hãy đếm số ảnh thật sự sẽ dùng, kèm nơi nó xuất hiện, trước khi hỏi giá.</p>

<h3>Độ phức tạp của món hàng</h3>
<p>Một hủ kem hình trụ có nhãn dán là một mức công việc. Một thiết bị có khứa, lưới thông hơi, chữ nổi, cảm ứng và phần lắp ghép là mức khác hẳn. Chi tiết nhỏ lại là chỗ tốn thời gian nhất, vì mắt người nhìn vào đó để quyết định hình thật hay giả.</p>

<h3>Mức hoàn thiện của hình cuối</h3>
<p>Hình để duyệt nội bộ, hình cho trang bán hàng, và hình làm key visual chính của một chiến dịch là ba mức yêu cầu khác nhau về ánh sáng, về độ sạch bề mặt và về thời gian hậu kỳ. Nói rõ mức bạn cần giúp bên nhận việc không báo theo mức cao nhất cho an toàn.</p>

<h3>Số vòng sửa đã bao gồm</h3>
<p>Đây là dòng hay bị bỏ trống và cũng là dòng gây tranh chấp nhiều nhất. Hai vòng sửa cho mỗi góc là mức thông thường, và đi kèm một định nghĩa rõ ràng về thứ gì tính là sửa, thứ gì tính là việc mới.</p>

<h2>Bốn dạng việc hay bị gộp vào cùng một câu hỏi giá</h2>

<p>Phần lớn các cuộc hỏi giá bắt đầu bằng một câu chung: dựng 3D món này bao nhiêu. Nhưng bốn dạng dưới đây có khối lượng khác nhau rất xa, nên câu trả lời cũng khác.</p>

<div class="table-wrap">
<table>
<thead><tr><th>Dạng việc</th><th>Việc chính</th><th>Khối lượng tương đối</th><th>Phù hợp khi</th></tr></thead>
<tbody>
<tr><td>Ảnh nền trắng</td><td>Dựng món, đèn sạch, nhiều góc</td><td>Thấp nhất trên mỗi ảnh</td><td>Cần bộ ảnh cho sàn và website</td></tr>
<tr><td>Ảnh có bối cảnh</td><td>Thêm tiểu cảnh, vật liệu, đèn theo câu chuyện</td><td>Trung bình tới cao</td><td>Cần hình truyền thông, hình mùa vụ</td></tr>
<tr><td>Hình cắt lớp và chú thích</td><td>Tách linh kiện, dựng phần bên trong</td><td>Cao, phụ thuộc bản vẽ</td><td>Giải thích công nghệ, hồ sơ kỹ thuật</td></tr>
<tr><td>Clip ngắn hoặc TVC</td><td>Thêm chuyển động, nhịp cắt, âm thanh</td><td>Nhảy bậc so với ảnh tĩnh</td><td>Cần vài giây cho quảng cáo</td></tr>
</tbody>
</table>
</div>

<p>Dòng cuối cần đọc thật kỹ. Một clip sáu giây không bằng sáu ảnh tĩnh, vì mỗi giây là hai mươi bốn tới ba mươi khung và mọi sai sót nhỏ ở vật liệu đều bị nhân lên theo thời lượng. Các mốc duyệt của một shot động nằm trong bài <a href="blog-quy-trinh-mot-shot-tvc.html">quy trình dựng TVC 3D</a>, còn phần giao nhận của nhóm ảnh tĩnh được viết kỹ hơn trong bài <a href="blog-dich-vu-render-3d-san-pham.html">dịch vụ render 3D sản phẩm</a>.</p>

<h2>Bạn cần gửi gì để nhận báo giá có cơ sở</h2>

<p>Gửi thiếu đầu vào thì bên nhận việc buộc phải báo theo trường hợp xấu nhất, và bạn là người trả phần dự phòng đó. Dưới đây là bộ tối thiểu chúng tôi hỏi trước khi báo lại một con số.</p>

<ul>
<li>Bản vẽ kỹ thuật hoặc số đo ba chiều của món hàng, ở định dạng bất kỳ bên bạn đang có, kể cả ảnh chụp bản vẽ giấy.</li>
<li>Ảnh chụp món thật từ sáu hướng, cộng ảnh cận các chi tiết nhỏ như nút, khứa, đường ghép.</li>
<li>File bao bì và nhãn ở dạng vector, kèm mã màu in và font.</li>
<li>Danh sách ảnh cần giao, ghi rõ tỉ lệ khung và nơi mỗi ảnh sẽ xuất hiện.</li>
<li>Một câu nói rõ hình dùng để duyệt nội bộ, để bán hàng, hay để làm key visual.</li>
<li>Ba tới năm ảnh tham chiếu phong cách, kèm một câu nói rõ bạn thích điểm nào ở mỗi ảnh.</li>
<li>Số phiên bản màu hoặc số dung tích của cùng dòng sản phẩm, nếu có.</li>
<li>Mốc thời gian thật, gồm cả ngày duyệt nội bộ chứ không chỉ ngày chạy chiến dịch.</li>
<li>Ai là người duyệt cuối, và có bao nhiêu người có quyền yêu cầu sửa.</li>
</ul>

<p>Dòng cuối trông như chuyện hành chính nhưng ảnh hưởng tới giá nhiều hơn người ta tưởng. Một người duyệt và năm người duyệt là hai khối lượng sửa khác nhau.</p>

<figure>
  <img src="assets/vplas-ban-ve-kich-thuoc-3d.jpg" alt="Bản vẽ kích thước ba chiều của thiết bị VPLAS dùng làm đầu vào để báo giá dựng 3D sản phẩm" loading="lazy" width="1600" height="900">
  <figcaption><strong>Đây là thứ biến một con số đoán thành một con số có cơ sở.</strong> Có bản vẽ kèm số đo, bên nhận việc đếm được khối lượng dựng và bớt được phần dự phòng. Xem trọn bộ hình ở <a href="du-an-vplas.html">dự án render thiết bị VPLAS</a>.</figcaption>
</figure>

<h2>Vì sao hai nơi báo giá lệch nhau nhiều lần</h2>

<p>Khi hai báo giá cho cùng một món lệch nhau gấp mấy lần, lý do thường không nằm ở đơn giá. Nó nằm ở bốn chỗ sau.</p>

<p><strong style="color:#fff;">Hai bên đang đếm số hình khác nhau.</strong> Một bên hiểu là ba góc, bên kia hiểu là ba góc nhân ba tỉ lệ khung. Cách chữa là gửi đúng một danh sách ảnh cho mọi nơi bạn hỏi.</p>

<p><strong style="color:#fff;">Mức hoàn thiện được hiểu khác nhau.</strong> Ảnh đủ dùng cho trang bán hàng và ảnh làm key visual đứng đầu một chiến dịch cách nhau khá xa ở khâu ánh sáng và hậu kỳ. Nếu việc của bạn thuộc mức sau, bài <a href="blog-thue-studio-3d-lam-key-visual.html">thuê studio 3D làm key visual</a> liệt kê những gì cần gửi kèm để báo giá không bị đội lên vì phải đoán.</p>

<p><strong style="color:#fff;">Số vòng sửa không được ghi.</strong> Báo giá thấp thường đã ngầm cắt phần này xuống một vòng, và phần còn lại sẽ quay về dạng phí phát sinh.</p>

<p><strong style="color:#fff;">Quyền sử dụng và file gốc không đồng nhất.</strong> Giao ảnh cuối khác với giao kèm file dựng để bạn tái sử dụng về sau. Hỏi rõ ngay từ đầu, vì đòi sau khi đã chốt giá là rất khó.</p>

<blockquote><p>Một báo giá rẻ hơn chưa chắc là rẻ. Phần lớn trường hợp nó đang mô tả một khối lượng nhỏ hơn, và phần thiếu sẽ xuất hiện lại ở giữa dự án với một cái tên khác.</p></blockquote>

<p>Khoảng lệch giữa freelancer, studio và agency cũng nằm ở nhóm nguyên nhân này nhiều hơn là ở tay nghề. Cách so ba nhóm đó trên cùng một bảng được viết trong bài <a href="blog-studio-3d-chon-the-nao.html">studio 3D là gì và chọn thế nào</a>, phần so trong nước với nước ngoài nằm ở bài <a href="blog-studio-3d-tai-viet-nam.html">studio 3D tại Việt Nam</a>, còn nếu việc của bạn là một chương trình chứ không phải một món hàng thì bài <a href="blog-phoi-canh-su-kien-3d.html">phối cảnh sự kiện 3D</a> đi đúng vào nhóm đó.</p>

<h2>Chỗ cắt được chi phí và chỗ không nên cắt</h2>

<p>Ngân sách có hạn là chuyện bình thường. Vấn đề là cắt đúng chỗ thì hình vẫn dùng được, cắt sai chỗ thì phải làm lại.</p>

<h3>Ba chỗ cắt được</h3>
<ul>
<li>Giảm số góc ở vòng đầu, giữ lại mô hình để thêm góc sau khi hình đầu chứng minh được hiệu quả.</li>
<li>Thay bối cảnh phức tạp bằng nền đơn sắc có đèn tốt, nhóm ảnh này sống lâu hơn và đỡ lỗi thời.</li>
<li>Tự chuẩn bị đầu vào cho đủ và gọn, vì phần thời gian bên nhận việc phải bỏ ra để đoán đều nằm trong giá.</li>
</ul>

<h3>Ba chỗ không nên cắt</h3>
<ul>
<li>Số vòng sửa. Cắt xuống một vòng thường đổi thành phí phát sinh hoặc thành một bộ hình không ai hài lòng.</li>
<li>Độ chính xác của hình so với món thật. Hình đẹp hơn hàng thật là đường ngắn dẫn tới đổi trả và mất lòng tin.</li>
<li>Khâu chốt màu với mẫu in thật, nếu bao bì là phần nhận diện chính của sản phẩm.</li>
</ul>

<p>Nếu bạn ra hình thường xuyên, có một hướng thứ ba đáng tính: giữ một người trong nhà làm được phần dựng khối và các ảnh nền trắng, còn thuê ngoài phần key visual. Đầu ra cụ thể của hướng này được liệt kê trong bài <a href="blog-khoa-hoc-dung-hinh-san-pham.html">khoá học dựng hình sản phẩm</a>, phần máy móc cần cho người làm trong nhà được bóc theo giai đoạn trong bài <a href="blog-cau-hinh-may-hoc-blender.html">cấu hình máy học Blender</a> để không mua thừa ngay từ đầu, và phần danh mục dịch vụ chúng tôi đang nhận nằm ở trang <a href="dich-vu.html">dịch vụ 3D cho thương hiệu</a>.</p>

<h2>Dấu hiệu một báo giá chưa đáng tin</h2>

<p>Không phải dấu hiệu nào cũng là lỗi cố ý. Phần lớn chỉ là báo vội. Nhưng gặp những điểm này thì bạn nên hỏi thêm trước khi chốt.</p>

<ul>
<li>Báo một con số duy nhất, không tách phần dựng món và phần từng ảnh.</li>
<li>Không hỏi bản vẽ, không hỏi số đo, không hỏi nơi ảnh sẽ dùng.</li>
<li>Không ghi số vòng sửa, hoặc ghi sửa không giới hạn, vì điều đó không tồn tại trên thực tế.</li>
<li>Cam kết tiến độ rất ngắn trước khi xem đầu vào.</li>
<li>Portfolio chỉ có ảnh cuối, không có bất kỳ dấu vết nào của quy trình và các vòng duyệt.</li>
<li>Không nói gì về quyền sử dụng hình và việc có giao file gốc hay không.</li>
</ul>

<p>Ở chiều ngược lại, cũng nên nói thật một điều: người hỏi giá mang theo một danh sách ảnh rõ ràng và một mốc thời gian thật luôn nhận được báo giá tốt hơn. Không phải vì được ưu đãi, mà vì bên nhận việc không còn phải cộng phần rủi ro vào con số.</p>

<p>Muốn xem chúng tôi giao những gì trong thực tế trước khi hỏi giá thì các bộ ở trang <a href="du-an-san-pham.html">dự án render 3D sản phẩm</a> là chỗ nên bắt đầu, trong đó <a href="du-an-khoa-cua-thong-minh.html">bộ hình khoá cửa thông minh</a> là ví dụ của một món nhiều linh kiện cần cả ảnh nền trắng và hình cắt lớp.</p>

<h2>Câu hỏi thường gặp về báo giá dựng 3D sản phẩm</h2>

<p class="faq-q">Báo giá dựng 3D sản phẩm thường tính theo hình hay theo sản phẩm?</p>
<p>Phổ biến nhất là tính theo hai phần cộng lại: một phần cho việc dựng món hàng, trả một lần vì mô hình dùng lại được cho mọi góc, và một phần cho từng hình giao. Vì vậy ảnh thứ nhất luôn đắt nhất và ảnh thứ năm rẻ hơn nhiều. Một báo giá chỉ đưa một con số gọn cho cả gói thì bạn nên hỏi tách hai phần này ra.</p>

<p class="faq-q">Chưa có bản vẽ kỹ thuật thì có báo giá được không?</p>
<p>Được, nhưng con số sẽ rộng hơn và thường kèm phần dự phòng. Thay cho bản vẽ, bạn gửi ảnh chụp món thật từ sáu hướng kèm số đo ba chiều và ảnh cận các chi tiết nhỏ. Ảnh điện thoại là đủ, miễn là thấy rõ đường nối giữa các mảng và chất liệu bề mặt.</p>

<p class="faq-q">Vì sao hai nơi báo giá lệch nhau nhiều lần cho cùng một món?</p>
<p>Thường vì hai báo giá đang nói về hai khối lượng khác nhau chứ không phải hai mức giá khác nhau. Một bên tính ba góc nền trắng với một vòng sửa, bên kia tính năm góc có bối cảnh, ba vòng sửa và giao kèm file gốc. Muốn so được thì phải đặt hai báo giá trên cùng một danh sách hạng mục.</p>

<p class="faq-q">Giá dựng 3D rẻ hơn chụp ảnh thật không?</p>
<p>Không phải luôn. Một món hàng đã có sản phẩm mẫu trong tay, chỉ cần vài ảnh nền trắng thì chụp thật thường nhanh và rẻ hơn. Dựng 3D thắng ở nhóm việc khác: món chưa sản xuất, cần nhiều phiên bản màu, cần hình cắt lộ bên trong, hoặc cần dùng lại mô hình cho nhiều chiến dịch sau đó.</p>

<p class="faq-q">Thỏa thuận về số vòng sửa nên ghi thế nào?</p>
<p>Ghi rõ bao nhiêu vòng, mỗi vòng gồm những gì, và việc gì tính là việc mới. Sửa màu, sửa cường độ đèn và sửa bố cục nhỏ nền nằm trong vòng sửa. Đổi góc camera, thêm phiên bản bao bì hay đổi thiết kế sản phẩm là việc mới. Không ghi ra thì chính chỗ này là nơi hai bên mất lòng nhau.</p>

<hr class="hr">

<p>Nếu bạn đang cần một con số cho món của mình, gửi cho chúng tôi bản vẽ hoặc ảnh mẫu kèm danh sách ảnh cần giao và nơi ảnh sẽ xuất hiện. Chúng tôi báo lại theo từng hạng mục thay vì một con số gọn, và nói thẳng nếu chụp thật là lựa chọn hợp hơn cho trường hợp của bạn. Còn nếu bạn muốn tự làm được phần này, hai hệ ở trang <a href="khoa-hoc.html">khoá học 3D Blender</a> ghi rõ đầu ra từng tuần, và <a href="cam-nang.html">cẩm nang học Blender</a> nói thật những việc một người mới làm được và chưa nên nhận.</p>
""",
    },
    {
        "slug": "studio-3d-tai-viet-nam",
        "title": "Studio 3D tại Việt Nam: thuê trong nước được gì",
        "desc": "Studio 3D tại Việt Nam mạnh ở đâu, yếu ở đâu, và khi nào nên thuê trong nước thay vì thuê nước ngoài. Kèm bảng so sánh và bộ câu hỏi nên hỏi trước khi ký.",
        "tag": "Dịch vụ",
        "date": "2026-11-04",
        "date_vn": "04/11/2026",
        "read": "12 phút đọc",
        "thumb": "assets/blog-thumb-studio-3d-tai-viet-nam.webp",
        "faq": [
            ('Thuê studio 3D tại Việt Nam có rẻ hơn thuê nước ngoài không?',
             'Thường là rẻ hơn ở cùng một khối lượng, nhưng đó không phải lý do chính nên chọn. Lý do chính là cùng múi giờ, cùng ngôn ngữ và khả năng cầm được sản phẩm mẫu thật. Khoảng chênh lệch giá là ước lượng theo thị trường và thay đổi theo từng loại việc, nên đừng lấy nó làm căn cứ duy nhất để quyết định.'),
            ('Studio 3D trong nước có làm được hình đạt chuẩn quảng cáo quốc tế không?',
             'Có, ở nhóm việc họ đã làm nhiều. Phần mềm, thư viện vật liệu và máy render ngày nay gần như giống nhau ở mọi nơi, nên khác biệt nằm ở số lần một nhóm đã làm đúng loại sản phẩm của bạn. Hãy xem portfolio theo nhóm sản phẩm chứ không xem theo tổng số dự án.'),
            ('Nên chọn freelancer, studio nhỏ hay agency lớn?',
             'Tùy quy mô việc và mức rủi ro bạn chịu được. Freelancer hợp với một tới ba hình và yêu cầu rõ. Studio nhỏ hợp với bộ hình nhiều góc, có lịch duyệt và cần người thay thế khi một người bận. Agency hợp khi hình chỉ là một phần của chiến dịch lớn cần điều phối nhiều hạng mục.'),
            ('Làm việc từ xa với studio 3D ở tỉnh khác có ổn không?',
             'Ổn, với điều kiện chốt được ba thứ ngay từ đầu: một kênh trao đổi duy nhất, một lịch duyệt có ngày cụ thể, và cách gửi sản phẩm mẫu nếu món hàng cần nhìn thật. Phần lớn trục trặc trong các dự án từ xa đến từ việc phản hồi nằm rải rác ở nhiều nơi, không phải từ khoảng cách địa lý.'),
            ('Studio 3D có giữ file gốc của dự án không?',
             'Mặc định của phần lớn nơi là giao hình cuối, còn file dựng thì giữ lại. Nếu bạn muốn dùng lại mô hình cho các chiến dịch sau thì phải ghi điều đó vào hợp đồng từ đầu, vì đòi sau khi chốt giá rất khó và thường phải trả thêm một khoản không nhỏ.'),
        ],
        "body": """
<p class="lead">Studio 3D tại Việt Nam ngày nay dùng cùng bộ phần mềm, cùng thư viện vật liệu và cùng chuẩn kỹ thuật với các nơi ở nước ngoài. Thứ bạn thật sự mua khi thuê trong nước là ba thứ khác: cùng múi giờ để duyệt trong ngày, cùng ngôn ngữ để nói rõ cái sai, và khả năng cầm được sản phẩm mẫu thật trước khi dựng. Nếu việc của bạn cần ba thứ đó, thuê trong nước gần như luôn hợp hơn.</p>

<p>Bài này viết cho người đang đi tìm nơi làm hình: cách phân biệt ba nhóm nhà cung cấp trong nước, khi nào nên thuê studio 3D làm key visual thay vì làm ảnh lẻ, những điểm yếu có thật của thị trường trong nước, và bộ câu hỏi nên hỏi trước khi ký. Chúng tôi là một studio 3D ở Việt Nam nên có phần thiên vị, vì vậy phần nhược điểm sẽ được viết thẳng chứ không né.</p>

<h2>Studio 3D tại Việt Nam khác gì so với thuê ngoài nước</h2>

<p>Khoảng mười năm trước, câu trả lời nằm ở công nghệ. Bây giờ thì không. Blender, Cycles, thư viện vật liệu và máy render đám mây đều có sẵn cho mọi người ở mọi nơi, nên khoảng cách kỹ thuật thuần túy đã hẹp lại rất nhiều.</p>

<p>Khoảng cách còn lại nằm ở vận hành. Một vòng duyệt với đối tác lệch sáu tới bảy múi giờ thường mất trọn một ngày làm việc, vì bạn gửi phản hồi lúc chiều thì bên kia mới bắt đầu buổi sáng. Cùng một vòng duyệt đó với một nhóm trong nước có thể xong trong vài giờ. Với dự án ba vòng duyệt thì khác biệt là vài ngày, với dự án mười vòng thì khác biệt là vài tuần.</p>

<p>Thứ hai là ngôn ngữ. Mô tả một cái sai về ánh sáng bằng tiếng mẹ đẻ chính xác hơn nhiều so với mô tả bằng ngoại ngữ. Câu nói kiểu nhìn hơi nặng, hơi bị cũ, hơi giống hàng chợ là những phản hồi rất thật mà rất khó dịch.</p>

<p>Thứ ba là sản phẩm mẫu. Nhiều loại hàng chỉ dựng đúng được khi có món thật trong tay để soi bề mặt, đo chi tiết và chốt màu dưới đèn thật. Gửi một món hàng đi nước ngoài vừa chậm vừa tốn, và nhiều mặt hàng không gửi được.</p>

<h2>Ba nhóm nhà cung cấp trong nước và việc hợp với từng nhóm</h2>

<p>Gọi chung là studio 3D nhưng thị trường trong nước có ít nhất ba nhóm, với cách tính giá và mức rủi ro khác hẳn nhau.</p>

<div class="table-wrap">
<table>
<thead><tr><th>Nhóm</th><th>Mạnh ở</th><th>Rủi ro chính</th><th>Hợp với việc</th></tr></thead>
<tbody>
<tr><td>Freelancer</td><td>Giá gọn, phản hồi nhanh, linh hoạt</td><td>Một người bận là cả việc dừng</td><td>Một tới ba hình, yêu cầu đã rõ</td></tr>
<tr><td>Studio nhỏ</td><td>Có quy trình duyệt, có người thay thế</td><td>Nhận quá nhiều việc cùng lúc</td><td>Bộ hình nhiều góc, có lịch chiến dịch</td></tr>
<tr><td>Agency lớn</td><td>Điều phối nhiều hạng mục, hồ sơ đầy đủ</td><td>Chi phí quản lý cộng vào giá</td><td>Chiến dịch lớn, nhiều kênh cùng chạy</td></tr>
<tr><td>Đội trong nhà</td><td>Hiểu sản phẩm, làm được việc nhỏ hằng tuần</td><td>Khó đạt mức key visual ngay</td><td>Thương hiệu ra hình liên tục quanh năm</td></tr>
</tbody>
</table>
</div>

<p>Dòng cuối đáng chú ý với các thương hiệu ra hình đều đặn. Giữ một người trong nhà lo phần ảnh nền trắng và ảnh biến thể, rồi thuê ngoài phần hình chủ đạo, thường tiết kiệm hơn thuê ngoài toàn bộ. Cách so ba nhóm đầu trên cùng một bảng tiêu chí được viết kỹ hơn trong bài <a href="blog-studio-3d-chon-the-nao.html">studio 3D là gì và chọn thế nào</a>, còn nếu bạn muốn dựng đội trong nhà thì đầu ra từng giai đoạn nằm ở bài <a href="blog-khoa-hoc-dung-hinh-san-pham.html">khoá học dựng hình sản phẩm</a>.</p>

<figure>
  <img src="assets/locphuc-10-nam-store-concept.webp" alt="Phối cảnh 3D concept cửa hàng Lộc Phúc dựng trong Blender để duyệt trước khi thi công" loading="lazy" width="1800" height="1013">
  <figcaption><strong>Duyệt trên hình trước, thi công sau.</strong> Phối cảnh concept cửa hàng dựng để các bên chốt bố cục và vật liệu khi chưa có gì được dựng ngoài đời. Xem trọn bộ ở <a href="du-an-locphuc-10-nam.html">dự án Lộc Phúc 10 năm</a>.</figcaption>
</figure>

<h2>Khi nào nên thuê studio 3D làm key visual</h2>

<p>Key visual là hình chủ đạo của một chiến dịch, thứ xuất hiện trên biển lớn, trên trang chủ và trên bài chạy quảng cáo. Nó khác ảnh sản phẩm thông thường ở chỗ phải chịu được việc phóng to, phải đọc được khi thu nhỏ và phải đứng vững cạnh các thương hiệu khác trong cùng một không gian. Phần brief, số vòng duyệt và danh sách kiểm tra trước khi gửi yêu cầu được bóc riêng trong bài <a href="blog-thue-studio-3d-lam-key-visual.html">thuê studio 3D làm key visual</a>.</p>

<h3>Ba trường hợp nên thuê ngoài</h3>
<ul>
<li>Sản phẩm chưa sản xuất xong nhưng chiến dịch đã có ngày chạy. Dựng 3D là cách duy nhất có hình trước khi có hàng.</li>
<li>Cần nhiều phiên bản màu, nhiều dung tích hoặc nhiều kiểu bao bì từ cùng một bố cục. Chụp thật phải làm lại từ đầu mỗi lần, mô hình 3D thì đổi vật liệu rồi render lại.</li>
<li>Hình phải dùng được ở cả khổ dọc, khổ ngang và khổ vuông. Dựng một cảnh 3D rồi cắt nhiều tỉ lệ rẻ hơn nhiều so với tổ chức ba buổi chụp.</li>
</ul>

<h3>Hai trường hợp nên cân nhắc lại</h3>
<ul>
<li>Món hàng đã có sẵn, chỉ cần vài ảnh nền trắng đơn giản. Chụp thật thường nhanh hơn và giống thật hơn.</li>
<li>Ngân sách chỉ đủ cho một vòng sửa. Key visual gần như luôn cần ít nhất hai vòng, và cắt chỗ này là cắt vào thứ quyết định chất lượng cuối.</li>
</ul>

<p>Cách tính tiền cho hai nhóm việc này khác nhau rõ rệt, và cả hai đều được bóc theo hạng mục chứ không theo một con số gọn. Phần bóc hạng mục nằm trong bài <a href="blog-bao-gia-dung-3d-san-pham.html">báo giá dựng 3D sản phẩm</a>, còn các mốc giao nhận của một bộ ảnh tĩnh thì ở bài <a href="blog-dich-vu-render-3d-san-pham.html">dịch vụ render 3D sản phẩm</a>.</p>

<blockquote><p>Thuê trong nước hay thuê nước ngoài không phải câu hỏi về chất lượng nữa. Nó là câu hỏi về số vòng duyệt bạn cần và tốc độ bạn cần chúng quay vòng.</p></blockquote>

<h2>Những điểm yếu có thật của studio 3D trong nước</h2>

<p>Phần này nên nói thẳng, vì người đi thuê gặp đủ rồi và không ai được lợi khi nó bị giấu đi.</p>

<p><strong style="color:#fff;">Nhận quá nhiều việc cùng lúc.</strong> Đây là vấn đề phổ biến nhất ở nhóm freelancer và studio nhỏ. Việc chồng việc dẫn tới trễ lịch và tới những vòng sửa làm cho xong. Cách phòng là hỏi thẳng lịch hiện tại và yêu cầu ghi ngày giao từng mốc vào hợp đồng.</p>

<p><strong style="color:#fff;">Portfolio không khớp với việc của bạn.</strong> Một nhóm giỏi dựng nội thất chưa chắc dựng tốt đồ kim loại bóng hay chất lỏng. Hãy xem phần portfolio đúng nhóm sản phẩm của bạn, và nếu không có thì hỏi xem họ đã làm chất liệu đó bao giờ chưa.</p>

<p><strong style="color:#fff;">Quy trình duyệt không rõ ràng.</strong> Nhiều nơi làm tốt phần kỹ thuật nhưng không có bước duyệt bố cục trước khi render. Hậu quả là bạn chỉ thấy hình ở bước cuối, khi sửa đã rất tốn.</p>

<p><strong style="color:#fff;">Không nói gì về quyền sử dụng và file gốc.</strong> Phần này hay bị bỏ qua cho tới khi bạn cần dùng lại mô hình cho chiến dịch sau. Hỏi và ghi rõ ngay từ đầu.</p>

<h2>Bộ câu hỏi nên hỏi trước khi ký</h2>

<p>Danh sách dưới đây dùng được cho cả ba nhóm nhà cung cấp. Một nơi làm việc chỉn chu sẽ trả lời được hết trong một buổi trao đổi.</p>

<ul>
<li>Đã làm nhóm sản phẩm và nhóm chất liệu giống của tôi chưa, cho xem hai ví dụ.</li>
<li>Quy trình có bước duyệt bố cục và duyệt ánh sáng trước khi render không.</li>
<li>Bao nhiêu vòng sửa đã nằm trong giá, và thứ gì tính là việc mới.</li>
<li>Ai là người trực tiếp làm, và nếu người đó bận thì ai thay.</li>
<li>Giao hình ở định dạng nào, độ phân giải nào, có giao bản cắt nhiều tỉ lệ không.</li>
<li>File dựng gốc có được giao không, nếu có thì tính thêm bao nhiêu.</li>
<li>Quyền sử dụng hình trong bao lâu và trên những kênh nào.</li>
<li>Nếu cần sản phẩm mẫu thì gửi về đâu, ai chịu chi phí vận chuyển.</li>
<li>Lịch hiện tại đang nhận bao nhiêu việc, ngày sớm nhất bắt đầu được là ngày nào.</li>
</ul>

<p>Hai câu cuối trông như thủ tục nhưng lại là nơi phần lớn dự án trượt tiến độ. Nếu việc của bạn là một chương trình chứ không phải một món hàng, bộ câu hỏi cần thêm phần mặt bằng và hạng mục thi công, viết trong bài <a href="blog-phoi-canh-su-kien-3d.html">phối cảnh sự kiện 3D</a>. Còn nếu đầu ra là vài giây chuyển động, các mốc duyệt lại khác hẳn và nằm ở bài <a href="blog-quy-trinh-mot-shot-tvc.html">quy trình dựng TVC 3D</a>.</p>

<h2>Cách làm việc từ xa cho gọn</h2>

<p>Phần lớn khách của một studio 3D ở Việt Nam không ngồi cùng thành phố, và điều đó hoàn toàn bình thường nếu ba thứ sau được chốt trong tuần đầu.</p>

<h3>Một kênh trao đổi duy nhất</h3>
<p>Phản hồi nằm rải ở tin nhắn riêng, nhóm chat và thư điện tử là nguyên nhân số một của việc sửa sai chỗ. Chọn một nơi, mọi phản hồi ghi vào đó, kể cả phản hồi nói miệng trong cuộc gọi.</p>

<h3>Lịch duyệt có ngày cụ thể</h3>
<p>Không phải duyệt khi nào xong, mà là ngày nào duyệt bố cục, ngày nào duyệt ánh sáng, ngày nào duyệt hình cuối. Có ngày thì cả hai bên biết mình đang chậm hay đúng hẹn.</p>

<h3>Một người duyệt cuối</h3>
<p>Nhiều người góp ý là tốt, nhưng phải có một người gom lại và chốt. Năm người cùng quyền yêu cầu sửa là cách chắc chắn nhất để một bộ hình đi lòng vòng.</p>

<p>Với các dự án dài, chúng tôi thường gửi hình xám chưa có vật liệu ở vòng đầu. Nhìn thì đơn sơ nhưng chính bước đó giúp chốt bố cục trước khi tốn giờ render, và giảm được phần lớn các vòng sửa nặng về sau.</p>

<h2>Vậy nên thuê studio 3D tại Việt Nam khi nào</h2>

<p>Gọn lại thành bốn trường hợp: khi bạn cần nhiều vòng duyệt và cần chúng quay vòng trong ngày, khi món hàng cần được cầm thật để dựng đúng, khi phản hồi của bạn khó diễn đạt bằng ngoại ngữ, và khi bạn muốn giữ quan hệ làm việc dài hạn để lần sau không phải giải thích lại từ đầu. Nếu việc của bạn không rơi vào bốn nhóm này, thuê ở đâu cũng được, và lúc đó hãy chọn theo portfolio chứ đừng chọn theo địa lý.</p>

<h2>Câu hỏi thường gặp về studio 3D tại Việt Nam</h2>

<p class="faq-q">Thuê studio 3D tại Việt Nam có rẻ hơn thuê nước ngoài không?</p>
<p>Thường là rẻ hơn ở cùng một khối lượng, nhưng đó không phải lý do chính nên chọn. Lý do chính là cùng múi giờ, cùng ngôn ngữ và khả năng cầm được sản phẩm mẫu thật. Khoảng chênh lệch giá là ước lượng theo thị trường và thay đổi theo từng loại việc, nên đừng lấy nó làm căn cứ duy nhất để quyết định.</p>

<p class="faq-q">Studio 3D trong nước có làm được hình đạt chuẩn quảng cáo quốc tế không?</p>
<p>Có, ở nhóm việc họ đã làm nhiều. Phần mềm, thư viện vật liệu và máy render ngày nay gần như giống nhau ở mọi nơi, nên khác biệt nằm ở số lần một nhóm đã làm đúng loại sản phẩm của bạn. Hãy xem portfolio theo nhóm sản phẩm chứ không xem theo tổng số dự án.</p>

<p class="faq-q">Nên chọn freelancer, studio nhỏ hay agency lớn?</p>
<p>Tùy quy mô việc và mức rủi ro bạn chịu được. Freelancer hợp với một tới ba hình và yêu cầu rõ. Studio nhỏ hợp với bộ hình nhiều góc, có lịch duyệt và cần người thay thế khi một người bận. Agency hợp khi hình chỉ là một phần của chiến dịch lớn cần điều phối nhiều hạng mục.</p>

<p class="faq-q">Làm việc từ xa với studio 3D ở tỉnh khác có ổn không?</p>
<p>Ổn, với điều kiện chốt được ba thứ ngay từ đầu: một kênh trao đổi duy nhất, một lịch duyệt có ngày cụ thể, và cách gửi sản phẩm mẫu nếu món hàng cần nhìn thật. Phần lớn trục trặc trong các dự án từ xa đến từ việc phản hồi nằm rải rác ở nhiều nơi, không phải từ khoảng cách địa lý.</p>

<p class="faq-q">Studio 3D có giữ file gốc của dự án không?</p>
<p>Mặc định của phần lớn nơi là giao hình cuối, còn file dựng thì giữ lại. Nếu bạn muốn dùng lại mô hình cho các chiến dịch sau thì phải ghi điều đó vào hợp đồng từ đầu, vì đòi sau khi chốt giá rất khó và thường phải trả thêm một khoản không nhỏ.</p>

<hr class="hr">

<p>Nếu bạn đang chọn nơi làm hình, gửi cho chúng tôi danh sách ảnh cần giao, nơi ảnh sẽ xuất hiện và ngày duyệt nội bộ. Chúng tôi báo lại theo từng hạng mục và nói thẳng nếu chụp thật hoặc một nhóm khác hợp hơn cho việc của bạn. Muốn xem chúng tôi làm gì trước khi hỏi thì <a href="du-an-san-pham.html">dự án render 3D sản phẩm</a> và <a href="du-an-event.html">dự án phối cảnh sự kiện 3D</a> là chỗ nên bắt đầu, còn danh mục đang nhận nằm ở trang <a href="dich-vu.html">dịch vụ 3D cho thương hiệu</a>.</p>
""",
    },
    {
        "slug": "thue-studio-3d-lam-key-visual",
        "title": "Thuê studio 3D làm key visual: chuẩn bị những gì",
        "desc": "Thuê studio 3D làm key visual cần brief thế nào, qua mấy vòng duyệt, mất bao lâu. Kèm bảng so sánh với chụp thật và danh sách kiểm tra trước khi gửi yêu cầu.",
        "tag": "Dịch vụ",
        "date": "2026-11-06",
        "date_vn": "06/11/2026",
        "read": "12 phút đọc",
        "thumb": "assets/blog-thumb-thue-studio-3d-lam-key-visual.webp",
        "faq": [
            ('Thuê studio 3D làm key visual mất bao lâu?',
             'Với một key visual sản phẩm có bố cục rõ từ đầu, khoảng một tới hai tuần là mức thường gặp, tính từ lúc chốt brief tới lúc giao bản cắt nhiều tỉ lệ. Con số này là ước lượng theo kinh nghiệm và phụ thuộc nhiều nhất vào tốc độ duyệt của phía bạn, không phải vào thời gian render. Nếu cảnh phức tạp, có nhiều sản phẩm trong khung hoặc cần dựng cả không gian xung quanh thì nên tính thêm một tuần.'),
            ('Cần gửi gì cho studio trước khi họ báo giá key visual?',
             'Bốn thứ: nơi hình sẽ xuất hiện kèm kích thước, một hình tham chiếu cho cảm giác muốn có, bản vẽ hoặc kích thước thật của sản phẩm, và ngày bạn cần hình. Thiếu nhóm thứ nhất là nguyên nhân phổ biến nhất của việc phải dựng lại, vì bố cục cho biển ngoài trời và bố cục cho khung vuông trên mạng xã hội không giống nhau.'),
            ('Key visual dựng 3D có cần sản phẩm mẫu thật không?',
             'Không bắt buộc, nhưng rất nên có với hàng kim loại bóng, thủy tinh, chất lỏng hoặc bao bì có hiệu ứng in đặc biệt. Những bề mặt đó khó đoán đúng từ ảnh chụp, và một món mẫu trong tay thường tiết kiệm được cả một vòng sửa. Với hàng nhựa hoặc giấy phẳng màu thì bản vẽ kèm mã màu là đủ.'),
            ('Bao nhiêu vòng sửa là hợp lý cho một key visual?',
             'Hai vòng nằm trong giá là mức thường thấy, cộng một vòng chỉnh nhỏ ở cuối. Điểm quan trọng hơn con số là vòng sửa được đặt ở đâu: nếu bạn chỉ thấy hình lần đầu khi nó đã render xong thì hai vòng cũng không đủ. Hãy yêu cầu một vòng duyệt ở giai đoạn khối xám, trước khi có vật liệu và ánh sáng.'),
            ('Thuê một studio 3D làm cả bộ hình hay chia cho nhiều nơi?',
             'Key visual nên để một nơi làm trọn, vì nó quyết định ánh sáng và tông màu cho mọi hình còn lại. Các hình phụ như ảnh nền trắng, ảnh biến thể màu hay ảnh cắt chi tiết thì chia được, miễn là bên làm phần phụ nhận được file hoặc bảng thông số ánh sáng từ bên làm key visual.'),
        ],
        "body": """
<p class="lead">Thuê studio 3D làm key visual là việc bạn đặt một hình chủ đạo cho cả chiến dịch, không phải đặt một tấm ảnh sản phẩm. Thứ quyết định kết quả nằm ở brief và ở số vòng duyệt, không nằm ở phần mềm hay máy render. Chuẩn bị đúng bốn thứ trước khi gửi yêu cầu là nơi sẽ đặt hình kèm kích thước, hình tham chiếu, kích thước thật của sản phẩm và ngày cần giao.</p>

<p>Bài này viết cho người sắp đi hỏi giá: key visual khác ảnh sản phẩm ở đâu, khi nào dựng 3D hợp hơn chụp thật, một key visual đi qua mấy vòng duyệt, mất bao lâu, và những chỗ dễ trượt khi thuê ngoài. Chúng tôi làm nghề này nên có phần thiên vị, vì vậy phần nên cân nhắc lại sẽ được viết thẳng.</p>

<h2>Key visual khác ảnh sản phẩm thông thường ở đâu</h2>

<p>Ảnh sản phẩm trả lời câu hỏi món này trông thế nào. Key visual trả lời câu hỏi chiến dịch này nói điều gì. Hai mục tiêu đó dẫn tới hai cách dựng khác nhau ngay từ bước bố cục.</p>

<p>Một key visual phải chịu được ba thứ cùng lúc. Nó bị phóng to lên biển lớn nên mọi bề mặt phải chịu được việc nhìn gần. Nó bị thu nhỏ xuống ô vuông trên điện thoại nên hình khối chính phải đọc được khi chỉ còn vài trăm pixel. Và nó phải đứng cạnh thương hiệu khác trong cùng một không gian mà không bị lẫn.</p>

<p>Ảnh sản phẩm thường không cần cả ba. Đó là lý do một bộ ảnh nền trắng rất đẹp vẫn không dùng được làm hình chủ đạo, và cũng là lý do giá của hai nhóm việc này khác nhau rõ rệt.</p>

<h3>Ba thứ một key visual phải có mà ảnh thường không cần</h3>
<ul>
<li>Một khoảng trống đã tính trước cho chữ và logo, ở đúng vị trí mà bộ phận thiết kế sẽ đặt chúng.</li>
<li>Bố cục dựng được ở nhiều tỉ lệ từ cùng một cảnh, thay vì chỉ đúng ở một khổ.</li>
<li>Một hướng ánh sáng đủ mạnh để các hình phụ về sau bám theo được, giữ cho cả bộ hình trông cùng một nhà.</li>
</ul>

<h2>Khi nào nên thuê studio 3D làm key visual</h2>

<p>Dựng 3D không phải lúc nào cũng hợp hơn. Bảng dưới đây so ba cách làm trên cùng một bộ tiêu chí mà người đi thuê thường quan tâm.</p>

<div class="table-wrap">
<table>
<thead><tr><th>Tiêu chí</th><th>Dựng 3D</th><th>Chụp thật</th><th>Kết hợp</th></tr></thead>
<tbody>
<tr><td>Cần hàng mẫu</td><td>Nên có, không bắt buộc</td><td>Bắt buộc, đủ số lượng</td><td>Một món là đủ</td></tr>
<tr><td>Đổi màu, đổi dung tích</td><td>Đổi vật liệu rồi render lại</td><td>Chụp lại từ đầu</td><td>Phần 3D gánh biến thể</td></tr>
<tr><td>Cảnh khó hoặc không có thật</td><td>Dựng được</td><td>Tốn hoặc không làm nổi</td><td>Ghép nền 3D vào hàng thật</td></tr>
<tr><td>Bề mặt phức tạp</td><td>Cần thời gian làm vật liệu</td><td>Giống thật ngay</td><td>Giữ hàng thật cho bề mặt khó</td></tr>
<tr><td>Nhiều tỉ lệ từ một cảnh</td><td>Cắt lại không tốn thêm buổi</td><td>Phải tính trước khi chụp</td><td>Tùy phần nào chiếm khung</td></tr>
<tr><td>Sửa sau khi đã giao</td><td>Mở lại cảnh, sửa được</td><td>Thường phải chụp lại</td><td>Sửa được phần dựng</td></tr>
</tbody>
</table>
</div>

<h3>Ba dấu hiệu nên thuê ngoài phần key visual</h3>
<ul>
<li>Hàng chưa ra khỏi nhà máy nhưng ngày chạy chiến dịch đã chốt. Dựng 3D là cách duy nhất có hình trước khi có hàng.</li>
<li>Một bố cục phải ra nhiều phiên bản màu, nhiều dung tích hoặc nhiều thị trường. Mỗi lần chụp lại là một buổi, mỗi lần render lại là một đêm.</li>
<li>Cảnh cần một không gian không tồn tại hoặc quá tốn để dựng thật, kiểu một sân khấu rộng hay một bối cảnh dải sáng kín.</li>
</ul>

<h3>Hai trường hợp nên cân nhắc lại</h3>
<ul>
<li>Sản phẩm đã có sẵn, chỉ cần một hình chủ đạo đơn giản trên nền phẳng. Một buổi chụp tử tế thường nhanh hơn và rẻ hơn.</li>
<li>Ngân sách chỉ đủ cho một vòng sửa. Key visual gần như luôn cần ít nhất hai, và cắt đúng chỗ này là cắt vào thứ quyết định chất lượng cuối.</li>
</ul>

<p>Nếu bạn còn đang chọn nơi làm, phần phân biệt freelancer, studio nhỏ và agency cùng những điểm yếu có thật của thị trường trong nước nằm ở bài <a href="blog-studio-3d-tai-viet-nam.html">studio 3D tại Việt Nam</a>, còn bộ tiêu chí chọn theo loại việc thì ở bài <a href="blog-studio-3d-chon-the-nao.html">studio 3D là gì và chọn thế nào</a>.</p>

<figure>
  <img src="assets/aston-dbx-goc-cao-key-visual.webp" alt="Key visual 3D Aston Martin DBX nhìn từ góc cao trong bối cảnh dải sáng xanh ngọc, dựng bằng Blender" loading="lazy" width="1800" height="1013">
  <figcaption><strong>Một bối cảnh không có thật, dựng để hình chủ đạo đứng được một mình.</strong> Góc cao và dải sáng chạy quanh xe được tính từ bước khối xám để chừa chỗ cho chữ ở nửa trên. Xem trọn bộ ở <a href="du-an-aston-martin-dbx.html">dự án Aston Martin DBX</a>.</figcaption>
</figure>

<h2>Brief cần có gì để không phải dựng lại</h2>

<p>Phần lớn các lần phải dựng lại từ đầu không đến từ tay nghề mà đến từ một brief thiếu. Bốn nhóm thông tin dưới đây là tối thiểu, và nhóm đầu là nhóm bị bỏ quên nhiều nhất.</p>

<h3>Nơi hình sẽ xuất hiện, kèm kích thước</h3>
<p>Một hình cho biển ngoài trời khổ ngang rất dài và một hình cho ô vuông trên mạng xã hội không thể cùng một bố cục. Hãy liệt kê đủ các nơi sẽ đặt hình ngay từ đầu, kể cả những nơi bạn nghĩ là phụ. Danh sách này quyết định góc máy, nên nó phải có trước khi ai đó bắt đầu dựng.</p>

<h3>Một hình tham chiếu cho cảm giác muốn có</h3>
<p>Không phải để bắt chước, mà để hai bên nói cùng một ngôn ngữ về ánh sáng và tông màu. Một hình tham chiếu kèm một câu giải thích bạn thích chỗ nào thì hiệu quả hơn mười hình không chú thích.</p>

<h3>Kích thước thật và bản vẽ của sản phẩm</h3>
<p>Dựng đúng tỉ lệ là phần không thương lượng được. Bản vẽ kỹ thuật, kích thước ba chiều hoặc ít nhất ảnh chụp sáu mặt kèm một vật chuẩn để đối chiếu. Thiếu phần này thì hình trông sai mà khó chỉ ra sai ở đâu.</p>

<h3>Ngày cần giao và ngày duyệt nội bộ</h3>
<p>Ngày duyệt nội bộ quan trọng hơn ngày giao. Nếu phía bạn cần ba người cùng đồng ý mà không ai chốt được lịch họp, tiến độ sẽ trượt bất kể studio làm nhanh thế nào.</p>

<blockquote><p>Một brief tốt không phải brief dài. Nó là brief nói rõ hình này sẽ bị treo ở đâu, bị thu nhỏ tới mức nào, và ai là người nói câu cuối cùng.</p></blockquote>

<h2>Một key visual đi qua mấy vòng duyệt</h2>

<p>Quy trình dưới đây là cách phần lớn studio làm việc, và cũng là cách chúng tôi làm. Điểm đáng chú ý là vòng đầu cố tình trông đơn sơ.</p>

<h3>Vòng một: khối xám, chưa có vật liệu</h3>
<p>Chỉ hình khối, một nguồn sáng tạm, chưa màu sắc. Mục tiêu duy nhất là chốt bố cục, góc máy và khoảng trống cho chữ. Nhiều khách thấy hình xám thì sốt ruột, nhưng đây là vòng rẻ nhất để sửa. Đổi góc máy ở bước này mất vài giờ, đổi ở bước đã render xong mất vài ngày.</p>

<h3>Vòng hai: vật liệu và ánh sáng</h3>
<p>Bề mặt, màu, phản chiếu và hướng sáng chính. Đây là vòng dài nhất và cũng là vòng cần phản hồi cụ thể nhất. Phản hồi kiểu nhìn chưa sang khó xử lý, còn phản hồi kiểu phản chiếu trên nắp hộp gắt quá so với hàng thật thì sửa được ngay.</p>

<h3>Vòng ba: hình cuối và bản cắt nhiều tỉ lệ</h3>
<p>Render ở độ phân giải cao, hậu kỳ nhẹ, rồi cắt ra các tỉ lệ đã liệt kê trong brief. Nếu danh sách tỉ lệ có từ đầu thì bước này gần như không phát sinh. Nếu nó xuất hiện ở đây, bạn sẽ phải trả thêm cho việc dựng lại bố cục.</p>

<p>Với đầu ra là vài giây chuyển động thì các mốc duyệt khác hẳn, có thêm vòng chốt chuyển động trước khi render, viết kỹ trong bài <a href="blog-quy-trinh-mot-shot-tvc.html">quy trình dựng TVC 3D</a>. Còn nếu hình chủ đạo của bạn là một không gian chứ không phải một món hàng, phần mặt bằng và hạng mục thi công nằm ở bài <a href="blog-phoi-canh-su-kien-3d.html">phối cảnh sự kiện 3D</a>.</p>

<h2>Thời gian và cách tính tiền</h2>

<p>Một key visual sản phẩm có brief rõ thường mất khoảng một tới hai tuần từ lúc chốt brief tới lúc giao bản cắt. Đây là ước lượng theo kinh nghiệm, không phải cam kết, và nó phụ thuộc nhiều nhất vào tốc độ duyệt của phía bạn chứ không vào thời gian máy chạy.</p>

<p>Về tiền, điều cần biết là key visual gần như luôn được bóc theo hạng mục chứ không có một con số gọn. Các hạng mục thường gặp là dựng mô hình, làm vật liệu, dựng cảnh và ánh sáng, render, hậu kỳ, rồi bản cắt cho từng tỉ lệ. Hai thứ hay bị bỏ quên khi so giá giữa các nơi là số vòng sửa nằm trong giá và quyền sử dụng hình. Cách bóc từng hạng mục và những gì cần gửi để nhận được báo giá dùng được nằm trong bài <a href="blog-bao-gia-dung-3d-san-pham.html">báo giá dựng 3D sản phẩm</a>, còn các mốc giao nhận của một bộ ảnh tĩnh thì ở bài <a href="blog-dich-vu-render-3d-san-pham.html">dịch vụ render 3D sản phẩm</a>.</p>

<h2>Những chỗ dễ trượt khi thuê ngoài</h2>

<p><strong style="color:#fff;">Không có vòng duyệt khối xám.</strong> Nếu studio chỉ cho bạn xem hình ở bước cuối, mọi lỗi bố cục sẽ thành lỗi đắt. Hỏi thẳng xem quy trình có bước này không trước khi ký.</p>

<p><strong style="color:#fff;">Danh sách tỉ lệ bổ sung sau.</strong> Thêm một khổ dọc sau khi đã chốt hình ngang thường không phải việc cắt, mà là việc dựng lại bố cục. Liệt kê hết ngay từ brief.</p>

<p><strong style="color:#fff;">Nhiều người cùng quyền yêu cầu sửa.</strong> Góp ý nhiều là tốt, nhưng phải có một người gom lại và chốt. Năm người cùng quyền là cách chắc chắn nhất để một key visual đi lòng vòng hai tuần.</p>

<p><strong style="color:#fff;">Không nói gì về file gốc.</strong> Mặc định của phần lớn nơi là giao hình cuối, giữ lại file dựng. Nếu bạn muốn dùng lại mô hình cho các chiến dịch sau thì ghi vào hợp đồng từ đầu, vì đòi sau khi đã chốt giá rất khó.</p>

<p><strong style="color:#fff;">Portfolio không khớp nhóm chất liệu.</strong> Một nhóm dựng nội thất giỏi chưa chắc dựng tốt kim loại bóng hay chất lỏng. Xem portfolio theo nhóm chất liệu của bạn, đừng xem theo tổng số dự án.</p>

<h2>Danh sách kiểm tra trước khi gửi yêu cầu</h2>

<p>Chạy qua danh sách này một lượt. Một studio làm việc chỉn chu sẽ trả lời được hết trong một buổi trao đổi, và bạn cũng nên trả lời được hết phần của mình.</p>

<ul>
<li>Đã liệt kê đủ nơi đặt hình kèm kích thước từng nơi chưa.</li>
<li>Đã có bản vẽ hoặc kích thước thật của sản phẩm chưa.</li>
<li>Đã chọn được một tới hai hình tham chiếu kèm chú thích bạn thích chỗ nào chưa.</li>
<li>Đã biết ai là người duyệt cuối, và người đó có mặt trong hai tuần tới không.</li>
<li>Đã chốt ngày duyệt bố cục, ngày duyệt ánh sáng và ngày giao chưa.</li>
<li>Quy trình của studio có vòng duyệt khối xám trước khi render không.</li>
<li>Bao nhiêu vòng sửa nằm trong giá, thứ gì được tính là việc mới.</li>
<li>Giao định dạng nào, độ phân giải nào, có kèm bản cắt các tỉ lệ không.</li>
<li>Quyền sử dụng hình trong bao lâu, trên những kênh nào.</li>
<li>File dựng gốc có giao không, nếu có thì tính thêm bao nhiêu.</li>
<li>Nếu cần hàng mẫu thì gửi về đâu, ai chịu phí vận chuyển.</li>
</ul>

<p>Nếu đội của bạn ra hình đều đặn quanh năm, giữ một người trong nhà lo phần ảnh biến thể rồi chỉ thuê ngoài phần hình chủ đạo thường tiết kiệm hơn thuê ngoài toàn bộ. Đầu ra từng giai đoạn để dựng được người đó nằm ở <a href="khoa-hoc.html">lộ trình hai hệ 3D</a>, còn bộ bảng tra cứu dùng khi làm việc thật thì ở <a href="cam-nang.html">cẩm nang Blender</a>.</p>

<h2>Vậy thuê studio 3D làm key visual khi nào thì đúng</h2>

<p>Gọn lại thành bốn trường hợp. Khi hàng chưa có mà ngày chạy đã chốt. Khi một bố cục phải ra nhiều biến thể màu hoặc nhiều thị trường. Khi cảnh cần một không gian không tồn tại hoặc quá tốn để dựng thật. Và khi bạn muốn giữ lại một mô hình dùng được cho các chiến dịch sau. Nếu việc của bạn không rơi vào bốn nhóm này, một buổi chụp tử tế có thể là lựa chọn đúng hơn, và một studio tử tế sẽ nói với bạn như vậy.</p>

<h2>Câu hỏi thường gặp về thuê studio 3D làm key visual</h2>

<p class="faq-q">Thuê studio 3D làm key visual mất bao lâu?</p>
<p>Với một key visual sản phẩm có bố cục rõ từ đầu, khoảng một tới hai tuần là mức thường gặp, tính từ lúc chốt brief tới lúc giao bản cắt nhiều tỉ lệ. Con số này là ước lượng theo kinh nghiệm và phụ thuộc nhiều nhất vào tốc độ duyệt của phía bạn, không phải vào thời gian render. Nếu cảnh phức tạp, có nhiều sản phẩm trong khung hoặc cần dựng cả không gian xung quanh thì nên tính thêm một tuần.</p>

<p class="faq-q">Cần gửi gì cho studio trước khi họ báo giá key visual?</p>
<p>Bốn thứ: nơi hình sẽ xuất hiện kèm kích thước, một hình tham chiếu cho cảm giác muốn có, bản vẽ hoặc kích thước thật của sản phẩm, và ngày bạn cần hình. Thiếu nhóm thứ nhất là nguyên nhân phổ biến nhất của việc phải dựng lại, vì bố cục cho biển ngoài trời và bố cục cho khung vuông trên mạng xã hội không giống nhau.</p>

<p class="faq-q">Key visual dựng 3D có cần sản phẩm mẫu thật không?</p>
<p>Không bắt buộc, nhưng rất nên có với hàng kim loại bóng, thủy tinh, chất lỏng hoặc bao bì có hiệu ứng in đặc biệt. Những bề mặt đó khó đoán đúng từ ảnh chụp, và một món mẫu trong tay thường tiết kiệm được cả một vòng sửa. Với hàng nhựa hoặc giấy phẳng màu thì bản vẽ kèm mã màu là đủ.</p>

<p class="faq-q">Bao nhiêu vòng sửa là hợp lý cho một key visual?</p>
<p>Hai vòng nằm trong giá là mức thường thấy, cộng một vòng chỉnh nhỏ ở cuối. Điểm quan trọng hơn con số là vòng sửa được đặt ở đâu: nếu bạn chỉ thấy hình lần đầu khi nó đã render xong thì hai vòng cũng không đủ. Hãy yêu cầu một vòng duyệt ở giai đoạn khối xám, trước khi có vật liệu và ánh sáng.</p>

<p class="faq-q">Thuê một studio 3D làm cả bộ hình hay chia cho nhiều nơi?</p>
<p>Key visual nên để một nơi làm trọn, vì nó quyết định ánh sáng và tông màu cho mọi hình còn lại. Các hình phụ như ảnh nền trắng, ảnh biến thể màu hay ảnh cắt chi tiết thì chia được, miễn là bên làm phần phụ nhận được file hoặc bảng thông số ánh sáng từ bên làm key visual.</p>

<hr class="hr">

<p>Nếu bạn đang chuẩn bị một chiến dịch, gửi cho chúng tôi danh sách nơi sẽ đặt hình, kích thước từng nơi và ngày duyệt nội bộ. Chúng tôi báo lại theo từng hạng mục và nói thẳng nếu chụp thật hợp hơn cho việc của bạn. Muốn xem trước thì <a href="du-an-san-pham.html">dự án render 3D sản phẩm</a> và <a href="du-an-chivas-18.html">dự án Chivas 18</a> là chỗ nên bắt đầu, còn danh mục đang nhận nằm ở trang <a href="dich-vu.html">dịch vụ 3D cho thương hiệu</a>.</p>
""",
    },
    {
        "slug": "hoc-modeling-3d-tu-dau",
        "title": "Học modeling 3D từ đâu: 5 bước đầu tiên",
        "desc": "Học modeling 3D từ đâu khi chưa biết gì: năm bước đầu theo đúng thứ tự, bài tập cho từng bước và dấu hiệu nhận ra mình đã qua bước đó hay chưa.",
        "tag": "Bắt đầu",
        "date": "2026-11-09",
        "date_vn": "09/11/2026",
        "read": "12 phút đọc",
        "thumb": "assets/blog-thumb-hoc-modeling-3d-tu-dau.webp",
        "faq": [
            ('Học modeling từ đâu nếu chưa từng dùng phần mềm 3D nào?',
             'Bắt đầu từ việc nhìn ra khối cơ bản của một món hàng thật, không bắt đầu từ danh sách công cụ. Lấy ba món trên bàn, vẽ ra giấy phần khối hộp, khối trụ và khối cầu của từng món, rồi mới mở phần mềm và dựng lại đúng ba món đó bằng khối nguyên thuỷ. Thứ tự này giúp bạn biết mình đang tìm công cụ để làm gì, thay vì học công cụ rồi không biết dùng vào đâu.'),
            ('Học modeling 3D mất bao lâu mới dựng được món hàng tử tế?',
             'Với khoảng một tới hai giờ mỗi ngày và học đúng thứ tự, phần lớn người mới dựng được một món hàng đơn giản có bản vẽ sau chừng bốn tới tám tuần. Đây là ước lượng theo kinh nghiệm dạy kèm, không phải con số bảo đảm, và nó xê dịch nhiều theo việc bạn có chịu dựng lại hàng thật hay chỉ xem hướng dẫn.'),
            ('Nên học modeling trong Blender hay phần mềm khác?',
             'Với người bắt đầu từ con số không, Blender là lựa chọn gọn nhất vì miễn phí, cài một lần là có đủ modeling, vật liệu, ánh sáng và render để làm xong một hình. Kỹ năng đọc khối, topology và dựng theo bản vẽ chuyển được gần như trọn vẹn sang phần mềm khác về sau, nên không có chuyện học sai chỗ rồi mất trắng.'),
            ('Có cần máy mạnh để học modeling không?',
             'Giai đoạn modeling nhẹ hơn render rất nhiều, nên một máy tầm trung vẫn học được. Thứ bạn cần trước tiên là chuột có con lăn giữa và màn hình đủ lớn để nhìn mặt lưới. Máy yếu chỉ thành vấn đề khi bạn render cảnh lớn hoặc dùng cảnh nhiều triệu mặt, và đó là chuyện của vài tháng sau.'),
            ('Học modeling theo hướng dẫn trên mạng có đủ không?',
             'Đủ để biết công cụ, không đủ để biết quyết định. Hướng dẫn thường bỏ phần vì sao chọn cách này, và người học theo thường làm lại được đúng cảnh trong video mà không làm được món hàng của mình. Cách sửa gọn nhất là sau mỗi hướng dẫn, dựng thêm một món khác cùng loại khối mà không mở lại video.'),
        ],
        "body": """
<p class="lead">Học modeling từ đâu thì câu trả lời ngắn là: từ việc nhìn ra khối của một món hàng thật, không phải từ danh sách công cụ. Người mới thường mở phần mềm trước rồi mới đi tìm thứ để dựng, và đó là lý do nhiều người thuộc nút bấm nhưng vẫn không dựng nổi một món hàng đơn giản. Bài này đi theo thứ tự ngược lại.</p>

<p>Bên dưới là năm bước đầu tiên của việc học modeling 3D, kèm bài tập cụ thể cho từng bước và dấu hiệu để biết mình đã qua bước đó hay chưa. Chúng tôi viết theo những gì thấy đi thấy lại ở người học kèm, nên phần nói về chỗ dễ mất thời gian sẽ thẳng, kể cả khi nó trái với cách phần lớn video hướng dẫn mở đầu.</p>

<h2>Học modeling từ đâu: trả lời gọn trước khi đi vào từng bước</h2>

<p>Modeling là việc tạo hình khối của vật thể trong không gian ba chiều. Nó là khâu đầu trong chuỗi làm hình, trước vật liệu, ánh sáng và render. Vì đứng đầu chuỗi nên mọi sai ở đây đều đội lên ở các khâu sau, và đó là lý do nên học nó trước.</p>

<p>Thứ tự học hợp lý cho người bắt đầu từ con số không gồm năm bước: nhìn khối, nắm vài công cụ cốt lõi, hiểu topology ở mức vừa đủ, dựng lại một món hàng thật có bản vẽ, rồi đưa mô hình đó vào một khung hình có ánh sáng. Năm bước này không phải năm khoá học. Chúng là năm mốc có thể kiểm tra được.</p>

<p>Nếu bạn muốn thấy toàn bộ chuỗi kỹ năng chứ không chỉ phần dựng hình, bảy kỹ năng theo đúng thứ tự nằm ở bài <a href="blog-lo-trinh-tu-hoc-blender.html">lộ trình tự học Blender</a>. Còn nếu bạn chưa từng mở phần mềm 3D nào, phần chuẩn bị ban đầu được viết riêng trong bài <a href="blog-hoc-do-hoa-3d-tu-con-so-0.html">học đồ hoạ 3D từ con số 0</a>.</p>

<h2>Bước một: tập nhìn khối trước khi học nút bấm</h2>

<p>Mọi món hàng đều phân tích được thành vài khối cơ bản. Một chai nước là khối trụ cộng khối cầu bị cắt. Một hộp loa là khối hộp vát cạnh. Một ổ khoá cửa là hai khối hộp lệch nhau cộng vài khối trụ nhỏ.</p>

<p>Bài tập của bước này không cần máy tính. Lấy ba món trên bàn, vẽ ra giấy phần khối của từng món, ghi rõ món nào chồng lên món nào. Làm chừng mười món là bạn bắt đầu thấy khối trước khi thấy chi tiết, và đó chính là kỹ năng cốt lõi của nghề dựng hình.</p>

<h3>Dấu hiệu đã qua bước một</h3>

<p>Nhìn một món hàng lạ, bạn nói ngay được nó gồm mấy khối và khối nào là khối chính. Nếu còn phải đoán, hãy vẽ thêm vài món nữa trước khi mở phần mềm.</p>

<h2>Bước hai: nắm năm công cụ, chưa cần nhiều hơn</h2>

<p>Phần mềm 3D nào cũng có hàng trăm lệnh, nhưng phần lớn việc dựng hình sản phẩm chỉ xoay quanh một nhóm rất nhỏ. Với Blender, nhóm đó là extrude, bevel, loop cut, mirror và một công cụ chọn theo vòng. Năm thứ này dựng được phần lớn hàng gia dụng, bao bì và đồ kỹ thuật đơn giản.</p>

<p>Cách học hiệu quả là mỗi lần chỉ thêm một công cụ, rồi dựng lại một món đã dựng trước đó để thấy công cụ mới giúp được gì. Học mười công cụ trong một buổi thì sang buổi sau quên chín.</p>

<blockquote><p>Người mới thường nghĩ mình thiếu công cụ. Gần như lúc nào cũng vậy, họ thiếu một quyết định về khối, và công cụ nào cũng không giải quyết được chuyện đó.</p></blockquote>

<figure>
  <img src="assets/khoa-cua-thong-minh-tach-roi-linh-kien.webp" alt="Mô hình 3D ổ khoá cửa thông minh tách rời từng linh kiện, dựng bằng Blender để thấy cấu trúc khối" loading="lazy" width="1800" height="1013">
  <figcaption><strong>Một món hàng tách rời để thấy nó gồm những khối gì.</strong> Khi dựng, các khối này được làm riêng rồi mới ghép, nhờ vậy sửa một chi tiết không phải đụng tới phần còn lại. Xem trọn bộ ở <a href="du-an-khoa-cua-thong-minh.html">dự án khoá cửa thông minh</a>.</figcaption>
</figure>

<h2>Bước ba: hiểu topology ở mức vừa đủ để đi tiếp</h2>

<p>Topology là cách các mặt lưới xếp trên bề mặt mô hình. Nó thành vấn đề khi bạn bẻ cong một bề mặt hoặc khi bề mặt bóng phản chiếu méo đi. Người mới hay bị dọa bởi chủ đề này và học quá sâu quá sớm.</p>

<p>Mức vừa đủ cho giai đoạn đầu gồm ba điều: giữ mặt bốn cạnh ở những vùng sẽ uốn cong, không để nhiều cạnh dồn về một điểm trên bề mặt bóng, và đặt cạnh phụ sát mép thay vì làm dày cả vùng. Ba điều này xử lý được phần lớn lỗi bóng méo mà người mới gặp.</p>

<h3>Lúc nào thì học sâu hơn</h3>

<p>Khi bạn bắt đầu dựng hàng có bề mặt cong liên tục như vỏ xe, tay cầm hay chai lọ bóp méo. Trước đó, thời gian học sâu về topology đổi được rất ít thành quả nhìn thấy được.</p>

<h2>Bước bốn: dựng lại một món hàng thật có bản vẽ</h2>

<p>Đây là bước đổi người xem hướng dẫn thành người dựng hình. Chọn một món hàng bạn có trong tay, đo hoặc tìm bản vẽ kích thước, rồi dựng lại đúng tỉ lệ. Ràng buộc về kích thước thật là phần quan trọng nhất, vì nó buộc bạn ra quyết định thay vì làm theo video.</p>

<p>Món đầu tiên nên chọn loại nhiều mặt phẳng và ít bề mặt cong: hộp sạc, remote, ổ cắm, kẹp giấy kim loại. Tránh tai nghe, chuột máy tính và chai nhựa bóp méo ở lần đầu, vì ba loại đó cần topology tốt hơn mức bạn đang có.</p>

<div class="table-wrap">
<table>
<thead><tr><th>Cách bắt đầu</th><th>Được gì nhanh</th><th>Mất gì</th><th>Hợp với ai</th></tr></thead>
<tbody>
<tr><td>Theo một chuỗi video từ đầu tới cuối</td><td>Thấy đủ chuỗi làm hình, có cảm giác tiến bộ sớm</td><td>Làm lại được đúng cảnh trong video, không làm được món của mình</td><td>Người cần hiểu bức tranh tổng thể trước</td></tr>
<tr><td>Dựng lại hàng thật có bản vẽ</td><td>Ra quyết định thật, hiểu nhanh vì sao chọn cách này</td><td>Chậm và dễ bí ở tuần đầu, cần kiên nhẫn</td><td>Người có mục tiêu rõ, muốn làm hàng sản phẩm</td></tr>
<tr><td>Học theo khoá có người sửa bài</td><td>Lỗi được chỉ ngay, không đi sai đường dài</td><td>Tốn chi phí, phụ thuộc lịch của người dạy</td><td>Người thiếu thời gian hoặc đã bí một chỗ lâu</td></tr>
</tbody>
</table>
</div>

<p>Nếu bạn đang cân nhắc giữa tự học và học có người sửa bài, phần so sánh theo tốc độ và chi phí nằm ở bài <a href="blog-tu-hoc-blender-hay-hoc-kem.html">tự học Blender hay học kèm</a>. Còn nội dung một chương trình dạy dựng hình nên có nằm ở bài <a href="blog-khoa-hoc-modeling-3d.html">khoá học modeling 3D</a>.</p>

<h2>Bước năm: đưa mô hình vào một khung hình có ánh sáng</h2>

<p>Mô hình nằm trên nền xám không nói được nó đúng hay sai. Chỉ khi có ánh sáng và một góc máy cố định, bạn mới thấy chỗ nào khối lệch, chỗ nào mép quá gắt, chỗ nào tỉ lệ sai.</p>

<p>Ở bước này chưa cần học sâu về ánh sáng. Một đèn chính, một nguồn sáng phản chiếu và một nền trơn là đủ để kiểm tra mô hình. Những lỗi làm hình trông giả ngay cả khi mô hình đúng được liệt kê trong bài <a href="blog-5-loi-lighting.html">năm lỗi lighting thường gặp</a>.</p>

<h3>Vòng lặp nên giữ lại</h3>

<p>Dựng, chiếu sáng, chụp một khung, soi lỗi, sửa mô hình. Lặp lại vòng này ba tới bốn lần cho mỗi món. Người tiến nhanh thường không phải người dựng nhiều món, mà là người sửa lại nhiều lần cùng một món.</p>

<h2>Những chỗ người mới mất thời gian nhất</h2>

<p>Bốn chỗ dưới đây chiếm phần lớn thời gian bị mất mà không đổi được kỹ năng.</p>

<p>Thứ nhất là cài quá nhiều add-on ngay tuần đầu. Add-on rút ngắn việc bạn đã biết làm, chứ không dạy bạn việc chưa biết. Danh sách những add-on thật sự đáng cài về sau nằm ở bài <a href="blog-add-on-hard-surface-blender.html">add-on hard surface cho Blender</a>.</p>

<p>Thứ hai là đổi phần mềm giữa đường vì nghe nói phần mềm khác mạnh hơn. Phần so sánh theo mục tiêu nghề nghiệp nằm ở bài <a href="blog-blender-hay-3dsmax-c4d.html">Blender hay 3ds Max và C4D</a>, đọc một lần rồi chốt.</p>

<p>Thứ ba là lo máy yếu trước khi biết mình cần gì. Giai đoạn modeling nhẹ, và ngưỡng cấu hình thật sự cần nằm ở bài <a href="blog-cau-hinh-may-hoc-blender.html">cấu hình máy học Blender</a>.</p>

<p>Thứ tư là dựng những món quá khó so với bước hiện tại, rồi bỏ dở. Mỗi món bỏ dở lấy đi thời gian mà không để lại gì kiểm tra được.</p>

<h2>Danh sách kiểm tra để biết mình đang ở bước nào</h2>

<p>Chạy qua danh sách này mỗi hai tuần. Chỉ đi tiếp khi phần lớn các dòng của bước hiện tại đã đúng.</p>

<ul>
<li>Nhìn một món hàng lạ, nói được nó gồm mấy khối chính.</li>
<li>Dựng được ba món bằng khối nguyên thuỷ, không xem lại hướng dẫn.</li>
<li>Dùng thành thạo extrude, bevel, loop cut, mirror và chọn theo vòng.</li>
<li>Biết vì sao nên giữ mặt bốn cạnh ở vùng uốn cong.</li>
<li>Sửa được một bề mặt bóng bị méo bóng, không cần dựng lại từ đầu.</li>
<li>Dựng lại được một món hàng thật đúng tỉ lệ theo bản vẽ hoặc số đo.</li>
<li>Đặt được một đèn chính và một nền trơn để soi mô hình.</li>
<li>Nhận ra ba lỗi của mô hình chỉ bằng cách nhìn khung hình đã chiếu sáng.</li>
<li>Có một món đã làm lại ít nhất ba lần, mỗi lần tốt hơn lần trước.</li>
<li>Giữ được thói quen dựng tối thiểu ba buổi mỗi tuần trong một tháng.</li>
</ul>

<p>Khi hết danh sách này, bạn đã xong phần nền của modeling và câu hỏi tiếp theo không còn là học modeling từ đâu, mà là chọn hướng nào để đi sâu. Hai hướng thường gặp cùng đầu ra từng giai đoạn nằm ở <a href="khoa-hoc.html">lộ trình hai hệ 3D</a>, còn bộ bảng tra cứu dùng khi làm việc thật thì ở <a href="cam-nang.html">cẩm nang Blender</a>.</p>

<h2>Vậy học modeling từ đâu, chốt lại</h2>

<p>Từ một món hàng thật trong tay, không từ danh sách công cụ. Phân tích khối của nó, dựng lại bằng vài công cụ cốt lõi, giữ topology đủ sạch để bề mặt không méo, dựng đúng tỉ lệ theo số đo, rồi chiếu sáng để soi lỗi và sửa lại. Làm xong vòng đó với ba món hàng là bạn đã đi xa hơn phần lớn người xem hướng dẫn trong nhiều tháng.</p>

<p>Thứ quyết định không phải bạn học nhanh hay chậm, mà là bạn có chịu quay lại sửa món cũ hay không. Người sửa lại nhiều lần một món tiến nhanh hơn người dựng mỗi tuần một món mới rồi không nhìn lại.</p>

<p>Khi đã có vài món trong tay, câu hỏi tiếp theo là giữ món nào và bỏ món nào ra khỏi hồ sơ. Sáu món nên có và cách bày từng món nằm ở bài <a href="blog-portfolio-3d-can-co-gi.html">portfolio 3D cần có gì</a>.</p>

<h2>Câu hỏi thường gặp về học modeling từ đầu</h2>

<p class="faq-q">Học modeling từ đâu nếu chưa từng dùng phần mềm 3D nào?</p>
<p>Bắt đầu từ việc nhìn ra khối cơ bản của một món hàng thật, không bắt đầu từ danh sách công cụ. Lấy ba món trên bàn, vẽ ra giấy phần khối hộp, khối trụ và khối cầu của từng món, rồi mới mở phần mềm và dựng lại đúng ba món đó bằng khối nguyên thuỷ. Thứ tự này giúp bạn biết mình đang tìm công cụ để làm gì, thay vì học công cụ rồi không biết dùng vào đâu.</p>

<p class="faq-q">Học modeling 3D mất bao lâu mới dựng được món hàng tử tế?</p>
<p>Với khoảng một tới hai giờ mỗi ngày và học đúng thứ tự, phần lớn người mới dựng được một món hàng đơn giản có bản vẽ sau chừng bốn tới tám tuần. Đây là ước lượng theo kinh nghiệm dạy kèm, không phải con số bảo đảm, và nó xê dịch nhiều theo việc bạn có chịu dựng lại hàng thật hay chỉ xem hướng dẫn.</p>

<p class="faq-q">Nên học modeling trong Blender hay phần mềm khác?</p>
<p>Với người bắt đầu từ con số không, Blender là lựa chọn gọn nhất vì miễn phí, cài một lần là có đủ modeling, vật liệu, ánh sáng và render để làm xong một hình. Kỹ năng đọc khối, topology và dựng theo bản vẽ chuyển được gần như trọn vẹn sang phần mềm khác về sau, nên không có chuyện học sai chỗ rồi mất trắng.</p>

<p class="faq-q">Có cần máy mạnh để học modeling không?</p>
<p>Giai đoạn modeling nhẹ hơn render rất nhiều, nên một máy tầm trung vẫn học được. Thứ bạn cần trước tiên là chuột có con lăn giữa và màn hình đủ lớn để nhìn mặt lưới. Máy yếu chỉ thành vấn đề khi bạn render cảnh lớn hoặc dùng cảnh nhiều triệu mặt, và đó là chuyện của vài tháng sau.</p>

<p class="faq-q">Học modeling theo hướng dẫn trên mạng có đủ không?</p>
<p>Đủ để biết công cụ, không đủ để biết quyết định. Hướng dẫn thường bỏ phần vì sao chọn cách này, và người học theo thường làm lại được đúng cảnh trong video mà không làm được món hàng của mình. Cách sửa gọn nhất là sau mỗi hướng dẫn, dựng thêm một món khác cùng loại khối mà không mở lại video.</p>

<hr class="hr">

<p>Nếu bạn đang ở bước bốn và bí ở một món cụ thể, gửi cho chúng tôi ảnh mô hình kèm món hàng thật, chúng tôi nói thẳng chỗ khối đang sai và nên sửa theo thứ tự nào. Muốn đi theo lộ trình có người sửa bài thì xem <a href="blog-khoa-hoc-dung-hinh-san-pham.html">khoá học dựng hình sản phẩm</a>, còn hai hệ học và đầu ra từng giai đoạn nằm ở trang <a href="khoa-hoc.html">khoá học 3D tại LXAM</a>. Muốn một cuốn xếp sẵn thứ tự năm giai đoạn thì đọc bài <a href="blog-giao-trinh-modeling-trong-blender.html">giáo trình modeling trong Blender</a>.</p>
""",
    },
    {
        "slug": "hoc-kem-3d",
        "title": "Học kèm 3D: năm hình thức và cách chọn đúng",
        "desc": "Học kèm 3D có năm hình thức, mỗi hình thức giải một bài toán khác nhau. Bảng so sánh theo thứ bạn thật sự nhận được và cách tự chọn trong ba câu hỏi.",
        "tag": "Định hướng",
        "date": "2026-11-11",
        "date_vn": "11/11/2026",
        "read": "12 phút đọc",
        "thumb": "assets/blog-thumb-hoc-kem-3d.webp",
        "faq": [
            ('Học kèm 3D là học những gì, có khác lớp 3D thường không?',
             'Học kèm 3D không có giáo trình cố định. Buổi học bắt đầu bằng việc mở file bạn đang làm dở, người dạy xem lưới, đèn, vật liệu rồi chỉ ra chỗ làm hình xấu đi và sửa cùng bạn. Lớp thường đi theo thứ tự của giáo trình, kèm riêng đi theo thứ tự của chỗ bạn đang kẹt. Vì vậy kèm riêng nhanh hơn khi bạn đã có file, và chậm hơn khi bạn chưa có gì để mang ra.'),
            ('Học kèm 3D cần bao nhiêu buổi?',
             'Ước lượng từ các nhóm chúng tôi đã kèm là sáu tới mười buổi cho một mục tiêu gọn, ví dụ hoàn thiện một món sản phẩm từ khối thô tới ảnh đăng được. Nếu đích đến là một bộ hồ sơ bốn tới sáu món thì khoảng mười tới mười sáu tuần. Quá mười lăm buổi mà chưa ra món nào hoàn chỉnh thì thường mục tiêu đặt quá rộng.'),
            ('Chưa biết gì về Blender có nên học kèm 3D ngay không?',
             'Thường là chưa. Hai tuần đầu chỉ là làm quen giao diện và dựng vài khối đơn giản, phần đó tài liệu miễn phí dạy tốt và trả tiền cho nó là lãng phí. Mốc hợp lý để bắt đầu kèm là khi bạn đã tự dựng xong ít nhất một món và tự thấy nó chưa đẹp nhưng không chỉ ra được vì sao.'),
            ('Học kèm 3D online có kém học trực tiếp không?',
             'Không kém, vì phần lớn thời gian là hai người cùng nhìn một màn hình. Điều kiện cần chỉ là gọi video ổn định và quyền điều khiển màn hình khi cần sửa trực tiếp. Phần nặng là kết xuất chạy trên máy bạn chứ không qua đường truyền, nên khoảng cách gần như không ảnh hưởng tới chất lượng buổi học.'),
            ('Làm sao biết một chỗ nhận học kèm 3D có làm nghề thật?',
             'Hỏi xem một file gốc chứ không chỉ ảnh đã kết xuất. Người làm nghề mở file ra được, chỉ cho bạn cách đặt tên, cách gom bộ sưu tập và chỗ họ đã phải sửa lại. Hỏi thêm xem có bài học viên còn yếu kèm nhận xét hay không, vì nơi chỉ trưng bài đẹp nhất thường đang trưng bài của người vốn đã giỏi.'),
        ],
        "body": """
<p class="lead">Học kèm 3D là hình thức học có người xem trực tiếp file của bạn và sửa cùng bạn, thay vì bạn ngồi làm theo một giáo trình chung. Nó đáng tiền khi bạn đã dựng được vài món nhưng không tự chỉ ra được chúng sai ở đâu. Nó lãng phí khi bạn mới mở phần mềm lần đầu, vì giai đoạn đó tài liệu miễn phí đã đủ dùng.</p>

<p>Vấn đề là cụm từ học kèm 3D đang được dùng cho ít nhất năm thứ khác nhau, từ gia sư một kèm một tới nhóm nhỏ bốn người, và giá của chúng chênh nhau nhiều lần. Bài này tách năm hình thức đó ra, nói rõ mỗi hình thức giải bài toán nào, rồi đưa ba câu hỏi để bạn tự chọn. Chúng tôi không nêu mức giá của bất kỳ ai, kể cả của mình, vì giá thay đổi theo thời điểm và theo việc buổi học có chữa file thật hay không.</p>

<h2>Học kèm 3D khác lớp đông ở chỗ nào</h2>

<p>Khác biệt không nằm ở kiến thức. Phần lớn nội dung một người dạy nói ra, bạn đều tìm được trên mạng, phần nhiều là miễn phí. Khác biệt nằm ở thứ tự và ở vòng phản hồi.</p>

<p>Lớp đông đi theo thứ tự của giáo trình, được thiết kế cho người học trung bình. Nếu bạn đã mạnh phần dựng khối nhưng yếu ánh sáng, bạn vẫn ngồi hết các buổi dựng khối. Thời gian mất đi ở đó không nhỏ, nhất là với người đã đi làm và mỗi tuần chỉ còn vài giờ rảnh.</p>

<p>Học kèm 3D đi theo thứ tự của chỗ bạn đang kẹt. Người dạy nhìn cấu trúc lưới, cách bạn đặt đèn, cách bạn tổ chức bộ sưu tập, rồi chỉ ra ba bốn chỗ làm hình xấu đi. Đó là việc không video nào làm được, vì video không biết bạn đã làm gì.</p>

<blockquote><p>Thứ bạn mua ở một buổi học kèm không phải bài giảng. Bài giảng 3D trên mạng đã quá nhiều. Bạn mua khả năng chẩn đoán: có người nhìn file của bạn và nói đúng chỗ sai trong mười phút thay vì để bạn mò ba tuần.</p></blockquote>

<p>Nếu bạn vẫn đang cân nhắc giữa hai hướng chứ chưa chọn hình thức kèm, bài <a href="blog-tu-hoc-blender-hay-hoc-kem.html">tự học Blender hay học kèm</a> so sánh thẳng thắn hai đường đi theo chi phí và theo tỉ lệ bỏ giữa chừng.</p>

<h2>Năm hình thức học kèm 3D đang phổ biến</h2>

<p>Năm hình thức dưới đây là những gì chúng tôi gặp nhiều nhất khi người học tới hỏi. Chúng khác nhau ở đích đến, không chỉ ở số người trong buổi. Nếu bạn đã chốt là cần người kèm và chỉ còn vướng khâu chọn người, bản tổng hợp <a href="blog-hoc-kem-3d-blender.html">học kèm 3D Blender</a> đưa năm tiêu chí chọn và cấu trúc một buổi kèm chạy đúng.</p>

<h3>1. Gia sư một kèm một theo chỗ kẹt</h3>
<p>Không có lộ trình dài, mỗi buổi gỡ một vấn đề. Hợp nhất khi bạn đã làm được món nhưng hình trông vẫn rẻ tiền, hoặc khi bạn chuyển từ phần mềm khác sang và chỉ cần ánh xạ thao tác. Cách kiểm tra người dạy và năm câu hỏi lọc trước buổi đầu nằm trong bài <a href="blog-gia-su-blender.html">gia sư Blender</a>.</p>

<h3>2. Kèm một kèm một theo chương trình</h3>
<p>Vẫn một người dạy một người, nhưng có lộ trình nhiều tuần, có bài về nhà và có đầu ra từng chặng. Hợp với người muốn đi từ nền tới hoàn chỉnh mà không muốn chờ lượt trong lớp. Phân tích theo từng kiểu người học nằm ở bài <a href="blog-hoc-blender-kem-1-1.html">học kèm 1 kèm 1 Blender</a>.</p>

<h3>3. Kèm theo đúng một loại sản phẩm</h3>
<p>Dành cho người cần dựng được đúng món hàng của công ty mình, không cần học rộng. Buổi học bám vào bản vẽ và ảnh thật của món đó. Cách chia buổi cho hướng này nằm trong bài <a href="blog-kem-rieng-dung-hinh-san-pham.html">kèm riêng dựng hình sản phẩm</a>.</p>

<figure>
  <img src="assets/vplas-exploded-view-blender.jpg" alt="Bản tách rời linh kiện của sản phẩm VPLAS dựng bằng Blender, các cụm chi tiết xếp theo trục dọc trên nền tối" loading="lazy" width="1600" height="900">
  <figcaption><strong>Bản tách rời linh kiện trong dự án VPLAS của LXAM Studio.</strong> Dạng hình này là bài kiểm tra thẳng thắn cho hình thức thứ ba: nếu cấu trúc file không sạch và không đặt tên đúng, tách rời ra là lộ ngay, còn nhìn ảnh ngoài thì không thấy gì.</figcaption>
</figure>

<h3>4. Kèm theo bộ hồ sơ xin việc</h3>
<p>Đích đến là bốn tới sáu món hoàn chỉnh đem đi nộp, không phải một danh sách kỹ năng. Mỗi buổi đẩy một món tiến thêm một bước, và phần trình bày món đó cũng được tính là việc phải làm. Lộ trình chi tiết nằm ở bài <a href="blog-kem-1-1-lam-portfolio-3d.html">kèm 1 kèm 1 làm portfolio 3D</a>.</p>

<h3>5. Nhóm nhỏ ba tới năm người có chữa bài</h3>
<p>Rẻ hơn kèm riêng, vẫn được chữa file nhưng phải chờ lượt. Điểm mạnh thật sự là có bạn cùng học, thứ làm giảm rõ rệt tỉ lệ bỏ giữa chừng. Hợp với người mới cần nhịp hơn cần chẩn đoán.</p>

<p>Nếu bạn không chắc mình đang thuộc nhánh nào của ngành và vì thế chưa chốt được đích đến, nên lùi lại một bước: bài <a href="blog-hoc-kem-1-1-do-hoa.html">học kèm 1 kèm 1 đồ hoạ</a> chia ngành thành bốn nhánh và chỉ ra chặng nào trong mỗi nhánh thì thuê kèm riêng mới đáng tiền.</p>

<h2>Bảng so sánh năm hình thức học kèm 3D</h2>

<div class="table-wrap">
<table>
<thead><tr><th>Tiêu chí</th><th>Gia sư theo chỗ kẹt</th><th>Kèm 1:1 theo chương trình</th><th>Kèm theo một loại sản phẩm</th><th>Kèm theo bộ hồ sơ</th><th>Nhóm nhỏ có chữa bài</th></tr></thead>
<tbody>
<tr><td>Đích đến</td><td>Gỡ một vấn đề cụ thể</td><td>Đi từ nền tới hoàn chỉnh</td><td>Dựng được đúng một loại món</td><td>Bốn tới sáu món nộp được</td><td>Có nền và có nhịp</td></tr>
<tr><td>Số buổi ước lượng</td><td>Hai tới sáu</td><td>Mười hai tới hai mươi</td><td>Sáu tới mười</td><td>Mười tới mười sáu tuần</td><td>Theo khoá, thường tám tới mười hai tuần</td></tr>
<tr><td>Chi phí tính theo buổi</td><td>Cao nhất</td><td>Cao</td><td>Cao</td><td>Cao</td><td>Trung bình</td></tr>
<tr><td>Chi phí tính theo một lần được chữa file</td><td>Thấp</td><td>Thấp</td><td>Thấp</td><td>Thấp</td><td>Trung bình</td></tr>
<tr><td>Cần có sẵn file của mình</td><td>Bắt buộc</td><td>Không bắt buộc</td><td>Nên có bản vẽ hoặc ảnh món</td><td>Nên có ít nhất một món</td><td>Không cần</td></tr>
<tr><td>Có bạn cùng học</td><td>Không</td><td>Không</td><td>Không</td><td>Không</td><td>Có</td></tr>
<tr><td>Rủi ro bỏ giữa chừng</td><td>Thấp</td><td>Thấp</td><td>Thấp</td><td>Trung bình vì đường dài</td><td>Trung bình</td></tr>
</tbody>
</table>
</div>

<p>Bảng này không chọn hộ bạn. Nó chỉ ra rằng năm hình thức giải năm bài toán khác nhau, và lỗi hay gặp là trả tiền cho hình thức đắt khi vấn đề chỉ cần hình thức rẻ, hoặc ngược lại. Cách quy mọi báo giá về một con số so sánh được, tính theo số lần bạn thật sự được chữa bài, nằm trong bài <a href="blog-hoc-phi-khoa-hoc-blender.html">học phí khoá học Blender</a>.</p>

<h2>Ba câu hỏi để tự chọn hình thức học kèm 3D</h2>

<p>Trả lời ba câu này trước khi nhắn cho bất kỳ ai, bạn sẽ tiết kiệm được cả tiền lẫn thời gian tư vấn.</p>

<p><strong style="color:#fff;">Câu một: bạn đã có file của riêng mình chưa?</strong> Nếu chưa có gì ngoài vài bài làm theo hướng dẫn, kèm riêng chưa phát huy được vì không có gì để chẩn đoán. Hãy tự đi hai tuần với tài liệu miễn phí trước, hoặc vào nhóm nhỏ để có nhịp.</p>

<p><strong style="color:#fff;">Câu hai: đích đến của bạn là một món, một bộ hồ sơ, hay một nghề?</strong> Một món thì chọn hình thức ba. Một bộ hồ sơ thì chọn hình thức bốn. Một nghề thì cần chương trình dài và nên xem đường đi dài hơn ở trang <a href="nghe-nghiep.html">nghề 3D artist</a>, nơi mô tả nhu cầu tuyển và mức thu nhập theo khoảng, có ghi rõ đó là ước lượng.</p>

<p><strong style="color:#fff;">Câu ba: mỗi tuần bạn còn bao nhiêu giờ thật sự rảnh?</strong> Dưới ba giờ thì mọi hình thức kèm đều biến thành buổi nhắc bài: người dạy giao việc, bạn không kịp làm, buổi sau lại ôn lại. Tiền chảy đi mà kỹ năng đứng yên. Từ tám giờ một tuần trở lên thì kèm riêng mới chạy đúng nhịp.</p>

<p>Thêm một câu phụ nhưng quan trọng về mặt kỹ thuật: máy của bạn có kham nổi khâu kết xuất chưa. Học kèm trên một máy dựng xong không render được là trả tiền để nhìn vòng xoay chờ. Mức cấu hình đủ cho từng giai đoạn nằm trong bài <a href="blog-cau-hinh-may-hoc-blender.html">cấu hình máy học Blender</a>.</p>

<p>Một câu phụ nữa thuộc về công cụ: nhiều người đi học kèm với kỳ vọng được chỉ bộ add-on thần kỳ. Danh sách thật ngắn hơn nhiều và phụ thuộc vào bạn đang ở mốc nào, bài <a href="blog-add-on-hard-surface-blender.html">add-on hard-surface Blender</a> nói rõ cái nào nên cài ở giai đoạn nào và cái nào cài sớm thì hại.</p>

<h2>Danh sách kiểm tra trước khi đóng tiền buổi đầu</h2>

<p>Chạy qua danh sách này với bất kỳ nơi nào bạn đang cân nhắc, kể cả với chúng tôi. Thiếu quá hai dòng thì nên hỏi lại cho rõ trước khi chuyển khoản.</p>

<ul>
<li>Người dạy mở được một file gốc cho bạn xem, không chỉ ảnh đã kết xuất.</li>
<li>Có bài học viên còn yếu kèm nhận xét, không chỉ trưng bài đẹp nhất.</li>
<li>Nói rõ được đầu ra sau mỗi chặng, không chỉ liệt kê nội dung sẽ dạy.</li>
<li>Ghi rõ bạn được chữa file bao nhiêu lần, dưới dạng con số chứ không phải chữ hỗ trợ nhiệt tình.</li>
<li>Có thoả thuận về việc dời buổi và việc buổi học có được ghi lại hay không.</li>
<li>Người dạy dám nói ra trường hợp bạn chưa cần trả tiền cho họ.</li>
<li>Bạn hiểu mình đang mua gì: chẩn đoán, lộ trình, hay môi trường học.</li>
</ul>

<p>Dạng bằng chứng bạn nên đòi hỏi trông như trang <a href="hoc-vien.html">bài tập học viên</a> của chúng tôi, có cả bài tốt lẫn bài còn yếu kèm nhận xét. Ảnh đẹp tải ở đâu cũng có, nhưng một file sạch và một lời nhận xét cụ thể thì không giả được.</p>

<h2>Khi nào học kèm 3D chưa đáng tiền, nói thẳng</h2>

<p>Phần này đi ngược lợi ích của một nơi vừa dạy vừa nhận kèm riêng như chúng tôi, nhưng nói trước thì bạn đỡ mất tiền.</p>

<p>Nếu bạn chưa mở phần mềm lần nào, hãy dành hai tuần tự làm quen trước. Tải <a href="cam-nang.html">cẩm nang Blender</a> và làm hết phần bài tập trong đó. Hai tuần này không tốn đồng nào và nó quyết định việc bạn có thật sự thích công việc này hay không. Sau hai tuần, nếu bạn thấy cần một lịch học đàng hoàng hơn là người gỡ rối theo giờ, phần nền tám tuần của một <a href="blog-khoa-hoc-blender-3d-cho-nguoi-moi.html">khoá học Blender 3D cho người mới</a> hợp hơn kèm riêng, vì giai đoạn này bạn cần đường đi chứ chưa cần người sửa lỗi.</p>

<p>Nếu bạn cần một môi trường có người cùng học để không bỏ cuộc, lớp mới là thứ bạn cần chứ không phải kèm riêng. Hình thức học từ xa có chữa bài theo tuần được mô tả trong bài <a href="blog-khoa-hoc-3d-online.html">khoá học 3D online</a>, còn nếu bạn ở miền Nam và muốn ngồi cùng phòng thì phần so sánh trực tiếp và trực tuyến nằm ở bài <a href="blog-khoa-hoc-3d-tai-tphcm.html">khoá học 3D tại TPHCM</a>.</p>

<p>Nếu bạn đang kẹt vì chưa biết mình muốn làm mảng nào, trả tiền cho người kèm cũng không giải được. Câu hỏi đó cần vài tuần thử nhiều mảng, không cần người ngồi cạnh.</p>

<h2>Dùng học kèm 3D sao cho hiệu quả nhất</h2>

<p>Đây là phần nhiều người không muốn nghe. Kèm riêng rút ngắn quãng mò mẫm, nó không rút ngắn quãng luyện tay. Một người dạy giỏi có thể chỉ cho bạn trong mười lăm phút thứ bạn tự tìm mất ba tuần, nhưng sau đó vẫn phải là bạn ngồi dựng lại cho tới khi thao tác thành phản xạ.</p>

<p>Cách dùng hiệu quả nhất, theo quan sát của chúng tôi, là xen kẽ chứ không liên tục. Học kèm một đợt ngắn để gỡ chỗ kẹt và nhận một bộ tiêu chuẩn, rồi tự làm vài tháng, rồi quay lại khi gặp bức tường mới. Chi phí thấp hơn nhiều so với kèm đều đặn, và kỹ năng bền hơn vì bạn tự giải quyết phần lớn vấn đề. Với người nhắm tới nhận việc tự do, mốc nên quay lại học kèm thường rơi đúng vào đoạn mô tả trong bài <a href="blog-hoc-blender-de-lam-freelancer.html">học Blender để làm freelancer</a>, tức là khi đã ra được hình nhưng chưa biết nó còn thiếu gì so với mức khách trả tiền.</p>

<p>Một thói quen nhỏ làm buổi kèm đáng tiền hơn hẳn: trước mỗi buổi, viết ra đúng một câu mô tả chỗ bạn thấy bí và gửi trước kèm file. Người dạy có thời gian xem trước, buổi học bắt đầu từ phút thứ nhất chứ không mất hai mươi phút để hiểu bạn đang làm gì.</p>

<h2>Hỏi đáp</h2>

<p class="faq-q">Học kèm 3D là học những gì, có khác lớp 3D thường không?</p>
<p>Học kèm 3D không có giáo trình cố định. Buổi học bắt đầu bằng việc mở file bạn đang làm dở, người dạy xem lưới, đèn, vật liệu rồi chỉ ra chỗ làm hình xấu đi và sửa cùng bạn. Lớp thường đi theo thứ tự của giáo trình, kèm riêng đi theo thứ tự của chỗ bạn đang kẹt. Vì vậy kèm riêng nhanh hơn khi bạn đã có file, và chậm hơn khi bạn chưa có gì để mang ra.</p>

<p class="faq-q">Học kèm 3D cần bao nhiêu buổi?</p>
<p>Ước lượng từ các nhóm chúng tôi đã kèm là sáu tới mười buổi cho một mục tiêu gọn, ví dụ hoàn thiện một món sản phẩm từ khối thô tới ảnh đăng được. Nếu đích đến là một bộ hồ sơ bốn tới sáu món thì khoảng mười tới mười sáu tuần. Quá mười lăm buổi mà chưa ra món nào hoàn chỉnh thì thường mục tiêu đặt quá rộng.</p>

<p class="faq-q">Chưa biết gì về Blender có nên học kèm 3D ngay không?</p>
<p>Thường là chưa. Hai tuần đầu chỉ là làm quen giao diện và dựng vài khối đơn giản, phần đó tài liệu miễn phí dạy tốt và trả tiền cho nó là lãng phí. Mốc hợp lý để bắt đầu kèm là khi bạn đã tự dựng xong ít nhất một món và tự thấy nó chưa đẹp nhưng không chỉ ra được vì sao.</p>

<p class="faq-q">Học kèm 3D online có kém học trực tiếp không?</p>
<p>Không kém, vì phần lớn thời gian là hai người cùng nhìn một màn hình. Điều kiện cần chỉ là gọi video ổn định và quyền điều khiển màn hình khi cần sửa trực tiếp. Phần nặng là kết xuất chạy trên máy bạn chứ không qua đường truyền, nên khoảng cách gần như không ảnh hưởng tới chất lượng buổi học.</p>

<p class="faq-q">Làm sao biết một chỗ nhận học kèm 3D có làm nghề thật?</p>
<p>Hỏi xem một file gốc chứ không chỉ ảnh đã kết xuất. Người làm nghề mở file ra được, chỉ cho bạn cách đặt tên, cách gom bộ sưu tập và chỗ họ đã phải sửa lại. Hỏi thêm xem có bài học viên còn yếu kèm nhận xét hay không, vì nơi chỉ trưng bài đẹp nhất thường đang trưng bài của người vốn đã giỏi.</p>

<hr class="hr">

<p>Nếu bạn không chắc mình thuộc hình thức nào trong năm hình thức trên, gửi cho chúng tôi hai ba món bạn đã làm và một câu mô tả chỗ bạn thấy bí. Chúng tôi sẽ nói thẳng bạn đang thiếu gì, kể cả khi câu trả lời là chưa cần trả tiền cho ai cả. Muốn xem lộ trình có người sửa bài theo tuần thì hai hệ ở trang <a href="khoa-hoc.html">khoá học 3D Blender</a> ghi rõ đầu ra từng tuần.</p>
""",
    },
    {
        "slug": "portfolio-3d-can-co-gi",
        "title": "Portfolio 3D cần có gì: sáu món và cách bày",
        "desc": "Portfolio 3D cần có gì để người xem dừng lại: sáu món bắt buộc, thứ tự ảnh trong từng món, lỗi làm mất điểm và bảng tự chấm trước khi gửi hồ sơ đi.",
        "tag": "Nghề",
        "date": "2026-11-13",
        "updated": "2026-12-10",
        "updated_vn": "10/12/2026",
        "date_vn": "13/11/2026",
        "read": "13 phút đọc",
        "thumb": "assets/blog-thumb-portfolio-3d-can-co-gi.webp",
        "faq": [
            ('Portfolio 3D cần có bao nhiêu món là đủ?',
             'Sáu món hoàn chỉnh là đủ cho vòng hồ sơ đầu tiên, và bốn món cũng đã mở được cửa nếu cả bốn đều sạch. Số lượng gần như không được tính điểm, vì người xem chỉ lướt khoảng một tới hai phút và dừng ở món yếu nhất chứ không ở món mạnh nhất. Thêm món thứ mười hai mà nó kém hơn mức trung bình của chín món trước thì bạn vừa kéo cả bộ xuống.'),
            ('Bài làm theo hướng dẫn trên mạng có được đưa vào portfolio 3D không?',
             'Được, với hai điều kiện. Một là bạn ghi rõ đó là bài theo hướng dẫn và ghi tên tác giả gốc. Hai là bạn đã đổi ít nhất một lớp của bài, thường là ánh sáng hoặc vật liệu, rồi nói được vì sao đổi. Giấu nguồn là rủi ro lớn nhất, vì người tuyển trong nghề này thường đã xem qua đúng những bài hướng dẫn phổ biến đó.'),
            ('Chưa có khách hàng nào thì lấy đề bài ở đâu?',
             'Lấy một sản phẩm có thật đang bán, tự đặt cho mình một yêu cầu cụ thể như một ảnh trưng bày và một ảnh chi tiết, rồi làm đúng như đang nhận việc. Ghi rõ trong phần mô tả rằng đây là bài tự đặt, không phải việc đã giao. Cách này cho bạn đề bài gần với thực tế mà không phải nói sai về kinh nghiệm.'),
            ('Nên đăng portfolio 3D ở đâu, ArtStation hay trang riêng?',
             'Nơi đăng ít quan trọng hơn cách sắp xếp. Một trang có sẵn cộng đồng giúp bạn được nhìn thấy, một trang riêng giúp bạn kiểm soát thứ tự và phần chú thích. Nếu chỉ chọn một thì bắt đầu ở nơi có sẵn người xem, miễn là món mạnh nhất nằm ở ô đầu tiên và mỗi món đều có mô tả ngắn về vai trò của bạn.'),
            ('Có nên đưa ảnh lưới vào portfolio 3D không?',
             'Nên, nhưng đặt sau ảnh cuối chứ không đặt trước. Ảnh cuối quyết định người xem có dừng lại hay không, ảnh lưới quyết định họ có tin bạn tự làm hay không. Với hồ sơ gửi studio thì ảnh lưới gần như bắt buộc, vì người xem nghề muốn biết bạn tổ chức file ra sao. Với khách hàng trực tiếp thì phần lớn họ không quan tâm, để ở cuối hoặc bỏ cũng được. Một ví dụ bày đủ hai lớp này nằm ở bài dựng xe của học viên Anh Tuấn trong trang bài học viên.'),
            ('Portfolio 3D có cần đoạn chuyển động không hay ảnh tĩnh là đủ?',
             'Ảnh tĩnh đủ để xin việc dựng hình và kết xuất sản phẩm. Một đoạn quay quanh dài tám tới mười hai giây chủ yếu để chứng minh khối chịu được mọi góc nhìn, thứ mà một ảnh tĩnh chọn góc đẹp có thể che giấu. Nếu bạn nhắm mảng quảng cáo hoặc sự kiện thì đoạn chuyển động chuyển từ nên có thành bắt buộc.'),
        ],
        "body": """
<p class="lead">Portfolio 3D cần có gì thì câu trả lời ngắn là sáu món, không phải sáu mươi: một món sản phẩm sạch lưới, một món vật liệu khó, một món ánh sáng kể được không khí, một món bối cảnh, một đoạn chuyển động ngắn và một trang mô tả quy trình. Người xem hồ sơ của bạn thường dừng lại một tới hai phút, nên thứ quyết định là món đầu tiên họ nhìn thấy và món yếu nhất họ tìm ra, chứ không phải tổng số bài bạn đăng.</p>

<p>Phần lớn hồ sơ bị bỏ qua không phải vì người làm kém. Chúng bị bỏ qua vì chúng là một đống ảnh xếp cạnh nhau, không nói được người làm giỏi ở khâu nào và nhận được việc gì. Bài này đi theo hướng ngược lại: mỗi món trong bộ hồ sơ phải chứng minh đúng một điều, và nếu không chứng minh được gì thì món đó nên bị bỏ ra.</p>

<h2>Portfolio 3D cần có gì: sáu món và việc mỗi món phải chứng minh</h2>

<p>Một bộ hồ sơ tốt giống một bộ bằng chứng hơn là một cuốn album. Người xem cần biết bạn làm được gì mà không cần họ hỏi thêm. Sáu món dưới đây bao phủ gần hết những câu hỏi mà một studio hoặc một khách hàng sẽ đặt ra.</p>

<h3>1. Một món sản phẩm có lưới sạch</h3>
<p>Thường là món mở đầu. Chọn một vật có mặt cong gặp mặt phẳng, ví dụ một thiết bị gia dụng hoặc một chai đựng. Người xem nhìn vào đây để biết bạn kiểm soát được hình khối chứ không chỉ che lỗi bằng ánh sáng. Nếu bạn chưa chắc bắt đầu từ đâu, thứ tự năm bước đầu nằm ở bài <a href="blog-hoc-modeling-3d-tu-dau.html">học modeling 3D từ đâu</a>.</p>

<h3>2. Một món vật liệu khó</h3>
<p>Kim loại xước, thuỷ tinh có độ dày, vải, da, hoặc chất lỏng. Vật liệu dễ là thứ ai cũng làm được sau hai tuần, nên nó không chứng minh gì. Một bề mặt kim loại có vết gia công đúng hướng nói nhiều hơn mười ảnh nhựa bóng.</p>

<h3>3. Một món ánh sáng có không khí</h3>
<p>Cùng một khối, đặt trong hai điều kiện sáng khác nhau, và bạn nói được vì sao chọn phương án cuối. Đây là món phân biệt rõ nhất giữa người mới và người đã làm nghề. Năm lỗi làm render trông rẻ tiền được liệt kê trong bài <a href="blog-5-loi-lighting.html">học lighting trong Blender</a>, nên soát lại món này theo danh sách đó trước khi đăng.</p>

<h3>4. Một món bối cảnh hoặc không gian</h3>
<p>Một góc phòng, một quầy trưng bày, một khu gian hàng. Món này chứng minh bạn tổ chức được cảnh nhiều vật thể, biết bố cục và biết giữ file không vỡ khi nặng. Nó cũng là món gần nhất với việc thật trong mảng sự kiện và trưng bày.</p>

<h3>5. Một đoạn chuyển động tám tới mười hai giây</h3>
<p>Không cần kể chuyện. Một vòng quay quanh hoặc một cú đẩy máy chậm đã đủ, vì mục đích là chứng minh khối của bạn chịu được mọi góc nhìn. Ảnh tĩnh cho phép bạn giấu một mặt chưa xong, đoạn quay thì không. Trình tự dựng một shot hoàn chỉnh nằm trong bài <a href="blog-quy-trinh-mot-shot-tvc.html">dựng TVC 3D</a>.</p>

<h3>6. Một trang mô tả quy trình</h3>
<p>Món bị bỏ quên nhiều nhất và lại là món ăn điểm nhất. Một trang gồm ảnh lưới, ảnh bố trí đèn, hai bản nháp bị loại và vài dòng giải thích. Người tuyển nhìn trang này để biết bạn làm việc có đầu có đuôi hay chỉ may mắn ra được một ảnh đẹp.</p>

<figure>
  <img src="assets/jhm-chu-thich-lo-vua.webp" alt="Chi tiết giá đỡ thép JHM dựng 3D, có đường chú thích chỉ vào các lỗ bám vữa kèm dòng giải thích bằng tiếng Anh trên nền lưới xám" loading="lazy" width="1800" height="1012">
  <figcaption><strong>Một chi tiết kỹ thuật được chú thích, trong dự án JHM của LXAM Studio.</strong> Dạng hình này đáng giá trong hồ sơ vì nó buộc bạn hiểu món đồ chứ không chỉ dựng lại hình dáng của nó. Khi bạn chỉ được vào một bộ phận và nói nó dùng để làm gì, người xem biết bạn đọc được bản vẽ.</figcaption>
</figure>

<h2>Người tuyển ở studio và khách hàng trực tiếp tìm thứ khác nhau</h2>

<p>Nhiều người làm một bộ hồ sơ rồi gửi cho cả hai nhóm. Hai nhóm này đọc hồ sơ theo hai cách khác hẳn, nên ít nhất bạn nên biết mình đang nhắm ai để xếp thứ tự món cho đúng. Muốn biết mức hoàn thiện mà khách trả tiền thường yêu cầu, xem vài shot giao thật ở trang <a href="dich-vu.html">dịch vụ render 3D sản phẩm</a>.</p>

<div class="table-wrap">
<table>
<thead><tr><th>Tiêu chí</th><th>Studio tuyển người</th><th>Khách hàng thuê ngoài</th></tr></thead>
<tbody>
<tr><td>Nhìn trước tiên</td><td>Độ sạch của khối và lưới</td><td>Ảnh cuối có dùng được cho hàng của họ không</td></tr>
<tr><td>Quan tâm tới quy trình</td><td>Rất quan tâm, vì bạn sẽ làm chung file</td><td>Ít quan tâm, trừ khi dự án dài</td></tr>
<tr><td>Thái độ với bài tự đặt</td><td>Chấp nhận, miễn ghi rõ</td><td>Thích món cùng ngành hàng của họ hơn</td></tr>
<tr><td>Giá trị của đoạn chuyển động</td><td>Cộng điểm, không bắt buộc</td><td>Quan trọng nếu họ cần nội dung quảng cáo</td></tr>
<tr><td>Số món cần xem</td><td>Bốn tới sáu, xem kỹ</td><td>Hai tới ba, xem nhanh</td></tr>
<tr><td>Điểm trừ nặng nhất</td><td>Món yếu lẫn trong bộ</td><td>Không thấy món nào giống hàng của họ</td></tr>
</tbody>
</table>
</div>

<p>Kết luận thực dụng từ bảng này: giữ một bộ lõi sáu món, rồi đổi thứ tự và đổi món mở đầu tuỳ người nhận. Nếu bạn nhắm mảng hàng tiêu dùng thì món sản phẩm phải nằm đầu, và phần kỹ năng cần có cho mảng đó nằm trong bài <a href="blog-khoa-hoc-dung-hinh-san-pham.html">khoá học dựng hình sản phẩm</a>.</p>

<h2>Trình bày một món: thứ tự ảnh quyết định ấn tượng</h2>

<p>Cùng một món, cách bày khác nhau cho kết quả khác hẳn. Thứ tự dưới đây là thứ tự chúng tôi thấy hiệu quả nhất khi xem hồ sơ của người tới xin học và xin việc. Nếu muốn xem một món thật được bày đủ lớp, <a href="du-an-hoc-vien.html#anh-tuan">bài dựng xe của học viên Anh Tuấn</a> đăng cả ảnh lưới, ảnh bàn làm việc trong Blender và ảnh cuối, đúng thứ tự nói ở đây.</p>

<p>Ảnh đầu là ảnh mạnh nhất, cắt đúng khung, không viền, không chữ. Ảnh thứ hai và ba là góc khác và một ảnh chi tiết gần. Ảnh thứ tư là lưới hoặc bản tách rời. Ảnh thứ năm là bố trí đèn. Cuối cùng là ba tới bốn dòng mô tả: đề bài là gì, bạn làm phần nào, phần nào khó nhất và bạn giải ra sao.</p>

<blockquote><p>Người xem hồ sơ không chấm điểm món đẹp nhất của bạn. Họ tìm món yếu nhất, vì món yếu nhất mới nói được mức sàn mà bạn luôn làm được. Bỏ một bài trung bình ra khỏi bộ hồ sơ thường làm cả bộ mạnh lên.</p></blockquote>

<p>Ba dòng mô tả quan trọng hơn vẻ ngoài nhiều người tưởng. Khi bạn viết được phần nào khó và bạn xử lý ra sao, người đọc hiểu bạn nhận thức được việc mình làm. Khi phần mô tả chỉ có tên phần mềm và vài thẻ gắn, hồ sơ của bạn trông giống mọi hồ sơ khác.</p>

<figure>
  <img src="assets/mercedes-g63-khung-gam-va-doi-ky-thuat.webp" alt="Khung gầm xe Mercedes G63 dựng 3D nằm giữa đường, vài nhân vật đội mũ bảo hiểm quỳ xung quanh kiểm tra, ánh sáng ngược vàng cam" loading="lazy" width="1800" height="1013">
  <figcaption><strong>Một cảnh trong TVC Mercedes G63 do LXAM Studio thực hiện.</strong> Hình dạng này hợp để làm món thứ tư trong hồ sơ: nó cho thấy bạn tổ chức được cảnh nhiều vật thể và giữ được ánh sáng thống nhất, hai thứ mà ảnh một món đặt trên nền trơn không chứng minh được.</figcaption>
</figure>

<h2>Những thứ làm portfolio 3D mất điểm nhanh nhất</h2>

<p>Phần này rút từ những bộ hồ sơ chúng tôi được gửi tới xem. Lỗi lặp lại nhiều hơn người ta nghĩ, và phần lớn sửa được trong một buổi.</p>

<p>Trộn bài theo hướng dẫn vào mà không ghi nguồn là lỗi nặng nhất. Người trong nghề nhận ra ngay những bài phổ biến, và khi họ nhận ra, mọi món còn lại cũng bị nghi ngờ theo.</p>

<p>Lỗi thứ hai là nhồi số lượng. Mười hai món trong đó bảy món dở kém hơn hẳn bốn món chọn lọc. Lỗi thứ ba là ảnh quá tối hoặc quá nhiều hậu kỳ tới mức không còn nhìn ra khối. Lỗi thứ tư là không nói rõ phần nào do bạn làm trong một dự án nhóm, thứ sẽ thành vấn đề lớn nếu người tuyển hỏi lại ở vòng phỏng vấn.</p>

<p>Lỗi thứ năm là để hình có AI tham gia mà không ghi chú gì. Người xem trong nghề nhận ra, nên ghi rõ khâu nào bạn dựng và khâu nào AI làm thì giữ được độ tin cậy, cách làm nằm trong bài <a href="blog-ai-ket-hop-3d-quy-trinh-lam-hinh.html">AI kết hợp 3D trong quy trình làm hình</a>.</p>

<p>Lỗi cuối cùng thuộc về kỹ thuật trình bày: ảnh nặng vài chục megabyte, trang tải chậm, người xem thoát trước khi hình hiện ra. Xuất ảnh ở cạnh dài khoảng 2000 pixel là đủ cho gần hết mọi nhu cầu xem trên màn hình.</p>

<h2>Danh sách kiểm tra trước khi gửi portfolio 3D đi</h2>

<p>Chạy qua danh sách này với bộ hồ sơ hiện tại của bạn. Thiếu quá hai dòng thì chưa nên gửi.</p>

<ul>
<li>Món mạnh nhất nằm ở vị trí đầu tiên, không phải món mới nhất.</li>
<li>Không còn món nào bạn phải giải thích hộ nó khi người khác xem.</li>
<li>Mỗi món có ít nhất một ảnh lưới hoặc một ảnh cho thấy cấu trúc.</li>
<li>Mỗi món có ba tới bốn dòng nói rõ đề bài và vai trò của bạn.</li>
<li>Bài theo hướng dẫn được ghi rõ nguồn, bài tự đặt được ghi rõ là tự đặt.</li>
<li>Có ít nhất một món thuộc đúng ngành hàng của nơi bạn đang gửi tới.</li>
<li>Toàn bộ ảnh tải xong trong vài giây trên mạng di động.</li>
<li>Tên và cách liên hệ nằm ngay trang đầu, không bắt người xem tìm.</li>
</ul>

<p>Dạng bằng chứng mà một nơi dạy nghề nên đưa ra cũng theo logic ấy, có cả bài tốt lẫn bài còn yếu kèm nhận xét, như trang <a href="hoc-vien.html">bài tập học viên</a> của chúng tôi. Ảnh đẹp thì tải ở đâu cũng có, còn một file sạch và một nhận xét cụ thể thì không mượn được.</p>

<h2>Portfolio 3D cần có gì khi bạn chưa đi làm ngày nào</h2>

<p>Đây là tình huống của gần hết người mới, và nó không phải trở ngại lớn như nhiều người sợ. Không ai chờ bạn có dự án thương mại ở bộ hồ sơ đầu tiên. Thứ họ chờ là bằng chứng rằng bạn làm việc được theo một đề bài.</p>

<p>Cách làm gọn nhất: chọn ba sản phẩm có thật đang bán trên thị trường, tự viết cho mỗi món một đề bài ngắn như cho một ảnh trưng bày và một ảnh chi tiết, rồi làm đúng như đang nhận việc, kể cả việc đặt hạn hoàn thành cho mình. Ghi rõ trong mô tả rằng đây là bài tự đặt. Không ai trừ điểm sự trung thực, nhưng việc nói quá về kinh nghiệm thì bị phát hiện rất nhanh ở vòng sau. Nếu bộ hồ sơ này là để nhận việc tự do chứ không phải để xin việc ở công ty, đọc thêm <a href="blog-hoc-blender-de-lam-freelancer.html">học Blender để làm freelancer</a>, vì thứ khách cần thấy có khác đôi chút.</p>

<p>Nếu bạn muốn làm bộ hồ sơ theo lộ trình có người chữa bài từng tuần thay vì tự mò, cách chia sáu món theo từng chặng nằm ở bài <a href="blog-kem-1-1-lam-portfolio-3d.html">kèm 1 kèm 1 làm portfolio 3D</a>. Còn nếu bạn đang phân vân nên nhắm nhánh nào trong nghề trước khi dồn sức vào hồ sơ, trang <a href="nghe-nghiep.html">nghề 3D artist</a> mô tả các nhánh và loại việc tương ứng, và bài <a href="blog-nghe-3d-artist-luong-bao-nhieu.html">nghề 3D artist lương bao nhiêu</a> nói rõ bộ hình ở mức nào thì đổi được sang mức thu nhập nào.</p>

<h2>Hỏi đáp</h2>

<p class="faq-q">Portfolio 3D cần có bao nhiêu món là đủ?</p>
<p>Sáu món hoàn chỉnh là đủ cho vòng hồ sơ đầu tiên, và bốn món cũng đã mở được cửa nếu cả bốn đều sạch. Số lượng gần như không được tính điểm, vì người xem chỉ lướt khoảng một tới hai phút và dừng ở món yếu nhất chứ không ở món mạnh nhất. Thêm món thứ mười hai mà nó kém hơn mức trung bình của chín món trước thì bạn vừa kéo cả bộ xuống.</p>

<p class="faq-q">Bài làm theo hướng dẫn trên mạng có được đưa vào portfolio 3D không?</p>
<p>Được, với hai điều kiện. Một là bạn ghi rõ đó là bài theo hướng dẫn và ghi tên tác giả gốc. Hai là bạn đã đổi ít nhất một lớp của bài, thường là ánh sáng hoặc vật liệu, rồi nói được vì sao đổi. Giấu nguồn là rủi ro lớn nhất, vì người tuyển trong nghề này thường đã xem qua đúng những bài hướng dẫn phổ biến đó.</p>

<p class="faq-q">Chưa có khách hàng nào thì lấy đề bài ở đâu?</p>
<p>Lấy một sản phẩm có thật đang bán, tự đặt cho mình một yêu cầu cụ thể như một ảnh trưng bày và một ảnh chi tiết, rồi làm đúng như đang nhận việc. Ghi rõ trong phần mô tả rằng đây là bài tự đặt, không phải việc đã giao. Cách này cho bạn đề bài gần với thực tế mà không phải nói sai về kinh nghiệm.</p>

<p class="faq-q">Nên đăng portfolio 3D ở đâu, ArtStation hay trang riêng?</p>
<p>Nơi đăng ít quan trọng hơn cách sắp xếp. Một trang có sẵn cộng đồng giúp bạn được nhìn thấy, một trang riêng giúp bạn kiểm soát thứ tự và phần chú thích. Nếu chỉ chọn một thì bắt đầu ở nơi có sẵn người xem, miễn là món mạnh nhất nằm ở ô đầu tiên và mỗi món đều có mô tả ngắn về vai trò của bạn.</p>

<p class="faq-q">Có nên đưa ảnh lưới vào portfolio 3D không?</p>
<p>Nên, nhưng đặt sau ảnh cuối chứ không đặt trước. Ảnh cuối quyết định người xem có dừng lại hay không, ảnh lưới quyết định họ có tin bạn tự làm hay không. Với hồ sơ gửi studio thì ảnh lưới gần như bắt buộc, vì người xem nghề muốn biết bạn tổ chức file ra sao. Với khách hàng trực tiếp thì phần lớn họ không quan tâm, để ở cuối hoặc bỏ cũng được. Một ví dụ bày đủ hai lớp này nằm ở <a href="du-an-hoc-vien.html#anh-tuan">bài dựng xe của học viên Anh Tuấn</a> trong trang bài học viên.</p>

<p class="faq-q">Portfolio 3D có cần đoạn chuyển động không hay ảnh tĩnh là đủ?</p>
<p>Ảnh tĩnh đủ để xin việc dựng hình và kết xuất sản phẩm. Một đoạn quay quanh dài tám tới mười hai giây chủ yếu để chứng minh khối chịu được mọi góc nhìn, thứ mà một ảnh tĩnh chọn góc đẹp có thể che giấu. Nếu bạn nhắm mảng quảng cáo hoặc sự kiện thì đoạn chuyển động chuyển từ nên có thành bắt buộc.</p>

<hr class="hr">

<p>Nếu bạn muốn một nhận xét thẳng về bộ hồ sơ đang có, gửi cho chúng tôi hai ba món và một câu nói rõ bạn đang nhắm loại việc nào. Chúng tôi sẽ chỉ ra món nên bỏ ra trước khi nói tới món nên thêm vào. Muốn đi theo lộ trình có đầu ra từng tuần thì hai hệ ở trang <a href="khoa-hoc.html">khoá học 3D Blender</a> ghi rõ mỗi chặng bạn phải nộp được gì, và nếu bạn mới bắt đầu thì tải <a href="cam-nang.html">cẩm nang Blender</a> làm hết phần bài tập trong đó trước đã.</p>
""",
    },
    {
        "slug": "hoc-render-cycles-va-eevee",
        "title": "Học render Cycles và Eevee: chọn theo từng việc",
        "desc": "Học render Cycles và Eevee đúng thứ tự: engine nào cho việc nào, bảng so sánh thời gian và chất lượng, cùng các lỗi khiến ảnh Eevee trông rẻ tiền.",
        "tag": "Kỹ thuật",
        "date": "2026-11-18",
        "date_vn": "18/11/2026",
        "read": "13 phút đọc",
        "thumb": "assets/blog-thumb-hoc-render-cycles-va-eevee.webp",
        "faq": [
            ('Học render Cycles và Eevee thì nên học cái nào trước?',
             'Cycles trước, nhưng chỉ ở mức cảnh đơn giản. Cycles tính ánh sáng theo đường đi nên nó phản hồi đúng với mọi thứ bạn chỉnh, và chính phản hồi đúng đó dạy bạn ánh sáng. Khi đã đọc được một tấm hình đúng sai ở đâu, chuyển sang Eevee bạn sẽ biết mình đang bù phần nào bị thiếu, thay vì chỉnh mò cho tới lúc trông tạm được.'),
            ('Eevee có thay được Cycles cho ảnh sản phẩm không?',
             'Được với nhóm sản phẩm bề mặt đục như nhựa, vải, gỗ, kim loại sơn, nếu bạn dựng thêm ánh sáng phản xạ bằng tay. Không nên với kính, nước, rượu, đá quý hoặc bất cứ thứ gì ăn tiền ở khúc xạ, vì phần Eevee phải đoán lại đúng là phần khách hàng nhìn vào đầu tiên.'),
            ('Vì sao ảnh Eevee của tôi trông phẳng và rẻ tiền hơn ảnh Cycles?',
             'Thường do ba thứ cộng lại: thiếu ánh sáng dội lại nhiều lần, bóng đổ tiếp xúc quá nhạt, và phản chiếu của những vật nằm ngoài khung hình bị mất. Cả ba đều bù được bằng đèn phụ, bằng khối chắn sáng đặt ngoài khung và bằng ảnh môi trường, nhưng bạn phải biết là mình đang bù.'),
            ('Máy yếu thì học render kiểu nào cho đỡ nản?',
             'Dựng và căn sáng trong Eevee cho nhanh, chỉ bật Cycles ở khung cuối và render ở cạnh dài nhỏ hơn trước khi xuất bản chính. Máy không có card đồ hoạ rời vẫn học được hết phần tư duy ánh sáng, chỉ là mỗi lần kiểm tra bản cuối sẽ lâu hơn.'),
            ('Học render bao lâu thì ra được ảnh dùng được cho hồ sơ?',
             'Ước lượng từ người học quanh LXAM Studio: khoảng tám tới mười hai tuần nếu học đều vài buổi mỗi tuần và có người sửa bài, lâu hơn đáng kể nếu tự mò. Phần tốn thời gian không phải là các nút trong engine mà là học cách nhìn ra tấm hình của mình đang sai ở đâu.'),
        ],
        "body": """
<p class="lead">Học render Cycles và Eevee không phải là chọn một và bỏ một. Cycles tính đường đi của ánh sáng nên cho kết quả đúng vật lý, hợp với ảnh sản phẩm và những bề mặt ăn tiền ở khúc xạ. Eevee tính xấp xỉ gần thời gian thực nên hợp với bản nháp, cảnh rộng và video dài. Thứ tự học nhanh nhất là hiểu ánh sáng trong Cycles trước, rồi mang hiểu biết đó sang Eevee để biết mình đang đánh đổi cái gì.</p>

<p>Phần lớn người mới học render theo chiều ngược lại. Họ bắt đầu ở Eevee vì nó hiện ra ngay, quen tay với việc kéo thanh trượt cho tới khi hình trông tạm được, rồi một ngày mở Cycles lên và không hiểu vì sao cùng một cảnh lại ra hai kết quả khác hẳn. Bài này sắp lại cho gọn: hai engine khác nhau ở đâu, việc nào thuộc về engine nào, và những lỗi lặp đi lặp lại ở cả hai phía.</p>

<h2>Cycles và Eevee khác nhau ở đâu, nói gọn trong một đoạn</h2>

<p>Khác biệt gốc nằm ở chỗ một bên mô phỏng ánh sáng, một bên vẽ lại hình. Mọi điểm mạnh và điểm yếu còn lại đều mọc ra từ đó, nên hiểu đoạn này rồi thì các lựa chọn phía sau gần như tự hiện ra.</p>

<h3>Cycles tính theo đường đi của tia sáng</h3>

<p>Cycles bắn tia từ máy quay vào cảnh, cho tia dội qua các bề mặt và cộng dần ánh sáng thu được. Vì nó mô phỏng đúng cách ánh sáng cư xử, bạn gần như không phải nói dối với nó: đặt một tấm phản quang bên trái thì vệt sáng xuất hiện đúng chỗ, dựng một ly thuỷ tinh có độ dày thì khúc xạ ra đúng hình. Giá phải trả là thời gian, và khi số tia chưa đủ thì ảnh bị nhiễu hạt.</p>

<h3>Eevee dựng hình theo khung hình đang nhìn thấy</h3>

<p>Eevee vẽ cảnh theo kiểu của một engine game: nó xử lý những gì nằm trong khung hình và dùng nhiều phép xấp xỉ để giả lập hiệu ứng ánh sáng. Các bản Blender gần đây đã cải thiện đáng kể phần bóng đổ và ánh sáng gián tiếp, nhưng bản chất vẫn là xấp xỉ. Thứ nằm ngoài khung hình thì engine không biết tới, nên một tấm phản quang đặt sau máy quay sẽ không tự động hiện vào bề mặt kim loại như ở Cycles.</p>

<p>Nói cách khác, Cycles trả lời câu hỏi ánh sáng sẽ đi thế nào, còn Eevee trả lời câu hỏi khung hình này trông ra sao nếu ta chấp nhận vài phép tính tắt. Hai câu hỏi khác nhau, nên không có engine nào đúng hơn engine nào. Chỉ có engine hợp hoặc không hợp với đề bài đang nằm trên bàn.</p>

<h2>Khi nào dùng Cycles, khi nào dùng Eevee</h2>

<p>Bảng dưới đây là cách chúng tôi phân việc trong thực tế khi làm ảnh sản phẩm và phối cảnh. Các con số thời gian chỉ là ước lượng trên một máy để bàn phổ thông có card đồ hoạ rời, cảnh của bạn có thể lệch nhiều.</p>

<div class="table-wrap">
<table>
<thead><tr><th>Tiêu chí</th><th>Cycles</th><th>Eevee</th></tr></thead>
<tbody>
<tr><td>Cách tính ánh sáng</td><td>Mô phỏng theo đường tia</td><td>Xấp xỉ theo khung hình đang thấy</td></tr>
<tr><td>Thời gian một khung ảnh sản phẩm</td><td>Vài phút tới vài chục phút</td><td>Vài giây tới dưới một phút</td></tr>
<tr><td>Kính, nước, khúc xạ nhiều lớp</td><td>Đúng mà không cần mẹo</td><td>Dễ sai, phải dựng lại bằng tay</td></tr>
<tr><td>Ánh sáng dội lại nhiều lần</td><td>Có sẵn</td><td>Giới hạn, thường phải thêm đèn phụ</td></tr>
<tr><td>Phản chiếu vật nằm ngoài khung</td><td>Hiện đúng</td><td>Thiếu, phải dùng ảnh môi trường</td></tr>
<tr><td>Video dài nhiều khung</td><td>Tốn, cần tính trước chi phí</td><td>Hợp, đây là chỗ Eevee thắng rõ</td></tr>
<tr><td>Duyệt bố cục qua lại với khách</td><td>Chậm</td><td>Nhanh, sửa tới đâu thấy tới đó</td></tr>
<tr><td>Rủi ro lớn nhất</td><td>Nhiễu hạt và thời gian</td><td>Hình phẳng, vật liệu sai chất</td></tr>
</tbody>
</table>
</div>

<p>Quy tắc rút gọn từ bảng này: việc nào mà khách hàng sẽ phóng to lên xem chất liệu thì để Cycles, việc nào cần nhiều khung hoặc cần sửa nhanh trước mặt người duyệt thì để Eevee. Phần kỹ năng chung cho cả hai, tức là đọc ánh sáng và đọc vật liệu, nằm trong <a href="blog-khoa-hoc-render.html">khoá học render</a> và nó không đổi khi bạn đổi engine.</p>

<h2>Thứ tự học render hợp lý cho người mới</h2>

<p>Nhiều người học hai engine song song ngay từ đầu rồi rối. Ba chặng dưới đây chia việc ra cho đỡ loãng, mỗi chặng có một đầu ra kiểm chứng được.</p>

<h3>Chặng một: học ánh sáng trong Cycles với cảnh đơn giản</h3>

<p>Một vật thể, một mặt sàn, một nguồn sáng chính. Đổi kích thước nguồn sáng và nhìn bóng đổ mềm hay cứng theo. Đổi góc đèn và nhìn khối nổi lên hay bẹt đi. Vì Cycles phản hồi đúng, bạn học được quan hệ nhân quả thật chứ không học mẹo. Năm lỗi hay gặp ở chặng này được liệt kê trong bài <a href="blog-5-loi-lighting.html">học lighting trong Blender</a>, soát lại theo danh sách đó trước khi đi tiếp.</p>

<h3>Chặng hai: mang đúng cảnh đó sang Eevee</h3>

<p>Đừng dựng cảnh mới. Lấy chính cảnh vừa làm, chuyển engine, rồi ghi ra giấy những chỗ khác nhau. Bóng tiếp xúc nhạt đi, vùng tối mất chi tiết, kim loại không còn phản chiếu đúng thứ. Mỗi khác biệt bạn tìm ra là một bài học về chỗ Eevee đang tính tắt, và cũng là danh sách những thứ bạn sẽ phải bù bằng tay về sau.</p>

<h3>Chặng ba: chọn engine theo đề bài, không theo thói quen</h3>

<p>Tới đây bạn cũng đủ nền để xét tới chuyện đưa <a href="blog-ai-ket-hop-3d-quy-trinh-lam-hinh.html">AI kết hợp 3D</a> vào quy trình, vì bạn đã phân biệt được hình đúng và hình chỉ trông đúng. Một ảnh chai rượu có nhãn kim loại thì chọn Cycles ngay từ đầu, vì thời gian bạn bỏ ra để ép Eevee ra đúng khúc xạ sẽ nhiều hơn thời gian render. Một đoạn đi máy dài hai mươi giây qua gian hàng thì chọn Eevee ngay từ đầu, vì nhân số khung lên là ra ngay câu trả lời.</p>

<blockquote><p>Người mới thường hỏi engine nào đẹp hơn. Câu hỏi dùng được hơn là engine nào trả lời đúng câu hỏi của tấm hình này. Một ảnh kính trong Eevee và một đoạn phim dài trong Cycles đều là chọn sai công cụ, dù cả hai vẫn ra hình.</p></blockquote>

<figure>
  <img src="assets/chivas18-vcca-khoi-trung-tam.webp" alt="Phối cảnh 3D không gian triển lãm Chivas 18, khối điêu khắc xanh dương nhiều mặt đặt trên bục có viền đèn LED, tranh treo tường được rọi đèn spot" loading="lazy" width="1800" height="810">
  <figcaption><strong>Một phối cảnh triển lãm do LXAM Studio dựng.</strong> Dạng cảnh này là chỗ hai engine phân vai rõ nhất: duyệt bố cục và vị trí đèn thì chạy Eevee cho nhanh, còn khung cuối có kim loại và đèn LED hắt nhiều lần thì chuyển sang Cycles vì ánh sáng dội lại chính là thứ làm không gian có chiều sâu.</figcaption>
</figure>

<p>Cách phân vai này cũng là cách chúng tôi làm việc khi nhận dựng <a href="blog-phoi-canh-su-kien-3d.html">phối cảnh sự kiện 3D</a>. Khách duyệt bố cục trên bản Eevee trong ngày, bản Cycles chỉ chạy khi mọi thứ đã chốt, nhờ vậy không ai phải chờ một đêm render để biết cái bục đặt lệch nửa mét.</p>

<h2>Những lỗi hay gặp khi học render Eevee</h2>

<p>Gần như mọi tấm hình Eevee trông rẻ tiền đều rơi vào một trong các lỗi dưới đây, và phần lớn sửa được trong một buổi.</p>

<p>Lỗi thứ nhất là bỏ qua ánh sáng dội lại. Ở Cycles, tường trắng tự hắt sáng lên vật thể. Ở Eevee phần này yếu hơn nhiều, nên bạn phải đặt thêm một đèn diện rộng cường độ thấp đóng vai bức tường. Không làm bước này thì vùng tối của bạn sẽ chết đen và cả hình trông như dán lên nền.</p>

<p>Lỗi thứ hai là quên bóng đổ tiếp xúc. Chỗ vật chạm sàn phải tối lại rõ rệt. Thiếu vệt tối đó, não người xem lập tức hiểu là vật đang lơ lửng, dù không ai gọi tên được vì sao.</p>

<p>Lỗi thứ ba là trông chờ Eevee tự biết thứ nằm ngoài khung hình. Mặt kim loại cần có gì đó để phản chiếu. Nếu cảnh của bạn trống xung quanh thì hãy gắn một ảnh môi trường hoặc dựng vài khối sáng tối đặt ngoài khung, đúng như cách người chụp ảnh thật kê tấm hắt sáng.</p>

<p>Lỗi thứ tư là đẩy hậu kỳ quá tay để cứu một bản render sai. Thêm bloom, thêm tương phản, thêm màu, và kết quả là một tấm hình vừa chói vừa bết. Sửa ở gốc luôn rẻ hơn, nhất là khi gốc chỉ là một cái đèn đặt sai độ cao.</p>

<h2>Những lỗi hay gặp khi học render Cycles</h2>

<p>Phía Cycles thì lỗi thường không nằm ở thẩm mỹ mà nằm ở thời gian. Người mới hay trả giá bằng cả đêm render cho những thứ đáng lẽ chỉ tốn vài phút.</p>

<p>Lỗi phổ biến nhất là tăng số mẫu lên thật cao để xử lý nhiễu, trong khi nguyên nhân nhiễu nằm ở nguồn sáng quá nhỏ hoặc ở vật liệu nhiều lớp bóng chồng nhau. Nguồn sáng to hơn một chút thường làm ảnh sạch nhanh hơn gấp nhiều lần so với việc nhân đôi số mẫu. Mười cách cắt thời gian khác nằm trong bài <a href="blog-render-nhanh-hon-blender-cycles.html">render nhanh hơn trong Blender Cycles</a>.</p>

<p>Lỗi thứ hai là để số lần dội sáng cao mặc định cho mọi cảnh. Một cảnh sản phẩm trên nền trơn hiếm khi cần nhiều lần dội như một nội thất kín. Giảm đúng chỗ này tiết kiệm thời gian mà mắt thường không nhận ra khác biệt.</p>

<p>Lỗi thứ ba là dùng khử nhiễu như một tấm chăn phủ lên mọi vấn đề. Khử nhiễu mạnh làm mất chi tiết nhỏ, và thứ đầu tiên bị xoá thường là vết xước trên kim loại, đúng cái phần khiến bề mặt trông thật. Hãy để ảnh sạch một cách tự nhiên trước, rồi mới khử nhiễu ở mức vừa.</p>

<p>Lỗi thứ tư là đổ lỗi cho máy quá sớm. Máy có ảnh hưởng, nhưng một cảnh dựng gọn chạy trên máy trung bình vẫn nhanh hơn một cảnh bừa bộn chạy trên máy mạnh. Nếu bạn đang cân nhắc nâng cấp, phần nào thực sự đáng tiền được phân tích trong bài <a href="blog-cau-hinh-may-hoc-blender.html">cấu hình máy học Blender</a>.</p>

<figure>
  <img src="assets/khoa-cua-thong-minh-ban-phim-cam-ung.webp" alt="Ảnh render cận cảnh khoá cửa thông minh màu đen, viền kim loại sáng, bàn phím cảm ứng hiện mờ trên mặt kính, nền xám chuyển sắc" loading="lazy" width="1800" height="1800">
  <figcaption><strong>Một ảnh sản phẩm khoá cửa thông minh do LXAM Studio dựng.</strong> Đây là loại hình nên để Cycles làm: giá trị của ảnh nằm ở vệt sáng chạy dọc viền kim loại và ở độ mờ của mặt kính, hai thứ phụ thuộc vào phản chiếu chính xác. Ép Eevee ra đúng hai chi tiết này thường tốn nhiều công hơn là chờ Cycles chạy.</figcaption>
</figure>

<p>Nếu bạn đang cần ảnh thương mại gấp mà chưa đủ tay nghề cho nhóm bề mặt khó này, cách chúng tôi xử lý và các mốc bàn giao được mô tả ở trang <a href="blog-dich-vu-render-3d-san-pham.html">dịch vụ render 3D sản phẩm</a>. Còn nếu mục tiêu của bạn là tự làm được, hãy giữ nguyên lộ trình ba chặng ở trên và đừng nhảy cóc.</p>

<h2>Danh sách kiểm tra trước khi bấm nút render</h2>

<p>Chạy qua danh sách này mỗi lần, cho cả hai engine. Nó ngắn, và nó tiết kiệm nhiều đêm làm lại hơn bạn tưởng.</p>

<ul>
<li>Đã chọn engine theo đề bài, không theo engine đang mở sẵn.</li>
<li>Cảnh có ít nhất một nguồn sáng chính đủ to để bóng đổ mềm đúng ý.</li>
<li>Vùng tối còn đọc được chi tiết, không chết đen thành mảng.</li>
<li>Chỗ vật chạm sàn có vệt tối tiếp xúc rõ ràng.</li>
<li>Mặt kim loại và mặt bóng đang phản chiếu một thứ có thật trong cảnh.</li>
<li>Tỉ lệ khung hình và cạnh dài đúng với nơi ảnh sẽ được dùng.</li>
<li>Đã render thử một khung nhỏ trước khi chạy bản đầy đủ.</li>
<li>Đã lưu file và ghi lại thiết lập, để bản sửa sau không phải dò lại từ đầu.</li>
</ul>

<p>Thói quen render thử một khung nhỏ nghe tầm thường nhưng là thứ phân biệt người làm nghề với người mới rõ nhất. Một bản thử mất ba phút có thể cứu một bản chính mất ba tiếng, và nó cũng là lúc bạn phát hiện ra mình quên tắt một đèn hay quên đổi vật liệu.</p>

<h2>Học render Cycles và Eevee trong bao lâu thì đủ dùng</h2>

<p>Mức đủ dùng ở đây hiểu là bạn ra được một ảnh sản phẩm sạch, tự chẩn đoán được lỗi và không phải chỉnh mò. Ước lượng từ người học quanh LXAM Studio là khoảng tám tới mười hai tuần nếu học đều và có người sửa bài, dài hơn đáng kể nếu tự học ngắt quãng.</p>

<p>Điểm nghẽn gần như luôn giống nhau: không phải nút nào nằm ở đâu, mà là nhìn một tấm hình và nói được nó sai ở chỗ nào. Kỹ năng đó chỉ lớn lên khi có người chỉ vào bài của bạn và nói thẳng, hoặc khi bạn tự so bản Cycles và bản Eevee của cùng một cảnh đủ nhiều lần. Thứ tự tổng thể của các kỹ năng, từ dựng hình tới hậu kỳ, nằm trong <a href="blog-lo-trinh-tu-hoc-blender.html">lộ trình tự học Blender</a>. Còn nếu bạn vốn quen V-Ray hoặc Corona và đang đổi công cụ, phần tên gọi tương đương nằm trong bài <a href="blog-chuyen-tu-3ds-max-sang-blender.html">chuyển từ 3ds Max sang Blender</a>.</p>

<h2>Hỏi đáp</h2>

<p class="faq-q">Học render Cycles và Eevee thì nên học cái nào trước?</p>
<p>Cycles trước, nhưng chỉ ở mức cảnh đơn giản. Cycles tính ánh sáng theo đường đi nên nó phản hồi đúng với mọi thứ bạn chỉnh, và chính phản hồi đúng đó dạy bạn ánh sáng. Khi đã đọc được một tấm hình đúng sai ở đâu, chuyển sang Eevee bạn sẽ biết mình đang bù phần nào bị thiếu, thay vì chỉnh mò cho tới lúc trông tạm được.</p>

<p class="faq-q">Eevee có thay được Cycles cho ảnh sản phẩm không?</p>
<p>Được với nhóm sản phẩm bề mặt đục như nhựa, vải, gỗ, kim loại sơn, nếu bạn dựng thêm ánh sáng phản xạ bằng tay. Không nên với kính, nước, rượu, đá quý hoặc bất cứ thứ gì ăn tiền ở khúc xạ, vì phần Eevee phải đoán lại đúng là phần khách hàng nhìn vào đầu tiên.</p>

<p class="faq-q">Vì sao ảnh Eevee của tôi trông phẳng và rẻ tiền hơn ảnh Cycles?</p>
<p>Thường do ba thứ cộng lại: thiếu ánh sáng dội lại nhiều lần, bóng đổ tiếp xúc quá nhạt, và phản chiếu của những vật nằm ngoài khung hình bị mất. Cả ba đều bù được bằng đèn phụ, bằng khối chắn sáng đặt ngoài khung và bằng ảnh môi trường, nhưng bạn phải biết là mình đang bù.</p>

<p class="faq-q">Máy yếu thì học render kiểu nào cho đỡ nản?</p>
<p>Dựng và căn sáng trong Eevee cho nhanh, chỉ bật Cycles ở khung cuối và render ở cạnh dài nhỏ hơn trước khi xuất bản chính. Máy không có card đồ hoạ rời vẫn học được hết phần tư duy ánh sáng, chỉ là mỗi lần kiểm tra bản cuối sẽ lâu hơn.</p>

<p class="faq-q">Học render bao lâu thì ra được ảnh dùng được cho hồ sơ?</p>
<p>Ước lượng từ người học quanh LXAM Studio: khoảng tám tới mười hai tuần nếu học đều vài buổi mỗi tuần và có người sửa bài, lâu hơn đáng kể nếu tự mò. Phần tốn thời gian không phải là các nút trong engine mà là học cách nhìn ra tấm hình của mình đang sai ở đâu.</p>

<hr class="hr">

<p>Chọn xong engine rồi thì phần còn lại là thứ tự học đèn, nằm ở bài <a href="blog-giao-trinh-lighting-va-render-trong-blender.html">giáo trình lighting và render trong Blender</a>.</p>

<p>Nếu bạn muốn đi theo thứ tự có người chữa bài từng tuần thay vì tự so hai engine một mình, hai hệ ở trang <a href="khoa-hoc.html">khoá học 3D Blender</a> ghi rõ mỗi chặng bạn phải nộp được gì, và phần render nằm ở chặng <a href="blog-khoa-hoc-blender-nang-cao.html">khoá học Blender nâng cao</a>. Còn nếu bạn mới bắt đầu, tải <a href="cam-nang.html">cẩm nang Blender</a> và làm hết phần bài tập ánh sáng trong đó trước đã, vì mọi thứ trong bài này đều đứng trên nền đó.</p>
""",
    },
    {
        "slug": "hoc-blender-de-lam-freelancer",
        "title": "Học Blender để làm freelancer: cần gì, mất bao lâu",
        "desc": "Học Blender để làm freelancer cần kỹ năng nào, portfolio ra sao, bao lâu thì có job trả tiền và báo giá thế nào. Kèm bảng lộ trình và phần bất lợi ít ai nói.",
        "tag": "Nghề",
        "updated": "2026-12-05",
        "date": "2026-11-25",
        "date_vn": "25/11/2026",
        "read": "12 phút đọc",
        "thumb": "assets/blog-thumb-hoc-blender-de-lam-freelancer.webp",
        "faq": [
            ('Học Blender để làm freelancer thì bao lâu có job đầu tiên?',
             'Ước lượng từ người học quanh LXAM Studio là khoảng sáu tới mười hai tháng nếu học đều vài buổi mỗi tuần và có người sửa bài. Mốc quyết định không phải là số giờ ngồi máy mà là lúc bạn có ba món hoàn chỉnh cùng một mảng. Trước mốc đó bạn vẫn nhận được việc lẻ, nhưng là việc giá thấp và khách thường không quay lại.'),
            ('Làm freelancer 3D có cần bằng cấp hay chứng chỉ không?',
             'Không. Khách gần như luôn quyết định sau khi xem hình, không ai hỏi bằng. Thứ thay thế bằng cấp là một bộ hình nhất quán và một lần trả bài đúng hẹn. Chứng chỉ chỉ có ích khi bạn đi làm công ty hoặc làm hồ sơ ra nước ngoài.'),
            ('Mới học Blender thì nên nhận job rẻ để lấy kinh nghiệm không?',
             'Nhận một hai job rẻ để biết cảm giác làm việc với khách thì được. Nhưng đừng ở lại nhóm giá đó quá lâu, vì nhóm khách trả rẻ thường sửa nhiều, brief mơ hồ và không giới thiệu bạn cho ai khác. Tốt hơn là làm hai ba dự án tự đặt đề bài cho thật sạch rồi chào giá đúng mức.'),
            ('Freelancer 3D ở Việt Nam kiếm được bao nhiêu một tháng?',
             'Không có con số chung, vì nó phụ thuộc vào mảng, vào số khách quay lại và vào việc bạn có tự chạy được một shot từ brief tới duyệt hay không. Khoảng tham khảo theo cấp độ nằm trong bài nghề 3D artist lương bao nhiêu, nhưng hãy đọc nó như khoảng ước lượng chứ không phải cam kết.'),
            ('Nên làm freelancer toàn thời gian ngay hay vừa đi làm vừa nhận job?',
             'Phần lớn người đi đường dài đều bắt đầu bằng cách nhận job ngoài giờ trong sáu tới mười hai tháng, tới khi có hai ba khách quay lại đều thì mới nghỉ việc. Nhảy thẳng sang freelance toàn thời gian lúc chưa có khách quen là cách nhanh nhất để phải nhận mọi job giá rẻ.'),
        ],
        "body": """
<p class="lead">Học Blender để làm freelancer khác với học Blender cho vui ở ba chỗ: bạn phải chọn một mảng đủ hẹp, phải có bộ hình chứng minh được mảng đó, và phải biết quy một đề bài ra số ngày công. Phần mềm chỉ chiếm khoảng một nửa quãng đường. Ước lượng thường gặp là sáu tới mười hai tháng học đều mới tới job trả tiền đầu tiên, và job đó gần như luôn nhỏ hơn bạn tưởng.</p>

<p>Bài này viết cho người đã dùng được Blender ở mức cơ bản và đang tính lấy nó làm nghề tay trái hoặc nghề chính. Không có phần động viên. Thứ tự sẽ là: cần những gì, mất bao lâu, portfolio nên trông ra sao, tìm khách ở đâu, báo giá thế nào, và những mặt bất lợi mà các video hướng nghiệp hay bỏ qua.</p>

<h2>Học Blender để làm freelancer cần ba thứ, phần mềm chỉ là một</h2>

<p>Người mới thường nghĩ rào cản là kỹ thuật. Thực tế rào cản hay gặp hơn là không ai biết nên thuê bạn làm gì. Ba thứ dưới đây phải có đủ thì job mới tới đều, thiếu một thứ là chuỗi đứt ở đó.</p>

<h3>Một mảng hẹp đủ để khách nhớ tên bạn</h3>

<p>Khách không tìm người làm 3D nói chung. Họ tìm người dựng hình sản phẩm cho sàn thương mại điện tử, người làm phối cảnh gian hàng, người làm hình trang sức, người làm shot xe. Chọn một mảng không khoá bạn lại mãi mãi, nó chỉ quyết định bạn được nhớ tới trong hoàn cảnh nào. Người làm được mọi thứ ở mức trung bình thường thua người làm được một thứ ở mức sạch.</p>

<h3>Bộ hình chứng minh được mảng đó</h3>

<p>Ba món cùng một mảng có sức thuyết phục hơn mười món mỗi thứ một kiểu. Khách xem portfolio để trả lời đúng một câu hỏi: người này đã làm thứ giống việc của mình chưa. Chi tiết về số lượng và cách bày nằm ở bài <a href="blog-portfolio-3d-can-co-gi.html">portfolio 3D cần có gì</a>, phần dưới đây chỉ nói riêng điểm khác biệt khi bạn làm freelancer.</p>

<h3>Khả năng ước lượng thời gian và báo giá</h3>

<p>Đây là phần làm nhiều người giỏi kỹ thuật vẫn lỗ. Bạn phải nói được một đề bài mất bao nhiêu ngày công, bao nhiêu vòng sửa, và nếu khách đổi ý ở vòng ba thì tính thế nào. Cách bóc tách một đề bài thành các đầu việc tính tiền được nằm trong bài <a href="blog-bao-gia-dung-3d-san-pham.html">báo giá dựng 3D sản phẩm</a>, viết từ phía studio nhưng freelancer dùng lại được gần hết.</p>

<h2>Bộ kỹ năng tối thiểu để nhận job freelance đầu tiên</h2>

<p>Mức tối thiểu ở đây hiểu là đủ để nhận một job nhỏ có trả tiền mà không phải nhờ người khác cứu. Chưa phải mức giỏi, chỉ là mức không gây rủi ro cho khách.</p>

<table>
<thead><tr><th>Kỹ năng</th><th>Mức tối thiểu cần có</th><th>Dấu hiệu bạn chưa tới mức đó</th></tr></thead>
<tbody>
<tr><td>Dựng hình</td><td>Dựng đúng tỉ lệ từ ảnh và bản vẽ, lưới sạch, bo cạnh đọc được khi nhìn gần</td><td>Hình nhìn xa thì ổn, phóng to là lộ cạnh gãy</td></tr>
<tr><td>Chất liệu</td><td>Làm được nhựa, kim loại sơn, kim loại trần, thuỷ tinh ở mức tin được</td><td>Mọi vật trong cảnh đều bóng như nhau</td></tr>
<tr><td>Ánh sáng</td><td>Tự dựng được bộ đèn ba hướng, kiểm soát được vùng sáng và bóng đổ tiếp xúc</td><td>Phải dùng ảnh môi trường có sẵn mới ra hình</td></tr>
<tr><td>Render</td><td>Biết chọn engine theo việc, xử lý được nhiễu hạt, xuất đúng kích thước khách cần</td><td>Render xong mới phát hiện sai tỉ lệ khung</td></tr>
<tr><td>Hậu kỳ</td><td>Chỉnh màu, ghép lớp, xoá lỗi nhỏ mà không làm hình bẹt đi</td><td>Ảnh gốc và ảnh đã chỉnh trông như hai sản phẩm khác nhau</td></tr>
<tr><td>Làm việc với khách</td><td>Đọc brief, hỏi lại đúng chỗ thiếu, trả bài đúng hẹn, nhận sửa có giới hạn</td><td>Nhận job xong mới nhận ra thiếu thông tin quan trọng</td></tr>
</tbody>
</table>

<p>Nhìn bảng này thì thấy ngay: bốn dòng đầu là kỹ thuật, hai dòng cuối không phải. Người tự học thường mạnh ở phần trên và yếu hẳn ở phần dưới, vì tự học không có ai đóng vai khách. Nếu bạn còn phân vân chọn engine nào cho việc nào, đọc thêm <a href="blog-hoc-render-cycles-va-eevee.html">học render Cycles và Eevee</a> trước khi nhận job thật.</p>

<blockquote><p>Khách không trả tiền cho bản render đẹp nhất bạn từng làm. Họ trả tiền cho bản render đúng hẹn, đúng brief, và sửa được trong giới hạn đã thống nhất.</p></blockquote>

<h2>Mất bao lâu từ lúc mở Blender tới đồng tiền đầu tiên</h2>

<p>Mốc thời gian dưới đây là ước lượng từ nhóm người học quanh LXAM Studio, tính cho người học đều vài buổi mỗi tuần và có người sửa bài. Tự học ngắt quãng thì kéo dài hơn đáng kể, có người mất gấp đôi. Đây là khoảng tham khảo, không phải cam kết.</p>

<table>
<thead><tr><th>Giai đoạn</th><th>Khoảng thời gian ước lượng</th><th>Thứ bạn làm xong ở cuối giai đoạn</th></tr></thead>
<tbody>
<tr><td>Quen phần mềm</td><td>Khoảng 4 tới 8 tuần</td><td>Dựng lại được một vật thật, chưa cần đẹp</td></tr>
<tr><td>Ra được hình sạch</td><td>Khoảng 2 tới 4 tháng</td><td>Một ảnh sản phẩm đủ sạch để đưa lên hồ sơ</td></tr>
<tr><td>Có ba món cùng mảng</td><td>Khoảng 4 tới 8 tháng</td><td>Bộ hình trả lời được câu hỏi bạn làm mảng gì</td></tr>
<tr><td>Job trả tiền đầu tiên</td><td>Khoảng 6 tới 12 tháng</td><td>Một job nhỏ chạy trọn từ brief tới nghiệm thu</td></tr>
<tr><td>Khách quay lại lần hai</td><td>Thường sau job thứ ba tới thứ năm</td><td>Nguồn việc bắt đầu đều, bớt phải đi tìm</td></tr>
</tbody>
</table>

<p>Điểm đáng chú ý nằm ở dòng cuối. Job đầu tiên là cột mốc tâm lý, nhưng khách quay lại mới là cột mốc kinh tế. Rất nhiều người dừng ở job thứ nhất rồi quay về trạng thái đi tìm việc từ đầu, vì họ làm xong rồi biến mất thay vì giữ liên lạc.</p>

<h2>Portfolio của freelancer khác portfolio của người đi xin việc</h2>

<p>Người đi xin việc cần chứng minh tiềm năng, nên họ bày cả bài tập và quá trình. Freelancer cần chứng minh độ tin cậy, nên thứ cần bày là kết quả cuối ở định dạng khách dùng được ngay: ảnh đúng tỉ lệ khung của sàn, bộ ảnh nhiều góc cho một sản phẩm, hình có chú thích chi tiết kỹ thuật.</p>

<figure>
  <img src="assets/vplas-lot-xac.webp" alt="Render bút VPLAS cùng pin và cáp sạc trên nền đen, có đường chú thích tên từng phụ kiện, dựng bằng Blender" loading="lazy" width="1800" height="1012">
  <figcaption><strong>Một dạng hình khách hay đặt: bộ phụ kiện tách riêng kèm chú thích.</strong> Hình này không khó về dựng hình nhưng đòi hỏi đúng thứ khách cần, tức là đọc được tên từng món khi thu nhỏ trên trang bán hàng. Dạng bài như vậy đáng đưa vào hồ sơ hơn một cảnh phức tạp không ai đặt bao giờ.</figcaption>
</figure>

<p>Thêm một điểm nữa: với mỗi món trong hồ sơ, viết hai ba dòng nói rõ đề bài là gì và bạn giải quyết ra sao. Khách đọc phần đó để đoán xem bạn có hiểu việc hay chỉ làm theo hướng dẫn. Nếu bạn chưa có dự án thật, tự đặt đề bài cho mình theo cách một khách hàng sẽ viết, đó cũng là cách làm bài trong <a href="blog-khoa-hoc-dung-hinh-san-pham.html">khoá học dựng hình sản phẩm</a>.</p>

<h2>Tìm khách ở đâu và báo giá thế nào</h2>

<p>Phần này ít liên quan tới Blender nhưng quyết định bạn sống được hay không với nghề.</p>

<h3>Ba nguồn khách thật, xếp theo độ bền</h3>

<ul>
  <li><strong>Người quen trong ngành.</strong> Bạn học cũ, người làm agency, thợ chụp sản phẩm, người làm thi công gian hàng. Nguồn này chậm lúc đầu nhưng bền nhất, vì nó đi kèm bảo chứng.</li>
  <li><strong>Các nhóm nghề và mạng xã hội.</strong> Đăng đều kết quả cuối, không đăng quá trình chưa xong. Khách lướt qua chỉ nhớ hình, không nhớ lời.</li>
  <li><strong>Sàn việc tự do.</strong> Nhanh có job nhưng cạnh tranh bằng giá và thường không có khách quay lại. Dùng để lấy nhịp làm việc trong vài tháng đầu thì hợp lý, coi là nguồn chính thì mệt.</li>
</ul>

<h3>Báo giá theo gói, đừng báo theo giờ khi còn mới</h3>

<p>Khi còn mới, bạn ước lượng thời gian chưa chuẩn, nên báo theo giờ gần như luôn lỗ. Báo theo gói thì phạm vi rõ: bao nhiêu góc hình, bao nhiêu vòng sửa, sửa ngoài phạm vi tính thêm thế nào. Luôn ghi rõ mức tạm ứng và thời điểm giao file gốc. Nếu muốn một khung giá có sẵn để đối chiếu, trang <a href="dich-vu.html">dịch vụ render 3D sản phẩm</a> liệt kê các đầu việc mà một job thật thường gồm.</p>

<h2>Mặt bất lợi của làm freelancer 3D, nói thẳng</h2>

<p>Nghề này được quảng cáo nhiều hơn mức nó xứng đáng, nên cần nói cả phần kia.</p>

<ul>
  <li><strong>Thu nhập không đều.</strong> Có tháng ba job chồng nhau, có tháng không có gì. Không có lương tháng nghĩa là bạn phải tự giữ một khoản đệm.</li>
  <li><strong>Bạn làm luôn phần việc hành chính.</strong> Tìm khách, viết báo giá, đòi nợ, xuất hoá đơn. Phần này ăn thời gian thật và không ai trả tiền cho nó.</li>
  <li><strong>Học một mình thì chậm.</strong> Không có người soi bài, lỗi của bạn lặp lại rất lâu mới tự phát hiện ra. Đây là lý do nhiều người chọn <a href="blog-hoc-kem-3d.html">học kèm 3D</a> ở giai đoạn giữa, đúng lúc đã biết mình thiếu gì nhưng chưa biết sửa ra sao.</li>
  <li><strong>Khách xấu tồn tại.</strong> Sẽ có người sửa vô hạn, trả chậm hoặc biến mất. Hợp đồng ngắn và tạm ứng là hai thứ cắt phần lớn rủi ro đó.</li>
  <li><strong>Phải tự cập nhật.</strong> Công cụ đổi liên tục, kể cả phần kết hợp AI vào quy trình làm hình. Không ai nhắc bạn học, và thị trường không chờ.</li>
</ul>

<p>Nói vậy không phải để can. Chỉ là người bước vào với kỳ vọng đúng thường trụ lâu hơn người bước vào vì một video quay cảnh làm việc ở quán cà phê.</p>

<h2>Danh sách kiểm tra trước khi nhận job freelance đầu tiên</h2>

<ul>
  <li>Bạn có ba món cùng một mảng, hoàn chỉnh tới bản cuối, không phải bài tập dở dang.</li>
  <li>Bạn dựng lại được một sản phẩm mới trong thời gian tự ước lượng, sai số dưới một phần ba.</li>
  <li>Bạn trả lời được câu hỏi khách hay hỏi nhất: bao lâu xong, bao nhiêu tiền, sửa mấy vòng.</li>
  <li>Bạn có nơi để khách xem hình trong vòng một phút, không bắt họ tải file về.</li>
  <li>Bạn đã viết ra phạm vi công việc thành văn bản, dù chỉ là một tin nhắn dài.</li>
  <li>Bạn biết mình sẽ làm gì nếu khách đòi sửa lần thứ năm.</li>
</ul>

<p>Thiếu hai mục trở lên thì chưa vội nhận job có trả tiền. Dành thêm vài tuần làm cho đủ, vì job đầu tiên hỏng sẽ lấy đi nhiều tự tin hơn là số tiền nó mang lại.</p>

<h2>Học Blender để làm freelancer có đáng không</h2>

<p>Đáng, với điều kiện bạn coi nó là một nghề chứ không phải một cách thoát khỏi công việc hiện tại. Phần kỹ thuật của Blender hoàn toàn học được bằng tài liệu miễn phí. Phần khó là giữ nhịp đủ lâu để đi hết đoạn từ hình đầu tiên tới khách thứ ba, và đoạn đó dài hơn vẻ ngoài của nó. Mức thu nhập tham khảo theo từng cấp độ nằm trong bài <a href="blog-nghe-3d-artist-luong-bao-nhieu.html">nghề 3D artist lương bao nhiêu</a>, đọc như khoảng ước lượng để tự đặt mục tiêu. Nếu bạn vẫn đang cân giữa làm tự do và vào làm cố định, trang <a href="nghe-nghiep.html">nghề 3D artist</a> liệt kê các vị trí trong studio và việc thật ở từng vị trí để bạn so hai hướng cạnh nhau.</p>

<p>Nếu bạn muốn rút ngắn đoạn giữa, thứ giúp nhiều nhất không phải thêm một khoá kỹ thuật mà là có người xem bài và nói thẳng bài đó thiếu gì so với mức khách chấp nhận được.</p>

<h2>Hỏi đáp</h2>

<p class="faq-q">Học Blender để làm freelancer thì bao lâu có job đầu tiên?</p>
<p>Ước lượng từ người học quanh LXAM Studio là khoảng sáu tới mười hai tháng nếu học đều vài buổi mỗi tuần và có người sửa bài. Mốc quyết định không phải là số giờ ngồi máy mà là lúc bạn có ba món hoàn chỉnh cùng một mảng. Trước mốc đó bạn vẫn nhận được việc lẻ, nhưng là việc giá thấp và khách thường không quay lại.</p>

<p class="faq-q">Làm freelancer 3D có cần bằng cấp hay chứng chỉ không?</p>
<p>Không. Khách gần như luôn quyết định sau khi xem hình, không ai hỏi bằng. Thứ thay thế bằng cấp là một bộ hình nhất quán và một lần trả bài đúng hẹn. Chứng chỉ chỉ có ích khi bạn đi làm công ty hoặc làm hồ sơ ra nước ngoài.</p>

<p class="faq-q">Mới học Blender thì nên nhận job rẻ để lấy kinh nghiệm không?</p>
<p>Nhận một hai job rẻ để biết cảm giác làm việc với khách thì được. Nhưng đừng ở lại nhóm giá đó quá lâu, vì nhóm khách trả rẻ thường sửa nhiều, brief mơ hồ và không giới thiệu bạn cho ai khác. Tốt hơn là làm hai ba dự án tự đặt đề bài cho thật sạch rồi chào giá đúng mức.</p>

<p class="faq-q">Freelancer 3D ở Việt Nam kiếm được bao nhiêu một tháng?</p>
<p>Không có con số chung, vì nó phụ thuộc vào mảng, vào số khách quay lại và vào việc bạn có tự chạy được một shot từ brief tới duyệt hay không. Khoảng tham khảo theo cấp độ nằm trong bài nghề 3D artist lương bao nhiêu, nhưng hãy đọc nó như khoảng ước lượng chứ không phải cam kết.</p>

<p class="faq-q">Nên làm freelancer toàn thời gian ngay hay vừa đi làm vừa nhận job?</p>
<p>Phần lớn người đi đường dài đều bắt đầu bằng cách nhận job ngoài giờ trong sáu tới mười hai tháng, tới khi có hai ba khách quay lại đều thì mới nghỉ việc. Nhảy thẳng sang freelance toàn thời gian lúc chưa có khách quen là cách nhanh nhất để phải nhận mọi job giá rẻ.</p>

<hr class="hr">

<p>Nếu bạn đang ở đoạn giữa, tức là ra được hình nhưng chưa biết nó còn thiếu gì so với mức khách trả tiền, hai hệ ở trang <a href="khoa-hoc.html">khoá học 3D Blender</a> ghi rõ mỗi chặng bạn phải nộp được gì và nộp cho ai chấm. Còn nếu bạn mới bắt đầu, tải <a href="cam-nang.html">cẩm nang Blender</a> và làm hết phần bài tập trong đó trước, vì mọi thứ trong bài này đều đứng trên nền đó.</p>
""",
    },
{
        "slug": "chuyen-tu-3ds-max-sang-blender",
        "title": "Chuyển từ 3ds Max sang Blender: lộ trình 4 tuần",
        "desc": "Chuyển từ 3ds Max sang Blender mất bao lâu, kỹ năng nào giữ được, công cụ nào tương đương, đưa file cũ sang kiểu gì. Kèm lộ trình bốn tuần và phần bất lợi.",
        "tag": "Định hướng",
        "date": "2026-11-27",
        "date_vn": "27/11/2026",
        "read": "11 phút đọc",
        "thumb": "assets/blog-thumb-chuyen-tu-3ds-max-sang-blender.webp",
        "faq": [
            ('Chuyển từ 3ds Max sang Blender mất bao lâu?',
             'Với người đã dùng 3ds Max thành thạo, ước lượng thường gặp là khoảng ba tới sáu tuần học đều để quay lại mức làm việc được, tính theo vài buổi mỗi tuần. Tuần đầu là tuần khó chịu nhất vì tay vẫn nhớ phím cũ. Từ tuần thứ ba trở đi tốc độ hồi lại khá nhanh, vì phần tư duy dựng hình và ánh sáng của bạn không mất đi đâu cả.'),
            ('Có nên bật Emulate 3 Button Mouse hay dùng keymap giống 3ds Max không?',
             'Keymap giả lập giúp tuần đầu dễ thở hơn nhưng kéo dài quãng chuyển. Lý do là mọi hướng dẫn, mọi add-on và mọi người bạn hỏi đều nói theo phím mặc định của Blender. Cách đỡ mệt nhất là giữ keymap mặc định, chỉ đổi lại vài phím bạn dùng nhiều nhất, và chấp nhận chậm trong khoảng mười ngày.'),
            ('File .max cũ có mở được trong Blender không?',
             'Không. Blender không đọc được định dạng .max. Bạn phải mở bằng 3ds Max rồi xuất ra FBX, OBJ hoặc USD, sau đó nhập vào Blender. Hình khối và UV thường sang được khá nguyên vẹn, còn vật liệu V-Ray hay Corona thì gần như phải dựng lại trong hệ node của Blender.'),
            ('Chuyển sang Blender rồi thì kỹ năng V-Ray có còn dùng được không?',
             'Phần hiểu biết về ánh sáng, phơi sáng, vật liệu phản xạ và khử nhiễu vẫn dùng được gần như toàn bộ, vì đó là kiến thức về nhiếp ảnh chứ không phải về một engine. Thứ mất đi là thói quen bấm theo giao diện V-Ray. Cycles có cách gọi tên khác nhưng cùng một logic, nên phần học lại chủ yếu là tên gọi và vị trí nút.'),
            ('Có nên bỏ hẳn 3ds Max hay dùng song song?',
             'Nếu công ty hoặc khách của bạn vẫn chạy file 3ds Max thì dùng song song là lựa chọn an toàn trong vài tháng đầu: dựng hoặc nhận file ở 3ds Max, đưa sang Blender để làm chất liệu, ánh sáng và render. Chỉ bỏ hẳn khi bạn đã chạy trọn một job thật bằng Blender mà không phải quay về phần mềm cũ để cứu khâu nào.'),
        ],
        "body": """
<p class="lead">Chuyển từ 3ds Max sang Blender thường mất khoảng ba tới sáu tuần để quay lại mức làm việc được, không phải vài ngày như các video giới thiệu hay nói. Phần khó không nằm ở tính năng, vì hầu hết việc bạn làm trong 3ds Max đều có chỗ tương ứng trong Blender. Phần khó nằm ở phím tắt, ở logic chọn đối tượng và ở việc bạn phải dựng lại toàn bộ vật liệu.</p>

<p>Bài này viết cho người đã dùng 3ds Max đi làm thật, mảng nội thất, kiến trúc, gian hàng hoặc sản phẩm, và đang tính đổi sang Blender. Nếu bạn chưa biết nên chọn phần mềm nào từ đầu thì đọc bài <a href="blog-blender-hay-3dsmax-c4d.html">Blender hay 3ds Max, C4D</a> trước, vì bài này giả định bạn đã quyết định chuyển rồi và chỉ cần biết chuyển ra sao cho đỡ mất thời gian.</p>

<h2>Chuyển từ 3ds Max sang Blender mất bao lâu</h2>

<p>Mốc dưới đây là ước lượng từ nhóm người học quanh LXAM Studio, phần lớn là người đã đi làm bằng 3ds Max từ hai năm trở lên. Con số này thay đổi theo mảng bạn làm, nên hãy đọc như khoảng tham khảo.</p>

<table>
<thead><tr><th>Mốc</th><th>Khoảng thời gian ước lượng</th><th>Dấu hiệu bạn đã qua mốc đó</th></tr></thead>
<tbody>
<tr><td>Hết bỡ ngỡ giao diện</td><td>Khoảng 3 tới 7 ngày</td><td>Không còn phải dừng lại tìm nút mỗi vài phút</td></tr>
<tr><td>Dựng lại được một vật quen thuộc</td><td>Khoảng 1 tới 2 tuần</td><td>Làm xong một món từng làm bằng 3ds Max, không cần xem hướng dẫn</td></tr>
<tr><td>Ra được hình sạch bằng Cycles</td><td>Khoảng 2 tới 4 tuần</td><td>Ánh sáng và chất liệu đạt mức bạn từng đạt ở phần mềm cũ</td></tr>
<tr><td>Quay lại tốc độ làm việc cũ</td><td>Khoảng 3 tới 6 tuần</td><td>Ước lượng được thời gian một job mà không hụt</td></tr>
<tr><td>Nhận job thật bằng Blender</td><td>Sau mốc trên, thường thêm 1 tới 2 tuần</td><td>Chạy trọn một job từ brief tới file giao mà không mở 3ds Max</td></tr>
</tbody>
</table>

<p>Điều đáng chú ý là mốc thứ tư, không phải mốc thứ nhất. Rất nhiều người dừng ở chỗ dùng được nhưng chậm hơn trước, thấy bực rồi quay lại phần mềm cũ. Nếu bạn đã quyết chuyển, hãy đặt kỳ vọng cho đúng: sẽ có khoảng hai tới ba tuần bạn làm chậm hơn mình của tháng trước.</p>

<h2>Kỹ năng bạn giữ được và thứ phải học lại</h2>

<p>Tin tốt là phần lớn thời gian bạn bỏ ra cho 3ds Max không mất. Phần mềm chỉ là lớp vỏ, bên dưới vẫn là cùng một nghề.</p>

<table>
<thead><tr><th>Nhóm</th><th>Giữ nguyên được</th><th>Phải học lại</th></tr></thead>
<tbody>
<tr><td>Dựng hình</td><td>Tư duy khối, tỉ lệ, đọc bản vẽ, cách chia lưới sạch</td><td>Phím tắt, cách chọn thành phần, tên gọi công cụ</td></tr>
<tr><td>Vật liệu</td><td>Hiểu biết về phản xạ, độ nhám, lớp phủ, bản đồ ảnh</td><td>Toàn bộ thư viện cũ, cách nối node trong Blender</td></tr>
<tr><td>Ánh sáng</td><td>Bố trí đèn, kiểm soát tương phản, phơi sáng</td><td>Tên thông số và cách đặt đèn trong Blender</td></tr>
<tr><td>Render</td><td>Cách khử nhiễu, chọn độ phân giải, xuất theo lớp</td><td>Thiết lập của Cycles và Eevee, cách chia lớp mới</td></tr>
<tr><td>Quy trình</td><td>Cách tổ chức cảnh, đặt tên, làm việc với khách</td><td>Cấu trúc collection thay cho layer và group cũ</td></tr>
</tbody>
</table>

<p>Nhìn cột giữa thì thấy ngay: thứ bạn giữ được nhiều hơn thứ phải bỏ. Đây cũng là lý do người có nghề chuyển nhanh hơn người mới học từ đầu rất nhiều, kể cả khi tuần đầu họ thấy vụng về. Ngược lại, nếu phần tư duy khối của bạn vốn chưa chắc thì đổi phần mềm không chữa được chuyện đó, lúc ấy nên xem bài <a href="blog-khoa-hoc-modeling-3d.html">khoá học modeling 3D</a> để biết một lớp dựng hình tử tế phải dạy gì và theo thứ tự nào. Nếu bạn muốn so Cycles với Eevee trước khi chọn engine chính, bài <a href="blog-hoc-render-cycles-va-eevee.html">học render Cycles và Eevee</a> chia theo từng loại việc chứ không chia theo thông số.</p>

<blockquote><p>Đổi phần mềm không làm mất nghề của bạn. Nó chỉ làm bạn chậm trong vài tuần, và phần lớn người bỏ cuộc là vì không chấp nhận nổi vài tuần đó.</p></blockquote>

<h2>Bảng đối chiếu những thứ bạn dùng hằng ngày</h2>

<p>Đây là phần tiết kiệm thời gian nhất cho tuần đầu. Thay vì tra từng thứ khi cần, in bảng này ra và để cạnh máy.</p>

<table>
<thead><tr><th>Trong 3ds Max</th><th>Tương đương trong Blender</th><th>Khác biệt cần nhớ</th></tr></thead>
<tbody>
<tr><td>Modifier Stack</td><td>Modifier Properties</td><td>Thứ tự vẫn từ dưới lên, nhưng không gộp theo nhóm như cũ</td></tr>
<tr><td>Editable Poly</td><td>Edit Mode với ba chế độ đỉnh, cạnh, mặt</td><td>Chuyển chế độ bằng phím số thay vì bấm biểu tượng</td></tr>
<tr><td>TurboSmooth</td><td>Subdivision Surface</td><td>Nên dùng kèm cạnh phụ hoặc bevel để giữ cạnh cứng</td></tr>
<tr><td>Chamfer</td><td>Bevel</td><td>Cho đổi số phân đoạn ngay trong lúc thao tác</td></tr>
<tr><td>Symmetry</td><td>Mirror</td><td>Phụ thuộc gốc toạ độ của đối tượng, kiểm tra trước khi dùng</td></tr>
<tr><td>Layer Manager</td><td>Collection trong Outliner</td><td>Lồng được nhiều tầng, dùng luôn để bật tắt khi render</td></tr>
<tr><td>Slate Material Editor</td><td>Shader Editor</td><td>Cùng kiểu node, khác tên và khác cách nối mặc định</td></tr>
<tr><td>V-Ray Physical Camera</td><td>Camera với phần Depth of Field và Exposure</td><td>Thông số phơi sáng nằm rải ở hai chỗ, không gộp một bảng</td></tr>
<tr><td>Render Elements</td><td>View Layer và Passes</td><td>Chia lớp linh hoạt hơn nhưng phải tự đặt tên cho gọn</td></tr>
</tbody>
</table>

<p>Có hai thói quen nên đổi sớm. Thứ nhất, dùng collection ngay từ ngày đầu thay vì để mọi thứ trong một đống, vì cảnh lớn mà không chia collection thì khâu render theo lớp sẽ rất khổ. Thứ hai, tập quen với việc chuột phải không phải là menu lệnh chính, phần lớn thao tác đi qua phím tắt và menu bên.</p>

<h2>Đưa file và thư viện cũ sang Blender</h2>

<p>Đây là chỗ nhiều người hụt hẫng nhất, nên nói thẳng: bạn không mang được cả thư viện sang. Hình khối thì sang được, phần còn lại thì không.</p>

<h3>Hình khối và UV</h3>

<p>Xuất từ 3ds Max ra FBX cho cảnh có nhiều đối tượng, OBJ cho vật đơn lẻ, USD nếu bạn làm việc theo nhóm và cần giữ cấu trúc. Trước khi xuất, kiểm tra đơn vị đo và reset xform, vì sai tỉ lệ lúc nhập vào là lỗi hay gặp nhất và thường chỉ lộ ra khi bạn đặt đèn.</p>

<h3>Vật liệu</h3>

<p>Vật liệu V-Ray hoặc Corona gần như luôn phải dựng lại. Thứ mang sang được là các file ảnh bản đồ. Cách đỡ mất công nhất là lập một bộ vật liệu gốc trong Blender cho những chất bạn dùng nhiều nhất, thường là nhựa, kim loại sơn, kim loại trần, gỗ, kính, rồi lưu thành file thư viện để nối vào cảnh sau này.</p>

<h3>Thư viện mẫu và add-on</h3>

<p>Phần lớn add-on của 3ds Max không có bản cho Blender, nhưng hệ sinh thái bên này cũng dày tương đương. Danh sách add-on nên cài cho người làm hard surface nằm ở bài <a href="blog-add-on-hard-surface-blender.html">add-on hard surface Blender</a>, cài vừa đủ thôi, cài nhiều quá thì tuần đầu càng rối.</p>

<figure>
  <img src="assets/chivas18-mat-bang-isometric-1.webp" alt="Mặt bằng isometric cắt nóc của một khu trưng bày, tường trắng, vách và màn hình màu xanh đậm, dựng và render bằng Blender" loading="lazy" width="1800" height="810">
  <figcaption><strong>Dạng hình quen thuộc với người làm 3ds Max: mặt bằng isometric cắt nóc để khách duyệt luồng đi.</strong> Loại bài này chuyển sang Blender khá êm vì chủ yếu là khối lớn và ánh sáng đều. Nó cũng là bài tập chuyển đổi tốt cho tuần thứ hai, trước khi bạn đụng tới cảnh nhiều chất liệu phức tạp.</figcaption>
</figure>

<h2>Lộ trình bốn tuần chuyển từ 3ds Max sang Blender</h2>

<p>Lộ trình này giả định bạn vẫn đi làm, học được khoảng một tới hai giờ mỗi ngày. Nguyên tắc xuyên suốt: không học dàn trải, mỗi tuần làm lại một việc bạn vốn đã làm được bằng phần mềm cũ.</p>

<table>
<thead><tr><th>Tuần</th><th>Trọng tâm</th><th>Bài phải nộp cuối tuần</th></tr></thead>
<tbody>
<tr><td>Tuần 1</td><td>Điều hướng, chọn đối tượng, phím tắt, collection</td><td>Dựng lại một món đồ đơn giản đã từng làm, chưa cần chất liệu</td></tr>
<tr><td>Tuần 2</td><td>Modifier, bevel, subdivision, nhập file FBX cũ</td><td>Một vật hard surface có cạnh sạch, nhìn gần không gãy</td></tr>
<tr><td>Tuần 3</td><td>Shader Editor, bộ vật liệu gốc, ánh sáng ba hướng</td><td>Một ảnh sản phẩm đủ sạch để đưa vào hồ sơ</td></tr>
<tr><td>Tuần 4</td><td>Cycles, khử nhiễu, render theo lớp, hậu kỳ</td><td>Làm lại một job cũ của chính bạn, so hai bản cạnh nhau</td></tr>
</tbody>
</table>

<p>Bài của tuần thứ tư là bài quan trọng nhất và cũng hay bị bỏ qua nhất. Khi đặt bản cũ và bản mới cạnh nhau, bạn thấy ngay mình còn thiếu khâu nào, thay vì đoán. Nếu muốn một thứ tự kỹ năng đầy đủ hơn cho giai đoạn sau, bài <a href="blog-lo-trinh-tu-hoc-blender.html">lộ trình tự học Blender</a> xếp bảy kỹ năng theo đúng thứ tự nên học.</p>

<h2>Những chỗ Blender thua 3ds Max, nói thẳng</h2>

<p>Không có phần mềm nào thắng toàn diện. Biết trước mấy điểm này sẽ đỡ bực hơn là phát hiện ra giữa lúc chạy job.</p>

<ul>
  <li><strong>Hệ sinh thái nội thất và kiến trúc.</strong> Thư viện model, vật liệu và plugin cho mảng này bên 3ds Max vẫn dày hơn, nhất là với người cần model nội thất thương mại.</li>
  <li><strong>Làm việc với file của đối tác.</strong> Nhiều công ty và nhà thầu vẫn gửi nhận bằng định dạng của 3ds Max. Bạn sẽ phải qua một bước chuyển đổi, và bước đó luôn có hao hụt.</li>
  <li><strong>Vài công cụ dựng hình theo bản vẽ.</strong> Một số thao tác quen tay trong 3ds Max phải thay bằng cách làm khác hoặc bằng add-on, chứ không có nút tương đương một đổi một.</li>
  <li><strong>Người xung quanh.</strong> Nếu cả nhóm dùng 3ds Max, bạn thành người duy nhất không nhờ được ai khi kẹt. Đây là bất lợi thật và ít người nhắc.</li>
</ul>

<p>Đổi lại, Blender được phần miễn phí, cập nhật nhanh, một mình chạy được cả chuỗi từ dựng hình tới dựng cảnh động, và cộng đồng tài liệu rất rộng. Với người làm sản phẩm, gian hàng hoặc hình quảng cáo, phần được thường lớn hơn phần mất. Với người làm nội thất số lượng lớn, cân nhắc kỹ hơn.</p>

<h2>Danh sách kiểm tra trước khi nhận job thật bằng Blender</h2>

<ul>
  <li>Bạn dựng lại được một món cũ trong thời gian không quá gấp rưỡi lúc làm bằng 3ds Max.</li>
  <li>Bạn có bộ vật liệu gốc cho ít nhất năm chất liệu dùng nhiều nhất.</li>
  <li>Bạn nhập được file FBX hoặc OBJ của đối tác mà không sai tỉ lệ, không lật mặt.</li>
  <li>Bạn render được theo lớp và ghép lại ở hậu kỳ, không chỉ xuất một ảnh phẳng.</li>
  <li>Bạn biết máy mình render một cảnh cỡ trung mất bao lâu, để còn ước lượng cho khách.</li>
  <li>Bạn đã làm trọn một bài từ brief tới file giao mà không phải mở phần mềm cũ.</li>
</ul>

<p>Thiếu hai mục trở lên thì chưa nên nhận job gấp bằng Blender. Làm thêm một hai bài tự đặt đề cho đủ, vì job đầu tiên trễ hẹn sẽ tốn của bạn nhiều hơn vài tuần luyện thêm. Nếu máy của bạn đã cũ và bạn lo Cycles chạy không nổi, bài <a href="blog-cau-hinh-may-hoc-blender.html">cấu hình máy học Blender</a> nói rõ ngưỡng nào là đủ và ngưỡng nào thì nên nâng.</p>

<h2>Chuyển từ 3ds Max sang Blender có đáng không</h2>

<p>Đáng, nếu bạn làm sản phẩm, quảng cáo, gian hàng, sự kiện hoặc muốn tự chạy trọn một shot mà không phụ thuộc giấy phép phần mềm. Quãng chuyển đổi khoảng ba tới sáu tuần là có thật, nhưng nó ngắn hơn nhiều so với cảm giác lúc ở trong đó, và phần nghề bạn tích luỹ suốt những năm dùng 3ds Max vẫn đi theo bạn gần như nguyên vẹn.</p>

<p>Chưa đáng, nếu bạn đang làm trong một nhóm chạy toàn bộ bằng 3ds Max và không ai có ý định đổi. Trường hợp đó, dùng song song vài tháng là cách hợp lý hơn: giữ phần nhận và trả file ở phần mềm cũ, đưa phần chất liệu và ánh sáng sang Blender, rồi quyết định sau khi đã có dữ liệu thật từ chính công việc của mình.</p>

<h2>Hỏi đáp</h2>

<p class="faq-q">Chuyển từ 3ds Max sang Blender mất bao lâu?</p>
<p>Với người đã dùng 3ds Max thành thạo, ước lượng thường gặp là khoảng ba tới sáu tuần học đều để quay lại mức làm việc được, tính theo vài buổi mỗi tuần. Tuần đầu là tuần khó chịu nhất vì tay vẫn nhớ phím cũ. Từ tuần thứ ba trở đi tốc độ hồi lại khá nhanh, vì phần tư duy dựng hình và ánh sáng của bạn không mất đi đâu cả.</p>

<p class="faq-q">Có nên bật Emulate 3 Button Mouse hay dùng keymap giống 3ds Max không?</p>
<p>Keymap giả lập giúp tuần đầu dễ thở hơn nhưng kéo dài quãng chuyển. Lý do là mọi hướng dẫn, mọi add-on và mọi người bạn hỏi đều nói theo phím mặc định của Blender. Cách đỡ mệt nhất là giữ keymap mặc định, chỉ đổi lại vài phím bạn dùng nhiều nhất, và chấp nhận chậm trong khoảng mười ngày.</p>

<p class="faq-q">File .max cũ có mở được trong Blender không?</p>
<p>Không. Blender không đọc được định dạng .max. Bạn phải mở bằng 3ds Max rồi xuất ra FBX, OBJ hoặc USD, sau đó nhập vào Blender. Hình khối và UV thường sang được khá nguyên vẹn, còn vật liệu V-Ray hay Corona thì gần như phải dựng lại trong hệ node của Blender.</p>

<p class="faq-q">Chuyển sang Blender rồi thì kỹ năng V-Ray có còn dùng được không?</p>
<p>Phần hiểu biết về ánh sáng, phơi sáng, vật liệu phản xạ và khử nhiễu vẫn dùng được gần như toàn bộ, vì đó là kiến thức về nhiếp ảnh chứ không phải về một engine. Thứ mất đi là thói quen bấm theo giao diện V-Ray. Cycles có cách gọi tên khác nhưng cùng một logic, nên phần học lại chủ yếu là tên gọi và vị trí nút.</p>

<p class="faq-q">Có nên bỏ hẳn 3ds Max hay dùng song song?</p>
<p>Nếu công ty hoặc khách của bạn vẫn chạy file 3ds Max thì dùng song song là lựa chọn an toàn trong vài tháng đầu: dựng hoặc nhận file ở 3ds Max, đưa sang Blender để làm chất liệu, ánh sáng và render. Chỉ bỏ hẳn khi bạn đã chạy trọn một job thật bằng Blender mà không phải quay về phần mềm cũ để cứu khâu nào.</p>

<hr class="hr">

<p>Nếu bạn muốn rút ngắn quãng bốn tuần đó bằng cách có người soi bài từng tuần thay vì tự mò, hai hệ ở trang <a href="khoa-hoc.html">khoá học 3D Blender</a> ghi rõ mỗi chặng bạn phải nộp được gì. Còn nếu bạn muốn tự đi trước một đoạn, tải <a href="cam-nang.html">cẩm nang Blender</a> và làm phần bài tập dựng hình trong đó bằng Blender, coi như bài tuần một.</p>
""",
    },
    {
        "slug": "khoa-hoc-blender-mien-phi",
        "title": "Khoá học Blender miễn phí: học được tới đâu",
        "desc": "Khoá học Blender miễn phí đưa bạn tới mức nào, thiếu gì so với lớp có người kèm, kèm lộ trình tám tuần và danh sách kiểm tra trước khi tin một khoá miễn phí.",
        "tag": "Định hướng",
        "date": "2026-12-02",
        "date_vn": "02/12/2026",
        "read": "10 phút đọc",
        "thumb": "assets/blog-thumb-khoa-hoc-blender-mien-phi.webp",
        "faq": [
            ('Khoá học Blender miễn phí có đủ để đi làm không?',
             'Đủ để làm ra ảnh đầu tiên và đủ để biết mình có hợp nghề này không. Chưa đủ để đi làm, vì phần thiếu không nằm ở kiến thức mà nằm ở phản hồi: không ai nói cho bạn biết lưới của bạn sai ở đâu, ánh sáng của bạn rẻ tiền ở chỗ nào, và hồ sơ của bạn thiếu món gì so với mức khách chịu trả tiền. Người tự học tới mức đi làm được thường là người tự tìm được nguồn phản hồi, qua cộng đồng hoặc qua một người đi trước.'),
            ('Blender có thật sự miễn phí cả khi làm việc kiếm tiền không?',
             'Có. Blender là phần mềm nguồn mở, không thu phí bản quyền, và bạn được dùng cho công việc thương mại mà không phải mua giấy phép. Đây là điểm khác biệt lớn so với phần mềm thuê bao theo năm. Thứ tốn tiền trong nghề này không phải phần mềm, mà là máy, thời gian học và đôi khi là tài nguyên như thư viện chất liệu hoặc add-on.'),
            ('Học Blender miễn phí trên YouTube bao lâu thì ra được ảnh đầu tiên?',
             'Nếu bạn theo một series có đầu có cuối và làm theo từng bước, ước lượng thường gặp là khoảng hai tới bốn tuần để có ảnh đầu tiên trông tạm được, tính theo vài buổi mỗi tuần. Vấn đề hay gặp hơn là ảnh thứ hai: khi không còn ai cầm tay nữa, nhiều người đứng lại vì không biết nên dựng gì tiếp theo.'),
            ('Tài liệu miễn phí nào nên đọc trước nhất?',
             'Tài liệu hướng dẫn chính thức của Blender là nơi tra cứu đáng tin nhất khi bạn cần hiểu một công cụ làm gì, nhưng nó không phải là khoá học và không dạy theo thứ tự. Cách dùng hợp lý là theo một series video có lộ trình để làm xong một vật trọn vẹn, rồi dùng tài liệu chính thức để tra mỗi khi gặp nút lạ.'),
            ('Khi nào thì nên chuyển từ học miễn phí sang trả tiền?',
             'Khi bạn đã làm xong vài bài mà vẫn không biết bài của mình sai ở đâu, hoặc khi bạn dừng lại quá ba tuần vì không biết học tiếp cái gì. Hai dấu hiệu đó cho thấy thứ bạn thiếu là phản hồi và thứ tự, và đó đúng là hai thứ tiền mua được. Còn nếu bạn vẫn đang tiến đều và vẫn thấy vui, chưa cần vội trả tiền cho ai cả.'),
        ],
        "body": """
<p class="lead">Khoá học Blender miễn phí đưa bạn đi được xa hơn nhiều người nghĩ: đủ để dựng xong vật đầu tiên, đủ để ra một ảnh render sạch, và đủ để biết mình có hợp với nghề này hay không. Thứ nó gần như không cho được là phản hồi đúng lúc, thứ tự học và chuẩn nghề. Bài này nói rõ ranh giới đó, kèm lộ trình tám tuần để bạn đi hết phần miễn phí trước khi nghĩ tới chuyện trả tiền cho bất cứ ai.</p>

<p>Trước hết, một điều cần nói cho sòng phẳng: bản thân Blender miễn phí thật, không phải bản dùng thử, không giới hạn tính năng, và dùng cho công việc kiếm tiền cũng không phải mua giấy phép. Vì vậy câu hỏi đúng không phải là học miễn phí có được không, mà là học miễn phí tới đâu thì hết đường, và lúc đó nên làm gì tiếp.</p>

<p>Phần lớn người đi đường miễn phí đều học từ xa, nên cách tổ chức việc <a href="blog-hoc-blender-online.html">học Blender online</a> quyết định bạn đi được tới đâu nhiều hơn là chọn được nguồn tài liệu nào.</p>

<h2>Khoá học Blender miễn phí gồm những loại nào</h2>

<p>Gọi chung là miễn phí nhưng thực ra có năm loại rất khác nhau, mỗi loại giải quyết một việc. Nhầm loại là lý do phổ biến khiến người mới xem rất nhiều mà vẫn không dựng nổi một vật hoàn chỉnh.</p>

<table>
<thead><tr><th>Loại</th><th>Làm tốt việc gì</th><th>Thiếu gì</th></tr></thead>
<tbody>
<tr><td>Tài liệu hướng dẫn chính thức của Blender</td><td>Tra cứu một công cụ làm gì, thông số nghĩa là gì</td><td>Không có thứ tự học, không có bài tập, không ai chấm</td></tr>
<tr><td>Series video có đầu có cuối</td><td>Đưa người mới đi hết một vật trọn vẹn, từ khối tới ảnh cuối</td><td>Làm theo thì ra, tự làm vật khác thì đứng lại</td></tr>
<tr><td>Video mẹo rời rạc</td><td>Gỡ đúng một chỗ kẹt, học một thủ thuật nhỏ</td><td>Xem nhiều thành ảo giác đã biết, thực ra chưa làm lần nào</td></tr>
<tr><td>File sản xuất và phim nguồn mở</td><td>Mở ra xem người làm nghề tổ chức cảnh ra sao</td><td>Quá nặng với người mới, dễ nản trong ba mươi phút đầu</td></tr>
<tr><td>Tài liệu và cẩm nang tải về</td><td>Cho một bản đồ tổng thể để biết mình đang ở đâu</td><td>Vẫn là một chiều, không ai nhìn file của bạn</td></tr>
</tbody>
</table>

<p>Cách ghép hợp lý nhất cho ba tháng đầu: chọn một series có lộ trình làm xương sống, dùng tài liệu chính thức để tra mỗi khi gặp nút lạ, và giữ một bản đồ tổng thể bên cạnh để biết khâu mình đang học nằm ở đâu trong cả nghề. Nếu bạn chưa có bản đồ đó, bài <a href="blog-lo-trinh-tu-hoc-blender.html">lộ trình tự học Blender</a> xếp bảy kỹ năng theo đúng thứ tự nên học, và đó cũng là thứ tự mà phần lớn video miễn phí không nói ra.</p>

<h2>Học Blender miễn phí đưa bạn tới đâu, nói thẳng</h2>

<p>Phần này quan trọng hơn danh sách tài nguyên, vì nó quyết định bạn có mất nửa năm vô ích hay không.</p>

<h3>Ba thứ tài liệu miễn phí làm rất tốt</h3>

<ul>
  <li><strong>Thao tác và giao diện.</strong> Mọi phím tắt, mọi nút, mọi công cụ đều có người quay lại và giảng kỹ. Không có lý do gì phải trả tiền cho phần này.</li>
  <li><strong>Bài đầu tiên.</strong> Một series tốt đưa bạn đi hết một vật từ khối thô tới ảnh cuối, và cảm giác làm xong vật đầu tiên là thứ giữ người ta ở lại với nghề.</li>
  <li><strong>Thử xem mình có hợp không.</strong> Ba tuần đầu đủ để biết bạn thấy việc ngồi chỉnh một cạnh bo trong hai mươi phút là thú vị hay là tra tấn. Biết sớm điều này tiết kiệm cho bạn rất nhiều tiền.</li>
</ul>

<h3>Ba thứ tài liệu miễn phí gần như không làm được</h3>

<ul>
  <li><strong>Phản hồi vào đúng file của bạn.</strong> Video không biết lưới của bạn đang gãy ở đâu. Và phần lớn lỗi ở ảnh cuối bắt nguồn từ chỗ bạn không nhìn thấy.</li>
  <li><strong>Thứ tự và điểm dừng.</strong> Không ai nói bạn đã đủ tốt ở khâu này, chuyển khâu khác đi. Người tự học thường học quá sâu một thứ và bỏ trống ba thứ khác.</li>
  <li><strong>Chuẩn nghề.</strong> Mức nào là nộp được cho khách, mức nào còn là bài tập, đó là thứ chỉ người đã giao hàng thật mới nói được.</li>
</ul>

<blockquote><p>Tài liệu miễn phí dạy bạn bấm nút. Thứ bạn phải tự tìm hoặc trả tiền để có là một người nhìn vào file của bạn và nói đúng một câu về chỗ sai.</p></blockquote>

<p>Nói cho công bằng, có người đi tới mức đi làm được hoàn toàn bằng tài nguyên miễn phí. Điểm chung của họ không phải là chăm hơn, mà là họ tự tạo ra được vòng phản hồi: đăng bài lên cộng đồng, nhờ người đi trước soi, hoặc so bài của mình với bài thật rồi tự tìm ra khác biệt. Nếu bạn đang cân nhắc giữa hai hướng, bài <a href="blog-tu-hoc-blender-hay-hoc-kem.html">tự học Blender hay học kèm</a> so hai đường theo thời gian và tiền bạc chứ không theo cảm tính.</p>

<figure>
  <img src="assets/cam-nang-trang-04.webp" alt="Trang mục lục phần hai của cẩm nang Blender, nền đen chữ cam, liệt kê các chương render, hậu kỳ, chuyển động sản phẩm, portfolio và lộ trình sáu tháng" loading="lazy" width="1240" height="1754">
  <figcaption><strong>Một trang mục lục của cẩm nang Blender mà LXAM Studio phát miễn phí.</strong> Thứ đáng lấy ở tài liệu dạng này không phải là từng chương, mà là bản đồ: nhìn một lượt là biết nghề có bao nhiêu khâu và mình đang đứng ở khâu nào.</figcaption>
</figure>

<h2>Lộ trình học Blender miễn phí tám tuần</h2>

<p>Lộ trình dưới đây giả định bạn đi học hoặc đi làm, học được khoảng một tới hai giờ mỗi ngày, và chỉ dùng tài nguyên miễn phí. Nguyên tắc xuyên suốt: mỗi tuần phải có một file nộp được, không tính số video đã xem.</p>

<table>
<thead><tr><th>Tuần</th><th>Trọng tâm</th><th>Phải có gì cuối tuần</th></tr></thead>
<tbody>
<tr><td>Tuần 1</td><td>Điều hướng, phím tắt, chế độ chỉnh sửa, collection</td><td>Một vật đơn giản dựng bằng khối cơ bản, chưa cần chất liệu</td></tr>
<tr><td>Tuần 2</td><td>Modifier, bevel, subdivision, cạnh sạch</td><td>Một vật nhìn gần không gãy cạnh</td></tr>
<tr><td>Tuần 3</td><td>Ánh sáng ba hướng, phông nền, bố cục khung hình</td><td>Cùng vật tuần 2 nhưng chụp lại bằng ánh sáng tử tế</td></tr>
<tr><td>Tuần 4</td><td>Vật liệu cơ bản: nhựa, kim loại, kính, gỗ</td><td>Một bộ năm vật liệu gốc lưu lại để dùng về sau</td></tr>
<tr><td>Tuần 5</td><td>Render, khử nhiễu, độ phân giải, thời gian render</td><td>Một ảnh sạch không nhiễu, biết rõ máy mình mất bao lâu</td></tr>
<tr><td>Tuần 6</td><td>Hậu kỳ nhẹ, màu sắc, xuất file</td><td>Bản trước và sau hậu kỳ đặt cạnh nhau</td></tr>
<tr><td>Tuần 7</td><td>Dựng lại một sản phẩm thật từ ảnh chụp</td><td>Một vật thật, có tỉ lệ đúng, không chép theo video nào</td></tr>
<tr><td>Tuần 8</td><td>Chọn lọc, bày bài, viết chú thích</td><td>Ba ảnh đầu tiên của hồ sơ, bày theo thứ tự</td></tr>
</tbody>
</table>

<p>Tuần 7 là tuần phân loại. Dựng một vật thật từ ảnh chụp, không có ai cầm tay, là lúc bạn biết tám tuần vừa rồi có đọng lại gì không. Rất nhiều người xem hết hàng trăm video nhưng chưa bao giờ làm bước này, nên tưởng mình biết nhiều hơn thực tế. Sang tuần 8, nếu bạn muốn biết ba ảnh đó còn thiếu gì so với mức khách chịu nhìn, bài <a href="blog-portfolio-3d-can-co-gi.html">portfolio 3D cần có gì</a> liệt kê sáu món và cách bày.</p>

<p>Nếu tới tuần 7 bạn thấy chỗ vướng nằm ở phần dựng hình chứ không phải ánh sáng hay render, đọc bài <a href="blog-khoa-hoc-modeling-3d.html">khoá học modeling 3D</a> trước khi bỏ tiền cho bất cứ lớp nào. Trong đó có bảng tự chấm file sáu dòng, bạn chấm bài tuần 7 của mình là biết ngay mình đang thiếu kiến thức hay chỉ thiếu số giờ ngồi dựng.</p>

<p>Nếu máy của bạn yếu và bạn lo không render nổi, đừng lấy đó làm lý do hoãn. Bài <a href="blog-cau-hinh-may-hoc-blender.html">cấu hình máy học Blender</a> nói rõ ngưỡng nào là học được và ngưỡng nào thì thật sự nên nâng, vì phần lớn bài tập tám tuần đầu không đòi máy mạnh.</p>

<h2>So sánh khoá học Blender miễn phí và lớp có người kèm</h2>

<p>Bảng này không nhằm chứng minh trả tiền thì tốt hơn. Nó nhằm cho bạn thấy mỗi bên mua được cái gì, để bạn chọn theo thứ mình đang thiếu.</p>

<table>
<thead><tr><th>Tiêu chí</th><th>Tài nguyên miễn phí</th><th>Lớp hoặc kèm có trả tiền</th></tr></thead>
<tbody>
<tr><td>Chi phí tiền mặt</td><td>Không</td><td>Có, khác nhau rất nhiều theo nơi</td></tr>
<tr><td>Chi phí thời gian</td><td>Cao hơn, do phải tự dò thứ tự</td><td>Thấp hơn, nếu lộ trình được viết rõ</td></tr>
<tr><td>Phản hồi vào file của bạn</td><td>Gần như không, trừ khi tự tìm cộng đồng</td><td>Đây là thứ chính bạn trả tiền để có</td></tr>
<tr><td>Thứ tự học</td><td>Bạn tự xếp, dễ học lệch</td><td>Được xếp sẵn, nhưng chất lượng không đều giữa các nơi</td></tr>
<tr><td>Kỷ luật và nhịp</td><td>Phụ thuộc hoàn toàn vào bạn</td><td>Có lịch và có người nhắc</td></tr>
<tr><td>Chuẩn nghề</td><td>Khó biết mức nào là đủ</td><td>Có, nếu người dạy đang làm nghề thật</td></tr>
<tr><td>Rủi ro</td><td>Mất thời gian</td><td>Mất cả tiền lẫn thời gian nếu chọn sai nơi</td></tr>
</tbody>
</table>

<p>Nhìn cột cuối thì rõ: trả tiền không tự động an toàn hơn. Một lớp dở còn tốn hơn tự học, vì bạn mất thêm tiền và mất luôn niềm tin. Trước khi chuyển khoản ở bất cứ đâu, nên đọc cách tính trong bài <a href="blog-hoc-phi-khoa-hoc-blender.html">học phí khoá học Blender</a>, và xem một lớp cho người mới cần có những gì trong bài <a href="blog-khoa-hoc-blender-3d-cho-nguoi-moi.html">khoá học Blender 3D cho người mới</a>.</p>

<h2>Dấu hiệu bạn nên dừng học miễn phí</h2>

<p>Không phải ai cũng cần chuyển. Nhưng nếu bạn thấy từ hai dấu hiệu trở lên trong danh sách này, phần miễn phí đã hết tác dụng với bạn rồi.</p>

<ul>
  <li>Bạn đã làm xong vài bài nhưng không biết bài của mình sai ở đâu, chỉ cảm thấy nó chưa giống hình của người khác.</li>
  <li>Bạn dừng lại quá ba tuần vì không biết nên học tiếp cái gì.</li>
  <li>Bạn xem video mới mỗi tối nhưng đã lâu không mở Blender ra làm.</li>
  <li>Bạn làm đi làm lại một kiểu vật vì chỉ kiểu đó là bạn chắc tay.</li>
  <li>Bạn có khách hỏi giá nhưng không dám nhận vì không ước lượng nổi thời gian.</li>
  <li>Bạn cần một mốc thời gian cụ thể, ví dụ ba tháng nữa phải có hồ sơ đi xin việc.</li>
</ul>

<p>Dấu hiệu cuối đáng nói thêm. Học miễn phí hợp với người không gấp. Khi đã có hạn chót thật, thứ bạn mua không phải là kiến thức mà là việc cắt bớt thời gian dò đường. Muốn biết quãng đường đó dài bao nhiêu với số giờ học mỗi tuần của mình, xem các mốc trong bài <a href="blog-hoc-blender-3d-bao-lau.html">học Blender 3D bao lâu</a>.</p>

<h2>Danh sách kiểm tra trước khi tin một khoá học Blender miễn phí</h2>

<p>Miễn phí không có nghĩa là không mất gì. Bạn vẫn trả bằng thời gian, và thời gian học sai thứ tự là khoản đắt nhất trong nghề này. Trước khi theo một khoá miễn phí nào, soát qua sáu mục sau.</p>

<ul>
  <li>Khoá đó có đi hết một vật trọn vẹn không, hay chỉ dừng ở phần dựng hình rồi bỏ lửng khâu ánh sáng và render.</li>
  <li>Người dạy có cho xem bài của chính họ hay của học viên họ không, hay chỉ có ảnh minh hoạ lấy từ nơi khác.</li>
  <li>Phiên bản Blender trong video có còn gần với bản bạn đang dùng không, vì giao diện đổi khá nhiều qua các đời.</li>
  <li>Có bài tập phải tự làm không, hay chỉ có phần làm theo từng bước.</li>
  <li>Có chỗ nào để hỏi khi kẹt không, dù chỉ là phần bình luận còn người trả lời.</li>
  <li>Khoá đó có nói thẳng phần nào nó không dạy không, hay hứa đủ thứ trong một video ba mươi phút.</li>
</ul>

<p>Mục cuối là mục lọc nhanh nhất. Tài liệu tử tế luôn ghi rõ nó dừng ở đâu. Thứ hứa biến bạn thành người làm nghề sau một buổi thì thường chỉ bán được đúng cái tiêu đề.</p>

<h2>Khoá học Blender miễn phí có đáng theo không</h2>

<p>Đáng, và nên bắt đầu từ đó. Không có lý do gì phải trả tiền cho tám tuần đầu tiên, vì toàn bộ phần thao tác, giao diện và bài tập mở đầu đều có sẵn, chất lượng tốt, và bạn còn chưa biết mình có hợp nghề hay không. Tiêu tiền trước khi biết điều đó là tiêu sớm.</p>

<p>Chưa đủ, nếu mục tiêu của bạn là đi làm hoặc nhận việc trong một khoảng thời gian cụ thể. Lúc đó thứ chặn bạn lại không phải là kiến thức, mà là ba thứ tiền mua được: phản hồi vào đúng file của bạn, thứ tự học, và một chuẩn để biết khi nào là đủ. Cách hợp lý nhất là đi hết phần miễn phí cho tới khi bạn tự thấy mình đứng lại, rồi mới trả tiền cho đúng phần mình thiếu, thay vì mua một khoá dài khi còn chưa biết mình yếu ở khâu nào.</p>

<h2>Hỏi đáp</h2>

<p class="faq-q">Khoá học Blender miễn phí có đủ để đi làm không?</p>
<p>Đủ để làm ra ảnh đầu tiên và đủ để biết mình có hợp nghề này không. Chưa đủ để đi làm, vì phần thiếu không nằm ở kiến thức mà nằm ở phản hồi: không ai nói cho bạn biết lưới của bạn sai ở đâu, ánh sáng của bạn rẻ tiền ở chỗ nào, và hồ sơ của bạn thiếu món gì so với mức khách chịu trả tiền. Người tự học tới mức đi làm được thường là người tự tìm được nguồn phản hồi, qua cộng đồng hoặc qua một người đi trước.</p>

<p class="faq-q">Blender có thật sự miễn phí cả khi làm việc kiếm tiền không?</p>
<p>Có. Blender là phần mềm nguồn mở, không thu phí bản quyền, và bạn được dùng cho công việc thương mại mà không phải mua giấy phép. Đây là điểm khác biệt lớn so với phần mềm thuê bao theo năm. Thứ tốn tiền trong nghề này không phải phần mềm, mà là máy, thời gian học và đôi khi là tài nguyên như thư viện chất liệu hoặc add-on.</p>

<p class="faq-q">Học Blender miễn phí trên YouTube bao lâu thì ra được ảnh đầu tiên?</p>
<p>Nếu bạn theo một series có đầu có cuối và làm theo từng bước, ước lượng thường gặp là khoảng hai tới bốn tuần để có ảnh đầu tiên trông tạm được, tính theo vài buổi mỗi tuần. Vấn đề hay gặp hơn là ảnh thứ hai: khi không còn ai cầm tay nữa, nhiều người đứng lại vì không biết nên dựng gì tiếp theo.</p>

<p class="faq-q">Tài liệu miễn phí nào nên đọc trước nhất?</p>
<p>Tài liệu hướng dẫn chính thức của Blender là nơi tra cứu đáng tin nhất khi bạn cần hiểu một công cụ làm gì, nhưng nó không phải là khoá học và không dạy theo thứ tự. Cách dùng hợp lý là theo một series video có lộ trình để làm xong một vật trọn vẹn, rồi dùng tài liệu chính thức để tra mỗi khi gặp nút lạ.</p>

<p class="faq-q">Khi nào thì nên chuyển từ học miễn phí sang trả tiền?</p>
<p>Khi bạn đã làm xong vài bài mà vẫn không biết bài của mình sai ở đâu, hoặc khi bạn dừng lại quá ba tuần vì không biết học tiếp cái gì. Hai dấu hiệu đó cho thấy thứ bạn thiếu là phản hồi và thứ tự, và đó đúng là hai thứ tiền mua được. Còn nếu bạn vẫn đang tiến đều và vẫn thấy vui, chưa cần vội trả tiền cho ai cả.</p>

<hr class="hr">

<p>Muốn so sánh các nguồn tài liệu miễn phí trước khi tải, xem bài <a href="blog-tai-lieu-hoc-blender-pdf.html">tài liệu học Blender PDF</a> và bài <a href="blog-tai-giao-trinh-blender-mien-phi.html">tải giáo trình Blender miễn phí</a>.</p>

<p>Bước tiếp theo cụ thể nhất cho tuần này: tải <a href="cam-nang.html">cẩm nang Blender</a> và dùng phần mục lục của nó làm bản đồ cho tám tuần ở trên, đánh dấu những khâu bạn chưa đụng tới lần nào. Khi đi hết phần miễn phí mà vẫn muốn có người soi bài từng tuần, hai hệ ở trang <a href="khoa-hoc.html">khoá học 3D Blender</a> ghi rõ mỗi chặng bạn phải nộp được gì, để bạn so với lộ trình tự học của mình trước khi quyết định.</p>
""",
    },
    {
        "slug": "khoa-hoc-3d-blender-cho-nguoi-di-lam",
        "title": "Khoá học 3D Blender cho người đi làm: xếp lịch sao",
        "desc": "Khoá học 3D Blender cho người đi làm sống hay chết là ở nhịp tuần, không phải ở nội dung. Bài này bóc cách xếp sáu giờ mỗi tuần và chỗ hay vỡ lịch.",
        "tag": "Định hướng",
        "date": "2026-12-11",
        "date_vn": "11/12/2026",
        "read": "11 phút đọc",
        "thumb": "assets/blog-thumb-khoa-hoc-3d-blender-cho-nguoi-di-lam.webp",
        "faq": [
            ('Đi làm toàn thời gian thì mỗi tuần cần bao nhiêu giờ cho khoá học 3D Blender?',
             'Mức thấp nhất còn tiến được là khoảng năm tới sáu giờ một tuần, chia thành ba buổi. Dưới mức đó bạn vẫn học được, nhưng phần lớn thời gian sẽ dùng để nhớ lại buổi trước chứ không phải để làm thêm cái mới. Đây là ước lượng theo cách chúng tôi quan sát học viên đang đi làm, không phải con số chuẩn cho mọi người.'),
            ('Nên học lớp trực tiếp buổi tối hay lớp quay sẵn?',
             'Nếu lịch làm của bạn ổn định và bạn cần áp lực bên ngoài để ngồi vào bàn, lớp trực tiếp buổi tối hợp hơn. Nếu bạn hay đi công tác hoặc tăng ca thất thường, lớp quay sẵn kèm buổi sửa bài định kỳ an toàn hơn, vì bỏ một tuần không làm bạn mất mạch cả lớp.'),
            ('Bỏ lỡ hai tuần liên tiếp thì có nên học tiếp không?',
             'Nên, nhưng phải hạ mục tiêu của tuần quay lại. Đừng cố đuổi cho kịp hai bài đã trôi qua. Chọn một bài duy nhất, làm bản rút gọn, nộp đúng hạn tuần đó, rồi mới tính chuyện bù. Người bỏ cuộc thường không phải vì nghỉ hai tuần, mà vì tuần thứ ba cố làm ba bài một lúc rồi đuối.'),
            ('Máy công ty hoặc laptop mỏng có đủ học không?',
             'Đủ cho phần dựng hình và phần lớn bài tập đầu, nhưng sẽ chậm rõ ở khâu render. Cách chữa thường dùng là làm bài ở độ phân giải thấp, chỉ render bản cuối qua đêm. Phần cấu hình nên mua theo giai đoạn nào được bóc kỹ trong bài về máy học Blender.'),
            ('Học xong có kịp nhận việc ngoài giờ không?',
             'Có người làm được, nhưng hiếm khi ngay sau khoá đầu. Thứ quyết định không phải chứng nhận mà là ba tới sáu món hoàn chỉnh trong portfolio, và mỗi món tử tế thường ngốn vài tuần cuối tuần. Hãy tính thêm một quãng sau khoá học để hoàn thiện portfolio trước khi báo giá cho ai đó.'),
        ],
        "body": """
<p class="lead">Khoá học 3D Blender cho người đi làm không thất bại vì nội dung dạy thiếu, mà vì nhịp học không khớp với một tuần đã kín. Thứ bạn cần kiểm tra trước khi đóng tiền là ba thứ: khối lượng bài mỗi tuần có vừa sáu tới tám giờ không, có cơ chế học bù khi bạn tăng ca không, và phản hồi bài có đến trong vòng vài ngày không.</p>

<p>Bài này viết cho người đang đi làm toàn thời gian và muốn học 3D nghiêm túc chứ không phải xem cho vui. Chúng tôi nói về cách bóc quỹ thời gian thật, ba kiểu lớp và kiểu nào hợp với lịch nào, cách xếp mười hai tuần không vỡ, và bốn chỗ người đi làm hay bỏ cuộc. Các con số thời gian ở đây là ước lượng theo những gì chúng tôi quan sát được, không phải cam kết.</p>

<h2>Khoá học 3D Blender cho người đi làm khác lớp toàn thời gian ở đâu</h2>

<p>Khác biệt không nằm ở chỗ dạy dễ hơn hay ít kiến thức hơn. Nó nằm ở chỗ mọi thứ phải chịu được việc bị ngắt quãng.</p>

<h3>Quỹ thời gian là ràng buộc cứng, không phải biến số</h3>
<p>Một người học toàn thời gian có hai mươi lăm tới ba mươi giờ một tuần. Người đi làm có năm tới tám giờ, và những giờ đó là giờ mệt nhất trong ngày. Một lớp thiết kế cho nhóm đầu mà đem dạy cho nhóm sau thì đến tuần thứ tư là bài tồn đọng nhiều hơn bài nộp.</p>

<h3>Bài tập phải chia nhỏ tới mức một buổi làm xong một phần</h3>
<p>Bài kiểu dựng trọn một căn phòng trong một tuần là bài dành cho người rảnh. Với người đi làm, cùng nội dung đó nên cắt thành bốn phần: khối lớn, chi tiết, vật liệu, ánh sáng. Mỗi phần nộp được riêng, hỏng phần nào sửa phần đó, không phải làm lại từ đầu.</p>

<h3>Phản hồi phải đến khi bạn còn nhớ mình đã làm gì</h3>
<p>Sửa bài sau mười ngày gần như vô dụng, vì bạn không còn nhớ lúc đó mình nghĩ gì. Hỏi thẳng nơi bạn định học: bài nộp tối thứ ba thì bao giờ có nhận xét. Câu trả lời mơ hồ ở chỗ này là dấu hiệu đáng ngại hơn nhiều so với học phí cao.</p>

<h2>Một tuần sáu giờ thật sự đi được tới đâu</h2>

<p>Đây là phần hay bị nói tránh. Người đi làm vẫn học được 3D, nhưng mốc thời gian dài hơn hẳn và cần biết trước để không tự trách mình ở tuần thứ sáu.</p>

<div class="table-wrap">
<table>
<thead><tr><th>Giờ học mỗi tuần</th><th>Cách chia thực tế</th><th>Sau mười hai tuần, ước lượng</th><th>Rủi ro chính</th></tr></thead>
<tbody>
<tr><td>3 tới 4 giờ</td><td>Hai buổi tối ngắn</td><td>Thạo thao tác cơ bản, một món đơn giản</td><td>Quên nhiều hơn học, dễ nản</td></tr>
<tr><td>5 tới 6 giờ</td><td>Ba buổi tối, mỗi buổi khoảng hai giờ</td><td>Hai tới ba món hoàn chỉnh mức cơ bản</td><td>Vỡ lịch khi có một tuần bận</td></tr>
<tr><td>8 tới 10 giờ</td><td>Hai buổi tối cộng một buổi cuối tuần</td><td>Ba tới bốn món, bắt đầu có phong cách riêng</td><td>Hụt sức nếu giữ nhịp này quá lâu</td></tr>
<tr><td>12 giờ trở lên</td><td>Buổi tối đều cộng cả ngày cuối tuần</td><td>Gần sát nhóm học toàn thời gian</td><td>Ảnh hưởng công việc chính và sức khoẻ</td></tr>
</tbody>
</table>
</div>

<p>Dòng giữa là dòng đáng nhắm nhất cho phần lớn người đi làm. Dòng cuối trông hấp dẫn nhưng hiếm ai giữ được quá sáu tuần, và khi gãy thì thường gãy hẳn. Cách quy đổi số giờ mỗi tuần ra mốc nhận việc đầu tiên được bóc kỹ hơn trong bài <a href="blog-hoc-blender-3d-bao-lau.html">học Blender 3D bao lâu</a>, còn thứ tự bảy kỹ năng nên học trước sau nằm ở bài <a href="blog-lo-trinh-tu-hoc-blender.html">lộ trình tự học Blender</a>.</p>

<figure>
  <img src="assets/anh-tuan-sian-ban-lam-viec-blender.webp" alt="Bàn làm việc Blender chia bốn khung: khung render chiếc Lamborghini Sian trong hầm xe, khung lưới đa giác của cùng chiếc xe và hai khung node ở dưới" loading="lazy" width="880" height="515">
  <figcaption><strong>Một buổi tối hai giờ chỉ đủ cho một trong bốn khung này.</strong> Chia bài theo khung làm việc là cách giữ nhịp khi quỹ thời gian ngắn. Bài của học viên trong ảnh nằm ở trang <a href="du-an-hoc-vien.html">dự án học viên LXAM</a>.</figcaption>
</figure>

<h2>Ba kiểu lớp và kiểu nào hợp lịch của bạn</h2>

<p>Đừng chọn theo kiểu lớp nào nghe hay hơn. Chọn theo mức ổn định của lịch làm việc, vì đó mới là thứ quyết định bạn có đi hết khoá hay không.</p>

<div class="table-wrap">
<table>
<thead><tr><th>Kiểu lớp</th><th>Hợp với ai</th><th>Điểm mạnh</th><th>Điểm yếu cần biết</th></tr></thead>
<tbody>
<tr><td>Lớp trực tiếp buổi tối theo lịch cố định</td><td>Lịch làm ổn định, cần áp lực bên ngoài</td><td>Có nhịp, có bạn học, khó trì hoãn</td><td>Nghỉ một buổi là tụt lại, khó bù</td></tr>
<tr><td>Video quay sẵn cộng buổi sửa bài định kỳ</td><td>Hay tăng ca, hay đi công tác</td><td>Học lúc nào cũng được, xem lại được</td><td>Phải tự giữ kỷ luật, dễ tồn bài</td></tr>
<tr><td>Kèm riêng theo buổi hẹn</td><td>Đã có nền, cần gỡ đúng chỗ tắc</td><td>Đi thẳng vào vấn đề của bạn</td><td>Chi phí mỗi giờ cao hơn rõ</td></tr>
</tbody>
</table>
</div>

<p>Trong thực tế, nhiều người đi làm chạy kiểu lai: học theo video quay sẵn cho phần nền, rồi mua vài buổi kèm khi tắc. Cách tính xem buổi kèm có đáng tiền không nằm trong bài <a href="blog-hoc-blender-kem-1-1.html">học kèm 1 kèm 1 Blender</a>, phần so sánh năm hình thức kèm nằm ở bài <a href="blog-hoc-kem-3d.html">học kèm 3D</a>, và nếu bạn đang cân nhắc học từ xa thay vì tới lớp thì bài <a href="blog-khoa-hoc-3d-online.html">khoá học 3D online</a> nói rõ chỗ dễ rơi rụng nhất.</p>

<blockquote><p>Người đi làm không thiếu động lực. Họ thiếu một tuần mà trong đó việc học có chỗ cố định, giống như cuộc họp không ai dời được.</p></blockquote>

<h2>Cách xếp mười hai tuần không vỡ</h2>

<p>Lịch học của người đi làm cần được thiết kế để chịu được tuần xấu, chứ không phải để chạy đẹp trong tuần lý tưởng.</p>

<h3>Tuần bình thường</h3>
<p>Ba buổi, mỗi buổi khoảng hai giờ, đặt cố định vào cùng khung giờ các ngày trong tuần. Hai buổi làm bài mới, một buổi dành riêng cho việc sửa theo nhận xét. Buổi sửa thường bị bỏ đầu tiên, và đó là buổi có giá trị nhất.</p>

<h3>Tuần bận</h3>
<p>Hạ xuống một buổi duy nhất, chín mươi phút, và chỉ làm phần nhỏ nhất của bài. Mục tiêu của tuần bận không phải tiến bộ, mà là không đứt mạch. Một buổi ngắn vẫn giữ được trí nhớ thao tác, còn bỏ trắng cả tuần thì buổi quay lại mất gần một giờ chỉ để nhớ lại.</p>

<h3>Quy tắc quay lại sau khi nghỉ</h3>
<p>Không đuổi bài. Chọn một bài, làm bản rút gọn, nộp đúng hạn tuần hiện tại, và coi các bài đã trôi là bài tham khảo. Nếu nơi bạn học không cho phép cách này, hãy hỏi trước khi đóng tiền xem chính sách học bù của họ cụ thể là gì.</p>

<h3>Việc cần làm ở tuần thứ tám</h3>
<p>Tuần tám là lúc nên dừng một buổi để dọn: chọn hai bài tốt nhất, làm lại phần ánh sáng, xuất bản sạch. Đây là lúc portfolio bắt đầu hình thành, và tiêu chí cho từng món được liệt kê trong bài <a href="blog-portfolio-3d-can-co-gi.html">portfolio 3D cần có gì</a>.</p>

<h2>Danh sách kiểm tra trước khi đóng tiền</h2>

<p>Hỏi đủ chín câu dưới đây trước khi chuyển khoản. Nơi dạy tử tế sẽ trả lời được bằng con số hoặc bằng một câu rõ ràng, không cần vòng vo.</p>

<ul>
<li>Mỗi tuần cần bao nhiêu giờ, tính cả thời gian render, và con số đó dựa trên đâu.</li>
<li>Bài tập được chia thành mấy phần nộp được riêng, hay nộp một lần cuối tuần.</li>
<li>Nộp bài hôm nay thì bao giờ có nhận xét, và nhận xét bằng chữ, bằng ảnh đánh dấu hay bằng video.</li>
<li>Nghỉ hai tuần vì công việc thì học bù thế nào, có mất quyền sửa bài không.</li>
<li>Buổi học trực tiếp có bản ghi lại không, lưu trong bao lâu.</li>
<li>Lớp bao nhiêu người, và mỗi buổi có bao nhiêu phút thật sự dành cho bài của từng người.</li>
<li>Hết khoá còn truy cập được tài liệu và nhóm hỏi đáp nữa không.</li>
<li>Máy của bạn có chạy nổi bài cuối khoá không, nếu không thì phương án thay thế là gì.</li>
<li>Học phí đã gồm những gì, và khoản nào có thể phát sinh về sau.</li>
</ul>

<p>Câu cuối nên hỏi thành văn bản. Cách bóc học phí theo giờ dạy, giờ sửa bài và tài nguyên đi kèm nằm trong bài <a href="blog-hoc-phi-khoa-hoc-blender.html">học phí khoá học Blender</a>, còn nếu máy đang là chỗ bạn lo nhất thì bài <a href="blog-cau-hinh-may-hoc-blender.html">cấu hình máy học Blender</a> nói rõ cái gì nên nâng trước, cái gì chưa cần.</p>

<h2>Bốn chỗ người đi làm hay bỏ cuộc</h2>

<p>Chúng tôi nói thẳng phần này, vì biết trước thì tránh được phần lớn.</p>

<p><strong style="color:#fff;">Tuần thứ ba, khi hào hứng hết và bài bắt đầu khó.</strong> Cách chữa là hạ mục tiêu tuần đó xuống còn một việc nhỏ và làm cho xong, thay vì cố làm đúng kế hoạch rồi bỏ dở.</p>

<p><strong style="color:#fff;">Khi render chậm hơn mức chịu được.</strong> Nhiều người tưởng mình dốt trong khi thật ra đang chờ máy. Hạ độ phân giải lúc làm bài và chỉ render bản cuối qua đêm là đủ gỡ phần lớn trường hợp.</p>

<p><strong style="color:#fff;">Khi bài không có ai xem.</strong> Học một mình mà không có người soi thì sai nhỏ tích lại thành thói quen. Đây là lúc vài buổi kèm rẻ hơn nhiều so với sáu tháng đi lệch.</p>

<p><strong style="color:#fff;">Khi không biết học xong để làm gì.</strong> Hãy chốt một đích cụ thể ngay tuần đầu: ba món cho portfolio, hoặc một bộ ảnh cho chính sản phẩm công ty bạn đang bán. Đích mơ hồ là lý do phổ biến nhất khiến một khoá học tử tế vẫn bị bỏ giữa chừng.</p>

<p>Nếu bạn ở Sài Gòn và còn phân vân giữa tới lớp hay học từ xa, bài <a href="blog-khoa-hoc-3d-tai-tphcm.html">khoá học 3D tại TPHCM</a> so hai hướng theo quãng đường đi lại và theo nhịp tuần, còn bản đồ tổng thể các lựa chọn nằm ở bài <a href="blog-khoa-hoc-3d-blender.html">khoá học 3D Blender</a>.</p>

<h2>Câu hỏi thường gặp về khoá học 3D Blender cho người đi làm</h2>

<p class="faq-q">Đi làm toàn thời gian thì mỗi tuần cần bao nhiêu giờ cho khoá học 3D Blender?</p>
<p>Mức thấp nhất còn tiến được là khoảng năm tới sáu giờ một tuần, chia thành ba buổi. Dưới mức đó bạn vẫn học được, nhưng phần lớn thời gian sẽ dùng để nhớ lại buổi trước chứ không phải để làm thêm cái mới. Đây là ước lượng theo cách chúng tôi quan sát học viên đang đi làm, không phải con số chuẩn cho mọi người.</p>

<p class="faq-q">Nên học lớp trực tiếp buổi tối hay lớp quay sẵn?</p>
<p>Nếu lịch làm của bạn ổn định và bạn cần áp lực bên ngoài để ngồi vào bàn, lớp trực tiếp buổi tối hợp hơn. Nếu bạn hay đi công tác hoặc tăng ca thất thường, lớp quay sẵn kèm buổi sửa bài định kỳ an toàn hơn, vì bỏ một tuần không làm bạn mất mạch cả lớp.</p>

<p class="faq-q">Bỏ lỡ hai tuần liên tiếp thì có nên học tiếp không?</p>
<p>Nên, nhưng phải hạ mục tiêu của tuần quay lại. Đừng cố đuổi cho kịp hai bài đã trôi qua. Chọn một bài duy nhất, làm bản rút gọn, nộp đúng hạn tuần đó, rồi mới tính chuyện bù. Người bỏ cuộc thường không phải vì nghỉ hai tuần, mà vì tuần thứ ba cố làm ba bài một lúc rồi đuối.</p>

<p class="faq-q">Máy công ty hoặc laptop mỏng có đủ học không?</p>
<p>Đủ cho phần dựng hình và phần lớn bài tập đầu, nhưng sẽ chậm rõ ở khâu render. Cách chữa thường dùng là làm bài ở độ phân giải thấp, chỉ render bản cuối qua đêm. Phần cấu hình nên mua theo giai đoạn nào được bóc kỹ trong bài về máy học Blender.</p>

<p class="faq-q">Học xong có kịp nhận việc ngoài giờ không?</p>
<p>Có người làm được, nhưng hiếm khi ngay sau khoá đầu. Thứ quyết định không phải chứng nhận mà là ba tới sáu món hoàn chỉnh trong portfolio, và mỗi món tử tế thường ngốn vài tuần cuối tuần. Hãy tính thêm một quãng sau khoá học để hoàn thiện portfolio trước khi báo giá cho ai đó.</p>

<hr class="hr">

<p>Việc cụ thể cho tuần này: mở lịch của bạn ra, tìm ba khung hai giờ trống đều đặn và đặt tên cho chúng như một cuộc hẹn thật. Nếu không tìm nổi ba khung, hãy tìm hai và chấp nhận mốc thời gian dài hơn, vì như vậy vẫn tốt hơn một kế hoạch đẹp rồi bỏ. Sau đó, hai hệ ở trang <a href="khoa-hoc.html">khoá học 3D Blender</a> ghi rõ mỗi tuần bạn phải nộp được gì để bạn so với quỹ thời gian thật của mình, và <a href="cam-nang.html">cẩm nang học Blender</a> là thứ nên đọc trước khi quyết định, vì nó nói thật những việc một người mới làm được và chưa nên nhận.</p>

<p>Còn nếu điều bạn muốn biết là đổi nghề xong thì thu nhập đi về đâu, bài <a href="blog-nghe-3d-artist-luong-bao-nhieu.html">nghề 3D artist lương bao nhiêu</a> có bảng khoảng ước lượng theo từng cấp, theo nơi làm và phần việc nào đang bị ép giá.</p>
""",
    },

    {
        "slug": "khoa-hoc-3d-automotive",
        "title": "Khoá học 3D automotive: học gì, bao lâu, hợp ai",
        "desc": "Khoá học 3D automotive khác khoá 3D thường ở đâu, cần bao lâu để ra một TVC ô tô, học phí gồm những gì và cách tự thử xem bạn hợp mảng xe chưa.",
        "tag": "Định hướng",
        "date": "2026-12-16",
        "date_vn": "16/12/2026",
        "read": "10 phút đọc",
        "thumb": "assets/blog-thumb-khoa-hoc-3d-automotive.webp",
        "faq": [
            ("Khoá học 3D automotive có cần biết vẽ hay biết về cơ khí không?",
             "Không bắt buộc. Thứ cần là khả năng nhìn ra sai lệch tỉ lệ và kiên nhẫn sửa bề mặt tới khi phản chiếu sạch. Hiểu chút về cấu tạo xe giúp bạn đặt tên và chia nhóm chi tiết gọn hơn, nhưng đó là thứ học trong vài buổi, không phải điều kiện đầu vào."),
            ("Chưa học 3D bao giờ thì vào thẳng mảng automotive được không?",
             "Được, nhưng phải đi qua chặng nền trước. Nhảy thẳng vào dựng thân xe khi chưa quen modifier và chưa kiểm soát được lưới là cách nhanh nhất để bỏ cuộc ở tuần thứ ba. Lịch chuẩn thường là ba tháng nền rồi mới tới phần xe."),
            ("Máy yếu có theo được khoá 3D automotive không?",
             "Phần dựng hình và bề mặt chạy được trên máy phổ thông. Nút thắt nằm ở khâu render và animation, vì cảnh xe có nhiều phản chiếu nên tốn thời gian hơn cảnh sản phẩm nhỏ. Cách chữa thông dụng là làm bài ở độ phân giải thấp, chỉ render bản cuối qua đêm."),
            ("Học xong có nhận được job automotive ngay không?",
             "Hiếm khi ngay. Thị trường xe ở Việt Nam có ít đầu việc hơn mảng sản phẩm, nhưng đơn giá cao hơn và yêu cầu khắt khe hơn. Phần lớn người đi theo hướng này nhận việc sản phẩm hoặc phối cảnh trước, rồi dùng bài xe trong portfolio để chen dần vào nhóm khách lớn."),
            ("Làm sao biết mình hợp với mảng xe trước khi đóng tiền?",
             "Lấy một chiếc xe mô hình hoặc một bức ảnh xe, dựng lại đúng một chi tiết thôi, ví dụ cụm đèn trước, trong vòng một tuần. Nếu bạn thấy việc chỉnh đi chỉnh lại đường bo cho mượt là thú vị chứ không phải cực hình, bạn hợp. Nếu thấy chán ngay ngày thứ hai, nên chọn mảng khác."),
        ],
        "body": """
<p class="lead">Khoá học 3D automotive khác khoá 3D phổ thông ở một chỗ duy nhất nhưng rất nặng: bề mặt xe không tha cho bạn bất cứ lỗi nào. Một thân xe là tập hợp những mặt cong lớn, phản chiếu toàn bộ môi trường xung quanh, nên mọi vết lồi lõm, mọi đường bo lệch đều hiện lên ngay khi bật đèn. Vì vậy chương trình học phải đi sâu vào kiểm soát lưới và ánh sáng studio, thay vì dạy rộng nhiều thứ.</p>

<p>Bài này nói rõ một khoá học 3D automotive tử tế gồm những phần nào, mất bao lâu để đi từ số không tới một TVC ô tô, học phí gồm những khoản gì, và cách tự thử xem bạn có hợp với mảng này không trước khi trả tiền. Chúng tôi dạy hệ này nên sẽ nói cả phần bất lợi, vì mảng xe không hợp với số đông.</p>

<h2>Khoá học 3D automotive dạy gì mà khoá 3D thường không dạy</h2>

<p>Nhiều người nghĩ học xe chỉ là dựng một vật thể to hơn bình thường. Thực tế có bốn nhóm kỹ năng gần như chỉ xuất hiện ở mảng này.</p>

<p><strong style="color:#fff;">Một, kiểm soát bề mặt ở mức khắt khe.</strong> Thân xe đòi lưới sạch theo kiểu khác hẳn đồ gia dụng. Bạn phải biết đặt đường cắt ở đâu để nắp capo giữ độ cong liền mạch, biết đọc phản chiếu dải sáng để thấy chỗ gợn sóng mà mắt thường bỏ qua. Đây là phần tốn thời gian nhất, và cũng là phần phân biệt người làm được việc với người chỉ xem hết video.</p>

<p><strong style="color:#fff;">Hai, vật liệu nhiều lớp.</strong> Sơn xe là lớp nền, lớp hạt kim loại và lớp phủ bóng, mỗi lớp phản ứng với ánh sáng một kiểu. Thêm kính, cao su, carbon, crôm, nhựa nhám trên cùng một vật thể, việc giữ cho tất cả trông thuộc về cùng một chiếc xe là một bài riêng.</p>

<p><strong style="color:#fff;">Ba, ánh sáng studio cho vật phản chiếu.</strong> Với sản phẩm nhỏ, ba đèn thường là đủ. Với xe, bạn gần như đang điêu khắc bằng những tấm hắt sáng dài, vì thứ người xem nhìn thấy không phải cái đèn mà là hình phản chiếu của nó trên thân xe.</p>

<p><strong style="color:#fff;">Bốn, chuyển động và góc máy.</strong> Phần lớn đầu ra của mảng xe là phim, không phải ảnh tĩnh. Nghĩa là bạn phải học thêm rig bánh và hệ treo, chuyển động camera theo kiểu điện ảnh, cùng khâu dựng và âm thanh cuối.</p>

<blockquote><p>Mảng sản phẩm dạy bạn làm hình đúng. Mảng xe bắt bạn làm hình không có chỗ nào sai. Hai mục tiêu đó dẫn tới hai cách học khác nhau.</p></blockquote>

<p>Nếu bạn muốn so với hướng dễ vào nghề hơn, hãy đọc bài <a href="blog-khoa-hoc-dung-hinh-san-pham.html">khoá học dựng hình sản phẩm</a> rồi quay lại đây. Nhiều người hợp với mảng sản phẩm hơn mà không biết, chỉ vì xe trông hào nhoáng hơn trên mạng xã hội.</p>

<figure>
  <img src="assets/mercedes-g63-lap-rap-khung-gam.webp" alt="Các cụm khung gầm và chi tiết cơ khí xe Mercedes G63 đang được lắp ráp trong Blender" loading="lazy" width="1800" height="1013">
  <figcaption><strong>Giai đoạn lắp cụm khung gầm trong dự án Mercedes G63 của LXAM Studio.</strong> Phần lớn thời gian của một bài xe nằm ở đây chứ không nằm ở lúc bấm render, và đây cũng là chỗ người mới cần được sửa bài nhiều nhất.</figcaption>
</figure>

<h2>Lộ trình thật mất bao lâu</h2>

<p>Con số trung thực nhất chúng tôi có thể đưa, dựa trên các nhóm đã đi qua hệ này, là sáu tới chín tháng cho người bắt đầu từ số không và học đều đặn, với đầu ra là một TVC ô tô hoàn chỉnh. Chia ra hai chặng.</p>

<div class="table-wrap">
<table>
<thead><tr><th>Chặng</th><th>Thời lượng</th><th>Học gì</th><th>Ra được gì</th></tr></thead>
<tbody>
<tr><td>Nền, Automotive Beginner</td><td>Khoảng 3 tháng</td><td>Làm quen Blender, modeling cơ bản, dựng đúng tỉ lệ, vật liệu và ánh sáng nhập môn</td><td>Bộ ảnh sản phẩm đầu tiên</td></tr>
<tr><td>Chuyên sâu, Automotive Masterclass</td><td>Khoảng 6 tháng</td><td>Hard-surface nâng cao, dựng thân xe, vật liệu xe, studio lighting, rig, animation, VFX, render và âm thanh</td><td>Một TVC ô tô hoàn chỉnh</td></tr>
</tbody>
</table>
</div>

<p>Hai mốc trên giả định bạn có khoảng sáu tới mười giờ mỗi tuần để ngồi vào bàn. Dưới mức đó, hãy nhân thời gian lên chứ đừng nén nội dung, vì mảng xe không có đường tắt ở khâu bề mặt. Cách chia giờ theo từng mức quỹ thời gian, kèm thứ tự bảy kỹ năng nền, nằm trong bài <a href="blog-lo-trinh-tu-hoc-blender.html">lộ trình tự học Blender</a>, dùng được cả khi bạn học có người kèm. Chi tiết từng tháng kèm học phí hiện hành nằm ở trang <a href="lo-trinh-3d-automotive.html">lộ trình hệ 3D Automotive</a>, nên xem bảng đó thay vì tin con số trong bất kỳ bài viết nào, kể cả bài này.</p>

<h3>Vì sao không nên học riêng phần xe</h3>
<p>Thỉnh thoảng có người hỏi xin học thẳng tháng dựng thân xe cho nhanh. Chúng tôi từ chối, vì buổi đó sẽ hỏng: khi chưa quen cách Blender xử lý lưới và modifier, bạn sẽ dành cả buổi gỡ lỗi thao tác thay vì học cách nhìn bề mặt.</p>

<h2>Học phí gồm những khoản nào</h2>

<p>Khi so giá giữa các nơi dạy mảng xe, hãy quy về ba con số: tổng tiền, số lần bài của bạn được chữa riêng, và số món hoàn chỉnh bạn có khi kết thúc. Một chương trình đắt hơn nhưng sửa bài hằng tuần thường rẻ hơn khi tính theo mỗi lần được chữa.</p>

<p>Ngoài hoá đơn còn vài khoản hay bị quên:</p>

<ul>
<li>Nâng cấp máy, chủ yếu là GPU và RAM, nếu bạn định đi tới khâu animation. Trước khi mua gì, đọc bài <a href="blog-cau-hinh-may-hoc-blender.html">cấu hình máy học Blender</a> để biết nên nâng cái nào trước.</li>
<li>Ổ cứng và sao lưu. Một dự án xe có cache mô phỏng và dãy ảnh render, dung lượng phình nhanh hơn người mới tưởng.</li>
<li>Thời gian render và thời gian làm bài ở nhà. Không mất tiền trực tiếp nhưng ăn vào tiến độ, và với mảng xe thì luôn lớn hơn số giờ trên lớp đáng kể.</li>
</ul>

<p>Cách bóc đủ các khoản và so sánh giữa nhiều nơi, chúng tôi viết riêng trong bài <a href="blog-hoc-phi-khoa-hoc-blender.html">học phí khoá học Blender</a>.</p>

<h2>Danh sách kiểm tra trước khi đăng ký</h2>

<p>Dùng được cho bất cứ nơi nào dạy mảng xe, không riêng chúng tôi. Hỏi thẳng, nơi dạy tử tế sẽ trả lời thẳng.</p>

<ul>
<li>Người chữa bài đã từng làm phim hoặc hình xe cho khách thật chưa, và xem được ở đâu?</li>
<li>Trong khoá tôi dựng mẫu xe nào, và đó là xe có sẵn tài liệu blueprint hay tôi phải tự tìm?</li>
<li>Bài của tôi được chữa riêng hay nhận xét chung trước cả lớp?</li>
<li>Khoá dừng ở ảnh tĩnh hay đi tới phim hoàn chỉnh có âm thanh?</li>
<li>Phần rig bánh và hệ treo có nằm trong chương trình không?</li>
<li>Kết thúc khoá tôi có bao nhiêu món đủ đưa vào portfolio?</li>
<li>Xem được một bài xe đã chữa của học viên cũ kèm phần nhận xét chỗ chưa được không?</li>
</ul>

<p>Câu cuối lọc mạnh nhất. Trang <a href="hoc-vien.html">bài tập học viên</a> của chúng tôi đăng cả phần lưới và phần nhận xét chỗ chưa đạt, và đó là dạng bằng chứng bạn nên đòi ở bất cứ đâu bạn định học. Một nơi chỉ đưa được hình đẹp của giảng viên mà không có bài học viên là một dấu hỏi.</p>

<h2>Tự thử xem bạn có hợp mảng xe không</h2>

<p>Đây là phần đáng làm nhất trước khi nghĩ tới học phí. Mảng automotive đòi một tính cách cụ thể: chịu được việc làm đi làm lại cùng một đường cong trong nhiều giờ. Có người thấy việc đó là thiền, có người thấy là tra tấn, và không ai biết mình thuộc nhóm nào cho tới lúc thử thật.</p>

<p>Phép thử một tuần, không tốn tiền:</p>

<ul>
<li>Chọn một cụm chi tiết nhỏ trên một chiếc xe bạn thích, ví dụ cụm đèn trước hoặc một chiếc mâm.</li>
<li>Tìm ảnh tham chiếu từ ba góc khác nhau.</li>
<li>Dựng lại đúng cụm đó, không dựng cả xe.</li>
<li>Bật một dải sáng dài quét qua bề mặt và soi phản chiếu. Sửa cho tới khi phản chiếu không gợn.</li>
</ul>

<p>Nếu tới ngày thứ năm bạn vẫn còn muốn chỉnh thêm, bạn hợp. Nếu bạn phát chán từ ngày thứ hai, hãy xem lại hướng đi, có thể mảng sản phẩm hoặc phối cảnh sự kiện phù hợp hơn và vào nghề nhanh hơn.</p>

<p>Chưa biết bắt đầu từ đâu để thử, hãy <a href="hoc-thu.html">học thử bài giới thiệu miễn phí</a> trước. Bài đó đủ để bạn biết giao diện và nhịp giảng của chúng tôi có hợp với mình không, trước khi bàn tới bất kỳ khoản nào. Song song, tải <a href="cam-nang.html">cẩm nang học Blender</a> và làm hết phần bài tập trong đó.</p>

<h2>Sau khoá học thì đi đâu</h2>

<p>Nói thẳng về đầu ra. Thị trường automotive ở Việt Nam nhỏ hơn mảng sản phẩm, đầu việc đến theo mùa ra mắt xe và mùa triển lãm, nhưng đơn giá cao hơn. Phần lớn người đi hướng này sống bằng việc sản phẩm hoặc phối cảnh giai đoạn đầu, dùng bài xe như tấm vé tiếp cận khách lớn hơn.</p>

<p>Thứ mở được cửa không phải tờ chứng nhận mà là bộ bài. Một portfolio xe thuyết phục thường cần ba tới năm món, mỗi món cho thấy một năng lực khác nhau: một bài khoe bề mặt và phản chiếu, một bài khoe chi tiết cơ khí, một bài khoe ánh sáng studio, và ít nhất một đoạn phim ngắn. Tiêu chí cụ thể cho từng món nằm ở bài <a href="blog-portfolio-3d-can-co-gi.html">portfolio 3D cần có gì</a>.</p>

<p>Muốn thấy mức hoàn thiện mà khách thương mại đòi hỏi, xem <a href="du-an-mercedes-g63-tvc.html">dự án TVC Mercedes G63</a> và nhóm <a href="du-an-automotive.html">dự án automotive</a> của studio. Còn nếu khâu bạn thấy mình yếu nhất là kết xuất chứ không phải dựng hình, bài <a href="blog-khoa-hoc-render.html">khoá học render</a> nói rõ nên học Cycles hay Eevee trước và học bao lâu là đủ.</p>

<h2>Hỏi đáp</h2>

<p class="faq-q">Khoá học 3D automotive có cần biết vẽ hay biết về cơ khí không?</p>
<p>Không bắt buộc. Thứ cần là khả năng nhìn ra sai lệch tỉ lệ và kiên nhẫn sửa bề mặt tới khi phản chiếu sạch. Hiểu chút về cấu tạo xe giúp bạn đặt tên và chia nhóm chi tiết gọn hơn, nhưng đó là thứ học trong vài buổi, không phải điều kiện đầu vào.</p>

<p class="faq-q">Chưa học 3D bao giờ thì vào thẳng mảng automotive được không?</p>
<p>Được, nhưng phải đi qua chặng nền trước. Nhảy thẳng vào dựng thân xe khi chưa quen modifier và chưa kiểm soát được lưới là cách nhanh nhất để bỏ cuộc ở tuần thứ ba. Lịch chuẩn thường là ba tháng nền rồi mới tới phần xe, chi tiết trong bài <a href="blog-khoa-hoc-blender-3d-cho-nguoi-moi.html">khoá học Blender 3D cho người mới</a>.</p>

<p class="faq-q">Máy yếu có theo được khoá 3D automotive không?</p>
<p>Phần dựng hình và bề mặt chạy được trên máy phổ thông. Nút thắt nằm ở khâu render và animation, vì cảnh xe có nhiều phản chiếu nên tốn thời gian hơn cảnh sản phẩm nhỏ. Cách chữa thông dụng là làm bài ở độ phân giải thấp, chỉ render bản cuối qua đêm.</p>

<p class="faq-q">Học xong có nhận được job automotive ngay không?</p>
<p>Hiếm khi ngay. Thị trường xe ở Việt Nam có ít đầu việc hơn mảng sản phẩm, nhưng đơn giá cao hơn và yêu cầu khắt khe hơn. Phần lớn người đi theo hướng này nhận việc sản phẩm hoặc phối cảnh trước, rồi dùng bài xe trong portfolio để chen dần vào nhóm khách lớn.</p>

<p class="faq-q">Làm sao biết mình hợp với mảng xe trước khi đóng tiền?</p>
<p>Lấy một chiếc xe mô hình hoặc một bức ảnh xe, dựng lại đúng một chi tiết thôi, ví dụ cụm đèn trước, trong vòng một tuần. Nếu bạn thấy việc chỉnh đi chỉnh lại đường bo cho mượt là thú vị chứ không phải cực hình, bạn hợp. Nếu thấy chán ngay ngày thứ hai, nên chọn mảng khác.</p>

<hr class="hr">

<p>Việc cụ thể cho tuần này: chọn một cụm chi tiết trên chiếc xe bạn thích và dựng lại đúng cụm đó trong bảy ngày. Kết quả bảy ngày ấy nói về sự phù hợp của bạn chính xác hơn mọi lời tư vấn. Sau đó đối chiếu với hai hệ ở trang <a href="khoa-hoc.html">khoá học Blender 3D</a> xem lịch nộp bài có khớp quỹ thời gian thật không. Cứ nhắn mô tả hoàn cảnh của bạn, chúng tôi nói thẳng là nên vào hệ automotive, nên bắt đầu từ mảng sản phẩm, hay chưa nên đóng tiền cho khoá nào cả.</p>
""",
    },
]



# ---------------------------------------------------------------- SEO: muc luc + bai lien quan
def _slugify(t):
    t = re.sub(r"<[^>]+>", "", t)
    t = unicodedata.normalize("NFD", t)
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    t = t.replace("đ", "d").replace("Đ", "D").lower()
    t = re.sub(r"[^a-z0-9]+", "-", t).strip("-")
    return t[:60] or "muc"


def with_toc(body):
    """Them id cho moi h2 va tra ve (body moi, khoi muc luc)."""
    items, used = [], set()
    def rep(m):
        inner = m.group(1)
        sl = _slugify(inner)
        n, base = 2, sl
        while sl in used:
            sl = "%s-%d" % (base, n); n += 1
        used.add(sl)
        items.append((sl, re.sub(r"<[^>]+>", "", inner)))
        return '<h2 id="%s">%s</h2>' % (sl, inner)
    body = re.sub(r"<h2>(.*?)</h2>", rep, body, flags=re.S)
    if len(items) < 3:
        return body, ""
    li = "".join('<li><a href="#%s">%s</a></li>' % (sl, html.escape(t)) for sl, t in items)
    toc = ('<nav class="toc" aria-label="Mục lục bài viết">'
           '<p class="toc-h">Trong bài này</p><ol>%s</ol></nav>' % li)
    return body, toc


# Hai bai viet tay khong sinh tu POSTS. Khai bao o day de chung xuat hien
# trong danh sach blog.html va sitemap, tranh thanh trang mo coi.
EXTRA_POSTS = [
    {
        "slug": "render-nhanh-hon-blender-cycles",
        "updated": "2026-11-21",
        "title": "Cách render nhanh hơn trong Blender Cycles",
        "desc": "Mười cách cắt thời gian render Cycles mà không làm hình xấu đi: noise threshold, denoise, bounce, volumetric, OptiX và những thứ không nên đụng vào.",
        "tag": "Kỹ thuật",
        "date": "2026-09-10",
        "date_vn": "10/09/2026",
        "read": "9 phút đọc",
        "thumb": "assets/blog-thumb-render-nhanh-hon-blender-cycles.webp",
    },
    {
        "slug": "blender-hay-3dsmax-c4d",
        "updated": "2026-11-27",
        "title": "Blender hay 3ds Max, C4D? So sánh cho người mới",
        "desc": "So sánh Blender, 3ds Max, Cinema 4D theo mục tiêu nghề nghiệp ở Việt Nam, kèm lộ trình chuyển từ 3ds Max sang Blender ba tuần và phần kỹ năng giữ lại được.",
        "tag": "Định hướng",
        "date": "2026-09-10",
        "date_vn": "10/09/2026",
        "read": "8 phút đọc",
        "thumb": "assets/blog-thumb-blender-hay-3dsmax-c4d.webp",
    },
]


def brand_title(t):
    """Giu the title duoi 60 ky tu: du cho thi gan thuong hieu day, khong du thi gan ngan hoac bo."""
    for suf in (" | LXAM Studio", " | LXAM"):
        if len(t) + len(suf) <= 60:
            return t + suf
    return t


def faq_html(p):
    """Hien thi phan hoi dap tren trang neu body chua tu viet."""
    items = p.get("faq") or []
    if not items:
        return ""
    out = ['<h2>C\u00e2u h\u1ecfi th\u01b0\u1eddng g\u1eb7p</h2>']
    for q, a in items:
        out.append('<p class="faq-q">%s</p>' % html.escape(q))
        out.append('<p>%s</p>' % a)
    return "\n".join(out)


def related_html(p):
    same = [x for x in POSTS if x is not p and x["tag"] == p["tag"]]
    other = [x for x in POSTS if x is not p and x["tag"] != p["tag"]]
    picks = (same + other)[:3]
    if not picks:
        return ""
    cards = "".join(
        '<a class="rel-c" href="blog-%s.html"><img src="%s" alt="%s" loading="lazy" width="640" height="360">'
        '<span class="rel-t">%s</span><span class="rel-k">%s</span></a>'
        % (x["slug"], x["thumb"], html.escape(x["title"]), html.escape(x["title"]), x["read"])
        for x in picks)
    return ('<section class="rel" aria-label="Bài viết liên quan">'
            '<p class="rel-h">Đọc tiếp</p><div class="rel-g">%s</div></section>' % cards)


DIEUKHOAN_BODY = """
<main>
  <article class="prose">
    <div class="wrap-narrow">
      <span class="tag">Điều khoản</span>
      <h1 style="margin-top:18px;font-size:clamp(26px,4.2vw,44px);">Điều khoản học phí, bảo lưu và bảo hành</h1>
      <p class="post-meta" style="margin-bottom:34px;">Áp dụng cho mọi khoá học và gói kèm của LXAM Academy</p>

      <p class="lead">Trang này nói rõ ba thứ hay bị hiểu nhầm nhất khi đóng học phí: bảo hành kéo dài bao lâu, bảo lưu thì còn phải đóng tiền không, và nếu ngừng đóng thì mất những gì. Viết ra để hai bên không phải nhớ bằng miệng.</p>

      <p>Điều khoản áp dụng cho cả ba gói ở hai hệ đào tạo: Tự học có chữa bài, Lớp 8 tuần và Kèm riêng 1 kèm 1. Xem nội dung và học phí từng gói ở trang <a href="lo-trinh.html">lộ trình và học phí</a>.</p>

      <h2>1. Bảo hành trọn đời và chăm sóc sau khoá trọn đời</h2>

      <ul>
        <li><strong>Bảo hành kiến thức trọn đời.</strong> Học viên được học lại bất kỳ phần nào trong lộ trình đã đăng ký, không tính thêm học phí, kể cả khi phần đó đã được cập nhật nội dung mới.</li>
        <li><strong>Takecare trọn đời.</strong> Học viên được hỏi nghề, nhờ xem file, nhờ nhận xét bài và hỏi về hướng đi, không giới hạn thời gian sau khi kết thúc lộ trình.</li>
        <li>Hai quyền lợi trên áp dụng cho phần lộ trình học viên đã hoàn thiện học phí.</li>
      </ul>

      <h2>2. Bảo lưu lộ trình vì công việc hoặc sức khoẻ</h2>

      <p>Học viên được xin bảo lưu, tức tạm hoãn việc học. Phần đã học, bài giảng đã mở và tài liệu đã nhận không bị thu hồi.</p>

      <div class="table-wrap">
      <table>
      <thead><tr><th>Cách đóng học phí</th><th>Trong thời gian bảo lưu</th></tr></thead>
      <tbody>
      <tr><td>Đóng một lần</td><td>Không phát sinh thêm khoản nào</td></tr>
      <tr><td>Đóng theo tháng</td><td>Vẫn phải hoàn thiện học phí hàng tháng theo cam kết ban đầu</td></tr>
      </tbody>
      </table>
      </div>

      <p>Nói cho gọn: bảo lưu là tạm hoãn việc học, không phải tạm hoãn nghĩa vụ học phí.</p>

      <h2>3. Bảo lưu kèm việc ngừng đóng học phí</h2>

      <ul>
        <li>Nếu học viên bảo lưu và không tiếp tục đóng học phí, LXAM sẽ nhắc nhở trong vòng <strong>1 tháng</strong>, bằng tin nhắn hoặc email, ghi rõ khoản còn thiếu và hạn đóng.</li>
        <li>Sau 1 tháng kể từ lần nhắc đầu tiên mà học phí duy trì vẫn chưa được đóng, <strong>mọi offer, discount và ưu đãi đã áp dụng sẽ tự động được xoá</strong>.</li>
        <li>Khi học viên đăng ký học lại sau đó, học phí được <strong>tính lại theo giá đang áp dụng tại thời điểm đăng ký mới</strong>.</li>
        <li>Việc xoá ưu đãi không làm mất phần kiến thức và tài liệu học viên đã nhận, cũng không làm mất bảo hành với phần lộ trình đã hoàn thiện học phí.</li>
      </ul>

      <h2>4. Vì sao có điều khoản này</h2>

      <blockquote><p>Ưu đãi được cấp theo từng đợt tuyển sinh và có số lượng. Giữ một suất ưu đãi cho người đã ngừng đóng phí đồng nghĩa với việc lấy suất đó khỏi tay người đang học và đang đóng đúng hạn.</p></blockquote>

      <p>Điều khoản này tồn tại để công bằng với các học viên khác, không phải để phạt ai. Nếu bạn gặp khó thật sự, nhắn trước khi tới hạn, chúng tôi xử lý theo tình huống thay vì để nó tự chạy tới mốc xoá ưu đãi.</p>

      <h2>5. Phần LXAM cam kết ngược lại</h2>

      <ul>
        <li>Mọi lần nhắc nhở đều bằng văn bản, ghi rõ số tiền và hạn, không nhắc miệng rồi tính.</li>
        <li>Trước khi xoá ưu đãi, học viên luôn được thông báo trước, không xoá âm thầm.</li>
        <li>Khi học phí được đóng lại trong thời gian nhắc nhở, ưu đãi cũ được giữ nguyên.</li>
        <li>Mọi thay đổi điều khoản chỉ áp dụng cho học viên đăng ký sau ngày thay đổi, không áp dụng ngược.</li>
      </ul>

      <h2>Câu hỏi thường gặp</h2>

      <p class="faq-q">Tôi đóng theo tháng, xin bảo lưu 2 tháng thì có phải đóng không?</p>
      <p>Có. Hai tháng đó vẫn đóng theo cam kết ban đầu. Đổi lại, thời gian học được giữ nguyên và bạn quay lại đúng chỗ đã dừng, không mất phần nào.</p>

      <p class="faq-q">Nếu tôi ngừng đóng hẳn thì mất những gì?</p>
      <p>Mất offer, discount và các ưu đãi đã được áp dụng, sau mốc 1 tháng kể từ lần nhắc đầu tiên. Không mất bài giảng đã mở, tài liệu đã nhận, và không mất bảo hành với phần lộ trình đã đóng đủ tiền.</p>

      <p class="faq-q">Học lại sau 1 năm thì tính giá cũ hay giá mới?</p>
      <p>Giá mới tại thời điểm đăng ký lại, nếu ưu đãi cũ đã bị xoá theo mục 3. Nếu bạn chưa từng ngừng đóng thì không rơi vào trường hợp này.</p>

      <p class="faq-q">Bảo hành trọn đời có kèm điều kiện ẩn nào không?</p>
      <p>Không. Điều kiện duy nhất là phần lộ trình đó đã hoàn thiện học phí. Học lại không tính thêm tiền, kể cả khi nội dung đã được cập nhật.</p>

      <hr class="hr">

      <p>Còn chỗ nào chưa rõ thì nhắn trước khi đóng tiền, đừng đóng rồi mới hỏi. Xem học phí từng gói ở <a href="lo-trinh.html">lộ trình và học phí</a>, xem nội dung hai hệ ở <a href="khoa-hoc.html">khoá học 3D Blender</a>.</p>
    </div>
  </article>
</main>
"""


POST_TPL = """
<main>
  <article class="prose">
    <div class="wrap-narrow">
      <a href="blog.html" style="display:inline-block;font-size:13px;color:#9a8f84;text-decoration:none;margin-bottom:26px;">← Tất cả bài viết</a>
      <span class="tag">{tag}</span>
      <h1 style="margin-top:18px;font-size:clamp(26px,4.2vw,44px);">{title}</h1>
      <p class="post-meta" style="margin-bottom:34px;">{date_vn} · {read}</p>
      <img src="{thumb}" alt="{title_plain}" width="1600" height="900" fetchpriority="high" decoding="async" style="width:100%;aspect-ratio:16/9;object-fit:cover;border-radius:4px;margin:0 0 40px;">
      {toc}
      {body}
      {sources}
      {related}
      <hr class="hr">
      <div class="card" style="text-align:center;border-color:rgba(255,122,26,.28);background:rgba(255,122,26,.05);">
        <h3 style="margin-bottom:12px;">Muốn được sửa bài trực tiếp?</h3>
        <p style="margin:0 auto 22px;max-width:460px;">Kèm riêng 1 kèm 1, sửa thẳng trên file của bạn. Để lại thông tin, tôi xem qua và tư vấn bạn nên bắt đầu từ đâu.</p>
        <a class="lxcta" href="lo-trinh.html#dangky">Đăng ký tư vấn</a>
      </div>
    </div>
  </article>
</main>
"""


def blog_index():
    cards = []
    allp = sorted(POSTS + EXTRA_POSTS, key=lambda x: x["date"], reverse=True)
    for p in allp:
        cards.append(f"""      <a class="post-card" href="blog-{p['slug']}.html">
        <div class="thumb"><img src="{p['thumb']}" alt="{html.escape(p['title'])}" width="640" height="360" loading="lazy" decoding="async"></div>
        <div class="body">
          <span class="tag" style="align-self:flex-start;">{p['tag']}</span>
          <h3 style="margin:6px 0 0;">{html.escape(p['title'])}</h3>
          <p style="font-size:14.5px;line-height:1.7;margin:0;flex:1;">{html.escape(p['desc'])}</p>
          <p class="post-meta" style="margin:6px 0 0;">{p['date_vn']} · {p['read']}</p>
        </div>
      </a>""")
    return f"""
<main>
  <section style="padding-bottom:0;">
    <div class="wrap">
      <p class="eyebrow">Blog</p>
      <h1>Ghi chép từ<br>bàn làm việc</h1>
      <p class="lead" style="max-width:700px;">Những thứ tôi rút ra khi làm job thật và khi sửa bài cho học viên. Không có bài nào ở đây là lý thuyết chép lại, nếu tôi chưa từng vấp phải nó, tôi không viết.</p>
    </div>
  </section>
  <section>
    <div class="wrap">
      <div class="grid3">
{chr(10).join(cards)}
      </div>
    </div>
  </section>
</main>
"""


# ---------------------------------------------------------------- STUDENT AREA
# CSS rieng cua khu hoc vien, truyen qua extra_css cua head()
HOCVIEN_CSS = """
<style>
@font-face{font-family:'BrownSport';src:url("assets/brown-italic.woff2") format('woff2');font-style:italic;font-weight:400;font-display:swap;}
@font-face{font-family:'BrownSport';src:url("assets/brown.woff2") format('woff2');font-style:normal;font-weight:400;font-display:swap;}
.num{font-family:'BrownSport',sans-serif;font-style:italic;font-weight:400;}
.mk{font-size:11px;letter-spacing:2.6px;text-transform:uppercase;color:var(--muted);margin:0;}
.mk b{color:var(--ac);font-weight:600;}
.lc-hero{display:grid;grid-template-columns:1fr 1.25fr;gap:clamp(30px,5vw,64px);align-items:center;}
.lc-h{text-transform:none;max-width:none;font-family:'BrownSport',sans-serif;font-style:italic;font-weight:400;font-size:clamp(44px,5vw,64px);line-height:1;color:#fff;margin:0 0 20px;}
.lc-h span{color:var(--ac);}
.lc-tag{font-family:'Unbounded',sans-serif;font-weight:500;font-size:clamp(16px,1.5vw,19px);line-height:1.5;color:#e2dad2;margin:0 0 12px;}
.lc-btns{display:flex;flex-wrap:wrap;gap:12px;margin-top:30px;}
.th{position:relative;display:block;aspect-ratio:16/9;overflow:hidden;background:radial-gradient(120% 90% at 30% 20%,#1c1611,#0b0b0b 70%);}
.th img.art{position:absolute;inset:-6px;width:calc(100% + 12px);height:calc(100% + 12px);max-width:none;object-fit:cover;filter:blur(1.6px);}
.th img.art.sharp{filter:none;inset:0;width:100%;height:100%;}
.th.off img.art{filter:blur(2.5px) grayscale(1) brightness(.55);}
.th svg.art{position:absolute;inset:-6px;width:calc(100% + 12px);height:calc(100% + 12px);filter:blur(1.6px);}
.th::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.05),rgba(0,0,0,.55));}
.th .pl,.th .lk{position:absolute;z-index:2;left:50%;top:50%;transform:translate(-50%,-50%);width:56px;height:56px;border-radius:50%;display:flex;align-items:center;justify-content:center;}
.th .pl{background:var(--ac);box-shadow:0 10px 40px rgba(255,122,26,.35);}
.th .lk{border:1px solid rgba(255,255,255,.18);background:rgba(0,0,0,.45);color:#a39a91;}
.th .tg{position:absolute;z-index:2;left:14px;top:12px;font-size:10px;letter-spacing:1.4px;text-transform:uppercase;color:#140c06;background:var(--ac);border-radius:999px;padding:4px 10px;font-weight:600;}
.th .lg{position:absolute;z-index:2;right:12px;bottom:10px;display:flex;align-items:center;gap:7px;}
.th .lg img{width:18px;height:18px;display:block;}
.th .lg b{display:block;font-family:'Space Age','Unbounded',sans-serif;font-weight:400;text-transform:lowercase;font-size:10px;letter-spacing:3.5px;color:#fff;line-height:1;}
.th .lg i{display:block;font-style:normal;font-family:'SFU Futura',sans-serif;font-size:5.5px;letter-spacing:2.4px;color:#cfc6bd;margin-top:3px;line-height:1;}
.th.off svg.art{filter:blur(2.5px) grayscale(1) brightness(.55);}
.th.off .lg{opacity:.55;}
.lc-big{text-decoration:none;display:block;}.lc-big .th{border-radius:6px;}
.lc-big .pl{width:76px;height:76px;}
.ls{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:22px;}
.lc{display:flex;flex-direction:column;background:var(--card);border:1px solid var(--line);border-radius:4px;overflow:hidden;text-decoration:none;color:inherit;transition:border-color .2s;}
a.lc:hover{border-color:rgba(255,122,26,.55);}
.lc .tt{display:flex;align-items:baseline;gap:12px;padding:20px 22px;font-size:15px;font-weight:500;color:#fff;}
.lc .tt .num{font-size:26px;line-height:1;color:var(--ac);}
.lc.off{background:rgba(255,255,255,.015);border-color:rgba(255,255,255,.06);}
.lc.off .tt{color:#6f665e;font-weight:400;}.lc.off .tt .num{color:#4d4741;}
.lc.off .tt em{margin-left:auto;font-style:normal;font-size:10.5px;letter-spacing:1.4px;text-transform:uppercase;color:#5e5750;white-space:nowrap;}
.shd{border-top:1px solid var(--line);padding-top:18px;margin-bottom:40px;}
.shd .n{display:flex;justify-content:space-between;font-size:11px;letter-spacing:2.6px;text-transform:uppercase;color:var(--muted);margin-bottom:20px;}
.shd .n b{color:var(--ac);font-weight:600;}
.shd h2{font-size:clamp(23px,2.6vw,32px);margin:0;}
.lc-reg{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:24px;margin-top:40px;padding:28px 0;border-top:1px solid var(--line);border-bottom:1px solid var(--line);}
.lc-reg p{font-family:'Unbounded',sans-serif;font-weight:500;font-size:clamp(16px,1.6vw,19px);line-height:1.5;color:#fff;margin:0;max-width:34ch;}
.mqw{overflow:hidden;-webkit-mask-image:linear-gradient(90deg,transparent,#000 8%,#000 92%,transparent);mask-image:linear-gradient(90deg,transparent,#000 8%,#000 92%,transparent);}
.mq{display:flex;gap:18px;width:max-content;animation:lcmq 60s linear infinite;}
.mq figure{margin:0;width:clamp(260px,30vw,440px);flex:none;}
.mq img{width:100%;aspect-ratio:16/10;object-fit:cover;border-radius:6px;display:block;}
.mq figcaption{margin-top:12px;font-size:11px;letter-spacing:1.6px;text-transform:uppercase;color:var(--dim);}
@keyframes lcmq{from{transform:translateX(0)}to{transform:translateX(-50%)}}
@media (prefers-reduced-motion:reduce){.mq{animation:none}}
@media (max-width:860px){.lc-hero{grid-template-columns:1fr;}}
.pv{display:grid;grid-template-columns:minmax(0,1fr) 340px;gap:44px;align-items:start;}
.pv-v{position:relative;aspect-ratio:16/9;border-radius:6px;overflow:hidden;background:#0a0a0a;}
.pv-v iframe{position:absolute;inset:0;width:100%;height:100%;border:0;}
.pv-l{background:var(--card);border:1px solid var(--line);border-radius:4px;}
.pv-l .hd{padding:22px 24px;border-bottom:1px solid var(--line);}
.pv-l a,.pv-l div.r{display:grid;grid-template-columns:48px 1fr;gap:10px;align-items:center;padding:16px 24px 16px 22px;border-bottom:1px solid rgba(255,255,255,.06);border-left:2px solid transparent;text-decoration:none;color:#fff;font-size:14.5px;}
.pv-l a.on{border-left-color:var(--ac);background:rgba(255,122,26,.06);font-weight:600;}
.pv-l .num{font-size:22px;color:var(--ac);}
.pv-l div.r{color:#6f665e;}.pv-l div.r .num{color:#4d4741;}
.pv-l small{display:block;font-size:12px;color:#8b8178;margin-top:3px;font-weight:400;}
.ac2{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:28px;border-radius:6px;padding:clamp(28px,4vw,44px);color:#140c06;background:radial-gradient(80% 120% at 100% 0%,#ffb070 0%,transparent 55%),linear-gradient(135deg,#ff7a1a 0%,#e5400c 100%);margin-top:40px;}
.ac2 h2{font-weight:600;text-transform:none;font-size:clamp(22px,2.4vw,30px);line-height:1.15;margin:0;color:#140c06;}
.ac2 a.b{display:inline-flex;gap:12px;padding:15px 24px;border-radius:999px;background:#000;color:#fff;font-weight:600;font-size:14px;text-decoration:none;}
@media (max-width:980px){.pv{grid-template-columns:1fr;}}
</style>"""

# Than trang khu hoc vien. Dung chuoi thuong (khong phai f-string) de khong phai
# thoat dau ngoac nhon cua CSS va JS ben trong. ENDPOINT chen qua __ENDPOINT__.
HOCVIEN_BODY = """
<main>
  <section style="padding-bottom:0;">
    <div class="wrap lc-hero">
      <div>
        <p class="eyebrow">Khu học viên</p>
        <h1 class="lc-h">LXAM<span>Courses</span></h1>
        <p class="lc-tag">Khơi dậy chất nghệ sĩ bên trong bạn</p>
        <p class="muted" style="font-size:14.5px;margin:0;">Xem trước buổi giới thiệu miễn phí, không cần đăng nhập.</p>
        <div class="lc-btns"><a class="lxcta" href="hoc-thu.html?bai=00" style="padding:15px 28px;font-size:14px;">Học thử miễn phí →</a><a class="lxcta-ghost" href="vao-hoc.html" style="padding:15px 26px;font-size:14px;">Đã có mã · Vào học</a></div>
      </div>
      <a class="lc-big" href="hoc-thu.html?bai=00" aria-label="Xem bài giới thiệu khoá học"><span class="th"><img class="art sharp" src="assets/card-mercedes-g63.webp" alt="" width="1280" height="720" loading="lazy" decoding="async"><span class="pl"><svg width="20" height="20" viewBox="0 0 24 24" fill="#140c06" aria-hidden="true"><path d="M8 5v14l11-7z"></path></svg></span><span class="tg">Học thử miễn phí</span><span class="lg"><img src="assets/logo-lxam.png" alt="" width="18" height="18"><span><b>LXAM</b><i>ACADEMY</i></span></span></span>
        <span style="display:flex;justify-content:space-between;align-items:baseline;gap:16px;margin-top:16px;text-decoration:none;"><span style="font-size:15px;color:#fff;font-weight:500;"><span class="num" style="color:var(--ac);font-size:20px;margin-right:10px;">00</span>Giới thiệu khoá học</span><span style="font-size:12px;letter-spacing:1.6px;text-transform:uppercase;color:var(--dim);">Không cần đăng nhập →</span></span>
      </a>
    </div>
  </section>

  <section id="hoc-thu">
    <div class="wrap">
      <div class="shd"><div class="n"><span>Học thử</span><span>LXAM Studio</span></div><h2>Xem trước buổi giới thiệu</h2></div>
      <div class="ls">
        <a class="lc" href="hoc-thu.html?bai=00"><span class="th"><img class="art sharp" src="assets/card-mercedes-g63.webp" alt="" width="1280" height="720" loading="lazy" decoding="async"><span class="pl"><svg width="20" height="20" viewBox="0 0 24 24" fill="#140c06" aria-hidden="true"><path d="M8 5v14l11-7z"></path></svg></span><span class="tg">Học thử</span><span class="lg"><img src="assets/logo-lxam.png" alt="" width="18" height="18"><span><b>LXAM</b><i>ACADEMY</i></span></span></span><span class="tt"><span class="num">00</span>Giới thiệu khoá học</span></a>
        <a class="lc off" href="vao-hoc.html" aria-label="Bài 01 đang khoá, nhập mã để mở"><span class="th off"><img class="art" src="assets/thumb-bai-01.webp" alt="" width="1280" height="720" loading="lazy" decoding="async"><span class="lk"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="5" y="11" width="14" height="9" rx="2"></rect><path d="M8 11V8a4 4 0 0 1 8 0v3"></path></svg></span><span class="lg"><img src="assets/logo-lxam.png" alt="" width="18" height="18"><span><b>LXAM</b><i>ACADEMY</i></span></span></span><span class="tt"><span class="num">01</span>Giới thiệu về Blender và không gian làm việc<em>Đã khoá</em></span></a>
        <a class="lc off" href="vao-hoc.html" aria-label="Bài 2.2 đang khoá, nhập mã để mở"><span class="th off"><img class="art" src="assets/thumb-bai-22.webp" alt="" width="1280" height="720" loading="lazy" decoding="async"><span class="lk"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="5" y="11" width="14" height="9" rx="2"></rect><path d="M8 11V8a4 4 0 0 1 8 0v3"></path></svg></span><span class="lg"><img src="assets/logo-lxam.png" alt="" width="18" height="18"><span><b>LXAM</b><i>ACADEMY</i></span></span></span><span class="tt"><span class="num">2.2</span>Hiểu về Cursor và Origin<em>Đã khoá</em></span></a>
        <a class="lc off" href="vao-hoc.html" aria-label="Bài 4 đang khoá, nhập mã để mở"><span class="th off"><img class="art" src="assets/thumb-bai-04.webp" alt="" width="1280" height="720" loading="lazy" decoding="async"><span class="lk"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="5" y="11" width="14" height="9" rx="2"></rect><path d="M8 11V8a4 4 0 0 1 8 0v3"></path></svg></span><span class="lg"><img src="assets/logo-lxam.png" alt="" width="18" height="18"><span><b>LXAM</b><i>ACADEMY</i></span></span></span><span class="tt"><span class="num">4</span>UV Mapping là gì<em>Đã khoá</em></span></a>
        <a class="lc off" href="vao-hoc.html" aria-label="Bài 6 đang khoá, nhập mã để mở"><span class="th off"><img class="art" src="assets/thumb-bai-06.webp" alt="" width="1280" height="720" loading="lazy" decoding="async"><span class="lk"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="5" y="11" width="14" height="9" rx="2"></rect><path d="M8 11V8a4 4 0 0 1 8 0v3"></path></svg></span><span class="lg"><img src="assets/logo-lxam.png" alt="" width="18" height="18"><span><b>LXAM</b><i>ACADEMY</i></span></span></span><span class="tt"><span class="num">6</span>Vật liệu và shading<em>Đã khoá</em></span></a>
        <a class="lc off" href="vao-hoc.html" aria-label="Bài M1 đang khoá, nhập mã để mở"><span class="th off"><img class="art" src="assets/thumb-veneno.webp" alt="" width="1280" height="720" loading="lazy" decoding="async"><span class="lk"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="5" y="11" width="14" height="9" rx="2"></rect><path d="M8 11V8a4 4 0 0 1 8 0v3"></path></svg></span><span class="lg"><img src="assets/logo-lxam.png" alt="" width="18" height="18"><span><b>LXAM</b><i>ACADEMY</i></span></span></span><span class="tt"><span class="num">M1</span>Master · Dựng Lamborghini Veneno<em>Đã khoá</em></span></a>
      </div>
      <div class="lc-reg" style="padding:28px clamp(22px,3vw,40px);"><p style="font-family:'Unbounded',sans-serif;font-weight:800;font-size:clamp(18px,2vw,26px);letter-spacing:.02em;max-width:none;">PRIVATE COACHING <span style="color:var(--ac);">· 1:1</span></p><a class="lxcta" href="lo-trinh.html#dangky" style="padding:15px 28px;font-size:14px;white-space:nowrap;">Đặt lịch coaching ngay →</a></div>
    </div>
  </section>

  <section>
    <div class="wrap"><div class="shd"><div class="n"><span>Bài tiêu biểu</span><span>LXAM Studio</span></div><h2>Học xong bạn sẽ làm được</h2></div></div>
    <div class="mqw"><div class="mq"><figure><img src="assets/hydran-porsche-dan-dau-duong-dua.webp" alt="Hydran · Porsche dẫn đầu đường đua" width="1600" height="1000" loading="lazy" decoding="async"><figcaption>Hydran · Porsche dẫn đầu đường đua</figcaption></figure><figure><img src="assets/slide-mclaren.webp" alt="McLaren 765LT · Key visual" width="1600" height="1000" loading="lazy" decoding="async"><figcaption>McLaren 765LT · Key visual</figcaption></figure><figure><img src="assets/hydran-mu-bao-hiem-va-may-bang-tu.webp" alt="Hydran · Mũ bảo hiểm và máy băng" width="1600" height="1000" loading="lazy" decoding="async"><figcaption>Hydran · Mũ bảo hiểm và máy băng</figcaption></figure><figure><img src="assets/slide-porsche-911.webp" alt="Porsche 911 · Key visual pit lane" width="1600" height="1000" loading="lazy" decoding="async"><figcaption>Porsche 911 · Key visual pit lane</figcaption></figure><figure><img src="assets/hydran-den-xuat-phat-duong-dua.webp" alt="Hydran · Đèn xuất phát" width="1600" height="1000" loading="lazy" decoding="async"><figcaption>Hydran · Đèn xuất phát</figcaption></figure><figure><img src="assets/hydran-vach-dich-nhin-tu-tren.webp" alt="Hydran · Vạch đích nhìn từ trên" width="1600" height="1000" loading="lazy" decoding="async"><figcaption>Hydran · Vạch đích nhìn từ trên</figcaption></figure><figure><img src="assets/hydran-goc-phong-anh-tu-lieu.webp" alt="Hydran · Căn phòng tư liệu" width="1600" height="1000" loading="lazy" decoding="async"><figcaption>Hydran · Căn phòng tư liệu</figcaption></figure><figure aria-hidden="true"><img src="assets/hydran-porsche-dan-dau-duong-dua.webp" alt="Hydran · Porsche dẫn đầu đường đua" width="1600" height="1000" loading="lazy" decoding="async"><figcaption>Hydran · Porsche dẫn đầu đường đua</figcaption></figure><figure aria-hidden="true"><img src="assets/slide-mclaren.webp" alt="McLaren 765LT · Key visual" width="1600" height="1000" loading="lazy" decoding="async"><figcaption>McLaren 765LT · Key visual</figcaption></figure><figure aria-hidden="true"><img src="assets/hydran-mu-bao-hiem-va-may-bang-tu.webp" alt="Hydran · Mũ bảo hiểm và máy băng" width="1600" height="1000" loading="lazy" decoding="async"><figcaption>Hydran · Mũ bảo hiểm và máy băng</figcaption></figure><figure aria-hidden="true"><img src="assets/slide-porsche-911.webp" alt="Porsche 911 · Key visual pit lane" width="1600" height="1000" loading="lazy" decoding="async"><figcaption>Porsche 911 · Key visual pit lane</figcaption></figure><figure aria-hidden="true"><img src="assets/hydran-den-xuat-phat-duong-dua.webp" alt="Hydran · Đèn xuất phát" width="1600" height="1000" loading="lazy" decoding="async"><figcaption>Hydran · Đèn xuất phát</figcaption></figure><figure aria-hidden="true"><img src="assets/hydran-vach-dich-nhin-tu-tren.webp" alt="Hydran · Vạch đích nhìn từ trên" width="1600" height="1000" loading="lazy" decoding="async"><figcaption>Hydran · Vạch đích nhìn từ trên</figcaption></figure><figure aria-hidden="true"><img src="assets/hydran-goc-phong-anh-tu-lieu.webp" alt="Hydran · Căn phòng tư liệu" width="1600" height="1000" loading="lazy" decoding="async"><figcaption>Hydran · Căn phòng tư liệu</figcaption></figure></div></div>
  </section>

  <section>
    <div class="wrap">
      <div class="grid2" id="truy-cap" style="gap:44px;align-items:start;">
        <div>
          <p class="eyebrow">Tư vấn 1:1</p>
          <h2 style="font-family:'Google Sans','Be Vietnam Pro',system-ui,sans-serif;font-weight:700;text-transform:none;letter-spacing:-.01em;line-height:1.2;">Bạn đang tìm lộ trình 3D?</h2>
          <p>Hiểu đơn giản: coach đầu ngành nói thẳng vào đúng chỗ bạn đang vướng, rồi cùng bạn tìm hướng giải quyết. Không sale khoá học.</p>
          <p>Ai chưa đủ tư duy và thái độ sẽ không được nhận vào hệ sinh thái đào tạo của LXAM Studio, theo đánh giá của giảng viên.</p>
          <p style="font-size:14px;color:#9a8f84;">Đã là học viên và cần mã? Vào <a href="vao-hoc.html" style="color:#ff7a1a;">trang Vào học</a> hoặc nhắn hotline bên dưới.</p>
          <div style="margin-top:26px;display:flex;flex-direction:column;gap:12px;">
            <a href="https://www.facebook.com/lxamstudio/" target="_blank" rel="noopener" style="font-size:14px;color:#cfc6bd;text-decoration:none;">Fanpage Studio ↗</a>
            <a href="tel:0942890363" style="font-size:14px;color:#cfc6bd;text-decoration:none;">Hotline 0942 890 363</a>
          </div>
        </div>
        <div class="card">
          <form id="hvform" novalidate>
            <label for="hv-name" style="display:block;font-size:12px;letter-spacing:1.4px;text-transform:uppercase;color:#9a8f84;margin-bottom:8px;">Họ và tên</label>
            <input id="hv-name" name="name" required autocomplete="name" placeholder="Nguyễn Văn A" style="width:100%;padding:13px 15px;border-radius:4px;border:1px solid rgba(255,255,255,.14);background:rgba(255,255,255,.04);color:#f2ebe4;font-size:15px;font-family:inherit;margin-bottom:18px;">
            <label for="hv-email" style="display:block;font-size:12px;letter-spacing:1.4px;text-transform:uppercase;color:#9a8f84;margin-bottom:8px;">Email</label>
            <input id="hv-email" name="email" type="email" required autocomplete="email" inputmode="email" placeholder="ban@email.com" style="width:100%;padding:13px 15px;border-radius:4px;border:1px solid rgba(255,255,255,.14);background:rgba(255,255,255,.04);color:#f2ebe4;font-size:15px;font-family:inherit;margin-bottom:18px;">
            <label for="hv-phone" style="display:block;font-size:12px;letter-spacing:1.4px;text-transform:uppercase;color:#9a8f84;margin-bottom:8px;">Số điện thoại</label>
            <input id="hv-phone" name="phone" type="tel" required autocomplete="tel" inputmode="tel" placeholder="09xx xxx xxx" style="width:100%;padding:13px 15px;border-radius:4px;border:1px solid rgba(255,255,255,.14);background:rgba(255,255,255,.04);color:#f2ebe4;font-size:15px;font-family:inherit;margin-bottom:18px;">
            <label for="hv-goi" style="display:block;font-size:12px;letter-spacing:1.4px;text-transform:uppercase;color:#9a8f84;margin-bottom:8px;">Bạn đang ở mức nào</label>
            <select id="hv-goi" name="goi" style="width:100%;padding:13px 15px;border-radius:4px;border:1px solid rgba(255,255,255,.14);background:rgba(255,255,255,.04);color:#f2ebe4;font-size:15px;font-family:inherit;margin-bottom:24px;appearance:none;"><option value="" style="background:#0d0d0d;">Chọn mức</option><option style="background:#0d0d0d;">Chưa biết gì về 3D</option><option style="background:#0d0d0d;">Đang tự học</option><option style="background:#0d0d0d;">Dựng được, chưa đẹp</option><option style="background:#0d0d0d;">Đang làm nghề</option></select>
            <button type="submit" class="lxcta" style="width:100%;border:0;padding:15px;font-size:15px;font-family:inherit;cursor:pointer;">ĐẶT LỊCH TƯ VẤN MIỄN PHÍ</button>
            <p id="hvmsg" style="display:none;margin:18px 0 0;font-size:14.5px;color:#ff7a1a;text-align:center;"></p>
          </form>
        </div>
      </div>
    </div>
  </section>
</main>
<script>
(function(){
  var ENDPOINT='__ENDPOINT__';
  var f=document.getElementById('hvform'), msg=document.getElementById('hvmsg');
  if(!f) return;
  f.addEventListener('submit', function(e){
    e.preventDefault();
    var g=function(n){ var el=f.querySelector('[name="'+n+'"]'); return el?el.value.trim():''; };
    if(!g('name')||!g('email')||!g('phone')){
      msg.style.display='block'; msg.style.color='#ff6b5a';
      msg.textContent='Bạn điền giúp mình tên, email và số điện thoại nhé.';
      return;
    }
    var d=new URLSearchParams();
    d.append('name',g('name')); d.append('email',g('email'));
    d.append('phone',g('phone')); d.append('fb','');
    d.append('pkg','Đặt lịch tư vấn miễn phí · '+(g('goi')||'chưa chọn mức'));
    d.append('src',location.href);
    var sent=false;
    try{ if(navigator.sendBeacon) sent=navigator.sendBeacon(ENDPOINT,d); }catch(err){}
    if(!sent){ try{ fetch(ENDPOINT,{method:'POST',mode:'no-cors',body:d,keepalive:true}); }catch(err){} }
    f.reset();
    msg.style.display='block'; msg.style.color='#ff7a1a';
    msg.textContent='Đã nhận. Chúng tôi sẽ gọi để hẹn giờ tư vấn, thường trong vòng 24 giờ.';
  });
})();
</script>
""".replace("__ENDPOINT__", ENDPOINT)


def sources_html(items):
    if not items:
        return ""
    lis = "".join(
        '<li><a href="%s" target="_blank" rel="noopener" style="color:#ff7a1a;">%s</a></li>'
        % (u, html.escape(t)) for t, u in items
    )
    return ('<hr class="hr">'
            '<h2 style="font-size:clamp(19px,2.2vw,26px);">Nguồn tham khảo</h2>'
            '<p style="font-size:14.5px;color:#9a8f84;">Bài viết là phân tích và quan điểm riêng của LXAM Studio, '
            'dựa trên thông tin từ các nguồn dưới đây. Bấm vào để đọc bản gốc.</p>'
            '<ul style="margin-top:14px;">%s</ul>' % lis)


def jsonld_post(p):
    import json
    data = {
        "@context": "https://schema.org",
        "@type": "BlogPosting",
        "headline": p["title"],
        "description": p["desc"],
        "image": "https://lxamstudio.com/" + p["thumb"],
        "datePublished": p["date"],
        "dateModified": p.get("updated", p["date"]),
        "inLanguage": "vi-VN",
        "mainEntityOfPage": {"@type": "WebPage",
                             "@id": "https://lxamstudio.com/blog-%s.html" % p["slug"]},
        "author": {"@type": "Organization", "name": "LXAM Studio",
                   "url": "https://lxamstudio.com/"},
        "publisher": {"@type": "Organization", "name": "LXAM Studio",
                      "logo": {"@type": "ImageObject",
                               "url": "https://lxamstudio.com/assets/2792c6e0.png"}},
    }
    crumbs = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Trang chủ",
             "item": "https://lxamstudio.com/"},
            {"@type": "ListItem", "position": 2, "name": "Blog",
             "item": "https://lxamstudio.com/blog.html"},
            {"@type": "ListItem", "position": 3, "name": p["title"],
             "item": "https://lxamstudio.com/blog-%s.html" % p["slug"]},
        ],
    }
    out = ['<script type="application/ld+json">%s</script>' % json.dumps(data, ensure_ascii=False),
           '<script type="application/ld+json">%s</script>' % json.dumps(crumbs, ensure_ascii=False)]
    if p.get("faq"):
        faq = {"@context": "https://schema.org", "@type": "FAQPage",
               "mainEntity": [{"@type": "Question", "name": q,
                               "acceptedAnswer": {"@type": "Answer", "text": a}}
                              for q, a in p["faq"]]}
        out.append('<script type="application/ld+json">%s</script>' % json.dumps(faq, ensure_ascii=False))
    return "\n".join(out)


def jsonld_simple(kind, name, desc, url):
    import json
    return '<script type="application/ld+json">%s</script>' % json.dumps({
        "@context": "https://schema.org", "@type": kind, "name": name,
        "description": desc, "url": url, "inLanguage": "vi-VN",
        "publisher": {"@type": "Organization", "name": "LXAM Studio",
                      "url": "https://lxamstudio.com/"},
    }, ensure_ascii=False)


def main():
    write("ve-chung-toi.html",
          head("Về LXAM Studio | Studio visual 3D Việt Nam",
               "LXAM Studio là studio visual 3D tại Việt Nam: TVC, render sản phẩm, phối cảnh sự kiện và dạy Blender 1 kèm 1. Founder, hệ triết lý và quan điểm nghề.",
               "about",
               canonical="ve-chung-toi.html",
               og_image="assets/a26a7e39.jpg",
               extra_css=ABOUT_CSS,
               jsonld=ABOUT_LD)
          + ABOUT_BODY + FOOTER)

    write("blog.html",
          head("Blog 3D và Blender | LXAM Studio",
               "Ghi chép về Blender, lighting, render và nghề 3D thương mại từ bàn làm việc LXAM Studio: lộ trình học, lỗi thường gặp và quy trình job thật.",
               "blog",
               canonical="blog.html",
               og_image=POSTS[0]["thumb"],
               jsonld=jsonld_simple("Blog", "Blog LXAM Studio",
                                    "Bài viết về Blender, lighting, render và nghề 3D thương mại",
                                    "https://lxamstudio.com/blog.html"))
          + blog_index() + FOOTER)

    for p in POSTS:
        body_src = p["body"]
        if "faq-q" not in body_src:
            body_src = body_src + "\n" + faq_html(p) + "\n"
        body_html_, toc_ = with_toc(body_src)
        body = POST_TPL.format(
            tag=p["tag"], title=html.escape(p["title"]),
            title_plain=html.escape(p["title"]),
            date_vn=(p["date_vn"] + " · Cập nhật " + p["updated_vn"]) if p.get("updated_vn") else p["date_vn"],
            read=p["read"],
            thumb=p["thumb"], body=body_html_, toc=toc_,
            related=related_html(p),
            sources=sources_html(p.get("sources")),
        )
        write("blog-%s.html" % p["slug"],
              head(brand_title(p["title"]), p["desc"], "blog",
                   canonical="blog-%s.html" % p["slug"],
                   og_image=p["thumb"],
                   og_type="article", published=p["date"],
                   jsonld=jsonld_post(p))
              + body + FOOTER)

    write("dieu-khoan.html",
          head("Điều khoản học phí và bảo lưu | LXAM Academy",
               "Điều khoản học phí LXAM Academy: bảo hành kiến thức trọn đời, chăm sóc sau khoá trọn đời, quy định bảo lưu lộ trình và mốc xoá ưu đãi khi ngừng đóng học phí.",
               "khoahoc",
               canonical="dieu-khoan.html",
               jsonld=jsonld_simple("WebPage", "Điều khoản học phí, bảo lưu và bảo hành",
                                    "Điều khoản áp dụng cho các khoá học và gói kèm của LXAM Academy",
                                    "https://lxamstudio.com/dieu-khoan.html"))
          + DIEUKHOAN_BODY + FOOTER)

    write("hoc-vien.html",
          head("Khu học viên LXAM Academy: bài giảng và file gốc",
               "Khu học viên LXAM Studio: bài giảng đã ghi, file .blend dự án gốc, thư viện asset dùng được cho job thật, khu nộp bài để được sửa và lịch buổi kèm 1 kèm 1.",
               "hocvien",
               extra_css=HOCVIEN_CSS,
               canonical="hoc-vien.html",
               jsonld=jsonld_simple("WebPage", "Khu học viên LXAM Studio",
                                    "Tài nguyên dành cho học viên LXAM Studio",
                                    "https://lxamstudio.com/hoc-vien.html"))
          + HOCVIEN_BODY + FOOTER)

    # sitemap
    P9 = ["cam-nang.html", "doc-thu-cam-nang-blender.html", "giao-trinh-blender-co-ban.html", "doc-thu-giao-trinh-blender-co-ban.html", "hoc-thu.html", "lo-trinh.html", "lo-trinh-3d-automotive.html", "lo-trinh-3d-ai.html"]
    P8 = ["dich-vu.html", "khoa-hoc.html", "du-an-event.html", "du-an-chivas-18.html", "du-an-chivas-18-chai-xviii.html", "du-an-chivas-15-trung-bay.html", "du-an-trien-lam-axe.html",
          "du-an-automotive.html", "du-an-mercedes-g63-tvc.html", "du-an-porsche-911.html",
          "du-an-mclaren-765lt.html", "du-an-aston-martin-dbx.html", "du-an-volvo-s90.html",
          "du-an-san-pham.html", "du-an-vplas.html", "du-an-jhm-masonry-hanger.html",
          "du-an-khoa-cua-thong-minh.html", "du-an-jewelry.html", "du-an-locphuc-10-nam.html",
          "du-an-locphuc-bo-suu-tap.html", "du-an-locphuc-high-jewelry.html", "du-an-hoc-vien.html",
          "du-an-ps-4d-chinh-phuc-vung-kho.html",
          "nghe-nghiep.html", "ve-chung-toi.html", "nha-sang-lap.html", "blog.html", "dieu-khoan.html"]
    urls = [""] + P9 + P8 + ["hoc-vien.html"] + ["blog-%s.html" % p["slug"] for p in POSTS] \
           + ["blog-%s.html" % p["slug"] for p in EXTRA_POSTS]
    # lastmod chi gan cho trang ma ta biet chac ngay doi: cac bai blog.
    lastmod = {}
    for p_ in POSTS + EXTRA_POSTS:
        lastmod["blog-%s.html" % p_["slug"]] = p_.get("updated") or p_["date"]

    rows = []
    for u in urls:
        pri = "1.0" if u == "" else ("0.9" if u in P9 else ("0.8" if u in P8 else "0.7"))
        freq = "weekly" if u in ("", "blog.html") else "monthly"
        lm = lastmod.get(u)
        lm_tag = "<lastmod>%s</lastmod>" % lm if lm else ""
        rows.append('  <url><loc>https://lxamstudio.com/%s</loc>%s'
                    '<changefreq>%s</changefreq><priority>%s</priority></url>' % (u, lm_tag, freq, pri))
    write("sitemap.xml",
          '<?xml version="1.0" encoding="UTF-8"?>\n'
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + "\n".join(rows) + "\n</urlset>\n")


if __name__ == "__main__":
    main()
