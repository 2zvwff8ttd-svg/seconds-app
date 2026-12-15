import sys, json, wave, struct, subprocess; sys.path.insert(0,'.')
from vv import make
VO={'yuki':(11,1.0,0.0,1.0),'riku':(12,1.0,-0.03,0.88),'kana':(14,0.95,0.0,1.0)}
LINES=[
 ('k1','kana','ゆうきは、きっとまた使う。そのときは、りくを撮らせる','say'),
 ('r1','riku','…おれが忘れられても、いいのか','say'),
 ('k2','kana','忘れても、この字は信じる。…自分の字だから','say'),
 ('r2','riku','…わかった。やろう','say'),
 ('th1','yuki','…かなでとりくが、2人でうちに来た','th'),
 ('th2','yuki','…何か、企んでる','th'),
 ('th3','yuki','…でも、りくを消せば、かなではりくを忘れる','th'),
 ('th4','yuki','…そうなれば、企みごと消える','th'),
 ('thH1','yuki','…かなでは、おれの癖を知ってる。大事な紙は、いつも料理本に挟む','th'),
 ('thH2','yuki','…写真も、そこだと読まれてる。だから、別の場所に隠そう','th'),
 ('y1','yuki','…ごめん、りく','say'),
 ('k3','kana','…あれ？ いま、誰と話してたんだっけ','say'),
 ('th5','yuki','…ほんとに、忘れてる','th'),
 ('th5b','yuki','…でも、おれも何か、大事なことを忘れた気がする','th'),
 ('th6','yuki','…まだ何か、持ってるかもしれない','th'),
 ('y2','yuki','玄関に荷物、届いてるかも。受け取ってきて','say'),
 ('k4','kana','…うん、いいよ','say'),
 ('th7','yuki','…いまのうちに、写真を隠そう','th'),
]
s=make({0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15})
D={}
for key,who,text,kind in LINES:
    sid,sp,pi,inton=VO[who]
    q=s.create_audio_query(text,sid); q.speed_scale=sp*(0.93 if kind=='th' else 1); q.pitch_scale=pi; q.intonation_scale=inton; q.pause_length_scale=0.55
    if kind=='th': q.volume_scale=0.8
    open(f'ep7b/{key}.wav','wb').write(s.synthesis(q,sid))
    w=wave.open(f'ep7b/{key}.wav'); D[key]=w.getnframes()/w.getframerate(); w.close()
S={}
S['k1']=3.3
S['r1']=S['k1']+D['k1']+0.6
S['k2']=S['r1']+D['r1']+0.6
S['m0']=S['k2']+0.3; S['m1']=S['k2']+D['k2']+2.4
S['r2']=S['m1']+0.3
S['sA_end']=S['r2']+D['r2']+1.0
S['sB']=S['sA_end']
S['th1']=S['sB']+1.0
S['th2']=S['th1']+D['th1']+0.5
S['th3']=S['th2']+D['th2']+0.5
S['th4']=S['th3']+D['th3']+0.5
S['thH1']=S['th4']+D['th4']+0.5
S['thH2']=S['thH1']+D['thH1']+0.5
S['aim']=S['thH2']+D['thH2']+0.3
S['y1']=S['aim']+0.4
S['shutter']=S['y1']+D['y1']+0.5
S['vanish']=S['shutter']+0.15
S['k3']=S['shutter']+1.8
S['th5']=S['k3']+D['k3']+0.7
S['th5b']=S['th5']+D['th5']+0.5
S['th6']=S['th5b']+D['th5b']+0.5
S['y2']=S['th6']+D['th6']+0.6
S['k4']=S['y2']+D['y2']+0.5
S['leave']=S['k4']+D['k4']+0.3
S['th7']=S['leave']+1.0
S['s_end']=S['th7']+D['th7']+1.4
S['end']=S['s_end']; S['total']=S['end']+3.4
S['dur']=D
json.dump(S,open('ep7b/sched.json','w'),ensure_ascii=False,indent=1)
SR=48000; buf=[0.0]*int(SR*(S['total']+1))
for key,who,text,kind in LINES:
    af='aresample=48000' if kind=='say' else 'aresample=48000,lowpass=f=3800,aecho=0.8:0.6:60:0.25,volume=0.9'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'ep7b/{key}.wav','-af',af,'-ac','1',f'ep7b/{key}_p.wav'],check=True)
    w=wave.open(f'ep7b/{key}_p.wav'); n=w.getnframes(); data=struct.unpack('<%dh'%n,w.readframes(n)); w.close()
    i0=int((S[key]+0.05)*SR)
    for k,v in enumerate(data):
        if i0+k<len(buf): buf[i0+k]+=v/32768
g=0.9/max(abs(x) for x in buf)
w=wave.open('voice_ep7.wav','w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes(b''.join(struct.pack('<h',int(max(-1,min(1,x*g))*32767)) for x in buf)); w.close()
print({k:round(v,1) for k,v in S.items() if k!='dur'})
