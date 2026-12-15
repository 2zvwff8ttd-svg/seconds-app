import math, random, struct, wave, json
SR=48000; S=json.load(open('../vv/ep2v/sched.json')); DUR=S['total']+1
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
# 部屋(朝): 小さな部屋の音と鳥
t=0.5
while t<S['s1_end']: add(t,tone(2400+random.random()*600,.02,90,.004,.04,3000)); t+=1.1+random.random()
shutter(S['flash1']); add(S['flash1']+.35,noise(.12,300,.5,.02,.12))
# 屋外(雨上がり)
for k in range(int(SR*(S['s2_end']-S['s2']))):
    pass
t=S['s2']
while t<S['s2_end']: add(t,tone(2800+random.random()*900,.018,80,.003,.04,3300)); t+=.9+random.random()*1.4
steps(S['yuki_enter0'],S['yuki_enter1'])
shutter(S['flash2']); add(S['flash2'],tone(900,.1,900,.01,.35,70)); add(S['flash2']+.1,noise(.15,500,.4,.02,.25))
add(S['flash2']+.35,noise(.1,280,.5,.02,.1))
# 回想: やわらかい和音のパッドと、りくが薄れる音
for fr,amp in ((261.6,.05),(329.6,.04),(392.0,.04),(523.3,.025)): add(S['mem0'],tone(fr,amp,int((S['mem1']-S['mem0'])*1000),.6,2.2))
add(S['mem0']+1.9,tone(1200,.05,900,.05,.5,300)); add(S['mem1']-.7,noise(.12,700,.5,.3,.3))
# 教室
p1=p2=0
for k in range(int(SR*(S['s5_end']-S['s5']))):
    n=random.uniform(-1,1);p1=.9*p1+.1*n;p2=.99*p2+.01*n
    i=int(S['s5']*SR)+k
    if i<len(buf): buf[i]+=(p1-p2)*.12
add(S['s5']+1.0,tone(220,.04,1200,.2,.6))
# 玄関
steps(S['s6']+.0,S['s6']+2.6,.34,.12); add(S['s6']+.2,noise(.15,200,.5,.01,.1)); add(S['s6']+2.7,tone(1000,.04,60,.003,.03))
# スマホ
t=S['s7']+.3
while t<S['th4']-.5: add(t,tone(1100,.03,35,.002,.02)); t+=.13
for dt in (1.2,1.55): add(S['th4']+dt,tone(1500,.07,50,.002,.025))
add(S['th4']+2.0,tone(300,.08,300,.004,.12,200))
# 終わり
t0=S['end']-1.2;n=int(SR*1.2)
add(t0,[0.10*math.sin(math.pi*(k/n))**2*math.sin(2*math.pi*(90+80*(k/n))*(k/SR)) for k in range(n)])
add(S['end'],tone(60,.22,1400,.003,.6))
pk=max(abs(x) for x in buf); g=.85/pk
w=wave.open('sfx_ep2.wav','w');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR)
w.writeframes(b''.join(struct.pack('<h',max(-32767,min(32767,int(x*g*32767)))) for x in buf));w.close();print('peak',pk)
