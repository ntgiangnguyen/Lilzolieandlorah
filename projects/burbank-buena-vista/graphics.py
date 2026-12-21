"""Buena Vista Haunt (Christmas) — 2038 N Buena Vista St, Burbank. Chữ kiểu TikTok của kênh, chỉ thông tin.
Nguồn: hauntedattractionnetwork.com (cập nhật 13/12/2026): miễn phí, mở mỗi tối 7–10 PM, chụp hình với Grinch hoặc
Jack Skellington (lịch nhân vật đăng trên Instagram của nhà). Cảnh có bé: chữ không che mặt bé và mặt Grinch.
Chạy: python3 graphics.py <work_dir>"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "pipeline", "gfx"))
from lib import *

E = []
def t(t0, t1, y, text, sm=False, cls="soft"):
    E.append(el(t0, t1, 0, y, tk(text, sm), w=1080, cls=cls))

# 0–3 HOOK — mặt Grinch y≈510–720, mặt bé y≈960–1080, chân y≈1590 → chữ dưới, trên thảm đỏ y≈1620
E.append(el(-1, 3.0, 0, 1620, '<div class="tk" style="font-size:68px"><span>FREE photos with<br>the Grinch in Burbank! 💚</span></div>', w=1080, cls="static"))
# 3–6.5 Bumble khổng lồ, mặt y≈300–600 → địa chỉ dưới y≈1400
t(3.1, 6.5, 1400, "📍 Buena Vista Haunt<br>2038 N Buena Vista St,<br>Burbank, CA", sm=True)
# 6.5–10 tuần lộc, cây thông → chữ trên y≈350
t(6.6, 10.0, 350, "Free · open nightly<br>7–10 PM 🎄", sm=True)
# 13.5–17 khu Grinch → chữ trên y≈350
t(13.6, 17.0, 350, "📸 Photos with the Grinch<br>or Jack Skellington", sm=True)
# 17–23 bé đi trên thảm đỏ — không chữ
# 23–29.33 kết — mặt Grinch y≈600–900, mặt bé y≈1050, chân y≈1620 → chữ trên (1 dòng) + dưới
T = 29.33
t(23.3, T, 350, "Save this for a family night! 🎄", sm=True)
t(23.9, T, 1660, "📍 2038 N Buena Vista St, Burbank", sm=True)

build(E, [], os.path.join(sys.argv[1], "overlay.html"))
