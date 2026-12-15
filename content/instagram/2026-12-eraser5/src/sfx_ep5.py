import math, random, struct, wave, json
SR=48000; S=json.load(open('../vv/ep5v/sched.json')); DUR=S['total']+1
buf=[0.0]*int(SR*DUR); random.seed(5)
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
# 朝の風と、遠い車
add(0,noise(.03,int(S['s1_end']*1000),.97,.8,40),1.0)
add(S['s1_end'],noise(.035,int((S['end']-S['s1_end'])*1000),.97,.5,40),1.0)
for t in (4.0,9.0,17.0): add(t,tone(2600,.02,90,.002,.04,3400)); add(t+.12,tone(3000,.02,80,.002,.04,3600))
add(2.0,noise(.05,900,.9,.2,.5)); add(23.0,noise(.05,900,.9,.2,.5))
# 腕時計に気づく: シャッター残響と心臓
add(S['th1']-.1,tone(1800,.08,60,.001,.02)); add(S['th1']-.1,noise(.1,90,.4,.001,.03))
t=S['tk2']
for i in range(4): add(S['wr0']+i*.75,tone(60,.22,220,.005,.09)); add(S['wr0']+i*.75+.18,tone(55,.16,200,.005,.08))
add(S['wr0'],tone(70,.1,int((S['wr1']-S['wr0'])*1000),.3,2.0))
t0=S['end']-1.0;n=int(SR*1.0)
add(t0,[0.10*math.sin(math.pi*(k/n))**2*math.sin(2*math.pi*(90+80*(k/n))*(k/SR)) for k in range(n)])
add(S['end'],tone(60,.22,1400,.003,.6))
pk=max(abs(x) for x in buf); g=.85/pk
w=wave.open('sfx_ep5.wav','w');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR)
w.writeframes(b''.join(struct.pack('<h',max(-32767,min(32767,int(x*g*32767)))) for x in buf));w.close();print('peak',pk)
