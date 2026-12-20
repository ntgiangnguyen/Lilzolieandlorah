# Style dựng video — Vlog gia đình

> Video ~30 giây cho **bố mẹ có con nhỏ**. Màu **nhẹ nhàng, trong sáng**: sáng, thoáng, hơi ấm, tông pastel. Chủ kênh góp ý gì thì ghi tiếp vào đây.

## Khung hình & nhịp
- 1080×1920, 30fps, dài đúng bằng voice (mục tiêu 25–35s).
- **Hook 0–3s**: mở bằng khoảnh khắc đẹp/đáng yêu nhất. Được lấy cảnh này từ giữa video (ngoại lệ duy nhất của quy tắc thứ tự quay). Chữ hook hiện ngay từ khung đầu, giữ yên tới ~3s.
- Sau hook: cảnh **theo thứ tự quay** (`creation_time` bằng ffprobe), không quay lại cảnh cũ (trừ cảnh hook).
- Nhịp vlog: mỗi cảnh **2–4 giây**, cắt ở ranh giới câu/cụm từ (từ `transcript.json`). Không giữ cảnh nào quá 5s.
- Không zoom gắt; chuyển cảnh cắt thẳng, nhẹ nhàng (không hiệu ứng xoay/lắc).

## Style kết hợp theo bối cảnh (chủ kênh chọn 01/12/2026)
Một video dùng cả 5 style. **Mỗi cảnh chọn style theo bối cảnh** của cảnh đó. Nền màu chung là pastel trong sáng (mục Màu). Mẫu hình: ảnh `5-style` đã gửi chủ kênh. Class/hàm trong `pipeline/gfx/lib.py`.

| Bối cảnh của cảnh | Style | Đồ hoạ (lib.py) | Nhịp & âm thanh |
|---|---|---|---|
| **Hook 0–3s** là địa điểm / chuyến đi | S5 POV | `pov("POV: ...")` ở y≈200 | cảnh đẹp nhất (có thể quay chậm), không bị che mặt |
| **Hook 0–3s** là khoảnh khắc của bé | S4 Góc nhìn bé | `.pop` chữ to + `.bubble` | cảnh cận biểu cảm bé, pop sound |
| Tới nơi, giới thiệu địa điểm, mẹo cho bố mẹ | S3 Cẩm nang | `.guide`, `glist([...])`, `.loc` | 2–3s/cảnh, ít chữ, đọc kịp |
| Lướt qua nhiều khu / nhiều hoạt động | S5 Cắt nhanh | `.count` "1/12" | 0,5–1s/cảnh theo nhịp nhạc, soft-slide |
| Bé tự làm, biểu cảm, câu nói đáng yêu | S4 Góc nhìn bé | `.pop.sm`, `.bubble` (`.r` đuôi phải), `.outline` | 2–3s, pop khi bong bóng hiện |
| Khoảnh khắc đẹp: trượt, bọt, nước, chị em ôm nhau | S2 Điện ảnh | `.cine`, `.cinem`, `.vignette` (class `fade`) | **quay chậm 0,25–0,5×** (source 120fps), màu ấm hơn, ít chữ |
| Lời mẹ (you & I), cảm xúc, kết video | S1 Nhật ký pastel | `.script`, `.title`, `paper()`, `heart()` | end card "a little day out with my girls" + câu hỏi kéo bình luận, chime |

Quy tắc chung:
- Không đặt 2 style cạnh nhau trong cùng 1 khung hình. Chuyển style theo cảnh, không chuyển giữa cảnh.
- Tối đa 1 đoạn cắt nhanh (S5) và 1–2 đoạn quay chậm (S2) mỗi video 30s.
- **Không ghi ngày tháng** trên video (chủ kênh dặn).
- Chữ trên video bằng tiếng Anh, xưng "you & I". Không ghi tên bé trên video.
- **Đoạn kết chậm lại** (chủ kênh dặn): cảnh cuối quay chậm 0,5×, dài ~4–5s; chữ end card hiện lần lượt cách nhau ~0,5s; 0,9s cuối mờ dần sang kem `#fffaf3`, âm thanh nhỏ dần ~1,4s. Video có thể dài tới ~32s.
- `edl.txt` có thêm cột 7 `speed` (vd `0.25` = chậm 4 lần; độ dài ra = dur / speed).

