"""Thư viện đồ hoạ scrapbook pastel cho vlog gia đình + phụ đề từng cụm chữ.
Mỗi project viết graphics.py: from lib import *; E = [...]; build(E, PROJECT_DIR)"""
import json, os, glob, math, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
FONTS = os.path.join(ROOT, ".cache", "fonts")


def load_captions(transcript_path, lines_path, hide_before=0.0, total=None):
    """Ghép lời đã sửa chính tả (lines.txt, 1 dòng = 1 segment Whisper) vào mốc thời gian từng từ."""
    segs = json.load(open(transcript_path))
    fixed = [l.strip() for l in open(lines_path, encoding="utf-8") if l.strip()]
    assert len(fixed) == len(segs), f"lines.txt có {len(fixed)} dòng, transcript có {len(segs)} segment"
    caps = []
    for seg, text in zip(segs, fixed):
        ws, cw = seg["words"], text.split()
        n, m = len(cw), len(ws)
        timed = [(ws[i if n == m else min(m - 1, int(i * m / n))]["s"], ws[i if n == m else min(m - 1, int(i * m / n))]["e"], w)
                 for i, w in enumerate(cw)]
        chunk = []
        for k, (s, e, w) in enumerate(timed):
            chunk.append((s, e, w))
            if w[-1] in ",.:" or chunk[-1][1] - chunk[0][0] >= 0.42 or len(chunk) == 3 or k == len(timed) - 1:
                caps.append([round(chunk[0][0], 2), " ".join(x[2] for x in chunk).rstrip(",.:")])
                chunk = []
    end = total or (segs[-1]["end"] + 0.5)
    for i in range(len(caps)):
        nxt = caps[i + 1][0] if i + 1 < len(caps) else end
        caps[i].append(round(min(nxt, caps[i][0] + 1.6), 2))
    return [c for c in caps if c[0] >= hide_before]


def star(n, size=96, color="#fde9a8"):
    pts = []
    import math
    for i in range(10):
        r = 48 if i % 2 == 0 else 22
        a = math.pi / 2 + i * math.pi / 5
        pts.append(f"{50 + r * math.cos(a):.1f},{50 - r * math.sin(a):.1f}")
    return (f'<div class="star" style="width:{size}px;height:{size}px">'
            f'<svg viewBox="0 0 100 100"><polygon points="{" ".join(pts)}" fill="{color}" stroke="#8a6a52" stroke-width="2.5" stroke-linejoin="round"/></svg>'
            f'<span>{n}</span></div>')

def el(t0, t1, x, y, html, rot=0, w=None, cls=""):
    style = f"left:{x}px;top:{y}px;--r:{rot}deg;" + (f"width:{w}px;" if w else "")
    return f'<div class="el {cls}" data-t0="{t0}" data-t1="{t1}" style="{style}">{html}</div>'

def paper(inner, tape=True, cls="paper"):
    return f'<div class="{cls}">' + ('<i class="tape"></i>' if tape else "") + inner + "</div>"

R = lambda t, inner, cls="": f'<div class="rv {cls}" data-t="{t}">{inner}</div>'
S = lambda t, inner: f'<span class="strike" data-t="{t}">{inner}</span>'
H = lambda t, inner: f'<span class="hl" data-t="{t}">{inner}</span>'


# ===== Helper cho style kết hợp theo bối cảnh =====
PASTEL = {"hong": "#f7c6c7", "bacha": "#cdeee0", "troi": "#cfe6fb", "bo": "#fde9a8"}

def heart(size=90, color="#f7c6c7"):
    return (f'<div class="heart"><svg width="{size}" height="{size}" viewBox="0 0 24 24"><path d="M12 21s-7.5-4.6-9.6-9.1C.9 8.6 3 5 6.6 5'
            f'c2.1 0 3.6 1.2 4.4 2.6C11.8 6.2 13.3 5 15.4 5 19 5 21.1 8.6 19.6 11.9 17.5 16.4 12 21 12 21z" fill="{color}" stroke="#fff" stroke-width="1.2"/></svg></div>')

def pov(text):
    """S5: chữ kiểu POV trên nền kem (dùng <br> để xuống dòng)."""
    return f'<div class="pov"><span>{text}</span></div>'

def glist(items, t0=None, step=0.35):
    """S3: danh sách đánh số tròn pastel. items = ["...", ...]; t0 = mốc hiện dòng đầu (None = hiện cùng thẻ)."""
    cols = list(PASTEL.values())
    rows = []
    for i, txt in enumerate(items):
        row = f'<div class="gnum" style="background:{cols[i % 4]}">{i + 1}</div>{txt}'
        rows.append(R(t0 + i * step, row, "grow") if t0 is not None else f'<div class="grow">{row}</div>')
    return '<div class="glist">' + "".join(rows) + "</div>"


