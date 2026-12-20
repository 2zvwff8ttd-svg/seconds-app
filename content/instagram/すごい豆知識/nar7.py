import sys, json, wave, os; sys.path.insert(0,'.')
from vv import make
SID=8; SP=1.05
T={
 'h3':["猫は、自分の名前を、聞き分けています。","日本の上智大学の研究です。七十八匹の猫に、別の言葉を何度か聞かせて、慣れさせました。","そのあと、その猫の名前を聞かせると、耳や頭を動かして、反応しました。","飼い主ではない人の声でも、同じ結果でした。","家で飼われている猫は、いっしょに暮らす別の猫の名前とも、聞き分けました。","返事をしないのは、聞こえていないからではないかもしれません。保存して、猫好きの友達に送ろう。"],
}
s=make(set(range(24))); os.makedirs('nar7',exist_ok=True); out={}
for k,ls in T.items():
    r=[]
    for i,t in enumerate(ls):
        p=f'nar7/{k}_{i}.wav'; q=s.create_audio_query(t,SID)
        print(k,i,'/'.join(''.join(m.text for m in ap.moras)+('？' if ap.is_interrogative else '') for ap in q.accent_phrases))
        q.speed_scale=SP; q.pause_length_scale=1.0; q.intonation_scale=1.0
        open(p,'wb').write(s.synthesis(q,SID)); w=wave.open(p); r.append(round(w.getnframes()/w.getframerate(),2)); w.close()
    out[k]=r; print(k,r)
json.dump(out,open('nar7/index.json','w'))
