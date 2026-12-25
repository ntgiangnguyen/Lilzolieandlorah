"""Bé ngủ dậy đi tìm quà Santa — v3: nhịp nhanh, có câu bé nói (phụ đề tiếng Anh dịch sát lời gốc), không tên, không ngày.
Vị trí mặt (y, khung 1920) dò theo từng cảnh, ghi ở comment. Chạy: python3 graphics.py <work_dir>"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "pipeline", "gfx"))
from lib import *

E = []
def sub(t0, t1, y, text, size=58):
    E.append(el(t0, t1, 40, y, f'<div class="outline" style="text-align:center;font-size:{size}px">{text}</div>', w=1000))

# 0–2.7 HOOK · bé cầm hộp búp bê — mặt y≈360–780 → tiêu đề trên đầu gối, phụ đề dưới
E.append(el(-1, 2.7, 0, 1200, '<div class="pop">SANTA<br>CAME! 🎅</div>', w=1080, cls="static"))
sub(0.25, 2.7, 1600, '“I got a mermaid!!” 🧜‍♀️')                       # "Con có mermaids! Trời ơi"
E.append(el(0.3, 2.7, 70, 980, heart(80, PASTEL["hong"]), rot=-12))
# 2.7–4.7 thư gửi Santa — thư y≈100–1300
E.append(el(2.8, 4.7, 140, 1430, paper('<div class="hand big">first, a letter</div><div class="hand big">to Santa ✉️</div>'), rot=-3, w=800))
# 4.7–12.9 nói chuyện với Santa (nguyên câu, tăng tốc 1.5×) — mặt y≈360–900
sub(4.8, 12.9, 1480, '& a little chat with Santa 🎅', 60)
# 12.9–18.8 sáng hôm sau, bé kể chuyện — mặt cận y≈300–1300 → chữ dưới y≈1560
sub(13.00, 14.80, 1560, 'rise &amp; shine ☀️', 64)
sub(14.90, 18.80, 1540, '“They squeezed down the chimney…<br>right to our window!” 🎅')  # "Tụi nó nhảy chui từ ống khói xuống cửa sổ"
# 18.8–20.2 xuống cầu thang — không chữ
# 20.2–22.6 chạy lên cầu thang (quay lưng) → chữ trên y≈380
sub(20.30, 22.60, 380, 'where are the gifts? 👀', 64)
# 22.6–24.5 giường bé — mặt y≈480–660 bên phải → sàn y≈1450
sub(23.60, 24.50, 1450, '“Nope!”', 70)                                   # "Nope"

# 24.5–27.4 hành lang — câu bé hỏi (nguyên câu)
sub(25.5, 27.4, 400, '“Where did Santa hide the gifts?” 🎁', 62)   # "Ông già Noel giấu ở đâu rồi?"
# 26.5–30.5 phát hiện quà (quay chậm) — mặt y≈780–1000 → chữ trên quần y≈1380
E.append(el(27.60, 31.40, 0, 1380, '<div class="pop" style="font-size:110px">FOUND IT!</div>', w=1080))
E.append(el(27.90, 31.40, 860, 1280, heart(70, PASTEL["hong"]), rot=10))
# 30.5–35.2 mẹ hỏi — mặt y≈180–600 → phụ đề y≈1500
sub(31.60, 33.60, 1500, 'Mom: “Is this the gift you asked Santa for?”')  # "Đúng cái quà hôm bữa con gửi ông Noel không?"
sub(33.70, 34.50, 1500, '“Yes!”', 70)                                    # "Dạ"
sub(34.60, 36.10, 1500, 'Mom: “Oh my, how wonderful!”')                  # "Trời ơi, hay vậy ta"
# 35.2–38.2 mở quà — lời mẹ phần 1
E.append(el(36.20, 39.10, 120, 1480, paper('<div class="hand big">you may outgrow</div><div class="hand big">believing in Santa one day…</div>'), rot=-2, w=840))
# 38.2–41.7 bé cầm thư Santa — mặt y≈360–860 → phụ đề y≈1560
sub(39.20, 41.00, 1560, '“I can read now!”', 64)                         # "Con biết đọc"
sub(41.10, 42.60, 1560, '“Let me read it!”', 64)                         # "Để con đọc thử"
# 41.7–46.3 bé nhỏ — mặt y≈480–1220 → y≈1480
sub(42.70, 47.20, 1480, 'little sis: “Thank you, Santa!” 🎅')            # "Cảm ơn ... ông già Noel"
# 46.3–49.1 cầu thang — mặt chị y≈100–400 → y≈1550
sub(47.30, 50.00, 1550, '“Santa knew I love puzzles!” 🧩')               # "Ông già ơi, biết là em thích đồ xếp hình"
# 49.1–54.8 khoe với bà — mặt bà y≈200–550, đầu bé y≈700–1100 → y≈1450
sub(50.10, 52.70, 1450, '“Grandma! Santa gave me this!” 🎁')              # bé khoe quà ông già Noel cho
sub(53.00, 55.70, 1450, 'Grandma: “Oh my goodness!”')                    # "Trời ơi"
# Che mặt bà ngoại bằng sticker 🎅 — tâm mặt (x,y khung 1080x1920) dò theo thời gian trong cảnh 15 (bắt đầu 43.9s);
# trước 46.9s chỉ thấy lưng/tóc bà ở mép trên. Nội suy tuyến tính, đổi vị trí mỗi 1/15 s.
K = [(1.9, 150, 0), (2.25, 110, 15), (2.45, 260, 20), (2.6, 420, 20), (2.77, 600, 40), (3.27, 667, 100), (3.5, 600, 150), (3.77, 640, 220), (4.27, 833, 235), (4.77, 822, 285), (5.27, 783, 320), (5.7, 783, 320)]
S0, R = 50.0, 265   # R = nửa cỡ sticker
def at(t):
    for (a, x0, y0), (b, x1, y1) in zip(K, K[1:]):
        if a <= t <= b:
            f = (t - a) / (b - a); return x0 + f * (x1 - x0), y0 + f * (y1 - y0)
t = K[0][0]
while t < K[-1][0]:
    x, y = at(t)
    E.append(el(S0 + t, S0 + t + 1/15 + 0.01, x - R, y - R, f'<div style="font-family:\'Noto Color Emoji\';font-size:{2*R*0.82:.0f}px;line-height:{2*R}px;width:{2*R}px;text-align:center">🎅</div>', cls="static"))
    t += 1/15
# 54.8–58.07 kết · hai chị em — mặt y≈360–780 → thẻ dưới (lời mẹ phần 2)
T = 58.97
E.append(el(55.90, T, 120, 1420, paper('<div class="hand big">…but you\'ll always be</div><div class="hand big">my little girls ❤️</div>'), rot=-2, w=840))
E.append(el(56.40, T, 860, 1360, heart(80, PASTEL["hong"]), rot=12))
E.append(el(56.60, T, 110, 1680, heart(60, PASTEL["bacha"]), rot=-14))

build(E, [], os.path.join(sys.argv[1], "overlay.html"))