def _ff(name, pat, weight, style="normal"):
    hits = glob.glob(f"{FONTS}/*/**/files/{pat}", recursive=True)
    if not hits:
        sys.exit(f"Thiếu font {pat} — chạy bash setup.sh")
    return (f"@font-face{{font-family:'{name}';src:url('file://{hits[0]}') format('woff2');"
            f"font-weight:{weight};font-style:{style};}}")


def build(E, caps, out_html):
    fonts = "".join(_ff(n, f"{fam}-{sub}-{w}-{st}.woff2", w, st)
                    for n, fam, w, st in [("Fraunces", "fraunces", 800, "normal"), ("Fraunces", "fraunces", 700, "normal"),
                                          ("Fraunces", "fraunces", 600, "italic"), ("Dancing", "dancing-script", 600, "normal"),
                                          ("Hand", "patrick-hand", 400, "normal"), ("Mono", "ibm-plex-mono", 500, "normal"),
                                          ("Baloo", "baloo-2", 800, "normal"), ("Baloo", "baloo-2", 700, "normal"),
                                          ("Cormorant", "cormorant-garamond", 500, "normal"), ("Cormorant", "cormorant-garamond", 500, "italic"),
                                          ("Montserrat", "montserrat", 700, "normal")]
                    for sub in ("vietnamese", "latin"))
    css = fonts + """
    html,body{margin:0;width:1080px;height:1920px;background:transparent;overflow:hidden}
    *{box-sizing:border-box}
    .el{position:absolute;opacity:0;transform-origin:50% 40%;will-change:transform}
    .hook{width:1080px}
    .title{font-family:Fraunces;font-weight:800;font-size:132px;line-height:1;color:#fffaf3;text-align:center;
      -webkit-text-stroke:3px #e39aa3;paint-order:stroke fill;text-shadow:0 6px 20px rgba(190,110,120,.55),0 2px 4px rgba(90,70,54,.3);letter-spacing:-2px}
    .script{font-family:Dancing;font-weight:600;font-size:64px;color:#fff;text-shadow:0 0 3px rgba(170,100,110,.9),0 2px 10px rgba(150,90,100,.6)}
    .paper{position:relative;background:#fffaf3;padding:34px 38px 30px;border-radius:18px;
      box-shadow:0 12px 28px rgba(120,90,80,.18),0 2px 4px rgba(120,90,80,.10);
      background-image:repeating-linear-gradient(0deg,rgba(120,100,60,.035) 0 2px,transparent 2px 5px)}
    .paper.torn{clip-path:polygon(0 3%,6% 0,14% 2%,22% 0,31% 3%,40% 1%,52% 3%,61% 0,72% 2%,83% 0,92% 3%,100% 1%,99% 96%,92% 100%,81% 97%,70% 100%,58% 97%,47% 100%,36% 97%,24% 100%,13% 97%,4% 100%,0 97%)}
    .tape{position:absolute;top:-24px;left:50%;width:150px;height:46px;margin-left:-75px;transform:rotate(-4deg);
      background:rgba(247,198,199,.85);box-shadow:0 1px 3px rgba(0,0,0,.12)}
    .sticky{position:relative;background:#fff3c9;border-radius:14px;padding:40px 40px 26px;
      background-image:repeating-linear-gradient(180deg,transparent 0 63px,rgba(150,190,230,.35) 63px 65px);
      box-shadow:0 12px 28px rgba(120,90,80,.18)}
    .sticky .row{display:flex;align-items:center;gap:14px;height:66px}
    .mono{font-family:Mono;font-weight:500;font-size:30px;color:#7a6656;letter-spacing:1px;text-transform:lowercase}
    .hand{font-family:Hand;font-size:46px;color:#5a4636;line-height:1.15}
    .hand.big{font-size:60px}
    .serif{font-family:Fraunces;font-weight:700;font-size:72px;color:#5a4636;line-height:1.05}
    .red{color:#e08a8a}
    .num{font-family:Fraunces;font-weight:800;font-size:150px;line-height:1}
    .num.grey{color:#a89a8c}.num.red{color:#e08a8a}
    .label{display:inline-block;font-family:Mono;font-weight:500;font-size:34px;color:#5a4636;
      background:#fde9a8;border-radius:999px;
      padding:8px 26px;box-shadow:0 6px 14px rgba(120,90,80,.15)}
    .label.lg{font-size:40px;padding:10px 26px}
    .paper .label{font-size:30px;padding:4px 14px;margin-bottom:8px;box-shadow:none}
    .hdr{display:flex;align-items:center;gap:6px}
    .star{position:relative;flex:none;filter:drop-shadow(0 4px 6px rgba(0,0,0,.25))}
    .star svg{width:100%;height:100%}
    .star span{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;
      font-family:Hand;font-size:46px;color:#5a4636;padding-top:4px}
    .sticky .star span{font-size:34px}
    .tick{font-family:Hand;font-size:44px;color:#5fae8c}
    .cross{font-family:Hand;font-size:44px;color:#e08a8a}
    .strike{position:relative;display:inline-block}
    .strike::after{content:"";position:absolute;left:-4%;top:52%;height:7px;width:108%;background:#e08a8a;border-radius:4px;
      transform-origin:0 50%;transform:scaleX(var(--s,0)) rotate(-2deg)}
    .hl{position:relative;display:inline-block;z-index:0}
    .hl::before{content:"";position:absolute;left:-6px;right:-6px;bottom:4%;height:46%;background:rgba(253,233,168,.95);z-index:-1;
      transform-origin:0 50%;transform:scaleX(var(--s,0))}
    .rv{opacity:0}

    /* ===== Style kết hợp theo bối cảnh (xem style/edit-style.md) ===== */
    /* S5 POV / trend: chữ trên nền kem bo góc */
    .pov{text-align:center}
    .pov span{display:inline;font-family:Baloo;font-weight:800;font-size:70px;line-height:1.45;color:#5a4636;background:#fffaf3;
      padding:6px 22px;border-radius:14px;box-decoration-break:clone;-webkit-box-decoration-break:clone}
    .count{font-family:Mono;font-weight:500;font-size:30px;color:#fff;background:rgba(0,0,0,.35);border-radius:999px;padding:8px 22px}
    /* S4 góc nhìn của bé: chữ tròn viền hồng + bong bóng thoại */
    .pop{font-family:Baloo;font-weight:800;font-size:128px;line-height:.95;color:#fff;-webkit-text-stroke:10px #f19aa6;paint-order:stroke fill;
      text-align:center;text-shadow:0 8px 0 rgba(241,154,166,.45)}
    .pop.sm{font-size:84px;-webkit-text-stroke:8px #f19aa6}
    .bubble{position:relative;background:#fff;border-radius:46px;padding:18px 38px;font-family:Baloo;font-weight:800;font-size:62px;color:#5a4636;
      box-shadow:0 10px 24px rgba(0,0,0,.18)}
    .bubble::after{content:"";position:absolute;left:70px;bottom:-34px;border:22px solid transparent;border-top:30px solid #fff}
    .bubble.r::after{left:auto;right:70px}
    .outline{font-family:Baloo;font-weight:800;font-size:62px;color:#fff;-webkit-text-stroke:6px #5a4636;paint-order:stroke fill}
    /* S3 cẩm nang: thẻ tiêu đề, danh sách số tròn, nhãn địa điểm */
    .guide{font-family:Baloo;font-weight:800;font-size:96px;line-height:1;color:#5a4636;background:#fffaf3;border-radius:28px;
      padding:26px 36px 16px;box-shadow:0 14px 30px rgba(120,90,80,.25);text-align:center}
    .guide b{background:linear-gradient(transparent 55%,#fde9a8 55%)}
    .glist{background:#fffaf3;border-radius:28px;padding:22px 34px;box-shadow:0 14px 30px rgba(120,90,80,.25)}
    .grow{display:flex;align-items:center;gap:20px;font-family:Baloo;font-weight:700;font-size:48px;color:#5a4636;height:84px}
    .gnum{width:66px;height:66px;flex:none;border-radius:50%;display:flex;align-items:center;justify-content:center;font-family:Baloo;font-weight:800;font-size:40px}
    .loc{font-family:Baloo;font-weight:700;font-size:38px;color:#5a4636;background:#cdeee0;border-radius:999px;padding:10px 30px;white-space:nowrap}
    /* S2 điện ảnh: chữ nghiêng mảnh, ngày tháng giãn chữ */
    .cine{font-family:Fraunces;font-style:italic;font-weight:600;font-size:92px;color:#fff8ec;text-shadow:0 2px 18px rgba(60,40,20,.55);text-align:center}
    .cine.sm{font-size:60px}
    .cinem{font-family:Mono;font-weight:500;font-size:30px;color:#fff3e0;letter-spacing:8px;text-align:center;text-shadow:0 0 3px rgba(60,40,20,.85),0 1px 10px rgba(60,40,20,.7)}
    .vignette{width:1080px;height:1920px;background:radial-gradient(ellipse at center,transparent 55%,rgba(40,25,10,.35) 100%)}
    /* S1 nhật ký pastel: chữ ký tên bé + trái tim */
    .heart svg{display:block;filter:drop-shadow(0 4px 6px rgba(120,90,80,.25))}
    .flash{width:1080px;height:1920px;background:#fffaf3}
        #cap{position:absolute;left:70px;top:1240px;font-family:Fraunces;font-style:italic;font-weight:600;font-size:58px;color:#fffaf3;
      text-shadow:0 2px 3px rgba(90,70,54,.55),0 0 16px rgba(90,70,54,.35);white-space:nowrap}
    /* Kiểu Tiny Snaps Studio: serif mảnh, chữ in hoa giãn + chữ nghiêng vàng gold, không khung/sticker */
    .ts{font-family:Cormorant;font-weight:500;font-size:96px;line-height:1.02;letter-spacing:6px;text-transform:uppercase;
      color:#f4f1ea;text-align:center;text-shadow:0 2px 4px rgba(49,43,34,.8),0 0 22px rgba(49,43,34,.7),0 0 44px rgba(49,43,34,.45)}
    .ts.sm{font-size:58px;letter-spacing:5px}
    .tsi{font-family:Cormorant;font-style:italic;font-weight:500;font-size:80px;line-height:1.1;color:#e6d3a0;text-align:center;
      text-shadow:0 2px 4px rgba(49,43,34,.85),0 0 18px rgba(49,43,34,.75),0 0 40px rgba(49,43,34,.5)}
    .tsi.sm{font-size:62px}
    /* Kiểu chữ TikTok của kênh: chữ trắng đậm trên nền đỏ bo góc, mỗi dòng một khối */
    .tk{font-family:Montserrat,'Noto Color Emoji';font-weight:700;font-size:80px;line-height:1.32;text-align:center;letter-spacing:-.5px}
    .tk span{background:#e8413e;color:#fff;padding:2px 26px 8px;border-radius:20px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
    .tk.sm{font-size:60px}
    """

    js = """
    const CAPS=%s;
    const els=[...document.querySelectorAll('.el')];
    const ease=x=>1-Math.pow(1-x,3);
    const back=x=>{const c1=1.70158,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
    const cl=x=>Math.max(0,Math.min(1,x));
    window.setT=function(t){
      for(const e of els){
        const t0=+e.dataset.t0,t1=+e.dataset.t1;
        if(t<t0-0.01||t>t1+0.01){e.style.opacity=0;continue}
        if(e.classList.contains('static')){e.style.opacity=1;e.style.transform='none';continue}
        if(e.classList.contains('soft')){const k=Math.min(cl((t-t0)/0.6),cl((t1-t)/0.5));e.style.opacity=k;e.style.transform=`translateY(${(1-ease(cl((t-t0)/0.8)))*14}px)`;continue}
        if(e.classList.contains('fade')){e.style.opacity=Math.min(cl((t-t0)/0.25),cl((t1-t)/0.25));e.style.transform='none';continue}
        const a=cl((t-t0)/0.32), b=cl((t1-t)/0.22);
        const sc=(a<1?0.82+0.18*back(a):1)*(b<1?0.94+0.06*b:1);
        const wob=Math.sin((t-t0)*1.6)*0.6;
        e.style.opacity=Math.min(ease(a),b);
        e.style.transform=`translateY(${(1-ease(a))*24}px) rotate(calc(var(--r) + ${wob+(1-ease(a))*-4}deg)) scale(${sc})`;
        for(const r of e.querySelectorAll('.rv')){
          const p=cl((t-(+r.dataset.t))/0.28);
          r.style.opacity=ease(p); r.style.transform=`translateY(${(1-ease(p))*18}px) scale(${0.9+0.1*back(p)})`;
        }
        for(const s of e.querySelectorAll('.strike,.hl')){
          s.style.setProperty('--s',ease(cl((t-(+s.dataset.t))/0.35)));
        }
      }
      const cap=document.getElementById('cap');
      const c=CAPS.find(c=>t>=c[0]&&t<c[2]);
      if(c){const p=cl((t-c[0])/0.12);cap.textContent=c[1];cap.style.opacity=p;cap.style.transform=`translateY(${(1-p)*10}px)`}
      else cap.style.opacity=0;
    };
    """ % json.dumps(caps, ensure_ascii=False)

    html = f"""<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head>
<body>{''.join(E)}<div id="cap"></div><script>{js}</script></body></html>"""
    open(out_html, "w").write(html)
    print(len(E), "elements,", len(caps), "captions ->", out_html)


def tk(text, sm=False):
    """Chữ kiểu TikTok của kênh (trắng trên nền đỏ bo góc). Xuống dòng bằng <br>."""
    return f'<div class="tk{" sm" if sm else ""}"><span>{text}</span></div>'
