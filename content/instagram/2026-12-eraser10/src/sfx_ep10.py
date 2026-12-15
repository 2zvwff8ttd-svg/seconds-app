import math, random, struct, wave, json
SR=48000; S=json.load(open('../vv/ep10v/sched.json')); DUR=S['total']+1
buf=[0.0]*int(SR*DUR); random.seed(20)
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
def clink(t): add(t,tone(2400,.05,160,.001,.07)); add(t+.05,tone(3100,.04,120,.001,.05))
# 食堂のざわめき(低い雑音)
add(0,noise(.035,int(S['sA_end']*1000),.93,.5,60))
add(2.3,tone(988,.12,500,.004,.2)); add(2.8,tone(740,.12,600,.004,.25))
add(0.2,tone(120,.08,1400,.1,.8,70))
for t in (S['m1']+1.2,S['m1']+1.6,S['m1']+2.0): clink(t)
for t in (S['y1']+.8,S['y1']+1.5,S['k1']+.9,S['m2']+2.0,S['k2']-.8): clink(t)
add(S['rt1']-.2,tone(70,.12,900,.02,.4))
# 外
add(S['sB'],noise(.03,int((S['sB_end']-S['sB'])*1000),.97,.5,60))
steps(S['y2']+D['y2'] if False else S['y2']+2.0,S['y2']+3.2,.3,.08) if False else None
# あの日: 雨
add(S['sC'],noise(.08,int((S['end']-S['sC'])*1000),.95,.4,60)); add(S['sC'],tone(160,.05,1200,.3,.8,80))
add(S['fz0'],tone(90,.1,2400,.1,1.2,60)); add(S['ph0']-.2,noise(.1,600,.5,.1,.3))
t0=S['end']-1.2;n=int(SR*1.2)
add(t0,[0.10*math.sin(math.pi*(k/n))**2*math.sin(2*math.pi*(90+80*(k/n))*(k/SR)) for k in range(n)])
add(S['end'],tone(60,.22,1400,.003,.6))
pk=max(abs(x) for x in buf); g=.85/pk
w=wave.open('sfx_ep10.wav','w');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR)
w.writeframes(b''.join(struct.pack('<h',max(-32767,min(32767,int(x*g*32767)))) for x in buf));w.close();print('peak',pk)
