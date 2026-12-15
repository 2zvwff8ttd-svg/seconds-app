import math, random, struct, wave, json
SR=48000; S=json.load(open('../vv/ep6v/sched.json')); DUR=S['total']+1
buf=[0.0]*int(SR*DUR); random.seed(6)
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
# 外の風と遠い車
add(0,noise(.035,int(S['end']*1000),.97,.8,60))
add(9.0,noise(.05,1400,.9,.3,.6)); add(27.0,noise(.05,1400,.9,.3,.6))
# 説明画面: 低いうなりと、ノイズ
rc0=S['rc0'];rc1=S['rc1']
add(rc0,tone(160,.10,int((rc1-rc0)*1000),.15,1.5,60)); add(rc0,noise(.09,int((rc1-rc0)*1000),.4,.2,1.0))
add(rc0+1.4,noise(.2,500,.3,.01,.2)); add(rc0+1.4,tone(300,.08,500,.01,.2,120))
# かなでの足音
t=S['turn']
while t<S['turn']+1.6: add(t,noise(.08,70,.7,.002,.03)); add(t+.01,tone(120,.05,60,.002,.04)); t+=.33
# 撮影
shutter(S['shutter']); add(S['shutter']+.35,noise(.12,300,.5,.02,.12)); add(S['shutter'],tone(900,.1,900,.01,.35,70))
add(S['ph0'],noise(.06,600,.5,.1,.3))
add(S['k2']-.3,tone(70,.1,700,.02,.3))
t0=S['end']-1.2;n=int(SR*1.2)
add(t0,[0.10*math.sin(math.pi*(k/n))**2*math.sin(2*math.pi*(90+80*(k/n))*(k/SR)) for k in range(n)])
add(S['end'],tone(60,.22,1400,.003,.6))
pk=max(abs(x) for x in buf); g=.85/pk
w=wave.open('sfx_ep6.wav','w');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR)
w.writeframes(b''.join(struct.pack('<h',max(-32767,min(32767,int(x*g*32767)))) for x in buf));w.close();print('peak',pk)
