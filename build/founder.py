# Sinh nha-sang-lap.html: trang nhà sáng lập, bố cục theo CV 2027.
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(ROOT, 've-chung-toi.html'), encoding='utf-8').read()
nav = src[src.index('<nav class="lxnav">'):src.index('<main>')].replace(' class="is-active"', '')
foot = src[src.index('<footer class="lxfooter">'):]

TITLE = 'Lê Xuân Anh Minh, nhà sáng lập LXAM Studio'
DESC = 'Lê Xuân Anh Minh (LXAM): 3D Visual Artist và Art Director, nhà sáng lập LXAM Studio. Kinh nghiệm, kỹ năng và dự án tiêu biểu cho thương hiệu lớn.'

EXP = [
  ('Multimedia Director', '4/2025 đến nay', 'Lộc Phúc Fine Jewelry / KHP',
   'Định hướng hình ảnh và điều phối sản xuất nội dung cho khối Marketing. Từ 2026 phụ trách thêm bộ phận Production, giám sát key visual chiến dịch, POSM, nội dung social và ấn phẩm in cho kênh phân phối PNJ và thị trường xuất&nbsp;khẩu.'),
  ('Founder', '2019 đến nay', 'LXAM Studio',
   'Thực hiện TVC 3D, CGI sản phẩm và animation kỹ thuật cho thương hiệu. Xây dựng chương trình đào tạo Blender kèm cặp từ Basic đến Master&nbsp;Class.'),
  ('3D Artist', '3/2024 đến 3/2025', 'SQUARE Communication',
   'Phát triển phối cảnh 3D cho sự kiện và activation của Pernod Ricard (Chivas) và Unilever (P/S Krypton Launching Stunt, triển lãm&nbsp;Axe).'),
  ('2D/3D Designer', '5/2022 đến 1/2024', 'IVAN / VICKINI',
   'Thiết kế 2D, dựng hình và render sản phẩm cho các dòng hàng của thương&nbsp;hiệu.'),
]
SK_MGMT = ['Định hướng sáng tạo', 'Quản trị đội ngũ', 'Giải quyết mâu thuẫn phòng Creative', 'Điều phối sản xuất nội dung đa kênh']
SK_PRO = ['Key visual chiến dịch', 'Car modeling, hard-surface', 'TVC 3D, animation sản phẩm', 'Phối cảnh event, activation', 'Blender, Rhino, Adobe Suite']
PROJ = [
  ('card-mercedes-g63.webp', 'Mercedes-AMG G63', 'TVC 3D, CGI cá nhân', 'du-an-mercedes-g63-tvc.html', 'center'),
  ('card-mclaren.webp', 'McLaren 765LT', 'Key visual, CGI cá nhân', 'du-an-mclaren-765lt.html', 'center'),
  ('founder-lpj.webp', 'Lộc Phúc 10 năm', 'Triển lãm trang sức', 'du-an-locphuc-10-nam.html', 'center'),
  ('card-chivas18.webp', 'Chivas XVIII', 'Event, Pernod Ricard', 'du-an-chivas-18.html', 'center'),
  ('axehibition-toan-canh-khoi-dau-nguoi.webp', 'Axehibition', 'Triển lãm, Unilever', 'du-an-trien-lam-axe.html', 'center 45%'),
  ('z113-dan-phong-phan-luc-render-blender.jpg', 'Z113', 'Dàn phóng phản lực', 'du-an-san-pham.html', 'center'),
]
CLIENTS = ['Pernod Ricard', 'Chivas Regal', 'Unilever', 'Axe', 'P/S', 'Lộc Phúc Jewelry', 'KHP']

def imgsize(f):
    """Doc kich thuoc that cua anh de ghi dung width va height."""
    try:
        from PIL import Image
        with Image.open(os.path.join(ROOT, 'assets', f)) as im:
            return im.size
    except Exception:
        return (1600, 900)


def li(t): return f'<li>{t}</li>'
exp_html = ''.join(f'''
      <article class="fd-job">
        <div class="fd-job-h"><h3>{t}</h3><span>{d}</span></div>
        <div class="fd-co">{c}</div>
        <p>{p}</p>
      </article>''' for t, d, c, p in EXP)
