#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Them 2 khoi vao trang du an: "Thong so ky thuat" (giai nghia tung con so) va "Can chi tiet" (3 anh cat can).
Chay lai bao nhieu lan cung duoc: khoi nam giua <!--ct--> va <!--/ct-->, chen truoc phan Result.
Anh can cat tu chinh anh gallery cua du an, luu assets/ct-<slug>-<n>.webp
"""
import os, re, html as H
from PIL import Image

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
def esc(t): return H.escape(t, quote=True)

# (anh goc, x, y, canh vuong) , tieu de, mot cau giai thich
D = {
 "vplas": {
  "spec": [("Phân cảnh", "10", "TVC chia thành 10 cảnh nối tiếp nhau."),
           ("Linh kiện dựng riêng", "30+", "Hơn 30 chi tiết bên trong được dựng từng cái, dùng cho cảnh tách lớp."),
           ("Màn chiếu", "10,5 × 3 m", "Màn LED tại sự kiện ra mắt. Chiều ngang gấp 3,5 lần chiều cao nên bố cục phải dàn rộng."),
           ("Kích thước máy", "17,4 × 2,9 cm", "Lấy từ bản vẽ của khách, hình dựng đúng tỉ lệ thật."),
           ("Nguồn dựng", "File CAD", "Kích thước và độ bo cạnh theo bản vẽ kỹ thuật, không ước bằng mắt."),
           ("Công cụ", "Blender · Premiere", "Blender để dựng và render, Premiere để dựng phim.")],
  "det": [(("assets/vplas-tia-plasma-can.webp", 735, 0, 420), "Tia plasma", "Dựng bằng hệ hạt kết hợp vật liệu phát sáng."),
          (("assets/vplas-cong-sac-chi-tiet.webp", 318, 530, 425), "Phím bấm trên thân", "Ba phím dập chìm, cạnh bo bắt sáng cho thấy độ gia công."),
          (("assets/vplas-exploded-view-blender.jpg", 630, 210, 420), "Bo mạch bên trong", "Từng linh kiện là mô hình riêng, không phải ảnh dán.")]},
 "jhm-masonry-hanger": {
  "spec": [("Thời lượng", "46 giây", "Toàn bộ TVC, dưới một phút."),
           ("Phân cảnh", "8", "Tám cảnh, mỗi cảnh nói một ý về sản phẩm."),
           ("Độ phân giải", "1920 × 1080", "Full HD, khung ngang 16:9."),
           ("Vật liệu", "Thép mạ kẽm", "Bề mặt vừa phản chiếu vừa nhám, phải giữ cùng một độ bóng qua mọi cảnh."),
           ("Nguồn dựng", "File CAD", "Lỗ bắt vít, độ dày tôn, gân tăng cứng khớp bản vẽ."),
           ("Công cụ", "Blender · Premiere", "Blender để dựng và render, Premiere để dựng phim.")],
  "det": [(("assets/jhm-chu-thich-thep-ma-kem.webp", 954, 318, 425), "Chú thích vật liệu", "Dòng chữ nằm trong cảnh 3D, đi theo góc máy."),
          (("assets/jhm-khoi-kinh-ky-thuat.webp", 636, 318, 425), "Nếp gập và lỗ bắt vít", "Cạnh gập có bán kính bo thật nên mới bắt được vệt sáng."),
          (("assets/jhm-chu-thich-lo-vua.webp", 742, 106, 425), "Chú thích lỗ vữa", "Đường chấm chỉ thẳng vào từng lỗ trên bản thép.")]},
 "chivas-18": {
  "spec": [("Bản dựng", "13", "13 hình phối cảnh của toàn bộ không gian."),
           ("Mặt bằng", "3", "Hình nhìn từ trên xuống và nhìn chéo isometric, để kiểm tra luồng khách đi."),
           ("Ngày khai mạc", "18.03.2025", "Trung tâm Nghệ thuật Đương đại Vincom."),
           ("Mục đích", "Duyệt trước thi công", "Hình dựng khi phòng còn trống, chưa có gì được lắp."),
           ("Công cụ", "Blender", "Dựng, ánh sáng và render.")],
  "det": [(("assets/chivas18-vcca-toan-canh-khoi-trung-tam.webp", 1365, 105, 420), "Tường nan chữ", "Chữ in trên vách nan dọc, dựng đúng khoảng hở giữa các nan."),
          (("assets/chivas18-vcca-quay-bar.webp", 735, 105, 420), "Tường LED chính", "Nội dung màn hình đặt vào cảnh để xem cỡ chữ ở tầm mắt."),
          (("assets/chivas18-vcca-khoi-trung-tam-tach-nen.webp", 636, 318, 425), "Khối trung tâm", "Các khối lơ lửng tách nền để duyệt riêng hình dáng.")]},
 "trien-lam-axe": {
  "spec": [("Khu mùi hương", "7", "Bảy không gian, mỗi mùi một màu, một chất liệu, một bối cảnh."),
           ("Ảnh ghi nhận", "14", "Ảnh chụp thực tế sau khi thi công xong."),
           ("Khai mạc", "5.10.2024", "Tại NEXT 600."),
           ("Loại hình", "Nhiếp ảnh", "Đây là ảnh chụp thật, không phải hình dựng 3D.")],
  "det": [(("assets/axehibition-khu-golden-mango.webp", 630, 630, 504), "Khu Golden Mango", "Trang truyện tranh khổ lớn, cùng tông vàng của mùi."),
          (("assets/axehibition-khu-fire-santal.webp", 378, 504, 504), "Khu Fire Santal", "Cỏ lau khô và mô tô, ánh đèn vàng ấm."),
          (("assets/axehibition-khu-bar-cuoi-trien-lam.webp", 630, 378, 504), "Quầy bar cuối tuyến", "Đèn hồng tím khép lại đường tham quan.")]},
 "locphuc-bo-suu-tap": {
  "spec": [("Bộ sưu tập", "11", "Mười một bộ trang sức cưới và dạ hội."),
           ("Bộ hình concept", "6", "Hình chạy trên mạng xã hội, ngoài phần ảnh sản phẩm."),
           ("Bộ khung chung", "1", "Mọi bộ dùng chung một khung bố cục, chỉ đổi màu và bối cảnh."),
           ("Công cụ", "Photoshop · Illustrator", "Ghép hình, chỉnh màu và dàn chữ.")],
  "det": [(("assets/locphuc-concept-nguoi-thuong.webp", 942, 0, 630), "Ổ chủ và viền đá", "Viên chủ ở giữa, vòng đá nhỏ bao quanh phải rõ từng viên."),
          (("assets/locphuc-concept-golden-radiance.webp", 756, 378, 756), "Cụm đá màu vàng", "Mỗi viên giữ được mặt cắt và chấu giữ."),
          (("assets/locphuc-bst-rovana.webp", 378, 189, 756), "Dây chuyền và nhẫn đồng bộ", "Cùng hoạ tiết hoa hồng, hai món đặt chung một khung.")]},
 "locphuc-10-nam": {
  "spec": [("Năm thương hiệu", "10", "Triển lãm kỷ niệm mười năm."),
           ("Khu concept", "4", "Store, Wedding, Family và gian hàng chính, mỗi khu một tông màu."),
           ("Địa điểm", "Saigon Centre", "Gian hàng trong trung tâm thương mại."),
           ("Mục đích", "Duyệt trước thi công", "Để thương hiệu duyệt hình và bên thi công đo kích thước."),
           ("Công cụ", "Blender", "Dựng, ánh sáng và render.")],
  "det": [(("assets/locphuc-10-nam-store-concept-can-canh.webp", 954, 530, 425), "Vách nan và đèn hắt", "Khoảng cách nan đo theo tầm mắt người đứng xem."),
          (("assets/locphuc-10-nam-store-concept.webp", 742, 530, 425), "Cửa lam trước tủ kính", "Lớp lam che bớt để tủ trưng bày không lộ hết từ xa."),
          (("assets/locphuc-10-nam-mat-tien-gian-hang.webp", 424, 530, 425), "Quầy và tủ trưng bày", "Hốc đèn trong tủ đặt sao cho không đổ bóng lên món hàng.")]},
 "mercedes-g63-tvc": {
  "spec": [("Shot hoàn chỉnh", "11", "11 cảnh đã render xong đủ ánh sáng, vật liệu và hiệu ứng."),
           ("Tỉ lệ khung", "16:9 và 9:16", "Bản ngang cho YouTube và màn hình, bản dọc cho Reels và TikTok."),
           ("Dựng 3D", "100%", "Xe, người, bối cảnh, khói lửa đều là hình dựng, không có cảnh quay thật."),
           ("Công cụ", "Blender · After Effects", "Blender để dựng và render, After Effects để ghép lớp và hiệu ứng.")],
  "det": [(("assets/mercedes-g63-khung-gam-va-doi-ky-thuat.webp", 424, 106, 425), "Khung gầm trần", "Từng chi tiết treo, trục và giảm xóc là mô hình riêng."),
          (("assets/mercedes-g63-logo-ngoi-sao-tren-nap-capo.webp", 636, 318, 425), "Logo trên nắp ca-pô", "Vành chữ dập nổi phải bắt sáng rõ ở cận cảnh."),
          (("assets/mercedes-g63-cum-den-truoc-can-canh.webp", 636, 212, 425), "Cụm đèn tròn", "Thấu kính và vòng LED dựng nhiều lớp để ánh sáng đi qua đúng.")]},
 "porsche-911": {
  "spec": [("Bản dựng", "9", "Chín hình hoàn chỉnh, từ toàn cảnh tới nội thất."),
           ("Tỉ lệ khung", "Ngang và dọc", "Một bộ cho banner, một bộ cho mạng xã hội."),
           ("Bối cảnh", "Pit lane chiều muộn", "Ánh sáng xiên, mặt đường ướt phản chiếu thân xe."),
           ("Công cụ", "Blender", "Dựng, ánh sáng, render và hậu kỳ.")],
  "det": [(("assets/porsche-911-tren-nen-asphalt-uot.webp", 945, 378, 756), "Nắp ca-pô carbon", "Vân sợi carbon nhìn rõ dưới lớp sơn bóng."),
          (("assets/porsche-911-den-truoc-va-nap-capo-carbon.webp", 756, 756, 756), "Đèn pha", "Kính đèn trong suốt, nhìn thấy cụm LED phía sau."),
          (("assets/porsche-911-duoi-xe-va-canh-gio.webp", 1272, 0, 425), "Cánh gió sau", "Mép cánh mỏng, chân đỡ khớp với thân xe.")]},
 "mclaren-765lt": {
  "spec": [("Bản dựng", "7", "Bảy hình hoàn chỉnh."),
           ("Màu sơn", "3", "Đen, đỏ và trắng dưới cùng một nguồn sáng hoàng hôn."),
           ("Bối cảnh", "Mặt nước phẳng", "Độ nhám mặt nước quyết định phản chiếu nét hay mờ."),
           ("Công cụ", "Blender", "Dựng, ánh sáng và render.")],
  "det": [(("assets/mclaren-765lt-ba-xe-tren-mat-nuoc.webp", 1060, 318, 425), "Phản chiếu trên mặt nước", "Đủ nét để đọc hình xe, đủ mờ để không thành gương."),
          (("assets/mclaren-765lt-duoi-xe-va-canh-gio.webp", 1060, 106, 425), "Ống xả và lưới sau", "Bốn ống xả và lưới tổ ong, từng ô dựng thật."),
          (("assets/mclaren-765lt-cum-den-truoc.webp", 954, 106, 425), "Cụm đèn trước", "Các lá phản quang bên trong đèn bắt sáng riêng từng lá.")]},
 "aston-martin-dbx": {
  "spec": [("Key visual", "4", "Bốn hình chính cho chiến dịch."),
           ("Phiên bản", "2", "Bản đã gắn chữ và bản sạch chưa gắn chữ, để đội thiết kế tự dàn layout."),
           ("Tông màu", "Xanh ngọc", "Xe và bối cảnh cùng màu, tách nhau bằng độ sáng và đường viền."),
           ("Công cụ", "Blender", "Dựng, ánh sáng và render.")],
  "det": [(("assets/aston-dbx-den-truoc-va-mam-xe.webp", 636, 424, 425), "Cụm đèn trước", "Viền LED và lưới bên trong dựng thành hình khối thật."),
          (("assets/aston-dbx-goc-ben-dai-sang.webp", 636, 424, 425), "Thân bên và mâm", "Dải sáng chạy dọc thân cho thấy đường cong liền mạch."),
          (("assets/aston-dbx-goc-cao-key-visual.webp", 530, 106, 425), "Kính và nội thất", "Nhìn xuyên kính thấy được ghế và taplo bên trong.")]},
 "volvo-s90": {
  "spec": [("Bản dựng", "10", "Mười hình hoàn chỉnh."),
           ("Nhóm sử dụng", "3", "Key visual mang thông điệp, cận cảnh cho mạng xã hội, cảnh phố làm nền cho chữ."),
           ("Màu sơn", "Trắng", "Màu dễ cháy sáng nhất, đèn phải giữ được chi tiết trên nắp ca-pô."),
           ("Công cụ", "Blender", "Dựng, ánh sáng, render và hậu kỳ.")],
  "det": [(("assets/volvo-s90-duoi-cau-vuot.webp", 424, 212, 425), "Đèn hình chữ T", "Dải đèn nhận diện của Volvo, đúng độ dày và độ sáng."),
          (("assets/volvo-s90-key-visual-elegance-evolved.webp", 210, 0, 420), "Thành phố phía sau", "Toà nhà dựng vừa đủ để có chiều sâu, không dựng thừa."),
          (("assets/volvo-s90-goc-ben-hoang-hon.webp", 954, 424, 425), "Lưới tản nhiệt và logo", "Thanh chéo và nan lưới bắt sáng chiều tối.")]},
 "khoa-cua-thong-minh": {
  "spec": [("Bản dựng", "6", "Sáu hình hoàn chỉnh của bộ khoá."),
           ("Ảnh tách rời", "1", "Toàn bộ linh kiện bên trong bung ra theo đúng thứ tự lắp."),
           ("Bề mặt", "Đen nhám", "Gần như không phản chiếu, phải dùng đèn viền hai bên để giữ hình."),
           ("Công cụ", "Blender", "Dựng, ánh sáng và render.")],
  "det": [(("assets/khoa-cua-thong-minh-khung-tieu-de.webp", 318, 106, 425), "Bản vẽ khoét cửa", "Kích thước lỗ khoét ghi bằng milimet để thợ lắp đặt dùng."),
          (("assets/khoa-cua-thong-minh-tach-roi-linh-kien.webp", 742, 212, 425), "Bàn phím cảm ứng", "Số chỉ sáng khi có đèn nền, không loè ra bề mặt nhám."),
          (("assets/khoa-cua-thong-minh-ban-phim-cam-ung.webp", 378, 189, 756), "Mắt camera", "Cụm camera và cảm biến ở đầu khoá.")]},
 "chivas-18-chai-xviii": {
  "spec": [("Khung hình", "7", "Bảy hình hoàn chỉnh."),
           ("Định dạng", "9:16", "Khung dọc cho story và reels."),
           ("Chất liệu", "4 lớp", "Thuỷ tinh, rượu bên trong, nhãn giấy dập nổi và nắp kim loại khắc."),
           ("Công cụ", "Blender", "Dựng, vật liệu, ánh sáng và render.")],
  "det": [(("assets/chivas18-chai-nap-vang-key-visual.webp", 212, 742, 425), "Nắp kim loại khắc tia", "Hoa văn tia khắc chìm, logo nổi ở giữa."),
          (("assets/chivas18-chai-key-visual-xviii.webp", 318, 954, 425), "Nhãn xanh dập nổi", "Chữ và viền vàng đọc rõ ở cận cảnh."),
          (("assets/chivas18-chai-tren-be-kinh.webp", 318, 742, 425), "Rượu sau thành chai", "Chỗ chai dày màu hổ phách đậm hơn chỗ chai mỏng.")]},
 "chivas-15-trung-bay": {
  "spec": [("Bản dựng", "13", "Mười ba hình, nhiều góc cho từng món."),
           ("Hạng mục", "8", "Tám món vật phẩm như kệ tôn chai, khay phục vụ, tent card, bảng đèn, photobooth."),
           ("Tông màu", "Vàng đen", "Vòng đèn quanh mỗi món vừa là thiết kế vừa là nguồn sáng."),
           ("Mục đích", "Duyệt trước sản xuất", "Đủ đúng tỉ lệ để xưởng nhìn hiểu kích thước và cách lắp."),
           ("Công cụ", "Blender", "Dựng, vật liệu, ánh sáng và render.")],
  "det": [(("assets/chivas15-tent-card-mo-mat-truoc.webp", 636, 212, 425), "Tent card", "Chai đặt giữa nền chữ dập vàng."),
          (("assets/chivas15-photobooth.webp", 636, 212, 425), "Ghế photobooth", "Đệm da trần trám và khung kim loại vàng."),
          (("assets/chivas15-glorifier-phuong-an-2.webp", 530, 424, 425), "Kệ tôn chai", "Vòng đèn sau chai làm nguồn sáng cho nhãn.")]},
}

CSS = """<style id="ct-css">
  .ct{padding:clamp(40px,6vw,70px) 0;border-top:1px solid var(--line-soft);}
  .ct h2{font-size:clamp(20px,2.2vw,26px);margin:0 0 24px;}
  .ct-sp{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:0 28px;}
  .ct-r{padding:18px 0;border-top:1px solid var(--line-soft);}
  .ct-k{display:block;font-size:11px;letter-spacing:1.6px;text-transform:uppercase;color:var(--dim);}
  .ct-v{display:block;margin-top:6px;font-family:'Google Sans','Be Vietnam Pro',system-ui,sans-serif;font-weight:700;font-size:clamp(18px,2vw,22px);color:#fff;}
  .ct-e{display:block;margin-top:6px;font-size:14px;line-height:1.65;color:#a79d93;}
  .ct-dt{display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(12px,2vw,22px);margin-top:clamp(30px,4vw,44px);}
  .ct-dt figure{margin:0;}
  .ct-dt img{width:100%;aspect-ratio:1/1;object-fit:cover;display:block;border-radius:12px;background:#0a0a0a;}
  .ct-dt figcaption{margin-top:10px;font-size:13.5px;line-height:1.6;color:#a79d93;}
  .ct-dt figcaption strong{display:block;color:#fff;font-weight:600;margin-bottom:2px;}
  @media (max-width:700px){ .ct-dt{grid-template-columns:1fr 1fr;} .ct-dt figure:last-child{grid-column:1/-1;} }
</style>"""

def crop(slug, n, src, x, y, s):
    out = "assets/ct-%s-%d.webp" % (slug, n)
    im = Image.open(os.path.join(ROOT, src)).convert("RGB").crop((x, y, x + s, y + s))
    if s > 720: im = im.resize((720, 720), Image.LANCZOS)
    im.save(os.path.join(ROOT, out), "WEBP", quality=90, method=6)
    return out, im.size[0]

def block(slug, d):
    sp = "".join('<div class="ct-r"><span class="ct-k">%s</span><span class="ct-v">%s</span><span class="ct-e">%s</span></div>'
                 % (esc(k), esc(v), esc(e)) for k, v, e in d["spec"])
    figs = []
    for n, ((src, x, y, s), t, e) in enumerate(d["det"], 1):
        out, w = crop(slug, n, src, x, y, s)
        figs.append('<figure><img src="%s" alt="%s" width="%d" height="%d" loading="lazy" decoding="async">'
                    '<figcaption><strong>%s</strong>%s</figcaption></figure>' % (out, esc("Cận chi tiết: " + t), w, w, esc(t), esc(e)))
    return ('<!--ct--><div class="ct"><h2>Thông số kỹ thuật</h2><div class="ct-sp">%s</div>'
            '<div class="ct-dt">%s</div></div><!--/ct-->' % (sp, "".join(figs)))

if __name__ == "__main__":
    for slug, d in D.items():
        f = os.path.join(ROOT, "du-an-%s.html" % slug); s = open(f, encoding="utf-8").read()
        s = re.sub(r"<!--ct-->.*?<!--/ct-->", "", s, flags=re.S)
        s = re.sub(r'<style id="ct-css">.*?</style>', "", s, flags=re.S)
        assert s.count('<div class="sq-res">') == 1, slug
        s = s.replace('<div class="sq-res">', block(slug, d) + '<div class="sq-res">', 1)
        s = s.replace("</head>", CSS + "\n</head>", 1)
        open(f, "w", encoding="utf-8").write(s); print("ok", slug)
