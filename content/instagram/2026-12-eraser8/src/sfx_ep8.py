import math, random, struct, wave, json
SR=48000; S=json.load(open('../vv/ep8b/sched.json')); DUR=S['total']+1
buf=[0.0]*int(SR*DUR); random.seed(18)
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
def door(t): add(t,noise(.12,380,.9,.05,.18)); add(t+.05,tone(140,.06,300,.01,.12,100))
add(0,noise(.02,int(S['end']*1000),.97,.8,60))
t=.4
while t<S['sA_end']: add(t,tone(1400,.012,30,.001,.012)); t+=1.0
# 料理本を開く・ページをめくる・写真を挟む
add(S['open'],noise(.15,260,.4,.02,.1)); add(S['open']+.15,tone(100,.08,300,.01,.1))
for i in range(4): add(S['pg0']-.2+i*.12,noise(.09,120,.5,.005,.05))
add(S['hide']+.1,noise(.1,260,.5,.02,.1))
# 玄関
steps(S['sB'],S['sB']+1.4,.3,.09); door(S['sB']+.4)
add(S['k1']+1.2,noise(.14,200,.5,.01,.09)); add(S['k1']+1.2,tone(90,.1,220,.005,.08))
add(S['mm0'],noise(.1,260,.5,.02,.1))
add(S['k2']-.1,tone(70,.1,700,.02,.3))
steps(S['k4'],S['sB_end']+.2,.17,.12)
# 部屋に戻る
steps(S['sC'],S['sC']+.9,.25,.09); steps(S['k5'],S['k5']+1.2,.3,.08)
# 破る
add(S['tear0'],noise(.34,int((S['tear1']-S['tear0'])*1000),.15,.05,.5)); add(S['tear0']+.2,noise(.2,300,.2,.02,.1))
add(S['flash'],tone(900,.1,900,.01,.35,70)); add(S['flash'],noise(.15,500,.4,.02,.25)); add(S['flash'],tone(80,.16,700,.01,.3,50))
add(S['th7']-.2,tone(60,.1,700,.02,.3))
t0=S['end']-1.2;n=int(SR*1.2)
add(t0,[0.10*math.sin(math.pi*(k/n))**2*math.sin(2*math.pi*(90+80*(k/n))*(k/SR)) for k in range(n)])
add(S['end'],tone(60,.22,1400,.003,.6))
pk=max(abs(x) for x in buf); g=.85/pk
w=wave.open('sfx_ep8.wav','w');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR)
w.writeframes(b''.join(struct.pack('<h',max(-32767,min(32767,int(x*g*32767)))) for x in buf));w.close();print('peak',pk)
