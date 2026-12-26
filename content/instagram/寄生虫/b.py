import json,subprocess
m=json.load(open('meta.json')); st=m['st']; TOT=m['TOT']; SEG=m['SEG']
def segstart(v): return [s for s in SEG if s['v']==v][0]
def mk(name,args): subprocess.run(['ffmpeg','-y','-loglevel','error']+args+[name],check=True)
mk('sfx_ding.wav',['-f','lavfi','-i','sine=f=1760:d=0.35','-af','afade=t=out:st=0.05:d=0.3,volume=0.5'])
mk('sfx_splash.wav',['-f','lavfi','-i','anoisesrc=d=0.7:c=white:r=44100','-af','lowpass=f=3500,highpass=f=300,afade=t=in:d=0.03,afade=t=out:st=0.1:d=0.6,volume=0.9'])
mk('sfx_plop.wav',['-f','lavfi','-i','sine=f=420:d=0.18','-af','afade=t=out:st=0.03:d=0.15,volume=0.8'])
mk('sfx_boing.wav',['-f','lavfi','-i','sine=f=300:d=0.4','-af','vibrato=f=12:d=0.6,afade=t=out:st=0.1:d=0.3,volume=0.6'])
mk('sfx_tick.wav',['-f','lavfi','-i','sine=f=900:d=0.05','-af','afade=t=out:st=0.01:d=0.04,volume=0.7'])
events=[]
for i in range(8): events.append((f'../vv/nar11/w1_{i}.wav',st[i]+0.1))
j=segstart('jump'); events.append(('sfx_splash.wav',j['a']+0.85*(j['b']-j['a'])))
events.append(('sfx_ding.wav',segstart('noon')['a']+0.6))
events.append(('sfx_ding.wav',segstart('polar')['a']+0.3))
events.append(('sfx_plop.wav',segstart('emerge')['a']+0.3))
events.append(('sfx_boing.wav',segstart('unknown')['a']+0.3))
events.append(('sfx_splash.wav',segstart('stream')['a']+0.45*(segstart('stream')['b']-segstart('stream')['a'])))
d=segstart('data');
for k in range(4): events.append(('sfx_tick.wav',d['a']+0.4+k*0.35))
inp=[];fl=''
for i,(f,t) in enumerate(events):
    inp+=['-i',f]; v=1.0 if 'nar11' in f else 0.5; fl+=f'[{i}:a]adelay={int(t*1000)}|{int(t*1000)},volume={v}[a{i}];'
fl+=''.join(f'[a{i}]' for i in range(len(events)))+f'amix=inputs={len(events)}:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=44100[aout]'
subprocess.run(['ffmpeg','-y','-loglevel','error',*inp,'-filter_complex',fl,'-map','[aout]','-t',str(TOT),'worm_audio.wav'],check=True)
print('audio ok',len(events),'events',TOT)
