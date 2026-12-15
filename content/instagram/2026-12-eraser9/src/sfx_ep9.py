import math, random, struct, wave, json
SR=48000; S=json.load(open('../vv/ep9b/sched.json')); DUR=S['total']+1
buf=[0.0]*int(SR*DUR); random.seed(19)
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
add(0,noise(.02,int(S['end']*1000),.97,.8,60))
t=.4
while t<S['fb0']: add(t,tone(1400,.01,30,.001,.012)); t+=1.0
# 空振りのシャッター: カチ、カチ
for c in (S['click1'],S['click2']):
    add(c,noise(.25,25,.3,.001,.01)); add(c+.03,tone(700,.08,40,.001,.02))
# フィルムなし表示: 警告音
add(S['cb0'],tone(220,.12,500,.01,.2)); add(S['cb0']+.5,tone(220,.12,500,.01,.2))
for i in range(4): add(S['tl0']+.3+i*.55,tone(1200,.04,60,.001,.03)); add(S['tl0']+.3+i*.55,noise(.05,60,.5,.001,.03))
add(S['r2']+.1,tone(520,.06,200,.005,.1)); add(S['r3']+.1,tone(760,.06,240,.005,.1))
# 告白: 低いうなり
add(S['r2']-.3,tone(70,.1,1200,.05,.5))
# 回想: 雨と、場面ごとの音
for i in range(5):
    t0=S['fb0']+.2+i*3.0
    add(t0,noise(.08,2800,.95,.3,1.6)); add(t0,tone(180,.05,900,.1,.5,90))
add(S['fb0'],noise(.06,int((S['fb1']-S['fb0'])*1000),.97,.5,40))
add(S['f6']-.2,tone(70,.1,900,.02,.4))
t0=S['end']-1.2;n=int(SR*1.2)
add(t0,[0.10*math.sin(math.pi*(k/n))**2*math.sin(2*math.pi*(90+80*(k/n))*(k/SR)) for k in range(n)])
add(S['end'],tone(60,.22,1400,.003,.6))
pk=max(abs(x) for x in buf); g=.85/pk
w=wave.open('sfx_ep9.wav','w');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR)
w.writeframes(b''.join(struct.pack('<h',max(-32767,min(32767,int(x*g*32767)))) for x in buf));w.close();print('peak',pk)
