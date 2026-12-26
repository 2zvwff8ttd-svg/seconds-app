import json,subprocess
m=json.load(open('meta.json')); st=m['st']; L=m['L']; TOT=m['TOT']; SEG=m['SEG']
def mk(name,args): subprocess.run(['ffmpeg','-y','-loglevel','error']+args+[name],check=True)
mk('sfx_ding.wav',['-f','lavfi','-i','sine=f=1760:d=0.35','-af','afade=t=out:st=0.05:d=0.3,volume=0.5'])
mk('sfx_splash.wav',['-f','lavfi','-i','anoisesrc=d=0.7:c=white:r=44100','-af','lowpass=f=3500,highpass=f=300,afade=t=in:d=0.03,afade=t=out:st=0.1:d=0.6,volume=0.9'])
mk('sfx_plop.wav',['-f','lavfi','-i','sine=f=420:d=0.18','-af','afade=t=out:st=0.03:d=0.15,volume=0.8'])
mk('sfx_boing.wav',['-f','lavfi','-i','sine=f=300:d=0.4','-af','vibrato=f=12:d=0.6,afade=t=out:st=0.1:d=0.3,volume=0.6'])
mk('sfx_tick.wav',['-f','lavfi','-i','sine=f=900:d=0.05','-af','afade=t=out:st=0.01:d=0.04,volume=0.7'])
mk('sfx_whoosh.wav',['-f','lavfi','-i','anoisesrc=d=0.5:c=pink:r=44100','-af','highpass=f=600,lowpass=f=5000,afade=t=in:d=0.2,afade=t=out:st=0.25:d=0.25,volume=0.7'])
mk('sfx_cough.wav',['-f','lavfi','-i','anoisesrc=d=0.25:c=brown:r=44100','-af','lowpass=f=1200,afade=t=in:d=0.02,afade=t=out:st=0.08:d=0.17,volume=1.0'])
ev=[(f'../vv/nar13/x1_{i}.wav',st[i]+0.05,1.0) for i in range(11)]
for k in range(10): ev.append(('sfx_tick.wav',st[1]+0.15+k*(L[1]-0.4)/10,0.5))
ev.append(('sfx_boing.wav',st[2]+0.3,0.5))
ev.append(('sfx_ding.wav',st[3]+0.4,0.4)); ev.append(('sfx_ding.wav',st[3]+1.2,0.35))
for k in range(3): ev.append(('sfx_plop.wav',st[4]+0.6+k*0.5,0.5))
ev.append(('sfx_whoosh.wav',st[5]+0.1,0.5)); ev.append(('sfx_splash.wav',st[5]+L[5]*0.9,0.6))
ev.append(('sfx_splash.wav',st[6]+L[6]*0.8,0.6))
ev.append(('sfx_splash.wav',st[8]+0.1,0.6)); ev.append(('sfx_ding.wav',st[8]+L[8]*0.55,0.5))
ev.append(('sfx_cough.wav',st[9]+L[9]*0.5,0.7)); ev.append(('sfx_cough.wav',st[9]+L[9]*0.5+0.35,0.7))
d=[s for s in SEG if s['v']=='data'][0]
for k in range(4): ev.append(('sfx_tick.wav',d['a']+0.5+k*0.4,0.5))
mk('sfx_kick.wav',['-f','lavfi','-i','sine=f=70:d=0.25','-af','afade=t=out:st=0.02:d=0.22,volume=1.0'])
mk('sfx_hat.wav',['-f','lavfi','-i','anoisesrc=d=0.06:c=white:r=44100','-af','highpass=f=6000,afade=t=out:st=0.01:d=0.05,volume=0.5'])
for n,fq in [('a',523),('b',659),('c',784),('d',880)]: mk(f'sfx_n{n}.wav',['-f','lavfi','-i',f'sine=f={fq}:d=0.22','-af','afade=t=out:st=0.04:d=0.18,volume=0.5'])
D0=st[7]
for k in range(18):
    ev.append(('sfx_kick.wav',D0+k*0.5,0.9))
    ev.append(('sfx_hat.wav',D0+k*0.5+0.25,0.7))
mel=['a','c','b','d','a','c','d','b']
for k in range(36): ev.append((f'sfx_n{mel[k%8]}.wav',D0+k*0.25+0.0,0.35))
ev.append(('sfx_boing.wav',D0+3.6,0.6)); ev.append(('sfx_whoosh.wav',D0+5.4,0.6)); ev.append(('sfx_ding.wav',D0+8.4,0.6))
inp=[];fl=''
for i,(f,t,v) in enumerate(ev):
    inp+=['-i',f]; fl+=f'[{i}:a]adelay={int(t*1000)}|{int(t*1000)},volume={v}[a{i}];'
fl+=''.join(f'[a{i}]' for i in range(len(ev)))+f'amix=inputs={len(ev)}:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=44100[aout]'
subprocess.run(['ffmpeg','-y','-loglevel','error',*inp,'-filter_complex',fl,'-map','[aout]','-t',str(TOT),'w2_audio.wav'],check=True)
print('audio ok',len(ev),TOT)
