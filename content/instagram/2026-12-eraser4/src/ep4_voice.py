import sys, json, wave, struct, subprocess; sys.path.insert(0,'.')
from vv import make
VO={'yuki':(11,1.0,0.0,1.0),'riku':(12,1.0,-0.03,0.88),'kana':(14,0.95,0.0,1.0)}
LINES=[
 ('th1','yuki','…この写真は、明日の午後には白紙になる','th'),
 ('th2','yuki','…こんな時間に、誰だ','th'),
 ('k0','kana','ゆうき、いる？ ちょっとだけ、話したくて','say'),
 ('k1','kana','…あれ。机の上のそれ、何の写真？','say'),
 ('th3','yuki','…見られたら、おれが消える','th'),
 ('y1','yuki','…何でもない','say'),
 ('k2','kana','…なんで、破いたの？','say'),
 ('y2','yuki','…いらないから','say'),
 ('k3','kana','ゆうき、最近へんだよ','say'),
 ('th4','yuki','…これで、いい','th'),
 ('r1','riku','…おれ、撮られた？','say'),
 ('th5','yuki','…りくが、戻った…','th'),
 ('y3','yuki','…りく？ …おまえ、なんで','say'),
 ('r2','riku','…わかんねえ。気づいたら、ここにいた','say'),
 ('th6','yuki','…写真を、破ったから…？','th'),
 ('th7','yuki','…読めなかった8行目が、読めるようになってる','th'),
]
s=make({0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15})
D={}
for key,who,text,kind in LINES:
    sid,sp,pi,inton=VO[who]
    q=s.create_audio_query(text,sid); q.speed_scale=sp*(0.93 if kind=='th' else 1); q.pitch_scale=pi; q.intonation_scale=inton; q.pause_length_scale=0.55
    if kind=='th': q.volume_scale=0.8
    open(f'ep4v/{key}.wav','wb').write(s.synthesis(q,sid))
    w=wave.open(f'ep4v/{key}.wav'); D[key]=w.getnframes()/w.getframerate(); w.close()
S={}
S['s1']=3.0; S['th1']=3.6
S['chime']=S['th1']+D['th1']+1.2
S['th2']=S['chime']+0.7
S['s1_end']=S['th2']+D['th2']+0.8
t=S['s1_end']; S['s2']=t
S['open']=t+0.7
S['k0']=t+1.5
S['s2_end']=S['k0']+D['k0']+1.0
t=S['s2_end']; S['s3']=t
S['k1']=t+1.6
S['th3']=S['k1']+D['k1']+0.6
S['rc0']=S['th3']-0.3; S['rc1']=S['th3']+D['th3']+0.6
S['y1']=S['th3']+D['th3']+1.2
S['tear0']=S['y1']+D['y1']+0.7
S['tear1']=S['tear0']+0.9
S['k2']=S['tear1']+1.0
S['y2']=S['k2']+D['k2']+0.6
S['k3']=S['y2']+D['y2']+0.8
S['th4']=S['k3']+D['k3']+0.9
S['s3_end']=S['th4']+D['th4']+1.0
t=S['s3_end']; S['s4']=t
S['bell']=t+1.2
S['open2']=t+2.0
S['r1']=t+3.0
S['th5']=S['r1']+D['r1']+0.9
S['y3']=S['th5']+D['th5']+0.6
S['r2']=S['y3']+D['y3']+0.7
S['th6']=S['r2']+D['r2']+0.8
S['th7']=S['th6']+D['th6']+0.9
S['rc2_0']=S['th7']-0.3
S['rc2_1']=S['th7']+D['th7']+2.4
S['s4_end']=S['rc2_1']+0.6
S['end']=S['s4_end']; S['total']=S['end']+3.4
S['dur']=D
json.dump(S,open('ep4v/sched.json','w'),ensure_ascii=False,indent=1)
SR=48000; buf=[0.0]*int(SR*(S['total']+1))
for key,who,text,kind in LINES:
    af='aresample=48000' if kind=='say' else 'aresample=48000,lowpass=f=3800,aecho=0.8:0.6:60:0.25,volume=0.9'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'ep4v/{key}.wav','-af',af,'-ac','1',f'ep4v/{key}_p.wav'],check=True)
    w=wave.open(f'ep4v/{key}_p.wav'); n=w.getnframes(); data=struct.unpack('<%dh'%n,w.readframes(n)); w.close()
    i0=int((S[key]+0.05)*SR)
    for k,v in enumerate(data):
        if i0+k<len(buf): buf[i0+k]+=v/32768
g=0.9/max(abs(x) for x in buf)
w=wave.open('voice_ep4.wav','w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes(b''.join(struct.pack('<h',int(max(-1,min(1,x*g))*32767)) for x in buf)); w.close()
print({k:round(v,1) for k,v in S.items() if k!='dur'})
