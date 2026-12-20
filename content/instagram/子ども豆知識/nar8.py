import sys, json, wave, os; sys.path.insert(0,'.')
from vv import make
SID=8; SP=1.05
T={
 'k1':["生まれたばかりの赤ちゃんの泣き声には、言葉のメロディが入っています。","ドイツの研究チームが、フランスとドイツの新生児、各三十人の泣き声を分析しました。","フランスの赤ちゃんは、声が上がっていく泣き方が多く、ドイツの赤ちゃんは、下がっていく泣き方が多かったそうです。","それぞれの言葉の、話し方の抑揚と、同じ向きでした。","お腹の中で聞いた言葉の抑揚が、影響していると考えられています。ただし、傾向です。","赤ちゃんは、生まれる前から、聞いている。保存して、家族に送ろう。"],
 'k2':["子どものほめ方で、次のやる気が変わります。","アメリカの研究です。子どもを二組に分けて、一方は「頭がいいね」、もう一方は「がんばったね」と、ほめました。","次の問題を選ばせると、頭がいいと言われた子は簡単な問題を、がんばったと言われた子は難しい問題を、選びやすくなりました。","失敗したあとも、がんばったと言われた子は、成績を保ちました。頭がいいと言われた子は、成績が下がりました。","能力をほめると、できる自分を見せることが、目的になりやすい、と研究者は考えています。","ほめるなら、結果より、努力のしかた。保存して、家族に送ろう。"],
 'k3':["生まれたばかりの赤ちゃんは、近くしか、はっきり見えません。","アメリカ小児科学会によると、新生児がいちばんよく見える距離は、二十から三十センチです。","これは、授乳のときの、お母さんの顔までの距離と、ほぼ同じです。","それより遠くは、かなりぼやけています。","顔を近づけたとき、赤ちゃんには、顔がいちばんはっきり見えます。","目の発達は、そのあと、少しずつ進みます。保存して、家族に送ろう。"],
}
s=make(set(range(24))); os.makedirs('nar8',exist_ok=True); out={}
for k,ls in T.items():
    r=[]
    for i,t in enumerate(ls):
        p=f'nar8/{k}_{i}.wav'; q=s.create_audio_query(t,SID)
        print(k,i,'/'.join(''.join(m.text for m in ap.moras)+('？' if ap.is_interrogative else '') for ap in q.accent_phrases))
        q.speed_scale=SP; q.pause_length_scale=1.0; q.intonation_scale=1.0
        open(p,'wb').write(s.synthesis(q,SID)); w=wave.open(p); r.append(round(w.getnframes()/w.getframerate(),2)); w.close()
    out[k]=r; print(k,r)
json.dump(out,open('nar8/index.json','w'))
