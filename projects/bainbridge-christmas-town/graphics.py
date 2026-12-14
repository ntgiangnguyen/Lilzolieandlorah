"""Christmas Town — 15 Bainbridge Ave, Ladera Ranch. Chữ minimal, chỉ thông tin đã kiểm tra:
tên "Christmas Town" + "Tune Your Radio to 107.7" (biển trong clip), giải nhất Best Yard Display cuộc thi trang trí Ladera Ranch (laderalife.com),
mẹo đi tối ngày thường cho vắng (blog OC), địa chỉ. Không ghi tên chủ nhà, không ghi ngày.
Chạy: python3 graphics.py <work_dir>"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "pipeline", "gfx"))
from lib import *

E = []
SCRIM = "background:radial-gradient(closest-side,rgba(40,32,24,.5),rgba(40,32,24,0));padding:26px 0;margin-top:-26px"
def ts(t0, t1, y, text, cls="ts"):
    E.append(el(t0, t1, 0, y, f'<div class="{cls}" style="{SCRIM}">{text}</div>', w=1080, cls="soft"))

# 0–2.5 HOOK — đu quay đèn, không người
E.append(el(-1, 2.5, 0, 860, f'<div class="ts" style="{SCRIM}">Christmas Town</div>', w=1080, cls="static"))
ts(0.3, 2.5, 975, "Ladera Ranch, CA", "tsi sm")
# 2.5–5.5 mặt tiền nhà — tượng Santa phía dưới → chữ y≈1250
ts(2.7, 5.5, 1250, "award-winning yard display", "tsi sm")
# 5.5–9.5 Santa's Workshop — biển "Tune Your Radio to 107.7" y≈760, màn hình y≈840–1080 → chữ y≈1250
ts(5.8, 9.5, 1250, "tune in · 107.7 fm", "ts sm")
# 16.5–18.9 lối kẹo — biển vàng phía dưới y≈1500+ → chữ y≈800
ts(16.7, 18.9, 800, "tip: weekday nights are quieter", "tsi sm")
# 18.9–23.9 bé với ông già Noel — không chữ
# 23.9–27.9 kết — nhà, không người
T = 27.9
ts(24.1, T, 1250, "15 Bainbridge Ave", "ts sm")
ts(24.6, T, 1325, "Ladera Ranch, CA 92694", "tsi sm")

build(E, [], os.path.join(sys.argv[1], "overlay.html"))
