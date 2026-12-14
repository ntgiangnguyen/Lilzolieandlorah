"""Christmas on Spadra v3 — chữ minimal (serif mảnh, ít chữ, không sticker).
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

# Chữ minimal: chỉ 3 lúc có chữ, 1–2 dòng nhỏ, canh giữa, không sticker.
# 0–2.4 HOOK — toàn cảnh nhà, không người
E.append(el(-1, 2.4, 0, 900, '<div class="ts sm">500,000 lights</div>', w=1080, cls="static"))
# 2.4–5.4 nhà Santa, thảm đỏ, không người
ts(2.6, 5.4, 1250, "Christmas on Spadra", "tsi")
# 24.3–28.8 kết — cửa trước y≈780–1260, lối đi phía dưới, không người
T = 28.8
ts(24.6, T, 1350, "25022 Spadra Ln · Mission Viejo", "tsi sm")

build(E, [], os.path.join(sys.argv[1], "overlay.html"))
