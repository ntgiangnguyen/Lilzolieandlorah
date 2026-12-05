"""Nhạc nền tự sáng tác bằng tổng hợp âm thanh (không dùng mẫu hay bài có sẵn → không dính bản quyền).
Nhạc cụ: ukulele (Karplus-Strong), chuông glockenspiel (sine cộng hưởng), bass sine, shaker + kick nhẹ.
Giai điệu sinh ngẫu nhiên có kiểm soát (theo seed) trên thang ngũ cung trưởng, motif lặp A A' B A.

usage: python3 music.py <out.wav> <duration_s> [--bpm 100] [--key C] [--seed 1] [--mood bright|calm] [--bells 1.0]
  calm: nhịp gảy thưa, giai điệu thưa do ukulele cao chơi, kick/shaker rất nhẹ. --bells: độ to tiếng chuông (0 = tắt).
Bài kết thúc bằng hợp âm chủ ngân dài, nốt cuối rơi vào khoảng 2s trước khi hết.
"""
import argparse, math, wave
import numpy as np

SR = 44100
NOTE = {"C": 0, "C#": 1, "D": 2, "D#": 3, "E": 4, "F": 5, "F#": 6, "G": 7, "G#": 8, "A": 9, "A#": 10, "B": 11}
MAJOR = [0, 2, 4, 5, 7, 9, 11]
PENTA = [0, 2, 4, 7, 9]


def hz(midi):
    return 440.0 * 2 ** ((midi - 69) / 12)


def pluck(freq, dur, rng, bright=0.5, decay=0.996):
    """Karplus-Strong, xử lý theo khối dài bằng 1 chu kỳ (vector hoá)."""
    n = int(dur * SR)
    p = max(2, int(round(SR / freq)))
    out = np.zeros(n + p + 1)
    burst = rng.uniform(-1, 1, p)
    # lọc thông thấp nhẹ cho tiếng mềm
    burst = np.convolve(burst, [bright, 1 - bright], mode="same")
    out[:p] = burst
    i = p
    while i < n + 1:
        j = min(i + p, n + 1)
        seg = out[i - p:j - p]
        seg2 = out[i - p + 1:j - p + 1] if j - p + 1 <= len(out) else seg
        out[i:j] = decay * 0.5 * (seg + seg2[:len(seg)])
        i = j
    y = out[:n]
    y *= np.minimum(1, np.arange(n) / (0.002 * SR))
    return y


def glock(freq, dur, amp=1.0):
    t = np.arange(int(dur * SR)) / SR
    env = np.exp(-t * 3.2) * np.minimum(1, t / 0.003)
    y = (np.sin(2 * np.pi * freq * t) + 0.35 * np.sin(2 * np.pi * freq * 2.76 * t) * np.exp(-t * 6)
         + 0.12 * np.sin(2 * np.pi * freq * 5.4 * t) * np.exp(-t * 12))
    return amp * y * env


def bass(freq, dur):
    t = np.arange(int(dur * SR)) / SR
    env = np.exp(-t * 2.0) * np.minimum(1, t / 0.01)
    return (np.sin(2 * np.pi * freq * t) + 0.25 * np.sin(4 * np.pi * freq * t)) * env


def kick():
    t = np.arange(int(0.25 * SR)) / SR
    f = 110 * np.exp(-t * 18) + 45
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 14)


def shaker(rng):
    n = int(0.07 * SR)
    x = rng.uniform(-1, 1, n)
    x = x - np.concatenate([[0], x[:-1]])  # thông cao
    t = np.arange(n) / SR
    return x * np.exp(-t * 60) * np.minimum(1, t / 0.004)


def lowpass(x, cutoff, taps=127):
    """FIR windowed-sinc, áp dụng 1 lần cho cả bus (nhanh hơn lọc từng nốt)."""
    fc = cutoff / SR
    n = np.arange(taps) - (taps - 1) / 2
    h = np.sinc(2 * fc * n) * np.hamming(taps)
    h /= h.sum()
    return np.stack([np.convolve(ch, h, mode="same") for ch in x])


def add(buf, sig, at, gain=1.0, pan=0.0):
    i = int(at * SR)
    if i >= buf.shape[1]:
        return
    j = min(buf.shape[1], i + len(sig))
    s = sig[:j - i] * gain
    buf[0, i:j] += s * math.sqrt(0.5 * (1 - pan))
    buf[1, i:j] += s * math.sqrt(0.5 * (1 + pan))


