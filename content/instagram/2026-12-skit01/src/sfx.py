# 寸劇の効果音（キーを打つ音・送信・既読・ボタン・通知）を、外部の音源を使わずに合成する
import math, random, struct, wave, sys
SR = 48000
DUR = 40.5
buf = [0.0] * int(SR * DUR)
random.seed(7)
def add(t, samples):
    i0 = int(t * SR)
    for k, v in enumerate(samples):
        if 0 <= i0 + k < len(buf): buf[i0 + k] += v
def env(n, a=0.002, d=0.05):
    out = []
    for k in range(n):
        x = k / SR
        out.append(min(1, x / a) * math.exp(-x / d))
    return out
def click(f=2000, amp=0.12, ms=18):
    n = int(SR * ms / 1000); e = env(n, 0.0008, 0.006); prev = 0
    out = []
    for k in range(n):
        noise = random.uniform(-1, 1); prev = 0.6 * prev + 0.4 * noise  # 少しこもらせる
        out.append(amp * e[k] * (0.6 * prev + 0.4 * math.sin(2 * math.pi * f * k / SR)))
    return out
def tone(f, amp, ms, a=0.003, d=0.1, f2=None):
    n = int(SR * ms / 1000); e = env(n, a, d); ph = 0; out = []
    for k in range(n):
        ff = f if f2 is None else f + (f2 - f) * k / n
        ph += 2 * math.pi * ff / SR; out.append(amp * e[k] * math.sin(ph))
    return out
def whoosh(amp, ms):
    n = int(SR * ms / 1000); out = []; prev = 0
    for k in range(n):
        x = k / n; a = math.sin(math.pi * x) ** 2
        noise = random.uniform(-1, 1); prev = 0.85 * prev + 0.15 * noise
        out.append(amp * a * prev * 3)
    return out

CHAT = [  # 打ち始め, 1文字の秒, 文字数, 消し始め, 1文字消す秒, 送信
    (2.9, 0.11, 9, None, None, 4.15),
    (8.6, 0.16, 4, 10.9, 0.11, None),
    (13.7, 0.14, 3, 15.6, 0.12, None),
    (18.3, 0.08, 20, 21.6, 0.04, None),
]
for (ta, per, n, da, dper, send) in CHAT:
    for i in range(n): add(ta + i * per + random.uniform(-0.01, 0.01), click(random.uniform(1700, 2300), random.uniform(0.09, 0.13)))
    if da:
        for j in range(n): add(da + j * dper, click(1400, 0.10, 16))
    if send: add(send, tone(420, 0.22, 90, 0.002, 0.04, 860))
for r in [4.6, 4.9, 5.15, 5.4, 5.7, 5.95, 6.3, 6.7]: add(r, tone(1250, 0.05, 40, 0.002, 0.012))
add(1.0, tone(95, 0.30, 220, 0.004, 0.08))                       # 冒頭「でも実は」
for a in [24.35, 25.05, 25.75, 26.45, 27.15]: add(a, tone(620, 0.07, 60, 0.002, 0.02))
add(28.6, tone(110, 0.26, 260, 0.004, 0.09))                      # 全員、暇だった
add(30.8 + 0.8, tone(70, 0.38, 200, 0.002, 0.06))                 # 🔥を押す
add(30.8 + 0.95, whoosh(0.10, 420))                               # 炎が広がる
J = 30.8 + 107 / 30
add(J + 1.0, click(1800, 0.14, 20))                                # 行ける！を押す
add(J + 1.15, tone(880, 0.16, 650, 0.004, 0.18)); add(J + 1.15, tone(1320, 0.10, 650, 0.004, 0.14))
peak = max(abs(x) for x in buf) or 1
g = 0.8 / peak if peak > 0.8 else 1
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes(b''.join(struct.pack('<hh', int(x * g * 32767), int(x * g * 32767)) for x in buf))
print('ok', peak)
