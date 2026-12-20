import sys, json, wave, os; sys.path.insert(0,'.')
from vv import make
SID=8; SP=1.05
T={
 'g1':["友達になるには、およそ五十時間かかります。","アメリカの研究です。引っ越した大人と、大学の新入生を調べました。","知り合いから気軽な友達まで、およそ五十時間。友達で九十時間。親友は二百時間以上です。","数えられたのは、遊びや雑談の時間。いっしょに働く時間は、あまり数えられません。","仲が進む人ほど、会う時間を増やしていました。三週間で、二倍から三倍です。","友達は、会った時間の積み重ね。暇な日に一回会う。それが、最初の一歩です。"],
 'g2':["ポテチは、音で、おいしさが変わります。","人がポテチをかむ音を録音して、ヘッドホンで聞かせる実験です。","音を大きくすると、同じポテチが、パリッと新鮮に感じられました。","高い音を強くするだけでも、同じ結果でした。","脳は、舌や口の感触に、音も合わせて、食感を決めているからです。","二千八年に、イグ・ノーベル賞。次は、音も味わってみてください。"],
}
s=make(set(range(24))); os.makedirs('nar5',exist_ok=True); out={}
for k,ls in T.items():
    r=[]
    for i,t in enumerate(ls):
        p=f'nar5/{k}_{i}.wav'; q=s.create_audio_query(t,SID)
        print(k,i,'/'.join(''.join(m.text for m in ap.moras)+('？' if ap.is_interrogative else '') for ap in q.accent_phrases))
        q.speed_scale=SP; q.pause_length_scale=1.0; q.intonation_scale=1.0
        open(p,'wb').write(s.synthesis(q,SID)); w=wave.open(p); r.append(round(w.getnframes()/w.getframerate(),2)); w.close()
    out[k]=r; print(k,r)
json.dump(out,open('nar5/index.json','w'))
