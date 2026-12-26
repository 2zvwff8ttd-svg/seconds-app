import json
N=json.load(open('../vv/nar13/index.json'))['x1']
L=[round(max(2.0,d+0.2),2) for d in N]; L[7]=9.0; TOT=round(sum(L),2)
st=[];a=0
for x in L: st.append(a); a+=x
W='#ffffff';Y='#ffd400';R='#ff5a4d'
def ln(t,s,c=W): return dict(t=t,s=s,c=c)
def seg(i,f0,f1,v,cap): return dict(a=round(st[i]+L[i]*f0,2),b=round(st[i]+L[i]*f1,2),v=v,cap=cap)
SEG=[seg(0,0,1,'title',[ln("ハリガネムシに",36,Y),ln("寄生された",34),ln("人間の1日",42,Y)]),
 seg(1,0,1,'cups',[ln("朝",30),ln("コップの水が、気になる",34,Y)]),
 seg(2,0,1,'bridge',[ln("通勤",30),ln("川に、全力で手を振る",34,Y)]),
 seg(3,0,1,'meeting',[ln("会議",30),ln("ホワイトボードがまぶしい",28,Y)]),
 seg(4,0,1,'ramen',[ln("昼",30),ln("スープに顔を突っ込む",32,Y)]),
 seg(5,0,1,'dash',[ln("午後",30),ln("噴水に、スーツでダッシュ",29,Y)]),
 seg(6,0,1,'boss2',[ln("止めに来た",30),ln("上司も、巻き込む",36,Y)]),
 seg(7,0,0.4,'dance1',[ln("夜",30),ln("謎のダンスを",32),ln("踊り出す",40,Y)]),
 seg(7,0.4,0.6,'dance2',[ln("くるくる",44,Y),ln("回る",30)]),
 seg(7,0.6,0.8,'dance3',[ln("ロボット",44,Y),ln("みんなで",30)]),
 seg(7,0.8,1,'dance4',[ln("フィニッシュ！",42,Y)]),
 seg(8,0,1,'dive',[ln("そして",30),ln("川にダイブ",38,Y),ln("ハリガネムシ、登場",28)]),
 seg(9,0,1,'sick',[ln("ハリガネムシは、元気",30,Y),ln("人間は、風邪",36)]),
 seg(10,0,0.65,'data',[ln("ちなみに、本物の宿主は",26),ln("カマキリ",40,Y),ln("16匹中14匹が、水に入った",26)]),
 seg(10,0.65,1,'end',[ln("ここまで、フィクションです",26),ln("保存して、友達に教えてね",30,Y)])]
h=open('tpl.html',encoding='utf8').read().replace('__SEG__',json.dumps(SEG,ensure_ascii=False))
open('worm2.html','w',encoding='utf8').write(h)
json.dump(dict(L=L,st=st,TOT=TOT,SEG=SEG),open('meta.json','w'),ensure_ascii=False)
print(L,TOT)
