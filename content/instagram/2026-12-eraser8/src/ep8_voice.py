import sys, json, wave, struct, subprocess; sys.path.insert(0,'.')
from vv import make
VO={'yuki':(11,1.0,0.0,1.0),'kana':(14,0.95,0.0,1.0)}
LINES=[
 ('th1','kana','…写真が、白くなってきてる','th'),
 ('k1','kana','ゆうきがりくにしたみたいに、破れば…','say'),
 ('y0','yuki','かなで、待て！','say'),
 ('y1','yuki','…その写真、よこせ','say'),
 ('k2','kana','やめて、ゆうき！','say'),
 ('th3','kana','…白紙になった。間に合わなかった','th'),
 ('y2','yuki','…ごめん。きみの名前、なんだっけ','say'),
 ('th4','yuki','…撮るたび、思い出が1つ消える。これだったのか','th'),
 ('k3','kana','…私のことも、覚えてないんだ','say'),
]
s=make({0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15})
D={}
for key,who,text,kind in LINES:
    sid,sp,pi,inton=VO[who]
    q=s.create_audio_query(text,sid); q.speed_scale=sp*(0.93 if kind=='th' else 1); q.pitch_scale=pi; q.intonation_scale=inton; q.pause_length_scale=0.55
    if kind=='th': q.volume_scale=0.8
    if key=='y0': q.volume_scale=1.2; q.intonation_scale=1.3
    open(f'ep8v/{key}.wav','wb').write(s.synthesis(q,sid))
    w=wave.open(f'ep8v/{key}.wav'); D[key]=w.getnframes()/w.getframerate(); w.close()
S={}
S['th1']=3.3
S['k1']=S['th1']+D['th1']+0.7
S['y0']=S['k1']+D['k1']+0.6
S['run0']=S['y0']-0.2
S['run1']=S['run0']+4.2
S['y1']=S['run1']+0.2
S['snatch']=S['y1']+D['y1']*0.7
S['k2']=S['y1']+D['y1']+0.4
S['blank0']=S['k2']+D['k2']+0.5
S['blank1']=S['blank0']+2.6
S['th3']=S['blank0']+0.6
S['y2']=S['blank1']+0.3
S['th4']=S['y2']+D['y2']+0.8
S['rc0']=S['th4']-0.3
S['rc1']=S['th4']+D['th4']+0.7
S['k3']=S['rc1']+0.5
S['s_end']=S['k3']+D['k3']+1.3
S['end']=S['s_end']; S['total']=S['end']+3.4
S['dur']=D
json.dump(S,open('ep8v/sched.json','w'),ensure_ascii=False,indent=1)
SR=48000; buf=[0.0]*int(SR*(S['total']+1))
for key,who,text,kind in LINES:
    af='aresample=48000' if kind=='say' else 'aresample=48000,lowpass=f=3800,aecho=0.8:0.6:60:0.25,volume=0.9'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'ep8v/{key}.wav','-af',af,'-ac','1',f'ep8v/{key}_p.wav'],check=True)
    w=wave.open(f'ep8v/{key}_p.wav'); n=w.getnframes(); data=struct.unpack('<%dh'%n,w.readframes(n)); w.close()
    i0=int((S[key]+0.05)*SR)
    for k,v in enumerate(data):
        if i0+k<len(buf): buf[i0+k]+=v/32768
g=0.9/max(abs(x) for x in buf)
w=wave.open('voice_ep8.wav','w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes(b''.join(struct.pack('<h',int(max(-1,min(1,x*g))*32767)) for x in buf)); w.close()
print({k:round(v,1) for k,v in S.items() if k!='dur'})
