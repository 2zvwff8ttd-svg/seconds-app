import sys, json, wave, struct; sys.path.insert(0,'.')
from vv import make
T_P,T_R,T_C,CDUR=29.5,41.5,45.5,8.4
LINES=[ # (start, who, text, kind)
 (5.4,'yuki','おつかれ。すごい雨だな','say'),
 (7.9,'riku','…うん','say'),
 (10.0,'riku','なあ。今日さ、ゆうきの家、行っていい？','say'),
 (13.6,'yuki','今日バイトなんだよ。また今度でいい？','say'),
 (17.4,'riku','…そっか','say'),
 (19.4,'riku','また今度、な','say'),
 (24.2,'yuki','…あいつ、どうしたんだ','th'),
 (T_P+0.4,'yuki','…いいな。おれ、母さんいないから','th'),
 (T_P+3.6,'yuki','…ん？ なんだこれ','th'),
 (T_P+5.9,'yuki','カメラ…？ このままだと壊れるな','th'),
 (T_P+8.6,'yuki','持って帰るか','th'),
 (T_C+CDUR+1.15,'yuki','…は？','say'),
]
V={'yuki':(99,1.0,0.0,1.0),'riku':(55,1.0,0.0,1.0)}
s=make(set(range(24)))
SR=24000; durs=[]
for i,(t,who,text,kind) in enumerate(LINES):
    sid,sp,pi,inton=V[who]
    q=s.create_audio_query(text,sid); q.speed_scale=sp*(0.93 if kind=='th' else 1); q.pitch_scale=pi; q.intonation_scale=inton
    q.pause_length_scale=0.55
    if kind=='th': q.volume_scale=0.8
    wav=s.synthesis(q,sid); open(f'ep1v/{i:02d}.wav','wb').write(wav)
    w=wave.open(f'ep1v/{i:02d}.wav'); durs.append(w.getnframes()/w.getframerate()); w.close()
json.dump([[t,who,text,kind,round(d,2)] for (t,who,text,kind),d in zip(LINES,durs)],open('ep1v/lines.json','w'),ensure_ascii=False)
print([round(d,2) for d in durs])
