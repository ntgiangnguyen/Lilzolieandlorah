"""Christmas Town — 15 Bainbridge Ave, Ladera Ranch. Chữ kiểu TikTok của kênh (trắng trên nền đỏ), chỉ thông tin đã kiểm tra:
tên "Christmas Town" + "Tune Your Radio to 107.7" (biển trong clip), giải nhất Best Yard Display cuộc thi trang trí Ladera Ranch (laderalife.com),
mẹo đi tối ngày thường cho vắng (blog OC), địa chỉ. Không ghi tên chủ nhà, không ghi ngày.
Chạy: python3 graphics.py <work_dir>"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "pipeline", "gfx"))
from lib import *

E = []
# Chữ kiểu TikTok của kênh (trắng trên nền đỏ), rõ ràng, chỉ thông tin.
def t(t0, t1, y, text, sm=False, cls="soft"):
    E.append(el(t0, t1, 0, y, tk(text, sm), w=1080, cls=cls))

# 0–5.5 đu quay + mặt tiền, không người → tên + địa chỉ ở trên y≈350–670
t(-1, 5.5, 350, "📍 Christmas Town<br>15 Bainbridge Ave,<br>Ladera Ranch, CA", cls="static")
# 5.5–9.5 Santa's Workshop — biển 107.7 y≈760, màn hình y≈840–1080 → chữ y≈1250
t(5.7, 9.5, 1250, "📻 Tune in to 107.7 FM", sm=True)
# 9.5–13.5 ngôi làng tí hon ở dưới → chữ y≈400
t(9.7, 13.5, 400, "🏆 Award-winning<br>yard display", sm=True)
# 16.5–18.9 lối kẹo — biển vàng dưới y≈1500+ → chữ y≈800
t(16.7, 18.9, 800, "Tip: weekday nights<br>are less crowded", sm=True)
# 18.9–23.9 bé với ông già Noel — không chữ
# 23.9–27.9 kết — nhà, không người
T = 27.9
t(24.1, T, 1200, "📍 15 Bainbridge Ave,<br>Ladera Ranch, CA 92694", sm=True)
t(24.7, T, 420, "Save this for<br>a family night! 🎄", sm=True)

build(E, [], os.path.join(sys.argv[1], "overlay.html"))