proj_html = ''.join(f'''
      <a class="fd-pj" href="{u}">
        <span class="fd-pj-img"><img src="assets/{f}" alt="{n}, dự án 3D của Lê Xuân Anh Minh" loading="lazy" decoding="async" width="{w}" height="{h}" style="object-position:{pos}"></span>
        <span class="fd-pj-n">{n}</span><span class="fd-pj-t">{t}</span>
      </a>''' for (f, n, t, u, pos), (w, h) in ((p, imgsize(p[0])) for p in PROJ))

CSS = '''
<style>
@font-face{font-family:'Bason';src:url(assets/bason.woff2) format('woff2');font-display:swap}
.fd{background:#000;color:#d9d1c9}
.fd-wrap{max-width:var(--wrap);margin:0 auto;padding:0 var(--pad)}
.fd-cover{position:relative;padding-top:76px;background:#000}
.fd-cover img{display:block;width:100%;height:auto;aspect-ratio:2480/1292;object-fit:cover}
.fd-cover:after{content:"";position:absolute;left:0;right:0;bottom:0;height:22%;background:linear-gradient(180deg,rgba(0,0,0,0),#000);pointer-events:none}
.fd-en{font-family:'Bason',sans-serif;font-weight:400;letter-spacing:.1em;color:#fff;text-transform:uppercase}
.fd-sec{padding:clamp(56px,8vw,110px) 0 0}
.fd-label{font-size:clamp(14px,1.2vw,17px);margin:0 0 clamp(18px,2.4vw,30px)}
.fd-lead{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.35fr);gap:clamp(28px,6vw,96px);align-items:start}
.fd-name{font-size:clamp(30px,4.4vw,64px);line-height:1.05;margin:0}
.fd-role{margin-top:14px;font-size:clamp(11px,.95vw,13px);color:#9a8f84}
.fd-profile{margin:0;font-size:clamp(17px,1.55vw,21px);line-height:1.65;color:#efe7df;text-wrap:pretty}
.fd-grid{display:grid;grid-template-columns:minmax(0,1.6fr) minmax(0,1fr);gap:clamp(32px,6vw,96px)}
.fd-job{padding:22px 0;border-top:1px solid rgba(255,255,255,.08)}
.fd-job:first-of-type{border-top:0;padding-top:0}
.fd-job-h{display:flex;justify-content:space-between;align-items:baseline;gap:16px}
.fd-job-h h3{margin:0;font-family:'Bason',sans-serif;font-weight:400;font-size:clamp(14px,1.15vw,16px);letter-spacing:.08em;text-transform:uppercase;color:#fff}
.fd-job-h span{font-size:13px;color:#8b8178;white-space:nowrap}
.fd-co{margin:4px 0 8px;font-size:14.5px;color:#bdb3a9}
.fd-job p{margin:0;font-size:15.5px;line-height:1.65;color:#d9d1c9;max-width:62ch;text-wrap:pretty}
.fd-side{display:flex;flex-direction:column;gap:clamp(34px,4vw,48px)}
.fd-side .fd-label{margin-bottom:16px}
.fd-ct{display:flex;flex-direction:column;gap:11px;font-size:15px}
.fd-ct a,.fd-ct span{display:flex;align-items:center;gap:12px;color:#d9d1c9;text-decoration:none}
.fd-ct a:hover{color:#fff}
.fd-ct svg{width:15px;height:15px;flex:none;color:#8b8178}
.fd-edu{display:flex;flex-direction:column;gap:14px}
.fd-edu b{display:flex;justify-content:space-between;gap:12px;font-weight:500;color:#fff;font-size:15px}
.fd-edu b span{font-weight:400;font-size:13px;color:#8b8178}
.fd-edu div{color:#bdb3a9;font-size:14.5px;margin-top:2px}
.fd-sk h4{margin:0 0 8px;font-size:12px;font-weight:500;letter-spacing:.12em;text-transform:uppercase;color:#8b8178}
.fd-sk ul{list-style:none;margin:0 0 20px;padding:0;display:flex;flex-direction:column;gap:7px}
.fd-sk li{position:relative;padding-left:16px;font-size:15px;color:#d9d1c9}
.fd-sk li:before{content:"";position:absolute;left:0;top:.62em;width:5px;height:5px;background:#ff7a1a}
.fd-pjs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(14px,1.6vw,22px)}
.fd-pj{display:block;text-decoration:none;color:inherit}
.fd-pj-img{display:block;aspect-ratio:16/10;overflow:hidden;border-radius:10px;background:#111;border:1px solid rgba(255,255,255,.06)}
.fd-pj-img img{width:100%;height:100%;object-fit:cover;transition:transform .6s cubic-bezier(.2,.8,.2,1),filter .4s}
.fd-pj:hover .fd-pj-img img{transform:scale(1.04)}
.fd-pj-n{display:block;margin-top:12px;font-size:15.5px;font-weight:500;color:#fff}
.fd-pj-t{display:block;margin-top:2px;font-size:13.5px;color:#8b8178}
.fd-clients{display:flex;flex-wrap:wrap;gap:14px clamp(24px,4vw,56px);padding:26px 0;border-top:1px solid rgba(255,255,255,.08);border-bottom:1px solid rgba(255,255,255,.08)}
.fd-clients span{font-size:clamp(12px,1vw,14px);color:#8b8178}
.fd-end{padding-top:clamp(56px,8vw,110px);padding-bottom:clamp(70px,9vw,130px);display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:24px}
.fd-end p{margin:0;text-wrap:balance;font-size:clamp(20px,2vw,28px);color:#fff;max-width:30ch;line-height:1.35}
.fd-btns{display:flex;flex-wrap:wrap;gap:12px}
@media (max-width:900px){.fd-lead,.fd-grid{grid-template-columns:1fr}.fd-pjs{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:520px){.fd-cover{padding-top:64px}.fd-pjs{grid-template-columns:1fr 1fr;gap:12px}.fd-pj-n{font-size:14px}.fd-job-h{flex-direction:column;gap:2px}}
</style>'''

