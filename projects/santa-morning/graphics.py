"""Bé ngủ dậy đi tìm quà Santa — vlog gia đình, chữ tiếng Anh nhẹ nhàng, không tên, không ngày.
Vị trí mặt (y, khung 1920) dò theo từng cảnh, ghi ở comment. Chạy: python3 graphics.py <work_dir>"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "pipeline", "gfx"))
from lib import *

E = []
# 0–3 HOOK · bé giơ hộp quà — mặt y≈360–780, thân tới y≈1700 → chữ trên đầu gối/giường
E.append(el(-1, 3.0, 0, 1330, '<div class="pop">SANTA<br>CAME! 🎅</div>', w=1080, cls="static"))
E.append(el(0.4, 3.0, 0, 1640, '<div class="outline" style="text-align:center;font-size:56px">christmas morning magic</div>', w=1080))
E.append(el(0.3, 3.0, 70, 980, heart(80, PASTEL["hong"]), rot=-12))
E.append(el(0.5, 3.0, 900, 960, heart(70, PASTEL["bo"]), rot=12))
# 3–5.5 thư gửi Santa — thư chiếm y≈100–1300 → thẻ giấy dưới
E.append(el(3.1, 5.5, 140, 1430, paper('<div class="hand big">first, a letter</div><div class="hand big">to Santa ✉️</div>'), rot=-3, w=800))
# 5.5–8.5 nói chuyện với Santa — mặt y≈360–900 → chữ dưới, trên áo
E.append(el(5.6, 8.5, 0, 1480, '<div class="outline" style="text-align:center">& a little chat with Santa 🎅</div>', w=1080))
# 8.5–10.9 xuống cầu thang — tóc bé từ y≈1000 → chữ trên tường y≈380
E.append(el(8.6, 10.9, 0, 380, '<div class="outline" style="text-align:center">rise &amp; shine ☀️</div>', w=1080))
# 10.9–13.7 chạy lên cầu thang (quay lưng) → chữ trên y≈380
E.append(el(11.0, 13.7, 0, 380, '<div class="outline" style="text-align:center">where are the gifts? 👀</div>', w=1080))
# 13.7–16.9 giường bé — mặt y≈480–660, bên phải → chữ trên sàn y≈1450
E.append(el(13.8, 16.9, 0, 1450, '<div class="outline" style="text-align:center">checking every spot…</div>', w=1080))
# 16.9–19.3 hành lang — không chữ
# 19.3–23.3 bé phát hiện quà, mặt bất ngờ (đứng trên giường) — tay + quà y≈500–800, mặt y≈780–1000, chân y≈1720 → chữ trên quần y≈1380
E.append(el(19.5, 23.3, 0, 1380, '<div class="pop" style="font-size:110px">FOUND IT!</div>', w=1080))
E.append(el(19.8, 23.3, 860, 1280, heart(70, PASTEL["hong"]), rot=10))
# 23.3–25.9 mở quà — mặt y≈180–600, gói búp bê y≈700–1300 → thẻ dưới y≈1480 (lời mẹ, phần 1)
E.append(el(23.4, 25.9, 120, 1480, paper('<div class="hand big">you may outgrow</div><div class="hand big">believing in Santa one day…</div>'), rot=-2, w=840))
# 25.9–28.5 hai chị em — mặt y≈360–780 → chữ dưới y≈1500
E.append(el(26.0, 28.5, 0, 1500, '<div class="outline" style="text-align:center">one for little sis too 💕</div>', w=1080))
# 28.5–32.23 kết · bé nhỏ cười — mặt y≈480–1200, hộp y≈1300+ → thẻ dưới (lời mẹ, phần 2)
T = 32.23
E.append(el(28.8, T, 120, 1380, paper('<div class="hand big">…but you\'ll always be</div><div class="hand big">my little girls ❤️</div>'), rot=-2, w=840))
E.append(el(29.4, T, 860, 1320, heart(80, PASTEL["hong"]), rot=12))
E.append(el(29.6, T, 110, 1640, heart(60, PASTEL["bacha"]), rot=-14))

build(E, [], os.path.join(sys.argv[1], "overlay.html"))
