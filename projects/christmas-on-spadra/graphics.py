"""Christmas on Spadra — nhà đèn Noel ở Mission Viejo. Lời viết lại theo ý reel @ocparentguide, chỉ dùng thông tin
đã kiểm tra trên christmasonspadra.com (500,000+ đèn, bắt đầu từ một vụ cá cược, địa chỉ) + biển "TUNE TO FM 88.3" quay được.
Không ghi ngày giờ mở cửa / ngày kết thúc (chưa kiểm tra được). Vị trí người/mặt (y, khung 1920) ghi ở comment.
Chạy: python3 graphics.py <work_dir>"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "pipeline", "gfx"))
from lib import *

E = []
# 0–2.4 HOOK · S2 quay chậm toàn cảnh nhà — không có người → chữ giữa khung
E.append(el(-1, 3.0, 0, 760, '<div class="pop">500,000+<br>LIGHTS</div>', w=1080, cls="static"))
E.append(el(0.5, 3.0, 0, 1110, '<div class="outline" style="text-align:center">…on ONE house?!</div>', w=1080))
E.append(el(0.7, 3.0, 90, 620, star("", 90), rot=-12))
E.append(el(0.9, 3.0, 900, 640, star("", 80), rot=10))
# 2.4–5.4 · S3 giới thiệu — nhà Santa + thảm đỏ, không người → thẻ trên thảm đỏ y≈1250
E.append(el(2.6, 5.4, 60, 1180, '<div class="guide">Christmas<br>on <b>Spadra</b></div>', w=960, rot=-2))
E.append(el(3.0, 5.4, 330, 1460, '<div class="loc">Mission Viejo, CA</div>', rot=2))
E.append(el(3.6, 5.4, 0, 450, '<div class="bubble">it all began as a friendly bet</div>', w=1080))
# 5.4–8.33 · S5 cắt nhanh — chỉ có đồ trang trí
E.append(el(5.4, 8.33, 120, 1250, pov("every corner sparkles"), w=840, cls="static"))
for i in range(4):
    a = 5.4 + i * 0.7333
    E.append(el(a, a + 0.72, 880, 1480, f'<div class="count">{i + 1} / 4</div>', cls="static"))
# 8.33–12.33 · S2 quay chậm ngôi làng tí hon — làng ở nửa dưới, cây thông phía trên → chữ y≈600
E.append(el(8.33, 12.33, 0, 0, '<div class="vignette"></div>', cls="fade"))
E.append(el(8.5, 12.2, 300, 520, '<div class="bubble">look closer…</div>', rot=-3))
E.append(el(9.2, 12.2, 140, 660, paper('<div class="hand big">a whole tiny village!</div>'), rot=2, w=800))
# 12.33–14.83 · S3 mẹo — biển "TUNE TO FM 88.3" ở dưới y≈1450–1900 → thẻ phía trên y≈480
E.append(el(12.4, 14.83, 40, 480, '<div class="glist" style="padding:16px 24px"><div class="grow" style="font-size:44px;height:66px">'
            '<div class="gnum" style="background:#fde9a8;width:56px;height:56px;font-size:30px">♪</div>tip: tune in to 88.3 FM</div></div>', rot=-2))
# 14.83–19.63 · S1/S4 quay chậm — bé quay lưng, đầu y≈480–720 (sau đó giơ tay lên y≈850) → chữ phía trên y≈330
E.append(el(15.0, 19.63, 0, 330, '<div class="outline" style="text-align:center">little eyes, big wonder</div>', w=1080))
E.append(el(15.8, 19.63, 60, 1150, heart(70, PASTEL["hong"]), rot=-12))
# 19.63–22.43 · S4 — Grinch bên phải y≈700–1300, không người → bong bóng trái phía trên
E.append(el(19.9, 22.43, 60, 430, '<div class="bubble">spot the Grinch!</div>', rot=-4))
# 22.43–27.63 · S1 kết, quay chậm — cửa trước y≈780–1260, lối đi phía dưới, không người → câu hỏi trên, địa chỉ dưới
T = 27.63
E.append(el(22.7, T, 120, 360, paper('<div class="hand big">would your little ones love this?</div>'), rot=-2, w=840))
E.append(el(23.6, T, 70, 1300, paper('<div class="hand big">save this for family night</div>'
            '<div class="loc" style="font-size:40px;margin-top:14px">25022 Spadra Ln, Mission Viejo, CA 92691</div>'), rot=-1, w=940))
E.append(el(24.7, T, 840, 1230, heart(90, PASTEL["hong"]), rot=12))

build(E, [], os.path.join(sys.argv[1], "overlay.html"))
