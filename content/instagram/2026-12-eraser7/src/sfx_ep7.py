import math, random, struct, wave, json
SR=48000; S=json.load(open('../vv/ep7b/sched.json')); DUR=S['total']+1
buf=[0.0]*int(SR*DUR); random.seed(7)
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
def shutter(t): add(t,noise(.35,40,.3,.001,.012)); add(t+.05,noise(.28,50,.3,.001,.015)); add(t+.02,tone(1800,.05,30,.001,.01))
def steps(t0,t1,every=.31,amp=.1):
    t=t0
    while t<t1: add(t,noise(amp,80,.7,.002,.03)); add(t+.01,tone(120,amp*.5,70,.002,.04)); t+=every
add(0,noise(.03,int(S['sA_end']*1000),.97,.8,60))
add(S['sA_end'],noise(.02,int((S['end']-S['sA_end'])*1000),.97,.8,60))
# 書く音(ペン)
t=S['m0']+.4
while t<S['m1']-.6: add(t,noise(.07,120,.4,.01,.05)); t+=.17
# 部屋の時計
t=S['sB']+.3
while t<S['shutter']-.3: add(t,tone(1400,.012,30,.001,.012)); t+=1.0
# 撮影と消える音
shutter(S['shutter']); add(S['shutter']+.2,noise(.12,300,.5,.02,.12)); add(S['shutter'],tone(900,.1,900,.01,.35,70))
add(S['vanish'],tone(80,.16,900,.01,.35,40)); add(S['vanish'],noise(.08,500,.4,.05,.25))
add(S['th5']-.2,tone(70,.1,700,.02,.3))
for i in range(4): add(S['thH1']+.3+i*.35,noise(.1,90,.5,.003,.04))
steps(S['leave'],S['leave']+1.2,.3,.09)
add(S['th7']-.2,tone(60,.1,700,.02,.3))
t0=S['end']-1.2;n=int(SR*1.2)
add(t0,[0.10*math.sin(math.pi*(k/n))**2*math.sin(2*math.pi*(90+80*(k/n))*(k/SR)) for k in range(n)])
add(S['end'],tone(60,.22,1400,.003,.6))
pk=max(abs(x) for x in buf); g=.85/pk
w=wave.open('sfx_ep7.wav','w');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR)
w.writeframes(b''.join(struct.pack('<h',max(-32767,min(32767,int(x*g*32767)))) for x in buf));w.close();print('peak',pk)