## Màu
**Không làm đẹp mặt / chỉnh dáng tự động.** Không làm mịn da trẻ.
Toàn khung chỉnh nhẹ cho sáng & trong (đã đặt trong `pipeline/make_video.sh`):
brightness +0.035, contrast 0.96, saturation 0.97, gamma 1.05, ấm nhẹ (đỏ +, xanh dương −). Không để cháy sáng mảng trắng; cảnh tối thì báo chủ kênh thay vì đẩy sáng quá.

## Bảng màu đồ hoạ (pastel)
| Vai trò | Màu |
|---|---|
| Nền giấy / thẻ | kem `#fffaf3` |
| Nhấn chính | hồng phấn `#f7c6c7` |
| Nhấn phụ | xanh bạc hà `#cdeee0`, xanh trời nhạt `#cfe6fb` |
| Highlight | vàng bơ `#fde9a8` |
| Chữ đậm | nâu ấm `#5a4636` (không dùng đen tuyền) |
| Nhấn "lưu ý" | hồng đất `#e08a8a` (không dùng đỏ gắt) |

## Đồ hoạ (`pipeline/gfx/lib.py`)
- **Hook**: tiêu đề lớn Fraunces 800 màu trắng kem, viền/bóng hồng nhạt mềm; dòng phụ chữ viết tay Dancing Script. Hiện đủ cả câu từ 0s (`t0` âm).
- Ít đồ hoạ hơn video kiến thức: **1 thẻ / ý**, để khoảnh khắc gia đình là chính.
- Thẻ giấy kem bo góc, băng keo pastel; nhãn highlight vàng bơ; sticker cute từ `assets/cute/` (PNG nền trong) cho cảm xúc (tim, sao, bong bóng).
- Đặt đồ hoạ ở vùng **y 90–650**, không che mặt bố mẹ và bé.
- **Phụ đề**: Fraunces italic 58px, trắng kem, bóng mềm, 1–3 chữ/cụm, y≈1240, ẩn trong lúc hook.

## Âm thanh
highpass 80Hz → khử ồn → compressor → loudnorm −14 LUFS (voice).
- **Tiếng gốc của clip: luôn giữ nhưng nhỏ** (chủ kênh dặn): chuẩn hoá về khoảng −26 LUFS, kể cả đoạn quay chậm (dùng tiếng gốc tốc độ thường của cùng đoạn). Có voice/nhạc thì tiếng gốc nằm dưới cả hai.
- Nhạc nền: nhẹ, vui, acoustic/ukulele/piano. **Tự sáng tác bằng `pipeline/music.py`** (chủ kênh dặn: không dùng nhạc có bản quyền) — tổng hợp ukulele + chuông + bass + shaker, giai điệu sinh theo seed; mỗi video một seed/key riêng, ghi lệnh vào `project.json` → `nhac`. **Mặc định: `--mood calm --bells 0.25`, bpm 84–90** (chủ kênh muốn nhẹ nhàng, bớt tiếng chuông). Không dùng mẫu, bài hát hay nhạc trend có sẵn.
- Mức âm khi chưa có voice: nhạc −18 LUFS, tiếng gốc −26 LUFS, cả bài chuẩn hoá −15 LUFS. Có voice thì nhạc thấp hơn voice ≈ −20 dB.
- Âm thanh gốc của bé (tiếng cười, nói ngọng) có thể giữ nhỏ dưới voice nếu dễ thương.
- Hiệu ứng trong `assets/sounds/Sounds/`: pop khi sticker/thẻ xuất hiện, soft-slide khi chuyển ý, gentle-success khi kết. Tối đa 3–4 hiệu ứng / video.

## Asset có sẵn
`assets/cute/` (Cute & Girly), `assets/workflow/`, `assets/animations/` (motion preset). Mở file Preview/Catalog HTML để xem. Ghi asset đã dùng vào `style/bo-dung/asset-index.md`.

