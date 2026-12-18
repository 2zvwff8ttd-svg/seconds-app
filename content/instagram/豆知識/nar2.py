import sys, json, wave, os; sys.path.insert(0,'.')
from vv import make
SID=8; SP=1.2
T={
 'v1':["勉強のやる気が出ない日。これだけ決めて。","先に決めるのは、いつ、どこで、何を。この3つだけ。","たとえば、夕食のあと、机で、英単語を10個。","もし何々したら、何々する。そう決めた人は、達成しやすい。","今日は、もし、を1つ。保存して、夜に見返そう。"],
 'v2':["テスト前日。覚えたことが残るのは、どっち？ A、徹夜。B、寝る。","答えは、B。勉強の直後の睡眠が、大事とされています。","寝ている間に、脳が覚えたことを、定着させる。","前日は、やりきったら、寝る。保存して、前日に見返そう。"],
 'v3':["テスト勉強。1週間後に残るのは、どっち？ A、読み直す。B、思い出す。","答えは、B。思い出す練習。1週間後の記憶が多かった。","5分後は、読み直しが上。2日後と1週間後は、逆転。","勉強の最後は、本を閉じて、思い出す。保存して、勉強前に見返そう。"],
 'v4':["暗記の勉強。長く覚えやすいのは、どっち？ A、前日に一気に。B、日を分ける。","答えは、B。同じ時間なら、分けたほうが長く覚えやすい。","言葉の暗記では、多くの研究で、分ける利点が出ました。","今日覚えたことを、明日も少し見返そう。保存してね。"],
}
CD=["さん","に","いち"]
s=make(set(range(24)))
os.makedirs('nar2',exist_ok=True); out={}
def syn(text,path,sp=SP):
    q=s.create_audio_query(text,SID); q.speed_scale=sp; q.pause_length_scale=0.45; q.intonation_scale=1.1
    open(path,'wb').write(s.synthesis(q,SID)); w=wave.open(path); d=w.getnframes()/w.getframerate(); w.close(); return round(d,2)
for k,ls in T.items():
    out[k]={'lines':[syn(t,f'nar2/{k}_{i}.wav') for i,t in enumerate(ls)]}
    if k!='v1': out[k]['cd']=[syn(t,f'nar2/{k}_cd{i}.wav',1.0) for i,t in enumerate(CD)]
    print(k,out[k])
json.dump(out,open('nar2/index.json','w'))
