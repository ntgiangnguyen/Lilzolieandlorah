"""Demo Playpie — style kết hợp theo bối cảnh. Chạy: python3 graphics.py <work_dir>"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "pipeline", "gfx"))
from lib import *

E = []
# 0–3 HOOK · S5 POV (địa điểm) — hiện đủ từ khung đầu
E.append(el(-1, 3.0, 80, 200, pov("POV: you find the coolest<br>indoor playground<br>for your little ones"), w=920, cls="static"))
# 3–8.5 · S3 Cẩm nang (tới nơi, giới thiệu)
E.append(el(3.0, 8.5, 60, 130, '<div class="guide">Rainy day plan<br>for <b>toddlers</b></div>', w=960))
E.append(el(3.3, 5.5, 280, 470, '<div class="loc">Playpie · family fun center</div>', rot=-2))
E.append(el(5.6, 8.5, 110, 470, glist(["Water play (raincoats provided)", "Foam truck wash", "Slides &amp; pretend play"], t0=5.8, step=0.45), w=860, rot=1))
# 8.5–11.5 · S5 Cắt nhanh (lướt nhiều khu)
E.append(el(8.5, 11.5, 140, 220, pov("so much to explore"), w=800, cls="static"))
for i in range(4):
    E.append(el(8.5 + i * 0.75, 8.5 + (i + 1) * 0.75 - 0.01, 880, 1560, f'<div class="count">{i + 1} / 4</div>', cls="static"))
# 11.5–14.2 · S4 Góc nhìn bé (bé tự làm)
E.append(el(11.6, 14.2, 0, 160, '<div class="pop">MY TURN!</div>', w=1080))
E.append(el(11.7, 14.2, 90, 470, heart(90, PASTEL["bo"]), rot=-10))
E.append(el(11.8, 14.2, 880, 500, heart(80, PASTEL["hong"]), rot=14))
E.append(el(12.3, 14.2, 70, 1320, '<div class="outline">a <span style="color:#fde9a8">tiny</span> water scientist</div>'))
E.append(el(13.2, 14.2, 560, 1000, '<div class="bubble">ta-daaa!</div>', rot=-4))
# 14.2–18.2 · S2 Điện ảnh (bọt xà phòng quay chậm)
E.append(el(14.2, 18.2, 0, 0, '<div class="vignette"></div>', cls="fade"))
E.append(el(14.4, 18.0, 0, 250, '<div class="cinem">slow motion · foam truck wash</div>', w=1080, cls="fade"))
E.append(el(14.7, 18.0, 0, 300, '<div class="cine">the little things</div>', w=1080, cls="fade"))
# 18.2–20.7 · S4 (hoạt động vui)
E.append(el(18.3, 20.7, 0, 150, '<div class="pop sm">milking a cow?!</div>', w=1080))
E.append(el(19.2, 20.7, 600, 560, '<div class="bubble r">moo!</div>', rot=5))
# 20.7–24.7 · S2 (chị em trượt cùng nhau, quay chậm)
E.append(el(20.7, 24.7, 0, 0, '<div class="vignette"></div>', cls="fade"))
E.append(el(20.9, 24.5, 0, 230, '<div class="cinem">slow motion</div>', w=1080, cls="fade"))
E.append(el(21.2, 24.5, 0, 280, '<div class="cine">sister slide</div>', w=1080, cls="fade"))
# 24.7–27.2 · S4
E.append(el(24.8, 27.2, 0, 140, '<div class="pop sm">doctor\'s orders:</div>', w=1080))
E.append(el(25.3, 27.2, 0, 250, '<div class="pop">MORE PLAY!</div>', w=1080))
E.append(el(25.9, 27.2, 120, 650, '<div class="bubble">say ahh!</div>', rot=-3))
# 27.2–30 · S1 Nhật ký pastel (kết, lời mẹ)
E.append(el(27.2, 30.0, 110, 170, '<div class="script">a little day out with</div>', rot=-4))
E.append(el(27.3, 30.0, 0, 270, '<div class="title" style="font-size:150px;line-height:.95">Zolie<br>&amp; Lorah</div>', w=1080))
E.append(el(27.5, 30.0, 830, 230, heart(110, PASTEL["hong"]), rot=12))
E.append(el(27.6, 30.0, 110, 560, heart(70, PASTEL["bacha"]), rot=-14))
E.append(el(28.0, 30.0, 300, 640, paper('<div class="hand big">would you take your</div><div class="hand big">little ones here?</div>'), rot=3, w=640))

build(E, [], os.path.join(sys.argv[1], "overlay.html"))
