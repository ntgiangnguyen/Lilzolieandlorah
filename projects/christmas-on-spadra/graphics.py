"""Christmas on Spadra v3 — chữ minimal (serif mảnh, ít chữ, không sticker).
Mọi cảnh quay chậm. Thông tin chỉ dùng phần đã kiểm tra trên christmasonspadra.com (500,000+ đèn, bắt đầu từ một vụ
cá cược, địa chỉ) + biển "TUNE TO FM 88.3". Không ghi ngày. Vị trí người/mặt (y, khung 1920) ghi ở comment.
Chạy: python3 graphics.py <work_dir>"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "pipeline", "gfx"))
from lib import *

E = []
# Chữ kiểu TikTok của kênh (trắng trên nền đỏ), rõ ràng, chỉ thông tin.
def t(t0, t1, y, text, sm=False, cls="soft"):
    E.append(el(t0, t1, 0, y, tk(text, sm), w=1080, cls=cls))

# 0–5.4 toàn cảnh + nhà Santa, không người → tên + địa chỉ ở trên y≈350–670
t(-1, 5.4, 350, "📍 Christmas on Spadra<br>25022 Spadra Ln,<br>Mission Viejo, CA", cls="static")
# 7.9–10.9 bông tuyết, Santa — không người
t(8.1, 10.9, 1250, "✨ 500,000+ lights", sm=True)
# 14.4–16.8 biển TUNE TO FM 88.3 ở dưới y≈1450+ → chữ y≈600
t(14.6, 16.8, 600, "📻 Tune in to 88.3 FM", sm=True)
# 16.8–21.3 bé quay lưng — không chữ
# 24.3–28.8 kết — cửa trước y≈780–1260, không người
T = 28.8
t(24.5, T, 1330, "📍 25022 Spadra Ln,<br>Mission Viejo, CA 92691", sm=True)
t(25.1, T, 420, "Save this for<br>a family night! 🎄", sm=True)

build(E, [], os.path.join(sys.argv[1], "overlay.html"))
