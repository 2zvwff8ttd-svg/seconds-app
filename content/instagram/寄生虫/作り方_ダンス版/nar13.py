import sys, json, wave, os; sys.path.insert(0,'.')
from vv import make
SID=8; SP=1.3
T={
 'x1':["ハリガネムシに寄生された、人間の1日。","朝。コップの水が、気になる。十杯目。","通勤中。川を見つけて、全力で手を振る。","会議中。ホワイトボードが、まぶしくて、話が入らない。","昼。ラーメンのスープに、顔を突っ込む。","午後。噴水を見つけて、スーツのまま、ダッシュ。","止めに来た上司も、巻き込む。","夜。川辺で、突然、謎のダンスを踊り始める。","そして、川にダイブ。体から、ハリガネムシが、出てきた。","ハリガネムシは、元気に泳いでいった。人間は、風邪をひいた。","ちなみに、本物の宿主は、カマキリ。感染した16匹中14匹が、水面の光に引き寄せられて、水に入りました。保存して、友達に教えてね。"],
}
s=make(set(range(24))); os.makedirs('nar13',exist_ok=True); out={}
for k,ls in T.items():
    r=[]
    for i,t in enumerate(ls):
        p=f'nar13/{k}_{i}.wav'; q=s.create_audio_query(t,SID)
        print(k,i,'/'.join(''.join(m.text for m in ap.moras)+('？' if ap.is_interrogative else '') for ap in q.accent_phrases))
        q.speed_scale=SP; q.pause_length_scale=0.35; q.intonation_scale=1.0
        open(p,'wb').write(s.synthesis(q,SID)); w=wave.open(p); r.append(round(w.getnframes()/w.getframerate(),2)); w.close()
    out[k]=r; print(k,r)
json.dump(out,open('nar13/index.json','w'))
