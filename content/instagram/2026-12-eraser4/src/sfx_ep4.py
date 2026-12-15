import math, random, struct, wave, json
SR=48000; S=json.load(open('../vv/ep4v/sched.json')); DUR=S['total']+1
buf=[0.0]*int(SR*DUR); random.seed(11)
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
def chime(t): add(t,tone(988,.16,700,.004,.25)); add(t+.45,tone(740,.16,900,.004,.3))
def door(t): add(t,noise(.12,380,.9,.05,.18)); add(t+.05,tone(140,.06,300,.01,.12,100))
# 夜の部屋: 低いうなり、時計の音
t=0.3
while t<S['s1_end']+0.1: add(t,tone(1400,.015,30,.001,.012)); t+=1.0
add(0,tone(55,.02,int(S['s1_end']*1000),.5,6.0))
chime(S['chime'])
steps(S['s2']+.1,S['open']+.4,.30,.1); door(S['open'])
# 回想: 低いうなりと、ざらつき
rc0=S['rc0'];rc1=S['rc1']
add(rc0,tone(160,.10,int((rc1-rc0)*1000),.15,1.5,60)); add(rc0,noise(.09,int((rc1-rc0)*1000),.4,.2,1.0))
add(rc0,tone(900,.05,120,.002,.05)); add(rc1-.25,tone(500,.05,200,.01,.1,120))
# 写真を破る
add(S['tear0'],noise(.34,int((S['tear1']-S['tear0'])*1000),.15,.05,.5)); add(S['tear0']+.15,noise(.2,300,.2,.02,.1))
add(S['tear1']+.2,noise(.08,380,.6,.05,.2)); add(S['tear1']+.8,tone(110,.12,160,.002,.05)); add(S['tear1']+.8,noise(.1,120,.5,.002,.04))
# 夜明けの玄関
for t in (S['bell'],): chime(t)
steps(S['s4']+.1,S['s4']+1.0,.32,.08); door(S['open2'])
add(S['r1']-.2,tone(70,.08,700,.02,.3)); add(S['r1']+.15,noise(.18,120,.5,.002,.05)); add(S['r1']+.15,tone(55,.2,500,.003,.18)); add(S['th5']-.1,tone(70,.1,800,.02,.3))
add(S['rc2_0'],tone(160,.10,int((S['rc2_1']-S['rc2_0'])*1000),.15,1.5,60)); add(S['rc2_0'],noise(.08,int((S['rc2_1']-S['rc2_0'])*1000),.4,.2,1.0)); add(S['rc2_0']+.2,tone(900,.05,120,.002,.05)); add(S['rc2_0']+.5,noise(.18,400,.3,.01,.15))
# 終わり
t0=S['end']-1.2;n=int(SR*1.2)
add(t0,[0.10*math.sin(math.pi*(k/n))**2*math.sin(2*math.pi*(90+80*(k/n))*(k/SR)) for k in range(n)])
add(S['end'],tone(60,.22,1400,.003,.6))
pk=max(abs(x) for x in buf); g=.85/pk
w=wave.open('sfx_ep4.wav','w');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR)
w.writeframes(b''.join(struct.pack('<h',max(-32767,min(32767,int(x*g*32767)))) for x in buf));w.close();print('peak',pk)
