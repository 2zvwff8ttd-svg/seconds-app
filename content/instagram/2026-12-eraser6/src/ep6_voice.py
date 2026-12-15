import sys, json, wave, struct, subprocess; sys.path.insert(0,'.')
from vv import make
VO={'yuki':(11,1.0,0.0,1.0),'riku':(12,1.0,-0.03,0.88),'kana':(14,0.95,0.0,1.0)}
LINES=[
 ('th1','yuki','…かなでには、写真を見られた','th'),
 ('th2','yuki','…でも、おれは消えてない','th'),
 ('th3','yuki','…ルール7は、嘘だったのか','th'),
 ('k1','kana','ゆうき、さっきから黙ってるね','say'),
 ('y1','yuki','…ちょっと、考えごと','say'),
 ('th4','yuki','…ごめん、かなで','th'),
 ('th5','yuki','…顔が、写ってない','th'),
 ('k2','kana','いまの音、なに？','say'),
 ('y2','yuki','…何でも、ない','say'),
 ('k3','kana','…やっぱり、あなたなんだ','say'),
]
s=make({0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15})
D={}
for key,who,text,kind in LINES:
    sid,sp,pi,inton=VO[who]
    q=s.create_audio_query(text,sid); q.speed_scale=sp*(0.93 if kind=='th' else 1); q.pitch_scale=pi; q.intonation_scale=inton; q.pause_length_scale=0.55
    if kind=='th': q.volume_scale=0.8
    open(f'ep6v/{key}.wav','wb').write(s.synthesis(q,sid))
    w=wave.open(f'ep6v/{key}.wav'); D[key]=w.getnframes()/w.getframerate(); w.close()
S={}
S['th1']=3.3
S['th2']=S['th1']+D['th1']+0.7
S['rc0']=S['th2']-0.3
S['th3']=S['th2']+D['th2']+0.6
S['rc1']=S['th3']+D['th3']+0.7
S['k1']=S['rc1']+0.9
S['y1']=S['k1']+D['k1']+0.7
S['turn']=S['y1']+D['y1']+0.8
S['th4']=S['turn']+2.0
S['shutter']=S['th4']+D['th4']+0.6
S['ph0']=S['shutter']+0.35; S['ph1']=S['ph0']+1.7
S['th5']=S['ph1']+0.3
S['k2']=S['th5']+D['th5']+1.0
S['y2']=S['k2']+D['k2']+0.7
S['k3']=S['y2']+D['y2']+1.0
S['s_end']=S['k3']+D['k3']+1.3
S['end']=S['s_end']; S['total']=S['end']+3.4
S['dur']=D
json.dump(S,open('ep6v/sched.json','w'),ensure_ascii=False,indent=1)
SR=48000; buf=[0.0]*int(SR*(S['total']+1))
for key,who,text,kind in LINES:
    af='aresample=48000' if kind=='say' else 'aresample=48000,lowpass=f=3800,aecho=0.8:0.6:60:0.25,volume=0.9'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'ep6v/{key}.wav','-af',af,'-ac','1',f'ep6v/{key}_p.wav'],check=True)
    w=wave.open(f'ep6v/{key}_p.wav'); n=w.getnframes(); data=struct.unpack('<%dh'%n,w.readframes(n)); w.close()
    i0=int((S[key]+0.05)*SR)
    for k,v in enumerate(data):
        if i0+k<len(buf): buf[i0+k]+=v/32768
g=0.9/max(abs(x) for x in buf)
w=wave.open('voice_ep6.wav','w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes(b''.join(struct.pack('<h',int(max(-1,min(1,x*g))*32767)) for x in buf)); w.close()
print({k:round(v,1) for k,v in S.items() if k!='dur'})
