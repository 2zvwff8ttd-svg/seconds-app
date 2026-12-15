import sys, json, wave, struct, subprocess; sys.path.insert(0,'.')
from vv import make
VO={'yuki':(11,1.0,0.0,1.0),'riku':(12,1.0,-0.03,0.88),'kana':(14,0.95,0.0,1.0)}
LINES=[
 ('th2','yuki','…あれ？ なんで料理本はだめだと思ってたんだっけ','th'),
 ('th3','yuki','…思い出せない。いつもの場所が、いちばん安全だ','th'),
 ('th4','yuki','…この88ページのメモ、誰が書いたんだろう','th'),
 ('th5','yuki','…まあいい。ここに挟もう','th'),
 ('k1','kana','…本当に、荷物があった','say'),
 ('k2','kana','…このメモ。わたしの字だ','say'),
 ('k3','kana','りくって、誰？ …でも、信じる','th'),
 ('k4','kana','ゆうきの料理本…！','say'),
 ('y1','yuki','…おかえり。荷物、あった？','say'),
 ('k5','kana','ゆうき、ごめん','say'),
 ('th6','yuki','…まずい。料理本を','th'),
 ('r1','riku','…ここは？','say'),
 ('k6','kana','…りく！ 思い出した','say'),
 ('th7','yuki','…なんで、見つかったんだ','th'),
]
s=make({0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15})
D={}
for key,who,text,kind in LINES:
    sid,sp,pi,inton=VO[who]
    q=s.create_audio_query(text,sid); q.speed_scale=sp*(0.93 if kind=='th' else 1); q.pitch_scale=pi; q.intonation_scale=inton; q.pause_length_scale=0.55
    if kind=='th': q.volume_scale=0.8
    open(f'ep8b/{key}.wav','wb').write(s.synthesis(q,sid))
    w=wave.open(f'ep8b/{key}.wav'); D[key]=w.getnframes()/w.getframerate(); w.close()
S={}
S['sA']=0.0
S['th2']=3.4
S['th3']=S['th2']+D['th2']+0.6
S['open']=S['th3']+D['th3']+0.3   # 料理本を開く
S['pg0']=S['open']+0.6            # 88ページのアップ
S['th4']=S['pg0']+0.4
S['th5']=S['th4']+D['th4']+0.8
S['hide']=S['th5']+D['th5']+0.2   # 写真を挟む
S['pg1']=S['hide']+1.2
S['sA_end']=S['pg1']+0.4
S['sB']=S['sA_end']
S['k1']=S['sB']+1.4
S['k2']=S['k1']+D['k1']+0.8
S['mm0']=S['k2']-0.2; S['mm1']=S['k2']+D['k2']+1.4   # かなでのメモ
S['k3']=S['mm1']+0.2
S['k4']=S['k3']+D['k3']+0.6
S['sB_end']=S['k4']+D['k4']+0.9
S['sC']=S['sB_end']
S['y1']=S['sC']+0.9
S['k5']=S['y1']+D['y1']+0.7
S['th6']=S['k5']+D['k5']+0.4
S['tear0']=S['th6']+D['th6']+0.3
S['tear1']=S['tear0']+1.1
S['flash']=S['tear1']+0.15
S['r1']=S['flash']+1.0
S['k6']=S['r1']+D['r1']+0.5
S['th7']=S['k6']+D['k6']+0.7
S['s_end']=S['th7']+D['th7']+1.4
S['end']=S['s_end']; S['total']=S['end']+3.4
S['dur']=D
json.dump(S,open('ep8b/sched.json','w'),ensure_ascii=False,indent=1)
SR=48000; buf=[0.0]*int(SR*(S['total']+1))
for key,who,text,kind in LINES:
    af='aresample=48000' if kind=='say' else 'aresample=48000,lowpass=f=3800,aecho=0.8:0.6:60:0.25,volume=0.9'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'ep8b/{key}.wav','-af',af,'-ac','1',f'ep8b/{key}_p.wav'],check=True)
    w=wave.open(f'ep8b/{key}_p.wav'); n=w.getnframes(); data=struct.unpack('<%dh'%n,w.readframes(n)); w.close()
    i0=int((S[key]+0.05)*SR)
    for k,v in enumerate(data):
        if i0+k<len(buf): buf[i0+k]+=v/32768
g=0.9/max(abs(x) for x in buf)
w=wave.open('voice_ep8.wav','w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes(b''.join(struct.pack('<h',int(max(-1,min(1,x*g))*32767)) for x in buf)); w.close()
print({k:round(v,1) for k,v in S.items() if k!='dur'})
