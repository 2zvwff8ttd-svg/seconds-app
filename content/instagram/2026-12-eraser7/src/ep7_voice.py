import sys, json, wave, struct, subprocess; sys.path.insert(0,'.')
from vv import make
VO={'yuki':(11,1.0,0.0,1.0),'kana':(14,0.95,0.0,1.0),'pres':(21,1.0,0.05,1.0)}
LINES=[
 ('th1','yuki','…かなでと、部長が話してる','th'),
 ('b1','pres','かなで。ゆうきのこと、おれも調べるよ','say'),
 ('k1','kana','…ありがとうございます、部長','say'),
 ('th2','yuki','…これ以上は、まずい','th'),
 ('th3','yuki','…ごめん、部長','th'),
 ('k2','kana','…部長？ あれ、いま、誰と話してたんだっけ','say'),
 ('th4','yuki','…あと、1枚','th'),
 ('k3','kana','…この写真。椅子だけが、写ってる','say'),
 ('th5','kana','…誰かが、消されたんだ','th'),
]
s=make({0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21})
D={}
for key,who,text,kind in LINES:
    sid,sp,pi,inton=VO[who]
    q=s.create_audio_query(text,sid); q.speed_scale=sp*(0.93 if kind=='th' else 1); q.pitch_scale=pi; q.intonation_scale=inton; q.pause_length_scale=0.55
    if kind=='th': q.volume_scale=0.8
    open(f'ep7v/{key}.wav','wb').write(s.synthesis(q,sid))
    w=wave.open(f'ep7v/{key}.wav'); D[key]=w.getnframes()/w.getframerate(); w.close()
S={}
S['th1']=3.3
S['b1']=S['th1']+D['th1']+0.8
S['k1']=S['b1']+D['b1']+0.6
S['th2']=S['k1']+D['k1']+0.7
S['aim']=S['th2']+D['th2']+0.2
S['th3']=S['aim']+0.5
S['shutter']=S['th3']+D['th3']+0.5
S['vanish']=S['shutter']+0.15
S['k2']=S['shutter']+1.9
S['th4']=S['k2']+D['k2']+0.8
S['leave']=S['th4']
S['run']=S['th4']+D['th4']+0.6
S['ph0']=S['run']+1.8; S['k3']=S['ph0']+0.2; S['ph1']=S['k3']+D['k3']+0.8
S['th5']=S['ph1']+0.4
S['s_end']=S['th5']+D['th5']+1.3
S['end']=S['s_end']; S['total']=S['end']+3.4
S['dur']=D
json.dump(S,open('ep7v/sched.json','w'),ensure_ascii=False,indent=1)
SR=48000; buf=[0.0]*int(SR*(S['total']+1))
for key,who,text,kind in LINES:
    af='aresample=48000' if kind=='say' else 'aresample=48000,lowpass=f=3800,aecho=0.8:0.6:60:0.25,volume=0.9'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'ep7v/{key}.wav','-af',af,'-ac','1',f'ep7v/{key}_p.wav'],check=True)
    w=wave.open(f'ep7v/{key}_p.wav'); n=w.getnframes(); data=struct.unpack('<%dh'%n,w.readframes(n)); w.close()
    i0=int((S[key]+0.05)*SR)
    for k,v in enumerate(data):
        if i0+k<len(buf): buf[i0+k]+=v/32768
g=0.9/max(abs(x) for x in buf)
w=wave.open('voice_ep7.wav','w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes(b''.join(struct.pack('<h',int(max(-1,min(1,x*g))*32767)) for x in buf)); w.close()
print({k:round(v,1) for k,v in S.items() if k!='dur'})
