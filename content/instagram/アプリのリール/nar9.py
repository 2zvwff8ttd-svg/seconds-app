import sys, json, wave, os; sys.path.insert(0,'.')
from vv import make
SID=8; SP=1.1
T={
 'm1':["あなた今、暇で、一人で、この動画見てますね。","休みの日、家で一人で過ごしていました。せっかくの休みなのに、このまま終わるのが嫌でした。","せっかく暇な時間だったのに、一人で過ごしました。友達と遊べませんでした。後で聞いたら、他にも暇な友達がいたんです。","だから思いました。暇な時間は、一人で過ごさなくていい。友達と過ごしたいんです。","暇な友達同士が、すぐに遊べるようにしたい。一人で暇な時間を過ごす人を、なくしたい。友達を誘いやすくしたい。","だから、暇な友達がすぐ分かる、アプリを作りました。","一週間分の暇な時間が見えて、重なったら通知が来ます。重なった時間は、ホームから見えます。","急にひまになった時は、いまひまボタンを押します。友達全員に通知がいって、そこから遊びに誘えます。そこから、チャットまで行けます。","誘っても、断られるこわさは、小さくなります。暇な人同士で、遊べます。","暇な友達は、きっと近くにいる。暇な時間は、一人で過ごさなくていいんです。"],
}
s=make(set(range(24))); os.makedirs('nar9',exist_ok=True); out={}
for k,ls in T.items():
    r=[]
    for i,t in enumerate(ls):
        p=f'nar9/{k}_{i}.wav'; q=s.create_audio_query(t,SID)
        print(k,i,'/'.join(''.join(m.text for m in ap.moras)+('？' if ap.is_interrogative else '') for ap in q.accent_phrases))
        q.speed_scale=SP; q.pause_length_scale=1.0; q.intonation_scale=1.0
        open(p,'wb').write(s.synthesis(q,SID)); w=wave.open(p); r.append(round(w.getnframes()/w.getframerate(),2)); w.close()
    out[k]=r; print(k,r)
json.dump(out,open('nar9/index.json','w'))
