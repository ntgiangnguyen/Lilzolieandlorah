"""Christmas on Spadra v2 — chữ kiểu Tiny Snaps Studio (serif mảnh in hoa + chữ nghiêng vàng gold, không sticker).
Mọi cảnh quay chậm. Thông tin chỉ dùng phần đã kiểm tra trên christmasonspadra.com (500,000+ đèn, bắt đầu từ một vụ
cá cược, địa chỉ) + biển "TUNE TO FM 88.3". Không ghi ngày. Vị trí người/mặt (y, khung 1920) ghi ở comment.
Chạy: python3 graphics.py <work_dir>"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "pipeline", "gfx"))
from lib import *

E = []
def ts(t0, t1, y, text, cls="ts"):
    E.append(el(t0, t1, 0, y, f'<div class="{cls}">{text}</div>', w=1080, cls="soft"))

# 0–2.4 HOOK — toàn cảnh nhà, không người
E.append(el(-1, 2.4, 0, 780, '<div class="ts">500,000<br>lights</div>', w=1080, cls="static"))
ts(0.4, 2.4, 1000, "on one single house", "tsi")
# 2.4–5.4 nhà Santa, thảm đỏ, không người
ts(2.6, 5.4, 1180, "Christmas<br>on Spadra")
ts(3.1, 5.4, 1395, "Mission Viejo, California", "tsi sm")
# 5.4–7.9 bóng đèn khổng lồ ở dưới y≈1250+ → chữ y≈820
ts(5.6, 7.9, 820, "it all began<br>with a friendly bet", "tsi")
# 7.9–10.9 bông tuyết, Santa — không người
ts(8.1, 10.9, 1250, "every corner, glowing", "tsi")
# 10.9–14.4 ngôi làng tí hon ở nửa dưới
ts(11.1, 14.4, 560, "a tiny village", "ts sm")
ts(11.6, 14.4, 640, "look a little closer", "tsi sm")
# 14.4–16.8 biển TUNE TO FM 88.3 ở dưới y≈1450+ → chữ y≈600
ts(14.6, 16.8, 600, "tune in · 88.3 fm", "ts sm")
# 16.8–21.3 bé quay lưng, đầu y≈480–1020 → chữ phía trên y≈350
ts(17.0, 21.3, 350, "little eyes, big wonder", "tsi sm")
# 21.3–24.3 Grinch y≈540–1380 → chữ dưới y≈1480
ts(21.5, 24.3, 1480, "spot the Grinch", "tsi")
# 24.3–28.8 kết — cửa trước y≈780–1260, lối đi phía dưới, không người
T = 28.8
ts(24.5, T, 1330, "25022 Spadra Ln", "ts sm")
ts(25.0, T, 1405, "Mission Viejo, CA 92691", "tsi sm")
ts(25.8, T, 400, "save this for<br>a cozy family night", "tsi sm")

build(E, [], os.path.join(sys.argv[1], "overlay.html"))