ICON = {
 'phone': '<svg viewBox="0 0 256 256" fill="currentColor" aria-hidden="true"><path d="M221.59,160.3l-47.24-21.17a14,14,0,0,0-13.28,1.22,4.81,4.81,0,0,0-.56.42l-24.69,21a1.88,1.88,0,0,1-1.68.06c-15.87-7.66-32.31-24-40-39.65a1.91,1.91,0,0,1,0-1.68l21.07-25a6.13,6.13,0,0,0,.42-.58,14,14,0,0,0,1.12-13.27L95.73,34.49a14,14,0,0,0-14.56-8.38A54.24,54.24,0,0,0,34,80c0,78.3,63.7,142,142,142a54.25,54.25,0,0,0,53.89-47.17A14,14,0,0,0,221.59,160.3ZM176,210C104.32,210,46,151.68,46,80A42.23,42.23,0,0,1,82.67,38h.23a2,2,0,0,1,1.84,1.31l21.1,47.11a2,2,0,0,1,0,1.67L84.73,113.15a4.73,4.73,0,0,0-.43.57,14,14,0,0,0-.91,13.73c8.87,18.16,27.17,36.32,45.53,45.19a14,14,0,0,0,13.77-1c.19-.13.38-.27.56-.42l24.68-21a1.92,1.92,0,0,1,1.6-.1l47.25,21.17a2,2,0,0,1,1.21,2A42.24,42.24,0,0,1,176,210Z"/></svg>',
 'mail': '<svg viewBox="0 0 256 256" fill="currentColor" aria-hidden="true"><path d="M224,50H32a6,6,0,0,0-6,6V192a14,14,0,0,0,14,14H216a14,14,0,0,0,14-14V56A6,6,0,0,0,224,50ZM208.58,62,128,135.86,47.42,62ZM216,194H40a2,2,0,0,1-2-2V69.64l86,78.78a6,6,0,0,0,8.1,0L218,69.64V192A2,2,0,0,1,216,194Z"/></svg>',
 'web': '<svg viewBox="0 0 256 256" fill="currentColor" aria-hidden="true"><path d="M128,26A102,102,0,1,0,230,128,102.12,102.12,0,0,0,128,26Zm89.8,96H173.89c-1.54-40.77-18.48-68.23-30.43-82.67A90.19,90.19,0,0,1,217.8,122ZM128,215.83a110,110,0,0,1-15.19-19.45A128.37,128.37,0,0,1,94.13,134h67.74a128.37,128.37,0,0,1-18.68,62.38A110,110,0,0,1,128,215.83ZM94.13,122a128.37,128.37,0,0,1,18.68-62.38A110,110,0,0,1,128,40.17a110,110,0,0,1,15.19,19.45A128.37,128.37,0,0,1,161.87,122Zm18.41-82.67c-12,14.44-28.89,41.9-30.43,82.67H38.2A90.19,90.19,0,0,1,112.54,39.33ZM38.2,134H82.11c1.54,40.77,18.48,68.23,30.43,82.67A90.19,90.19,0,0,1,38.2,134Zm105.26,82.67c11.95-14.44,28.89-41.9,30.43-82.67H217.8A90.19,90.19,0,0,1,143.46,216.67Z"/></svg>',
 'art': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M0 17.723l2.027 3.505h.001a2.424 2.424 0 0 0 2.164 1.333h13.457l-2.792-4.838H0zm24 .025c0-.484-.143-.935-.388-1.314L15.728 2.728a2.424 2.424 0 0 0-2.142-1.289H9.419L21.598 22.54l1.92-3.325c.378-.637.482-.919.482-1.467zm-11.129-3.462L7.428 4.858l-5.444 9.428h10.887z"/></svg>',
 'pin': '<svg viewBox="0 0 256 256" fill="currentColor" aria-hidden="true"><path d="M128,66a38,38,0,1,0,38,38A38,38,0,0,0,128,66Zm0,64a26,26,0,1,1,26-26A26,26,0,0,1,128,130Zm0-112a86.1,86.1,0,0,0-86,86c0,30.91,14.34,63.74,41.47,94.94a252.32,252.32,0,0,0,41.09,38,6,6,0,0,0,6.88,0,252.32,252.32,0,0,0,41.09-38c27.13-31.2,41.47-64,41.47-94.94A86.1,86.1,0,0,0,128,18Zm0,206.51C113,212.93,54,163.62,54,104a74,74,0,0,1,148,0C202,163.62,143,212.93,128,224.51Z"/></svg>',
}

