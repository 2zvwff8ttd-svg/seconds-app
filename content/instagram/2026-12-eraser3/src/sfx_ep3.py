import math, random, struct, wave, json
SR=48000; S=json.load(open('../vv/ep3v/sched.json')); DUR=S['total']+1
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
# コンビニ: 冷蔵庫のうなりとレジの電子音
for k in range(int(SR*(S['s2_end']))):
    pass
t=0.4
while t<S['s2_end']:
    add(t,tone(110,.03,900,.3,.8)); t+=1.0
add(S['t1']-.5,tone(1500,.05,60,.002,.03)); add(S['t1']-.38,tone(1900,.05,60,.002,.03))
add(S['y1']-.6,tone(1500,.05,60,.002,.03))
# バックヤード
steps(S['s3']+.2,S['s3']+1.6,.32,.09)
add(S['th2']-.4,noise(.1,200,.5,.01,.1))
shutter(S['flash']); add(S['flash'],tone(900,.1,900,.01,.35,70)); add(S['flash']+.1,noise(.15,500,.4,.02,.25))
add(S['flash']+.4,noise(.08,160,.5,.002,.05))
# ロッカー室
steps(S['hina_in0'],S['hina_in1'],.28,.1); add(S['h2']+1.4,noise(.12,100,.5,.002,.04)); add(S['h2']+1.7,noise(.1,100,.5,.002,.04))
# 帰り道: 冬の夜の風と、遠くを通る車(虫は鳴かない季節)
p1=p2=0
for k in range(int(SR*(S['s5_end']-S['s5']))):
    n=random.uniform(-1,1);p1=.97*p1+.03*n;p2=.9995*p2+.0005*n
    i=int(S['s5']*SR)+k
    if i<len(buf): buf[i]+=(p1-p2)*.30
for ct in (S['s5']+6.0,S['s5']+13.5):
    nn=int(SR*3.0);add(ct,[.05*math.sin(math.pi*(k/nn))**2*random.uniform(-1,1) for k in range(nn)])
steps(S['yuki_in0'],S['yuki_in1'],.31,.1)
# 思い出が消える音
add(S['mem'],noise(.15,900,.4,.15,.3)); add(S['mem'],tone(180,.08,1200,.05,.5,60))
add(S['th3']+.3,tone(70,.15,900,.01,.35))
# 終わり
t0=S['end']-1.2;n=int(SR*1.2)
add(t0,[0.10*math.sin(math.pi*(k/n))**2*math.sin(2*math.pi*(90+80*(k/n))*(k/SR)) for k in range(n)])
add(S['end'],tone(60,.22,1400,.003,.6))
pk=max(abs(x) for x in buf); g=.85/pk
w=wave.open('sfx_ep3.wav','w');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR)
w.writeframes(b''.join(struct.pack('<h',max(-32767,min(32767,int(x*g*32767)))) for x in buf));w.close();print('peak',pk)