def chord_notes(root_pc, degree, key_pc):
    """Hợp âm ba trên bậc `degree` (0-based) của gam trưởng. Trả về pitch class."""
    sc = [(key_pc + m) % 12 for m in MAJOR]
    return [sc[degree % 7], sc[(degree + 2) % 7], sc[(degree + 4) % 7]]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out"); ap.add_argument("duration", type=float)
    ap.add_argument("--bpm", type=float, default=100); ap.add_argument("--key", default="C")
    ap.add_argument("--seed", type=int, default=1); ap.add_argument("--mood", default="bright")
    ap.add_argument("--bells", type=float, default=1.0)
    a = ap.parse_args()
    rng = np.random.default_rng(a.seed)
    key = NOTE[a.key]
    beat = 60 / a.bpm; bar = 4 * beat
    D = a.duration
    total = int((D + 0.5) * SR)
    uke = np.zeros((2, total)); bel = np.zeros((2, total)); low = np.zeros((2, total))

    progs = {"bright": [[0, 4, 5, 3], [0, 5, 3, 4], [3, 4, 0, 0]], "calm": [[0, 5, 3, 4], [3, 0, 4, 0], [0, 3, 5, 4]]}
    prog = progs[a.mood][rng.integers(0, len(progs[a.mood]))]
    nbars = max(4, int(math.floor((D - 2.2) / bar)))  # số ô nhịp có nhịp điệu; phần còn lại là hợp âm kết
    end_t = nbars * bar

    # voicing ukulele (G4 C4 E4 A4 kiểu reentrant) → chọn nốt gần nhất trong khoảng 60–72
    def voice(pcs):
        vs = []
        for base in (67, 60, 64, 69):
            cands = [m for m in range(58, 76) if m % 12 in pcs]
            vs.append(min(cands, key=lambda m: abs(m - base)))
        return vs

    strum = [(0, "D"), (1, "D"), (1.5, "U"), (2.5, "U"), (3, "D"), (3.5, "U")] if a.mood == "bright" else [(0, "D"), (2, "D"), (3, "U")]

    # motif giai điệu: nhịp + đường nét (bước trong thang ngũ cung)
    calm = a.mood == "calm"
    rhythms = [[0, 1, 1.5, 2, 3], [0, 0.5, 1, 2, 2.5, 3], [0, 1, 2, 2.5, 3.5], [0, 1.5, 2, 3]]
    if calm:
        rhythms = [[0, 2, 3], [0, 1.5, 2], [0, 2, 2.5], [0, 1, 2]]
    motifA = (rhythms[rng.integers(0, 4)], rng.integers(-2, 3, 8))
    motifB = (rhythms[rng.integers(0, 4)], rng.integers(-2, 3, 8))
    penta = sorted({(key + p) % 12 for p in PENTA})
    mel_range = [m for m in range(72, 86) if m % 12 in penta]

    cur = mel_range[len(mel_range) // 3]
    for b in range(nbars):
        t0 = b * bar
        deg = prog[b % 4]
        pcs = chord_notes(key, deg, key)
        vs = voice(pcs)
        # ukulele
        for pos, d in strum:
            order = vs if d == "D" else vs[::-1]
            g = (0.55 if d == "D" else 0.38) * (0.75 if calm else 1)
            for k, m in enumerate(order):
                add(uke, pluck(hz(m), 1.6, rng, bright=0.45), t0 + pos * beat + k * 0.012, g * 0.5, pan=-0.25)
        # bass
        root = 36 + 12 + (pcs[0] - 0) % 12
        root = root if root < 55 else root - 12
        add(low, bass(hz(root), 1.2 * beat * 2), t0, 0.55)
        add(low, bass(hz(root), beat * 1.5), t0 + 2.5 * beat, 0.35)
        # nhịp
        if b >= 1:
            for k in (0, 2):
                add(low, kick(), t0 + k * beat, 0.12 if calm else 0.35)
            for s in range(8):
                add(bel, shaker(rng), t0 + s * 0.5 * beat, (0.10 if s % 2 else 0.06) * (0.3 if calm else 1), pan=0.35)
        # giai điệu chuông: bắt đầu từ ô nhịp 2, theo cấu trúc A A B A
        if b >= 1:
            phrase = (b - 1) // 2 % 4
            rh, steps = motifB if phrase == 2 else motifA
            for i, pos in enumerate(rh):
                if b % 2 == 0 and i == len(rh) - 1 and phrase != 2:
                    continue  # để khoảng thở cuối câu
                idx = mel_range.index(min(mel_range, key=lambda m: abs(m - cur)))
                idx = int(np.clip(idx + steps[i % len(steps)] + (1 if phrase == 1 and i == 0 else 0), 0, len(mel_range) - 1))
                cur = mel_range[idx]
                if pos in (0, 2):  # phách mạnh: kéo về nốt hợp âm gần nhất
                    cands = [m for m in range(72, 88) if m % 12 in pcs]
                    cur = min(cands, key=lambda m: abs(m - cur))
                if a.bells > 0:
                    add(bel, glock(hz(cur), 1.4), t0 + pos * beat, 0.32 * a.bells, pan=0.3)
                if calm:  # giai điệu chính do ukulele cao chơi, mềm và ấm
                    add(uke, pluck(hz(cur - 12), 2.2, rng, bright=0.35, decay=0.997), t0 + pos * beat, 0.42, pan=0.2)

    # kết: hợp âm chủ ngân + nốt chuông chủ
    pcs = chord_notes(key, 0, key)
    for k, m in enumerate(voice(pcs)):
        add(uke, pluck(hz(m), 3.5, rng, bright=0.4, decay=0.998), end_t + k * 0.03, 0.4, pan=-0.25)
    add(low, bass(hz(48 + key if 48 + key < 55 else 36 + key), 3.0), end_t, 0.5)
    add(bel, glock(hz(min(mel_range, key=lambda m: abs(m - 79) if m % 12 == key else 99)), 3.0), end_t + 0.05, 0.35 * a.bells, pan=0.3)

    buf = lowpass(uke, 3200) + lowpass(bel, 9000) + low
    buf = buf[:, :int(D * SR)]
    fade = int(1.2 * SR)
    buf[:, -fade:] *= np.linspace(1, 0, fade) ** 1.5
    buf /= np.max(np.abs(buf)) + 1e-9
    buf *= 0.89
    pcm = (buf.T * 32767).astype("<i2")
    with wave.open(a.out, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    print(f"{a.out}: {D:.2f}s, {a.bpm} bpm, key {a.key}, mood {a.mood}, seed {a.seed}, {nbars} ô nhịp + hợp âm kết")


if __name__ == "__main__":
    main()
