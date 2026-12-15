import sys, json, wave, struct, subprocess; sys.path.insert(0,'.')
from vv import make
VO={'yuki':(11,1.0,0.0,1.0),'riku':(12,1.0,-0.03,0.88),'kana':(14,0.95,0.0,1.0)}
LINES=[
 ('y1','yuki','…もういい。2人まとめて、撮ってやる','say'),
 ('th2','yuki','…あれ？ 撮れない','th'),
 ('y2','yuki','なんで撮れないんだ。まだ1枚あるはずだ','say'),
 ('r1','riku','…ないよ。5枚、全部使った','say'),
 ('y3','yuki','…は？ おれが使ったのは、4枚だけだ','say'),
 ('r2','riku','1枚は、おれが先に使った。…それ、おれが先に拾ったカメラなんだ','say'),
 ('y4','yuki','…りくが、前の持ち主…？','say'),
 ('r3','riku','あの雨の日。…ゆうきの母さんに、使った','say'),
 ('y5','yuki','…母さん？ おれに、母さんなんて…','say'),
 ('f1','yuki','…雨の日の、りくの様子','th'),
 ('f2','yuki','…玄関の、ピンクの傘','th'),
 ('f3','yuki','…料理本の、誰かのメモ','th'),
 ('f4','yuki','…アルバムの、誰もいない手','th'),
 ('f5','yuki','…親子を見て、羨ましかったのは','th'),
 ('f6','yuki','…だからか。おれには、母さんがいたんだ','th'),
 ('k1','kana','…これで、全部つながった','say'),
]
s=make({0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15})
D={}
for key,who,text,kind in LINES:
    sid,sp,pi,inton=VO[who]
    q=s.create_audio_query(text,sid); q.speed_scale=sp*(0.93 if kind=='th' else 1); q.pitch_scale=pi; q.intonation_scale=inton; q.pause_length_scale=0.55
    if kind=='th': q.volume_scale=0.8
    if key=='y1': q.intonation_scale=1.3; q.volume_scale=1.15
    open(f'ep9b/{key}.wav','wb').write(s.synthesis(q,sid))
    w=wave.open(f'ep9b/{key}.wav'); D[key]=w.getnframes()/w.getframerate(); w.close()
S={}
S['y1']=3.4
S['click1']=S['y1']+D['y1']+0.6
S['click2']=S['click1']+0.7
S['cb0']=S['click2']+0.4
S['th2']=S['cb0']+0.3
S['cb1']=S['th2']+D['th2']+1.8
S['y2']=S['cb1']+0.3
S['r1']=S['y2']+D['y2']+0.7
S['y3']=S['r1']+D['r1']+0.6
S['r2']=S['y3']+D['y3']+2.6
S['y4']=S['r2']+D['r2']+0.7
S['r3']=S['y4']+D['y4']+0.8
S['y5']=S['r3']+D['r3']+0.8
S['tl0']=S['y3']-0.1
S['tl1']=S['r3']+D['r3']+0.8
S['fb0']=S['y5']+D['y5']+1.0
for i,k in enumerate(['f1','f2','f3','f4','f5']):
    S[k]=S['fb0']+0.3+i*3.0
S['fb1']=S['f5']+D['f5']+1.0
S['f6']=S['fb1']+0.4
S['k1']=S['f6']+D['f6']+1.0
S['s_end']=S['k1']+D['k1']+1.4
S['end']=S['s_end']; S['total']=S['end']+3.4
S['dur']=D
json.dump(S,open('ep9b/sched.json','w'),ensure_ascii=False,indent=1)
SR=48000; buf=[0.0]*int(SR*(S['total']+1))
for key,who,text,kind in LINES:
    af='aresample=48000' if kind=='say' else 'aresample=48000,lowpass=f=3800,aecho=0.8:0.6:60:0.25,volume=0.9'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'ep9b/{key}.wav','-af',af,'-ac','1',f'ep9b/{key}_p.wav'],check=True)
    w=wave.open(f'ep9b/{key}_p.wav'); n=w.getnframes(); data=struct.unpack('<%dh'%n,w.readframes(n)); w.close()
    i0=int((S[key]+0.05)*SR)
    for k,v in enumerate(data):
        if i0+k<len(buf): buf[i0+k]+=v/32768
g=0.9/max(abs(x) for x in buf)
w=wave.open('voice_ep9.wav','w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes(b''.join(struct.pack('<h',int(max(-1,min(1,x*g))*32767)) for x in buf)); w.close()
print({k:round(v,1) for k,v in S.items() if k!='dur'})