html = f'''<!DOCTYPE html>
<html lang="vi"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{TITLE}</title>
<meta name="description" content="{DESC}">
<meta name="theme-color" content="#000000">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<meta property="og:type" content="profile">
<meta property="og:site_name" content="LXAM Studio">
<meta property="og:locale" content="vi_VN">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="{DESC}">
<meta property="og:image" content="https://lxamstudio.com/assets/founder-poster.webp">
<meta property="og:url" content="https://lxamstudio.com/nha-sang-lap.html">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="https://lxamstudio.com/nha-sang-lap.html">
<link rel="preload" as="image" href="assets/founder-poster.webp" imagesrcset="assets/founder-poster-1200.webp 1240w, assets/founder-poster.webp 2480w" imagesizes="100vw">
<link rel="stylesheet" href="assets/lx.css?v=h1">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"ProfilePage","url":"https://lxamstudio.com/nha-sang-lap.html","mainEntity":{{"@type":"Person","@id":"https://lxamstudio.com/ve-chung-toi.html#founder","name":"Lê Xuân Anh Minh","alternateName":"LXAM","jobTitle":["3D Visual Artist","Art Director","Founder LXAM Studio"],"image":"https://lxamstudio.com/assets/founder-poster.webp","alumniOf":{{"@type":"CollegeOrUniversity","name":"Trường Đại học Kiến trúc TP.HCM"}},"worksFor":{{"@type":"Organization","name":"LXAM Studio","url":"https://lxamstudio.com/"}},"knowsAbout":["Blender","CGI","TVC 3D","Key visual","Car modeling","Art direction"],"sameAs":["https://www.artstation.com/lxam","https://www.facebook.com/anhminh.lexuan/"],"email":"anhminhlexuan@gmail.com","telephone":"+84942890363"}}}}</script>
{CSS}
</head>
<body>
{nav}
<main class="fd">
  <section class="fd-cover">
    <img src="assets/founder-poster.webp" srcset="assets/founder-poster-1200.webp 1240w, assets/founder-poster.webp 2480w" sizes="100vw" width="2480" height="1292" alt="Lê Xuân Anh Minh, 3D Visual Artist và Art Director, nhà sáng lập LXAM Studio" fetchpriority="high">
  </section>

  <section class="fd-sec">
    <div class="fd-wrap fd-lead">
      <div>
        <h1 class="fd-name fd-en">Le Xuan<br>Anh Minh</h1>
        <div class="fd-role fd-en">3D Visual Artist &amp; Art Director</div>
      </div>
      <div>
        <div class="fd-label fd-en">Profile</div>
        <p class="fd-profile">Nghệ thuật thị giác không đến từ những điều cao siêu, mà bắt nguồn từ sự thấu hiểu những yếu tố căn bản nhất. Tư duy Industrial Design là nền tảng của việc kiến tạo hình khối, tỷ lệ, công năng và trải nghiệm. Thông qua ngôn ngữ 3D, những nguyên lý ấy được chuyển hóa thành hình ảnh, nơi ánh sáng, chất liệu và thẩm mỹ hòa quyện để tạo nên giá trị vượt khỏi thị giác, chạm đến cảm xúc con&nbsp;người.</p>
      </div>
    </div>
  </section>

  <section class="fd-sec">
    <div class="fd-wrap fd-grid">
      <div>
        <h2 class="fd-label fd-en">Experience</h2>{exp_html}
      </div>
      <aside class="fd-side">
        <div>
          <h2 class="fd-label fd-en">Contact</h2>
          <div class="fd-ct">
            <a href="tel:+84942890363">{ICON["phone"]}+84 942 890 363</a>
            <a href="mailto:anhminhlexuan@gmail.com">{ICON["mail"]}anhminhlexuan@gmail.com</a>
            <a href="https://lxamstudio.com/">{ICON["web"]}lxamstudio.com</a>
            <a href="https://www.artstation.com/lxam" target="_blank" rel="noopener">{ICON["art"]}artstation.com/lxam</a>
            <span>{ICON["pin"]}TP. Hồ Chí Minh, Việt Nam</span>
          </div>
        </div>
        <div>
          <h2 class="fd-label fd-en">Education</h2>
          <div class="fd-edu">
            <div><b>ĐH Kiến trúc TP.HCM <span>2018 đến 2023</span></b><div>Cử nhân Thiết kế công nghiệp</div></div>
            <div><b>TOEIC 625</b><div>Chứng chỉ tiếng Anh</div></div>
          </div>
        </div>
        <div class="fd-sk">
          <h2 class="fd-label fd-en">Skills</h2>
          <h4>Quản trị</h4><ul>{''.join(li(x) for x in SK_MGMT)}</ul>
          <h4>Chuyên môn</h4><ul>{''.join(li(x) for x in SK_PRO)}</ul>
        </div>
      </aside>
    </div>
  </section>

  <section class="fd-sec">
    <div class="fd-wrap">
      <h2 class="fd-label fd-en">Selected Projects</h2>
      <div class="fd-pjs">{proj_html}
      </div>
    </div>
  </section>

  <section class="fd-sec">
    <div class="fd-wrap">
      <h2 class="fd-label fd-en">Clients</h2>
      <div class="fd-clients fd-en">{''.join(f'<span>{c}</span>' for c in ['Pernod Ricard','Chivas Regal','Unilever','Axe','P/S','Loc Phuc Jewelry','KHP'])}</div>
    </div>
  </section>

  <section>
    <div class="fd-wrap fd-end">
      <p>Có một dự án cần hình ảnh chạm tới cảm xúc? Hãy bắt đầu từ một cuộc&nbsp;trò&nbsp;chuyện.</p>
      <div class="fd-btns"><a class="lxcta" href="mailto:anhminhlexuan@gmail.com">Gửi email</a><a class="lxcta-ghost" href="assets/cv-le-xuan-anh-minh.pdf" target="_blank" rel="noopener">Tải CV (PDF)</a></div>
    </div>
  </section>
</main>
{foot}'''
open(os.path.join(ROOT, 'nha-sang-lap.html'), 'w', encoding='utf-8').write(html)
print(len(html))
