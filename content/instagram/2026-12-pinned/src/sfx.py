# 寸劇の効果音（キーを打つ音・送信・既読・ボタン・通知）を、外部の音源を使わずに合成する
import math, random, struct, wave, sys, json
SR = 48000
E = json.load(open(sys.argv[2]))  # skit.html から書き出した出来事の時刻
DUR = E['duration']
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

for t in E['type']: add(t + random.uniform(-0.005, 0.005), click(random.uniform(1700, 2300), random.uniform(0.09, 0.13)))
for t in E['del']: add(t, click(1400, 0.10, 16))
for t in E.get('cand', []): add(t, click(2400, 0.10, 14))
for t in E['send']: add(t, tone(420, 0.22, 90, 0.002, 0.04, 860))
for t in E['reads']: add(t, tone(1250, 0.05, 40, 0.002, 0.012))
add(E['hook'], tone(95, 0.30, 220, 0.004, 0.08)) if E.get('hook') is not None else None                  # 冒頭「でも実は」
for t in E['lines']: add(t, tone(620, 0.07, 60, 0.002, 0.02))
add(E['all'], tone(110, 0.26, 260, 0.004, 0.09))                   # 全員、暇だった
add(E['press'], tone(70, 0.38, 200, 0.002, 0.06))                  # 🔥を押す
add(E['lit'], whoosh(0.10, 420))                                   # 炎が広がる
add(E['notif'], tone(988, 0.15, 500, 0.004, 0.14)); add(E['notif'] + 0.11, tone(1319, 0.13, 600, 0.004, 0.18))  # 通知の音
add(E['notifTap'], click(1800, 0.13, 20))
add(E['joinTap'], click(1800, 0.14, 20))                           # 行ける！を押す
add(E['chatTap'], click(1800, 0.13, 20))                           # チャットを開く
for t in E['msgs']: add(t, tone(740, 0.12, 120, 0.003, 0.05, 990))  # メッセージが届く
peak = max(abs(x) for x in buf) or 1
g = 0.8 / peak if peak > 0.8 else 1
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes(b''.join(struct.pack('<hh', int(x * g * 32767), int(x * g * 32767)) for x in buf))
print('ok', peak)
