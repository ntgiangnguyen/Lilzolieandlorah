# Style dựng video — Vlog gia đình

> Video ~30 giây cho **bố mẹ có con nhỏ**. Màu **nhẹ nhàng, trong sáng**: sáng, thoáng, hơi ấm, tông pastel. Chủ kênh góp ý gì thì ghi tiếp vào đây.

## Khung hình & nhịp
- 1080×1920, 30fps, dài đúng bằng voice (mục tiêu 25–35s).
- **Hook 0–3s**: mở bằng khoảnh khắc đẹp/đáng yêu nhất. Được lấy cảnh này từ giữa video (ngoại lệ duy nhất của quy tắc thứ tự quay). Chữ hook hiện ngay từ khung đầu, giữ yên tới ~3s.
- Sau hook: cảnh **theo thứ tự quay** (`creation_time` bằng ffprobe), không quay lại cảnh cũ (trừ cảnh hook).
- Nhịp vlog: mỗi cảnh **2–4 giây**, cắt ở ranh giới câu/cụm từ (từ `transcript.json`). Không giữ cảnh nào quá 5s.
- Không zoom gắt; chuyển cảnh cắt thẳng, nhẹ nhàng (không hiệu ứng xoay/lắc).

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
