"""Nhà Noel chủ đề Disney — 1505 N Valley St, Burbank. Chữ kiểu TikTok của kênh (trắng trên nền đỏ), chỉ thông tin.
Chụp hình với Santa & Mickey, donation $10: theo chủ kênh (đi tận nơi). Chủ đề Disney: Spectrum News, Narcity.
Không ghi giờ mở cửa (nguồn không rõ năm), không ghi tên chủ nhà.
Chạy: python3 graphics.py <work_dir>"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "pipeline", "gfx"))
from lib import *

E = []
def t(t0, t1, y, text, sm=False, cls="soft"):
    E.append(el(t0, t1, 0, y, tk(text, sm), w=1080, cls=cls))

# 0–3 HOOK — Santa (trái, y≈850–1150) + Mickey ở cửa (y≈780–1250) → chữ trên y≈350
E.append(el(-1, 3.0, 0, 350, '<div class="tk" style="font-size:68px"><span>The BEST Christmas house<br>in Burbank?! 🎄</span></div><div class="tk sm" style="margin-top:14px"><span>Meet Santa &amp; Mickey here!</span></div>', w=1080, cls="static"))
# 3–6 nhà sọc màu ở trên, cây cỏ dưới → địa chỉ y≈1350
t(3.1, 6.0, 1350, "📍 1505 N Valley St,<br>Burbank, CA 91505", sm=True)
# 6–9.5 Mermaid Cove — biển "Happy Holidays" trên, tượng giữa → chữ y≈1250
t(6.2, 9.5, 1250, "✨ A Disney-themed<br>Christmas wonderland", sm=True)
# 15.5–18.5 Santa ngồi y≈900–1300 → chữ y≈350
t(15.6, 18.5, 350, "📸 Photos with<br>Santa &amp; Mickey", sm=True)
# 18.5–21.7 Mickey ra cửa y≈800–1300 → chữ dưới, trên sân y≈1450
t(18.6, 21.7, 1450, "💵 $10 donation required", sm=True)
# 25.2–28.4 kết — Mickey vẫy tay y≈800–1300
T = 28.4
t(25.4, T, 350, "Save this for<br>a family night! 🎄", sm=True)
t(25.9, T, 1450, "📍 1505 N Valley St, Burbank", sm=True)

build(E, [], os.path.join(sys.argv[1], "overlay.html"))