## An toàn & riêng tư của trẻ (chủ kênh dặn 01/12/2026, bắt buộc)
**Duyệt khung hình trước khi chọn cảnh:** xem contact sheet dày của từng clip định dùng (`fps=2`, 0,5s/khung), không chọn theo 3–4 ảnh thưa.
- **Không chọn khung lộ vùng kín, bỉm, đáy quần của trẻ**: bé ngồi/trượt dạng chân hướng về máy quay, bé mặc váy/đồ liền ngắn đang leo, trượt, bò hoặc cúi; góc quay từ dưới lên. Bé nhỏ mặc đồ ngắn → chỉ dùng cảnh đứng/đi, hoặc cảnh rất xa.
- **Không chọn hành động dễ bị thuật toán hiểu là bạo lực/nguy hiểm**: đè, ghì, đẩy, kéo, vật nhau, trẻ nằm bất động hoặc bị người khác cúi đè (kể cả chơi "khám bệnh" nằm giường), vật cầm chĩa như súng (vòi xịt), té ngã, khóc.
- Không để mặt **trẻ nhà khác** chiếm phần lớn khung; người lạ chỉ ở xa/phía sau.
- Che/làm mờ: biển số xe, số nhà, tên trường, đồng phục có logo, giấy tờ, màn hình có thông tin cá nhân.
- **Quay ngoài đường gần nhà**: kiểm tra từng cảnh ở độ phân giải đầy đủ xem có **biển số xe** (xe đậu quay đuôi về máy), số nhà, biển tên đường đọc được không. Ưu tiên bỏ đoạn đó (biển số di chuyển theo máy quay nên làm mờ khó chính xác).
- Té ngã: không dùng (dù không nguy hiểm) — dễ bị hiểu là trẻ bị thương.
- Ghi các clip/đoạn đã loại và lý do vào đầu `edl.txt`.

## Vị trí chữ (chủ kênh dặn 01/12/2026)
- Chữ đặt ở **vùng giữa khung (y≈350–1550)**, không dồn sát mép trên. Vùng dưới y>1600 để trống cho nút của nền tảng.
- **Không đè mặt bất kỳ ai**: trước khi viết `graphics.py`, xuất 2 khung/cảnh có lưới y (240px/ô) để dò vị trí mặt, ghi chú vị trí mặt trong comment của từng cảnh, đặt chữ ở vùng trống (tường, sàn, thân áo). Mặt di chuyển trong cảnh → chọn đoạn clip bé đứng yên hoặc quay chậm đoạn đó.
- Sau khi dựng: xem lại sheet khung hình đúng các mốc có chữ (đầu và cuối mỗi cảnh).

## Tên các bé
**Zolie** = bé lớn, **Lorah** = bé nhỏ (`studio.json` → `chu_kenh.con`) — chỉ dùng nội bộ (tên thư mục, ghi chú).
**Không đưa tên các bé lên chữ trên video** (chủ kênh dặn 05/12/2026). Thay bằng "my girl", "my girls", "sisters", "the little one"…

## Chữ kiểu TikTok của kênh (video địa điểm: nhà đèn Noel, công viên…) — chủ kênh chọn
- Giống bài Sigler Park Splash Pad của kênh: chữ trắng đậm (Montserrat 700) trên nền đỏ #e8413e bo góc, mỗi dòng một khối — `tk(text, sm)` trong lib.py.
- Mở đầu: "📍 Tên địa điểm / số nhà + đường, / thành phố, bang" ở trên (y≈350), hiện ngay từ khung đầu.
- Giữa video: 2–3 dòng thông tin ngắn (📻 đài FM, 🏆 giải, mẹo đi giờ nào). Không câu kể chuyện ("it all began…"), không câu cảm xúc.
- Kết: địa chỉ đầy đủ có zip + "Save this for a family night!". Cảnh có bé: không chữ.
- Nhịp chậm: mọi cảnh 0.25–0.5×, không cắt nhanh, không SFX.

## Độ nét
- Nguồn tốt nhất: file gốc 4K (.MOV) up lên Drive. File gửi qua chat bị nén còn 720p ~2.5 Mbps → video ra sẽ mờ dù xử lý thế nào.
- `render_segment.sh` tự phóng to lanczos + khử nhiễu nhẹ + làm nét khi nguồn < 1080p.
- Xuất final: `-crf 17 -maxrate 14M -tune film`, không giảm contrast (eq contrast ≥ 1.0).
