"""Zolie roller skate — style kết hợp theo bối cảnh. Vị trí mặt (y, khung 1920) dò theo từng cảnh, ghi ở comment.
Chạy: python3 graphics.py <work_dir>"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "pipeline", "gfx"))
from lib import *

E = []
# 0–3 HOOK · S4 (khoảnh khắc của bé), quay chậm — mặt y≈590–830 → chữ trên thân áo/chân y≈1040
E.append(el(-1, 3.0, 0, 1040, '<div class="pop">LOOK AT<br>HER GO!</div>', w=1080, cls="static"))
E.append(el(0.5, 3.0, 0, 1300, '<div class="outline" style="text-align:center;font-size:56px">only a few days of practice</div>', w=1080))
E.append(el(0.4, 3.0, 80, 900, heart(80, PASTEL["hong"]), rot=-12))
E.append(el(0.6, 3.0, 900, 880, heart(70, PASTEL["bo"]), rot=12))
# 3–6 · S2 ánh hoàng hôn — mặt y≈450–650, chân tới y≈1100 → chữ trên vỉa hè y≈1300
E.append(el(3.0, 6.0, 0, 1300, '<div class="cinem">golden hour</div>', w=1080, cls="fade"))
E.append(el(3.2, 6.0, 0, 1350, '<div class="cine">little by little</div>', w=1080, cls="fade"))
# 6–8.4 · S3 + S4 — mặt/mũ y≈420–770, thân giữa khung x≈380–700
E.append(el(6.1, 8.4, 40, 1300, '<div class="glist" style="padding:16px 24px"><div class="grow" style="font-size:42px;height:64px">'
            '<div class="gnum" style="background:#cdeee0;width:54px;height:54px;font-size:32px">✓</div>helmet on</div></div>', rot=-3))
E.append(el(7.0, 8.4, 640, 360, '<div class="bubble r">ready!</div>', rot=4))
# 8.4–11.33 · S5 cắt nhanh — mặt nhỏ y≈600–700 → chữ y≈1250
E.append(el(8.4, 11.33, 120, 1250, pov("practice makes perfect"), w=840, cls="static"))
for i in range(4):
    a = 8.4 + i * 0.7333
    E.append(el(a, a + 0.72, 880, 1480, f'<div class="count">{i + 1} / 4</div>', cls="static"))
# 11.33–12.53 · S4 — gáy bé y≈450–650, tay phải y≈700–800
E.append(el(11.4, 12.53, 620, 1000, '<div class="bubble">wheee!</div>', rot=-4))
# 12.53–14.23 · S4 — mặt nhỏ y≈710
E.append(el(12.6, 14.23, 0, 1150, '<div class="outline" style="text-align:center">here she comes…</div>', w=1080))
# 14.23–17.23 · S2 quay chậm — mặt y≈600–890, chân y≈1290–1320 → chữ y≈1380
E.append(el(14.23, 17.23, 0, 0, '<div class="vignette"></div>', cls="fade"))
E.append(el(14.4, 17.1, 0, 1370, '<div class="cinem">slow motion</div>', w=1080, cls="fade"))
E.append(el(14.6, 17.1, 0, 1420, '<div class="cine">big smile</div>', w=1080, cls="fade"))
# 17.23–20.23 · S4 — mũ từ y≈560, mặt y≈600–720 → chữ phía trên y≈370
E.append(el(17.3, 20.23, 0, 370, '<div class="pop">TA-DA!</div>', w=1080))
E.append(el(18.0, 20.23, 120, 760, heart(80, PASTEL["bo"]), rot=-10))
E.append(el(18.2, 20.23, 880, 780, heart(70, PASTEL["hong"]), rot=12))
# 20.23–23.03 · S1 lời mẹ, quay chậm — mũ/mặt y≈450–740, thân bé x≈530–1080 → thẻ bên trái
E.append(el(20.4, 23.03, 40, 930, paper('<div class="hand big">proud of you,</div><div class="hand big">Zolie</div>'), rot=-4, w=440))
E.append(el(21.0, 23.03, 340, 1180, heart(70, PASTEL["hong"]), rot=10))
# 23.03–27.83 · S1 kết, quay chậm — bé nhỏ xa, mặt y≈665–870, chân y≈1170 → câu hỏi phía trên, tên phía dưới
T = 27.83
E.append(el(23.4, T, 120, 360, paper('<div class="hand big">does your little one skate yet?</div>'), rot=-2, w=840))
E.append(el(24.2, T, 110, 1230, '<div class="script">golden hour with</div>', rot=-4))
E.append(el(24.7, T, 0, 1310, '<div class="title" style="font-size:150px">Zolie</div>', w=1080))
E.append(el(25.3, T, 800, 1250, heart(100, PASTEL["hong"]), rot=12))
E.append(el(25.6, T, 170, 1420, heart(64, PASTEL["bacha"]), rot=-14))

build(E, [], os.path.join(sys.argv[1], "overlay.html"))
