import sys, json, wave, struct, subprocess; sys.path.insert(0,'.')
from vv import make
VO={'yuki':(11,1.0,0.0,1.0),'riku':(12,1.0,-0.03,0.88),'kana':(14,0.95,0.0,1.0)}
LINES=[ # key, who, text, kind
 ('th1','yuki','…ただのカメラじゃん','th'),
 ('y1','yuki','昨日さ、なんか変だったろ','say'),
 ('r1','riku','…いや。ちょっと、疲れててさ','say'),
 ('y2','yuki','昨日、これ拾ってさ。記念に1枚、撮っていい？','say'),
 ('r2','riku','…いいよ','say'),
 ('r3','riku','また今度、ちゃんと話そう','say'),
 ('th2','yuki','…りく？','th'),
 ('k1','kana','…あれ。なんで私、泣いてるんだろ','say'),
 ('th3','yuki','…おれが、消した？','th'),
 ('th4','yuki','…最初から、いなかったことになってる','th'),
]
s=make({0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15})
D={}
for key,who,text,kind in LINES:
    sid,sp,pi,inton=VO[who]
    q=s.create_audio_query(text,sid); q.speed_scale=sp*(0.93 if kind=='th' else 1); q.pitch_scale=pi; q.intonation_scale=inton; q.pause_length_scale=0.55
    if kind=='th': q.volume_scale=0.8
    open(f'ep2v/{key}.wav','wb').write(s.synthesis(q,sid))
    w=wave.open(f'ep2v/{key}.wav'); D[key]=w.getnframes()/w.getframerate(); w.close()
# --- 進行表(秒) ---
S={}
S['flash1']=3.0; S['th1']=4.6
S['s1_end']=S['th1']+D['th1']+1.3
t=S['s1_end']; S['s2']=t
S['yuki_enter0']=t+0.2; S['yuki_enter1']=t+2.6
S['y1']=t+3.0
S['r1']=S['y1']+D['y1']+0.55
S['y2']=S['r1']+D['r1']+0.45
S['r2']=S['y2']+D['y2']+0.9
S['r3']=S['r2']+D['r2']+0.75
S['flash2']=S['r3']+D['r3']+0.8
S['mem0']=S['flash2']+1.3; S['mem1']=S['flash2']+4.9
S['photo_in0']=S['flash2']+5.0; S['photo_in1']=S['flash2']+6.7
S['th2']=S['flash2']+6.9
S['s2_end']=S['th2']+D['th2']+1.0
t=S['s2_end']; S['s5']=t
S['k1']=t+2.3
S['th3']=S['k1']+D['k1']+0.9
S['s5_end']=S['th3']+D['th3']+1.2
t=S['s5_end']; S['s6']=t; S['s6_end']=t+4.2
t=S['s6_end']; S['s7']=t
S['th4']=t+4.2
S['s7_end']=S['th4']+D['th4']+1.4
S['end']=S['s7_end']; S['total']=S['end']+3.4
S['dur']=D
json.dump(S,open('ep2v/sched.json','w'),ensure_ascii=False,indent=1)
# --- 声のトラック ---
SR=48000; buf=[0.0]*int(SR*(S['total']+1))
for key,who,text,kind in LINES:
    af='aresample=48000' if kind=='say' else 'aresample=48000,lowpass=f=3800,aecho=0.8:0.6:60:0.25,volume=0.9'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'ep2v/{key}.wav','-af',af,'-ac','1',f'ep2v/{key}_p.wav'],check=True)
    w=wave.open(f'ep2v/{key}_p.wav'); n=w.getnframes(); data=struct.unpack('<%dh'%n,w.readframes(n)); w.close()
    i0=int((S[key]+0.05)*SR)
    for k,v in enumerate(data):
        if i0+k<len(buf): buf[i0+k]+=v/32768
g=0.9/max(abs(x) for x in buf)
w=wave.open('voice_ep2.wav','w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes(b''.join(struct.pack('<h',int(max(-1,min(1,x*g))*32767)) for x in buf)); w.close()
print({k:round(v,2) for k,v in S.items() if k!='dur'})
