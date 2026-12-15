import sys, json, wave, struct, subprocess; sys.path.insert(0,'.')
from vv import make
VO={'yuki':(11,1.0,0.0,1.0),'riku':(12,1.0,-0.03,0.88),'kana':(14,0.95,0.0,1.0)}
LINES=[
 ('r2','riku','…ゆうき。おまえ、おれを撮ったよな','say'),
 ('r3','riku','…そっか。そう、だよな','say'),
 ('th1','yuki','…覚えてるのか','th'),
 ('y1','yuki','…なに言ってんの。夢でも見たんだろ','say'),
 ('k1','kana','りく。昨日、ほんとに何もなかった？','say'),
 ('r4','riku','…何もないよ。カメラなんて、知らないし','say'),
 ('tk1','kana','…カメラ？ わたし、言ってない','th'),
 ('tk2','kana','…りく。なにを、知ってるの','th'),
]
s=make({0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15})
D={}
for key,who,text,kind in LINES:
    sid,sp,pi,inton=VO[who]
    q=s.create_audio_query(text,sid); q.speed_scale=sp*(0.93 if kind=='th' else 1); q.pitch_scale=pi; q.intonation_scale=inton; q.pause_length_scale=0.55
    if kind=='th': q.volume_scale=0.8
    open(f'ep5v/{key}.wav','wb').write(s.synthesis(q,sid))
    w=wave.open(f'ep5v/{key}.wav'); D[key]=w.getnframes()/w.getframerate(); w.close()
S={}
S['s1']=0.0
S['r2']=3.3
S['th1']=S['r2']+D['r2']+0.8
S['y1']=S['th1']+D['th1']+0.8
S['r3']=S['y1']+D['y1']+0.9
S['s1_end']=S['r3']+D['r3']+1.2
S['s2']=S['s1_end']
S['k1']=S['s2']+1.2
S['r4']=S['k1']+D['k1']+1.0
S['tk1']=S['r4']+D['r4']+0.8
S['tk2']=S['tk1']+D['tk1']+0.9
S['wr0']=S['tk2']+0.2
S['wr1']=S['tk2']+D['tk2']+1.0
S['s2_end']=S['wr1']
S['end']=S['s2_end']; S['total']=S['end']+3.4
S['dur']=D
json.dump(S,open('ep5v/sched.json','w'),ensure_ascii=False,indent=1)
SR=48000; buf=[0.0]*int(SR*(S['total']+1))
for key,who,text,kind in LINES:
    af='aresample=48000' if kind=='say' else 'aresample=48000,lowpass=f=3800,aecho=0.8:0.6:60:0.25,volume=0.9'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'ep5v/{key}.wav','-af',af,'-ac','1',f'ep5v/{key}_p.wav'],check=True)
    w=wave.open(f'ep5v/{key}_p.wav'); n=w.getnframes(); data=struct.unpack('<%dh'%n,w.readframes(n)); w.close()
    i0=int((S[key]+0.05)*SR)
    for k,v in enumerate(data):
        if i0+k<len(buf): buf[i0+k]+=v/32768
g=0.9/max(abs(x) for x in buf)
w=wave.open('voice_ep5.wav','w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes(b''.join(struct.pack('<h',int(max(-1,min(1,x*g))*32767)) for x in buf)); w.close()
print({k:round(v,1) for k,v in S.items() if k!='dur'})
