"""Demo Playpie v2 — style kết hợp theo bối cảnh. Chữ đặt vùng giữa, tránh mặt (vị trí mặt đã dò theo từng cảnh).
Chạy: python3 graphics.py <work_dir>"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "pipeline", "gfx"))
from lib import *

E = []
# 0–3 HOOK · S5 POV — quay chậm 0.5× đoạn bé đứng thẳng, mặt y≈500–800 → chữ trên thân áo mưa y≈1230–1540
E.append(el(-1, 3.0, 80, 1230, pov("POV: you find the coolest<br>indoor playground<br>for your little ones"), w=920, cls="static"))
# 3–8.5 · S3 Cẩm nang — biển Playpie y 640–800; đám đông xa y 960–1100
E.append(el(3.0, 8.5, 60, 380, '<div class="guide">Rainy day plan<br>for <b>toddlers</b></div>', w=960))
E.append(el(3.3, 5.5, 290, 1000, '<div class="loc">Playpie · family fun center</div>', rot=-2))
E.append(el(5.6, 8.5, 110, 1230, glist(["Foam truck wash", "Pretend hospital", "Play kitchen &amp; slides"], t0=5.8, step=0.45), w=860, rot=1))
# 8.5–11.43 · S5 Cắt nhanh
E.append(el(8.5, 11.43, 140, 520, pov("so much to explore"), w=800, cls="static"))
for i in range(4):
    a = 8.5 + i * 0.7333
    E.append(el(a, a + 0.72, 880, 1480, f'<div class="count">{i + 1} / 4</div>', cls="static"))
# 11.43–13.53 · S4 — mặt bé y≈640–960 bên trái
E.append(el(11.5, 13.53, 0, 360, '<div class="pop">MY TURN!</div>', w=1080))
E.append(el(11.6, 13.53, 860, 620, heart(80, PASTEL["hong"]), rot=14))
E.append(el(12.0, 13.53, 70, 1400, '<div class="outline">a <span style="color:#fde9a8">tiny</span> explorer</div>'))
E.append(el(12.7, 13.53, 600, 1060, '<div class="bubble">ta-daaa!</div>', rot=-4))
# 13.53–17.53 · S2 quay chậm — mặt y≈630–800 → chữ y≈930–1100
E.append(el(13.53, 17.53, 0, 0, '<div class="vignette"></div>', cls="fade"))
E.append(el(13.7, 17.4, 0, 930, '<div class="cinem">slow motion · foam truck wash</div>', w=1080, cls="fade"))
E.append(el(13.9, 17.4, 0, 980, '<div class="cine">the little things</div>', w=1080, cls="fade"))
# 17.53–21.53 · S2 quay chậm — 2 chị em, đầu y≈1080–1300; tường trống y 500–800
E.append(el(17.53, 21.53, 0, 0, '<div class="vignette"></div>', cls="fade"))
E.append(el(17.7, 21.4, 0, 560, '<div class="cinem">sisters</div>', w=1080, cls="fade"))
E.append(el(17.9, 21.4, 0, 610, '<div class="cine">side by side</div>', w=1080, cls="fade"))
# 21.53–24.43 · S4 — đầu 2 bé y≈1080–1250
E.append(el(21.6, 24.43, 0, 440, '<div class="pop sm">the doctor is in!</div>', w=1080))
E.append(el(22.4, 24.43, 470, 620, '<div class="bubble r">next patient!</div>', rot=4))
# 24.43–26.83 · S4 — bé nhỏ, đầu y≈965–1250, x≈540–720 → chữ phía trên y≤830
E.append(el(24.5, 26.83, 0, 500, '<div class="pop sm">check-up time</div>', w=1080))
E.append(el(25.1, 26.83, 560, 700, '<div class="bubble">all good!</div>', rot=-4))
E.append(el(25.0, 26.83, 120, 860, heart(80, PASTEL["bo"]), rot=-10))
# 26.83–31.63 · S1 kết, quay chậm 0.5× — 2 bé nhỏ ở đầu cầu trượt y≈510–800 → mọi chữ đặt dưới y 860. Chữ hiện thong thả, cuối mờ dần.
T = 31.63
E.append(el(27.3, T, 120, 880, paper('<div class="hand big">would you take your little ones here?</div>'), rot=-2, w=840))
E.append(el(28.1, T, 110, 1210, '<div class="script">a little day out with</div>', rot=-4))
E.append(el(28.6, T, 0, 1290, '<div class="title" style="font-size:140px;line-height:.95">my girls</div>', w=1080))
E.append(el(29.2, T, 860, 1180, heart(100, PASTEL["hong"]), rot=12))
E.append(el(29.5, T, 90, 1440, heart(64, PASTEL["bacha"]), rot=-14))

build(E, [], os.path.join(sys.argv[1], "overlay.html"))
