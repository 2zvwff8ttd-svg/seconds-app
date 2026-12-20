import sys, json, wave, os; sys.path.insert(0,'.')
from vv import make
SID=8; SP=1.05
T={
 'h1':["宇宙に行くと、身長が伸びます。","NASAによると、最大で三パーセント。身長百八十センチの人なら、およそ五センチです。","地球では、重力で背骨が押し縮められています。宇宙では、その重さがなくなって、背骨が伸びると考えられています。","ただし、代わりに背中が痛くなります。半数以上のアメリカの宇宙飛行士が、背中の痛みを経験しています。","地球に戻ると、数か月で、元の身長に戻ります。","同じ体でも、重力しだいで、サイズが変わる。保存して、友達に教えてね。"],
 'h2':["ミツバチは、ゼロを理解しています。","オーストラリアとフランスの研究チームが、ミツバチに、数の少ないほうを選ぶ練習をさせました。","そのあと、何もないカードを見せると、ミツバチは、ゼロを、いちばん少ない数として選びました。","ゼロと六は選べても、ゼロと一は、迷いやすかったそうです。","ミツバチの脳は、神経細胞が百万個もありません。それでも、数の順番がわかります。","小さな脳でも、意外と、できることは多い。保存して、友達に教えてね。"],
}
s=make(set(range(24))); os.makedirs('nar6',exist_ok=True); out={}
for k,ls in T.items():
    r=[]
    for i,t in enumerate(ls):
        p=f'nar6/{k}_{i}.wav'; q=s.create_audio_query(t,SID)
        print(k,i,'/'.join(''.join(m.text for m in ap.moras)+('？' if ap.is_interrogative else '') for ap in q.accent_phrases))
        q.speed_scale=SP; q.pause_length_scale=1.0; q.intonation_scale=1.0
        open(p,'wb').write(s.synthesis(q,SID)); w=wave.open(p); r.append(round(w.getnframes()/w.getframerate(),2)); w.close()
    out[k]=r; print(k,r)
json.dump(out,open('nar6/index.json','w'))
