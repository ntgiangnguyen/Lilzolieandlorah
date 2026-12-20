"""3 nhà Noel ở La Mirada — chữ kiểu TikTok của kênh (trắng trên nền đỏ), chỉ thông tin.
Địa chỉ + tên lấy từ bài hướng dẫn chủ kênh gửi (viết lại), tên "Santa's Village" thấy trên cổng trong clip,
nhà Griswold ở Golva Dr có báo CBS LA / ABC7 / Fox LA đưa tin; giờ 5–10 PM khớp giữa biển trong clip và bài hướng dẫn.
Không ghi ngày (biển trong clip và bài hướng dẫn lệch nhau), không ghi tên chủ nhà.
Chạy: python3 graphics.py <work_dir>"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "pipeline", "gfx"))
from lib import *

E = []
def t(t0, t1, y, text, sm=False, cls="soft"):
    E.append(el(t0, t1, 0, y, tk(text, sm), w=1080, cls=cls))

# 0–3 HOOK — Minion, không người
t(-1, 3.0, 350, "3 Christmas houses<br>in La Mirada 🎄", cls="static")
# 3–11 Nhà 1 — cổng "Santa's Village" ở y≈700 → chữ dưới, trên nền tuyết y≈1350
t(3.1, 11.0, 1350, "1️⃣ Santa's Village<br>14014 De Alcala Dr,<br>La Mirada, CA 90638")
# 11–19 Nhà 2 — trời tối phía trên → chữ y≈350
t(11.1, 19.0, 350, "2️⃣ Minion House<br>12832 Corley Dr,<br>La Mirada, CA 90638")
# 19–22.2 Nhà 3 — tượng ở y≈1100–1500 → chữ trên y≈350
t(19.1, 22.2, 350, "3️⃣ Griswold House<br>15912 Golva Dr,<br>La Mirada, CA 90638")
# 22.2–25.2 cây thông + xe — bãi cỏ y≈1400+ → chữ y≈1450
t(22.3, 25.2, 1450, "🕔 Open nightly 5–10 PM", sm=True)
# 25.2–28.4 kết
T = 28.4
t(25.4, T, 350, "Save this for<br>a family night! 🎄", sm=True)

build(E, [], os.path.join(sys.argv[1], "overlay.html"))
