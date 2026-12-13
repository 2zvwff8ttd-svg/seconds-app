# 固定用リールの効果音（外部の音源は使わず、その場で合成する）。出来事の時刻は explainer.html が書き出す
import math, random, struct, wave, sys, json
SR = 48000
E = json.load(open(sys.argv[2])); DUR = E['duration']
buf = [0.0] * int(SR * DUR)
random.seed(11)
def add(t, samples):
    i0 = int(t * SR)
    for k, v in enumerate(samples):
        if 0 <= i0 + k < len(buf): buf[i0 + k] += v
def env(n, a, d): return [min(1, (k / SR) / a) * math.exp(-(k / SR) / d) for k in range(n)]
def click(f=1900, amp=0.13, ms=20):
    n = int(SR * ms / 1000); e = env(n, 0.0008, 0.007); prev = 0; out = []
    for k in range(n):
        prev = 0.6 * prev + 0.4 * random.uniform(-1, 1)
        out.append(amp * e[k] * (0.6 * prev + 0.4 * math.sin(2 * math.pi * f * k / SR)))
    return out
def tone(f, amp, ms, a=0.003, d=0.1, f2=None):
    n = int(SR * ms / 1000); e = env(n, a, d); ph = 0; out = []
    for k in range(n):
        ff = f if f2 is None else f + (f2 - f) * k / n
        ph += 2 * math.pi * ff / SR; out.append(amp * e[k] * math.sin(ph))
    return out
def whoosh(amp, ms, lo=0.85):
    n = int(SR * ms / 1000); out = []; prev = 0
    for k in range(n):
        x = k / n; a = math.sin(math.pi * x) ** 2; prev = lo * prev + (1 - lo) * random.uniform(-1, 1)
        out.append(amp * a * prev * 3)
    return out
for t in E['taps']: add(t, click())
for t in E['thump']: add(t + 0.0, tone(70, 0.36, 200, 0.002, 0.06))
for t in E['lit']: add(t, whoosh(0.10, 420))
for t in E['ticks']: add(t, click(1500, 0.10, 18)); add(t + 0.02, tone(520, 0.05, 160, 0.004, 0.06, 640))
for t in E['ding']: add(t, tone(880, 0.09, 220, 0.003, 0.07))
for t in E['chime']: add(t, tone(988, 0.13, 500, 0.004, 0.14)); add(t + 0.1, tone(1319, 0.11, 600, 0.004, 0.18))
for t in E['swish']: add(t, whoosh(0.05, 260, 0.9))
peak = max(abs(x) for x in buf) or 1; g = 0.8 / peak if peak > 0.8 else 1
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes(b''.join(struct.pack('<hh', int(x * g * 32767), int(x * g * 32767)) for x in buf))
print('ok', round(peak, 3))
