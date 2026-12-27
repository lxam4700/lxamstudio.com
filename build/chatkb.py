# Sinh assets/lx-chat-kb.txt: kiến thức cho chatbot, lấy thẳng từ nội dung các trang web.
import re, os
from bs4 import BeautifulSoup
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES = [
 ('index','Trang chủ'),('khoa-hoc','Khoá học và thẻ hội viên'),('lo-trinh','Lộ trình'),
 ('lo-trinh-3d-automotive','Hệ 3D Automotive'),('lo-trinh-3d-ai','Hệ 3D × A.I'),
 ('dich-vu','Dịch vụ studio'),('ve-chung-toi','Về chúng tôi'),('nha-sang-lap','Nhà sáng lập'),('hoc-thu','Học thử'),
 ('vao-hoc','Vào học'),('hoc-vien','Khu học viên'),('cam-nang','Cẩm nang miễn phí'),
 ('dieu-khoan','Điều khoản'),('nghe-nghiep','Cơ hội nghề nghiệp'),
 ('du-an-event','Dự án Event'),('du-an-automotive','Dự án Automotive'),
 ('du-an-san-pham','Dự án Sản phẩm'),('du-an-jewelry','Dự án Jewelry'),('du-an-hoc-vien','Bài học viên'),
]
def text_of(path):
    s = BeautifulSoup(open(path, encoding='utf-8'), 'html.parser')
    for t in s(['script','style','nav','noscript','svg','header','form']): t.decompose()
    for t in s.select('.lxnav,footer'): t.decompose()
    t = re.sub(r'\s+', ' ', s.get_text(' ')).strip()
    t = re.sub(r'Bỏ qua tới nội dung.*?Giữ chỗ →', '', t, count=1)
    return t
out = []
for slug, name in PAGES:
    p = os.path.join(ROOT, slug + '.html')
    if os.path.exists(p):
        out.append(f'### {name} (https://lxamstudio.com/{"" if slug=="index" else slug+".html"})\n{text_of(p)}')
blog = []
for f in sorted(os.listdir(ROOT)):
    if f.startswith('blog-') and f.endswith('.html'):
        s = BeautifulSoup(open(os.path.join(ROOT, f), encoding='utf-8'), 'html.parser')
        t = s.title.get_text().split('|')[0].strip() if s.title else f
        blog.append(f'- {t}: https://lxamstudio.com/{f}')
out.append('### Bài blog\n' + '\n'.join(blog))
dur = []
for f in sorted(os.listdir(ROOT)):
    if f.startswith('du-an-') and f.endswith('.html') and f[:-5] not in [p for p,_ in PAGES]:
        s = BeautifulSoup(open(os.path.join(ROOT, f), encoding='utf-8'), 'html.parser')
        t = s.title.get_text().split('|')[0].strip() if s.title else f
        dur.append(f'- {t}: https://lxamstudio.com/{f}')
out.append('### Trang dự án chi tiết\n' + '\n'.join(dur))
open(os.path.join(ROOT, 'assets', 'lx-chat-kb.txt'), 'w', encoding='utf-8').write('\n\n'.join(out) + '\n')
print(sum(len(x) for x in out))
