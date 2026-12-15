import sys, json, wave, struct, subprocess; sys.path.insert(0,'.')
from vv import make
# 店長=剣崎雌雄(21) / ひなた=春日部つむぎ(8) / ゆうき=玄野武宏(11) / かなで=冥鳴ひまり(14)
VO={'yuki':(11,1.0,0.0,1.0),'mgr':(21,0.98,-0.02,1.1),'hina':(8,1.0,0.02,1.05),'kana':(14,0.95,0.0,1.0)}
LINES=[
 ('t1','mgr','また違算かよ。やる気あんのか','say'),
 ('th1','yuki','…さっきから、手が震える','th'),
 ('y1','yuki','店長、りくって知ってます？','say'),
 ('t2','mgr','…誰だそれ。くだらん話してないで、品出ししろ','say'),
 ('t3','mgr','おい、聞いてんのか！','say'),
 ('th2','yuki','…本当に、消えるのか。もう1回だけ','th'),
 ('h1','hina','あれ、このロッカー、誰のでしたっけ？','say'),
 ('h2','hina','ずっと開かないんですよ、これ','say'),
 ('k1','kana','小学校の遠足のとき、ゆうきがお弁当ひっくり返したじゃん','say'),
 ('y2','yuki','…そんなこと、あったっけ','say'),
 ('k2','kana','それより、最近うちの歯ブラシが1本多いの。誰のか、分からなくて','say'),
 ('th3','yuki','…りくのだ','th'),
]
s=make({0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15})
D={}
for key,who,text,kind in LINES:
    sid,sp,pi,inton=VO[who]
    q=s.create_audio_query(text,sid); q.speed_scale=sp*(0.93 if kind=='th' else 1); q.pitch_scale=pi; q.intonation_scale=inton; q.pause_length_scale=0.55
    if kind=='th': q.volume_scale=0.8
    open(f'ep3v/{key}.wav','wb').write(s.synthesis(q,sid))
    w=wave.open(f'ep3v/{key}.wav'); D[key]=w.getnframes()/w.getframerate(); w.close()
S={}
S['s1']=3.0
S['t1']=S['s1']+0.8
S['th1']=S['t1']+D['t1']+0.6
S['s1_end']=S['th1']+D['th1']+1.0
t=S['s1_end']; S['s2']=t               # レジ(質問)
S['y1']=t+0.8
S['t2']=S['y1']+D['y1']+0.9
S['s2_end']=S['t2']+D['t2']+1.0
t=S['s2_end']; S['s3']=t                # バックヤード
S['t3']=t+2.4
S['th2']=S['t3']+D['t3']+0.5
S['flash']=S['th2']+D['th2']+0.9
S['s3_end']=S['flash']+2.8
t=S['s3_end']; S['s4']=t                # ロッカー
S['hina_in0']=t+0.3; S['hina_in1']=t+2.0
S['h1']=t+2.4
S['h2']=S['h1']+D['h1']+0.6
S['s4_end']=S['h2']+D['h2']+1.6
t=S['s4_end']; S['s5']=t                # 帰り道
S['yuki_in0']=t+0.2; S['yuki_in1']=t+2.2
S['k1']=t+2.6
S['y2']=S['k1']+D['k1']+0.7
S['mem']=S['y2']-0.2
S['k2']=S['y2']+D['y2']+1.0
S['th3']=S['k2']+D['k2']+0.8
S['s5_end']=S['th3']+D['th3']+1.6
S['end']=S['s5_end']; S['total']=S['end']+3.4
S['dur']=D
json.dump(S,open('ep3v/sched.json','w'),ensure_ascii=False,indent=1)
SR=48000; buf=[0.0]*int(SR*(S['total']+1))
for key,who,text,kind in LINES:
    af='aresample=48000' if kind=='say' else 'aresample=48000,lowpass=f=3800,aecho=0.8:0.6:60:0.25,volume=0.9'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'ep3v/{key}.wav','-af',af,'-ac','1',f'ep3v/{key}_p.wav'],check=True)
    w=wave.open(f'ep3v/{key}_p.wav'); n=w.getnframes(); data=struct.unpack('<%dh'%n,w.readframes(n)); w.close()
    i0=int((S[key]+0.05)*SR)
    for k,v in enumerate(data):
        if i0+k<len(buf): buf[i0+k]+=v/32768
g=0.9/max(abs(x) for x in buf)
w=wave.open('voice_ep3.wav','w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes(b''.join(struct.pack('<h',int(max(-1,min(1,x*g))*32767)) for x in buf)); w.close()
print({k:round(v,1) for k,v in S.items() if k!='dur'})
