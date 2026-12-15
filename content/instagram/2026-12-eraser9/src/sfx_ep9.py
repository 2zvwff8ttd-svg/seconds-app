import math, random, struct, wave, json
SR=48000; S=json.load(open('../vv/ep9v/sched.json')); DUR=S['total']+1
buf=[0.0]*int(SR*DUR); random.seed(9)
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
# 昼の部屋: 時計の音と、遠い外の音
add(0,noise(.02,int(S['end']*1000),.97,.8,60))
t=.4
while t<S['th1']: add(t,tone(1400,.012,30,.001,.012)); t+=1.0
add(3.0,noise(.08,160,.5,.005,.06))  # ドアが閉まる小さな音
# りく: 気づく低い音
add(S['r1']-.3,tone(70,.14,900,.02,.4)); add(S['r1']-.3,tone(520,.03,700,.05,.3,300))
# 探す音(紙ずれ)
for tt in (S['k2']+3.0,S['k2']+4.2): add(tt,noise(.1,260,.4,.02,.1))
# アルバムを開く
add(S['al0']-.4,noise(.12,300,.5,.02,.12)); add(S['al0'],tone(110,.1,1500,.05,.8)); add(S['al0'],noise(.05,1500,.5,.2,.7))
add(S['r3']-.2,tone(60,.1,700,.02,.3))
t0=S['end']-1.2;n=int(SR*1.2)
add(t0,[0.10*math.sin(math.pi*(k/n))**2*math.sin(2*math.pi*(90+80*(k/n))*(k/SR)) for k in range(n)])
add(S['end'],tone(60,.22,1400,.003,.6))
pk=max(abs(x) for x in buf); g=.85/pk
w=wave.open('sfx_ep9.wav','w');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR)
w.writeframes(b''.join(struct.pack('<h',max(-32767,min(32767,int(x*g*32767)))) for x in buf));w.close();print('peak',pk)
