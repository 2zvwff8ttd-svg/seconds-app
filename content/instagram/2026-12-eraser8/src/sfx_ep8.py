import math, random, struct, wave, json
SR=48000; S=json.load(open('../vv/ep8v/sched.json')); DUR=S['total']+1
buf=[0.0]*int(SR*DUR); random.seed(8)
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
def steps(t0,t1,every=.31,amp=.1):
    t=t0
    while t<t1: add(t,noise(amp,80,.7,.002,.03)); add(t+.01,tone(120,amp*.5,70,.002,.04)); t+=every
add(0,noise(.03,int(S['end']*1000),.97,.8,60))
# 時計の秒針: だんだん速く
t=S['th1']
while t<S['blank0']:
    add(t,tone(1500,.05,25,.001,.01)); u=(t-S['th1'])/(S['blank0']-S['th1']); t+=1.0-.6*u
# 走る
steps(S['run0'],S['run1'],.2,.12); steps(S['y0']-.2,S['run1'],.19,.13)
# 奪う
add(S['snatch'],noise(.2,200,.3,.01,.08)); add(S['snatch'],tone(300,.06,180,.005,.07,120))
add(S['rc0'],tone(160,.10,int((S['rc1']-S['rc0'])*1000),.15,1.5,60)); add(S['rc0'],noise(.09,int((S['rc1']-S['rc0'])*1000),.4,.2,1.0)); add(S['rc0'],tone(900,.05,120,.002,.05))
# 白紙: 低いうなり
add(S['blank0'],tone(70,.2,1800,.02,.8)); add(S['blank0'],tone(400,.04,1200,.1,.6,150))
add(S['blank0']+.1,noise(.06,800,.5,.1,.4))
add(S['y2']-.2,tone(60,.1,700,.02,.3))
t0=S['end']-1.2;n=int(SR*1.2)
add(t0,[0.10*math.sin(math.pi*(k/n))**2*math.sin(2*math.pi*(90+80*(k/n))*(k/SR)) for k in range(n)])
add(S['end'],tone(60,.22,1400,.003,.6))
pk=max(abs(x) for x in buf); g=.85/pk
w=wave.open('sfx_ep8.wav','w');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR)
w.writeframes(b''.join(struct.pack('<h',max(-32767,min(32767,int(x*g*32767)))) for x in buf));w.close();print('peak',pk)
