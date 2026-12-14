# 第1話の効果音（外部の音源は使わず、その場で合成する）
import math, random, struct, wave, sys, json
SR = 48000
E = json.load(open(sys.argv[2])); DUR = E['duration']
buf = [0.0] * int(SR * DUR); random.seed(5)
def add(t, xs):
    i0 = int(t * SR)
    for k, v in enumerate(xs):
        if 0 <= i0 + k < len(buf): buf[i0 + k] += v
def env(n, a, d): return [min(1, (k / SR) / a) * math.exp(-(k / SR) / d) for k in range(n)]
def tone(f, amp, ms, a=0.003, d=0.1, f2=None):
    n = int(SR * ms / 1000); e = env(n, a, d); ph = 0; out = []
    for k in range(n):
        ff = f if f2 is None else f + (f2 - f) * k / n
        ph += 2 * math.pi * ff / SR; out.append(amp * e[k] * math.sin(ph))
    return out
def whoosh(amp, ms, lo=0.9):
    n = int(SR * ms / 1000); out = []; prev = 0
    for k in range(n):
        x = k / n; a = math.sin(math.pi * x) ** 2; prev = lo * prev + (1 - lo) * random.uniform(-1, 1)
        out.append(amp * a * prev * 3)
    return out
for t in E['notifs']: add(t, tone(988, 0.15, 500, 0.004, 0.14)); add(t + 0.11, tone(1319, 0.12, 600, 0.004, 0.18))   # 通知の音
for t in E['msgs']: add(t, tone(760, 0.11, 110, 0.003, 0.05, 1010))                                                 # メッセージが届く音
for a, b in E['typing']:                                                                                              # 「入力中…」のかすかな音
    t = a + 0.05
    while t < b - 0.1: add(t, tone(520, 0.025, 50, 0.003, 0.02)); t += 0.22
for t in E['swish']: add(t, whoosh(0.05, 260))
t0 = E['riser']; n = int(SR * 1.4)                                                                                   # 最後の「つづく」に向かう、低い音の盛り上がり
add(t0, [0.10 * math.sin(math.pi * (k / n)) ** 2 * math.sin(2 * math.pi * (110 + 70 * (k / n)) * (k / SR)) for k in range(n)])
add(E['end'], tone(82, 0.22, 700, 0.005, 0.25))
peak = max(abs(x) for x in buf) or 1; g = 0.8 / peak if peak > 0.8 else 1
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes(b''.join(struct.pack('<hh', int(x * g * 32767), int(x * g * 32767)) for x in buf))
print('ok', round(peak, 3))
