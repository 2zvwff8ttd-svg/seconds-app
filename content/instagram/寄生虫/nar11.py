import sys, json, wave, os; sys.path.insert(0,'.')
from vv import make
SID=8; SP=1.1
T={
 'w1':["もしも、人間が、ハリガネムシに寄生されたら。その1日です。","朝。体の中で、ハリガネムシが、育ち切りました。","昼。なぜか、水面が、まぶしく感じます。","水面に多い、水平偏光という光に、引き寄せられるからです。感染したカマキリは、16匹中14匹が、その光の強い池に、入りました。","夕方。理由もなく、水に飛び込みます。","すると、ハリガネムシは、体から出て、水の中で暮らし始めます。どうやって操るのかは、まだ、はっきり分かっていません。","日本の川では、飛び込んだカマドウマが、魚の大事なごはん。研究者は、渓流の魚の年間エネルギーの、約6割と話しています。","本物の宿主は、カマキリやカマドウマ。人間では、ありません。保存して、友達に教えてね。"],
}
s=make(set(range(24))); os.makedirs('nar11',exist_ok=True); out={}
for k,ls in T.items():
    r=[]
    for i,t in enumerate(ls):
        p=f'nar11/{k}_{i}.wav'; q=s.create_audio_query(t,SID)
        print(k,i,'/'.join(''.join(m.text for m in ap.moras)+('？' if ap.is_interrogative else '') for ap in q.accent_phrases))
        q.speed_scale=SP; q.pause_length_scale=1.0; q.intonation_scale=1.0
        open(p,'wb').write(s.synthesis(q,SID)); w=wave.open(p); r.append(round(w.getnframes()/w.getframerate(),2)); w.close()
    out[k]=r; print(k,r)
json.dump(out,open('nar11/index.json','w'))
