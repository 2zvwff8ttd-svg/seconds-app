import sys, json, wave, struct, subprocess; sys.path.insert(0,'.')
from vv import make
VO={'riku':(12,1.0,-0.03,0.88),'kana':(14,0.95,0.0,1.0)}
LINES=[
 ('k0','kana','ゆうきは、いまバイト。…入るよ','say'),
 ('r0','riku','…勝手に、いいのかよ','say'),
 ('r1','riku','…それ。おれが先に、拾ったやつだ','say'),
 ('k1','kana','…え？ りく、カメラなんて知らないって','say'),
 ('r2','riku','…ごめん。言えなかった','say'),
 ('k2','kana','…話は、あとで聞く。いまは、手がかりを探そう','say'),
 ('th1','kana','…この写真。子どものゆうきの影が、2つある','th'),
 ('k3','kana','手も、誰かと繋いでるみたい。…ゆうきの家に、誰かがいた','say'),
 ('r3','riku','…やめろ。それ、見たくない','say'),
]
s=make({0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15})
D={}
for key,who,text,kind in LINES:
    sid,sp,pi,inton=VO[who]
    q=s.create_audio_query(text,sid); q.speed_scale=sp*(0.93 if kind=='th' else 1); q.pitch_scale=pi; q.intonation_scale=inton; q.pause_length_scale=0.55
    if kind=='th': q.volume_scale=0.8
    if key=='r1': q.pitch_scale=pi-0.03; q.intonation_scale=1.15
    open(f'ep9v/{key}.wav','wb').write(s.synthesis(q,sid))
    w=wave.open(f'ep9v/{key}.wav'); D[key]=w.getnframes()/w.getframerate(); w.close()
S={}
S['k0']=3.3
S['r0']=S['k0']+D['k0']+0.7
S['r1']=S['r0']+D['r0']+1.6
S['k1']=S['r1']+D['r1']+1.0
S['r2']=S['k1']+D['k1']+0.9
S['k2']=S['r2']+D['r2']+0.9
S['th1']=S['k2']+D['k2']+1.6
S['al0']=S['th1']-0.1
S['k3']=S['th1']+D['th1']+1.0
S['al1']=S['k3']+D['k3']+0.5
S['r3']=S['al1']+0.5
S['s_end']=S['r3']+D['r3']+1.4
S['end']=S['s_end']; S['total']=S['end']+3.4
S['dur']=D
json.dump(S,open('ep9v/sched.json','w'),ensure_ascii=False,indent=1)
SR=48000; buf=[0.0]*int(SR*(S['total']+1))
for key,who,text,kind in LINES:
    af='aresample=48000' if kind=='say' else 'aresample=48000,lowpass=f=3800,aecho=0.8:0.6:60:0.25,volume=0.9'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'ep9v/{key}.wav','-af',af,'-ac','1',f'ep9v/{key}_p.wav'],check=True)
    w=wave.open(f'ep9v/{key}_p.wav'); n=w.getnframes(); data=struct.unpack('<%dh'%n,w.readframes(n)); w.close()
    i0=int((S[key]+0.05)*SR)
    for k,v in enumerate(data):
        if i0+k<len(buf): buf[i0+k]+=v/32768
g=0.9/max(abs(x) for x in buf)
w=wave.open('voice_ep9.wav','w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes(b''.join(struct.pack('<h',int(max(-1,min(1,x*g))*32767)) for x in buf)); w.close()
print({k:round(v,1) for k,v in S.items() if k!='dur'})
