import math, random, struct, wave
SR=48000; DUR=60.0
T_P,T_R,T_C,CDUR=29.5,41.5,45.5,8.4; T_END=T_C+CDUR+2.6
buf=[0.0]*int(SR*DUR); random.seed(3)
def add(t,xs,g=1.0):
    i0=int(t*SR)
    for k,v in enumerate(xs):
        if 0<=i0+k<len(buf): buf[i0+k]+=v*g
def env(n,a,d): return [min(1,(k/SR)/a)*math.exp(-(k/SR)/d) for k in range(n)]
def tone(f,amp,ms,a=.003,d=.1,f2=None):
    n=int(SR*ms/1000);e=env(n,a,d);ph=0;o=[]
    for k in range(n):
        ff=f if f2 is None else f+(f2-f)*k/n; ph+=2*math.pi*ff/SR; o.append(amp*e[k]*math.sin(ph))
    return o
def noise(amp,ms,lo=.6,a=.002,d=.05):
    n=int(SR*ms/1000);e=env(n,a,d);p=0;o=[]
    for k in range(n):
        p=lo*p+(1-lo)*random.uniform(-1,1); o.append(amp*e[k]*p*3)
    return o
# 雨のベッド(場面ごとに音量)
def rain_gain(t):
    if t<23.6: return .24
    if t<26.5: return .24+.2*(t-23.6)/2.9
    if t<T_R: return .44
    if t<T_C: return .16
    return .08
p1=p2=0;sm=0
for i in range(len(buf)):
    t=i/SR;n=random.uniform(-1,1);p1=.82*p1+.18*n;p2=.97*p2+.03*n;x=(p1-p2)
    sm=.995*sm+.005*x
    buf[i]+=x*.55*rain_gain(t)*min(1,t/1.0)*min(1,(DUR-t)/1.5)
# 足音(濡れた床)
def steps(t0,t1,every=.31,amp=.12):
    t=t0
    while t<t1: add(t,noise(amp,90,.7,.002,.03)); add(t+.01,tone(110,amp*.5,80,.002,.04)); t+=every
steps(2.2,5.0); steps(21.6,23.9,.26,.14); steps(26.4,29.5); steps(T_P+.2,T_P+3.0); steps(T_P+10.8,T_P+12.0)
# 紙・傘・手
add(22.7,noise(.05,140,.5,.01,.06))                      # 紙が落ちる
add(25.0,noise(.04,200,.5,.02,.1)); add(25.6,tone(300,.08,120,.002,.05,120)) # 隙間から落ち、水たまりへ
add(25.6,noise(.2,260,.6,.003,.09))                       # 傘がひらく
add(T_P+6.4,noise(.1,160,.6,.004,.05))                    # 手がのびる
add(T_P+7.3,tone(900,.07,70,.002,.03)); add(T_P+7.3,noise(.08,100,.7,.002,.03)) # つかむ
add(T_P+8.2,noise(.08,220,.6,.01,.08))
# 部屋: 低いうなり
for k in range(int(SR*(T_C-T_R))):
    pass
t=T_R
while t<T_C+CDUR+2.6:
    add(t,tone(60,.012,500,.2,.5)); t+=.45
# 画面のルール表示
for i in range(8): add(T_C+.6+i*.7,tone(1180,.06,60,.002,.03)); add(T_C+.6+i*.7+.03,tone(1560,.04,50,.002,.025))
add(T_C+.6+8*.7+.5,tone(300,.10,300,.004,.12,180))          # 1行目が強調
# 「…は？」 と 終わりのライザー
add(T_C+CDUR+1.15,tone(70,.18,900,.01,.35))
t0=T_END-1.2;n=int(SR*1.2)
add(t0,[0.10*math.sin(math.pi*(k/n))**2*math.sin(2*math.pi*(90+80*(k/n))*(k/SR)) for k in range(n)])
add(T_END,tone(60,.22,1400,.003,.6))
pk=max(abs(x) for x in buf)
g=.85/pk if pk>0 else 1
w=wave.open('sfx_ep1.wav','w');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR)
w.writeframes(b''.join(struct.pack('<h',max(-32767,min(32767,int(x*g*32767)))) for x in buf));w.close();print('peak',pk)
