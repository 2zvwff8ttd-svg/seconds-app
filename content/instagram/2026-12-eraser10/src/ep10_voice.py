import sys, json, wave, struct, subprocess; sys.path.insert(0,'.')
from vv import make
VO={'yuki':(11,1.0,0.0,1.0),'riku':(12,1.0,-0.03,0.88),'kana':(14,0.95,0.0,1.0),'mom':(8,0.95,-0.06,1.0)}
LINES=[
 ('d1','kana','ここ、よさそうなお店。入ろう','say'),
 ('d2','yuki','おれ、お腹すいた','say'),
 ('th0','yuki','…この3ヶ月、母さんを探した。でも、手がかりは見つからなかった','th'),
 ('m1','mom','お待たせしました。日替わり定食です','say'),
 ('rt1','riku','…あの人は','th'),
 ('rt2','riku','…ゆうきの、母さん…','th'),
 ('rt2b','riku','…あの人は、ゆうきを覚えてない','th'),
 ('rt2c','riku','…おれ以外みんな、記憶が消えちゃってるんだ','th'),
 ('rt2d','riku','…言えない。あの人は、ゆうきを覚えてないから','th'),
 ('y1','yuki','いただきます。…おいしいね','say'),
 ('k1','kana','ほんと。落ち着く味','say'),
 ('m2','mom','ふふ、ありがとうございます。ごゆっくり','say'),
 ('k2','kana','りく、泣いてるの？','say'),
 ('yw','yuki','…え、りく？ なんで泣いてんだよ、ははっ','say'),
 ('r2','riku','…ご飯が、おいしくて','say'),
 ('y2','yuki','ごちそうさまでした。…また来よう','say'),
 ('ty','yuki','…なんでだろう。あの店、少し懐かしかった','th'),
 ('fy','yuki','今日バイトなんだよ。また今度でいい？','fl'),
 ('fr','riku','…そっか。また今度、な','fl'),
 ('rt3','riku','…あのとき落とした写真は、雨で破れてた','th'),
 ('rt4','riku','…だから、あの人だけ、戻ったんだ','th'),
]
s=make({0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15})
D={}
for key,who,text,kind in LINES:
    sid,sp,pi,inton=VO[who]
    q=s.create_audio_query(text,sid); q.speed_scale=sp*(0.93 if kind in('th','fl') else 1); q.pitch_scale=pi; q.intonation_scale=inton; q.pause_length_scale=0.55
    if kind=='th': q.volume_scale=0.8
    open(f'ep10v/{key}.wav','wb').write(s.synthesis(q,sid))
    w=wave.open(f'ep10v/{key}.wav'); D[key]=w.getnframes()/w.getframerate(); w.close()
S={}
S['d1']=3.4
S['d2']=S['d1']+D['d1']+0.5
S['th0']=S['d2']+D['d2']+0.8
S['m1']=S['th0']+D['th0']+1.2
S['rt1']=S['m1']+D['m1']+0.8
S['rt2']=S['rt1']+D['rt1']+0.5
S['rt2b']=S['rt2']+D['rt2']+0.5
S['rt2c']=S['rt2b']+D['rt2b']+0.5
S['rt2d']=S['rt2c']+D['rt2c']+0.5
S['y1']=S['rt2d']+D['rt2d']+1.2
S['k1']=S['y1']+D['y1']+0.6
S['m2']=S['k1']+D['k1']+0.6
S['k2']=S['m2']+D['m2']+0.9
S['yw']=S['k2']+D['k2']+0.4
S['r2']=S['yw']+D['yw']+0.6
S['sA_end']=S['r2']+D['r2']+1.3
S['sB']=S['sA_end']
S['y2']=S['sB']+1.2
S['ty']=S['y2']+D['y2']+0.8
S['sB_end']=S['ty']+D['ty']+1.0
S['sC']=S['sB_end']
S['fy']=S['sC']+1.2
S['fr']=S['fy']+D['fy']+0.5
S['fz0']=S['fr']+D['fr']+0.7
S['rt3']=S['fz0']+0.4
S['ph0']=S['fz0']+2.6
S['rt4']=S['rt3']+D['rt3']+0.9
S['s_end']=max(S['rt4']+D['rt4'],S['ph0']+3.0)+1.6
S['end']=S['s_end']; S['total']=S['end']+3.4
S['dur']=D
json.dump(S,open('ep10v/sched.json','w'),ensure_ascii=False,indent=1)
SR=48000; buf=[0.0]*int(SR*(S['total']+1))
for key,who,text,kind in LINES:
    af='aresample=48000' if kind=='say' else 'aresample=48000,lowpass=f=3800,aecho=0.8:0.6:60:0.25,volume=0.9'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'ep10v/{key}.wav','-af',af,'-ac','1',f'ep10v/{key}_p.wav'],check=True)
    w=wave.open(f'ep10v/{key}_p.wav'); n=w.getnframes(); data=struct.unpack('<%dh'%n,w.readframes(n)); w.close()
    i0=int((S[key]+0.05)*SR)
    for k,v in enumerate(data):
        if i0+k<len(buf): buf[i0+k]+=v/32768
g=0.9/max(abs(x) for x in buf)
w=wave.open('voice_ep10.wav','w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes(b''.join(struct.pack('<h',int(max(-1,min(1,x*g))*32767)) for x in buf)); w.close()
print({k:round(v,1) for k,v in S.items() if k!='dur'})
