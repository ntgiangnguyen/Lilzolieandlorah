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
| Lời mẹ (you & I), cảm xúc, kết video | S1 Nhật ký pastel | `.script`, `.title`, `paper()`, `heart()` | end card "Zolie & Lorah" + câu hỏi kéo bình luận, chime |

Quy tắc chung:
- Không đặt 2 style cạnh nhau trong cùng 1 khung hình. Chuyển style theo cảnh, không chuyển giữa cảnh.
- Tối đa 1 đoạn cắt nhanh (S5) và 1–2 đoạn quay chậm (S2) mỗi video 30s.
- Chữ trên video bằng tiếng Anh, xưng "you & I". Tên bé chỉ dùng ở hook / end card khi đã biết bé nào là ai.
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
highpass 80Hz → khử ồn → compressor → loudnorm −14 LUFS.
- Nhạc nền: nhẹ, vui, acoustic/ukulele/piano, thấp hơn voice nhiều (≈ −22 dB so với voice). Chỉ dùng nhạc chủ kênh gửi hoặc có giấy phép rõ ràng. Chưa có thì để trống.
- Âm thanh gốc của bé (tiếng cười, nói ngọng) có thể giữ nhỏ dưới voice nếu dễ thương.
- Hiệu ứng trong `assets/sounds/Sounds/`: pop khi sticker/thẻ xuất hiện, soft-slide khi chuyển ý, gentle-success khi kết. Tối đa 3–4 hiệu ứng / video.

## Asset có sẵn
`assets/cute/` (Cute & Girly), `assets/workflow/`, `assets/animations/` (motion preset). Mở file Preview/Catalog HTML để xem. Ghi asset đã dùng vào `style/bo-dung/asset-index.md`.

## An toàn & riêng tư của trẻ
- Che/làm mờ: biển số xe, số nhà, tên trường, đồng phục có logo, giấy tờ, màn hình có thông tin cá nhân.
- Không dùng cảnh bé không mặc đồ, đang tắm lộ người, hoặc đang khóc quá mức.
