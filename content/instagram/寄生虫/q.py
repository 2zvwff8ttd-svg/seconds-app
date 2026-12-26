import json
N=json.load(open('../vv/nar11/index.json'))['w1']
L=[round(max(2.6,d+0.35),2) for d in N]; TOT=round(sum(L),2)
st=[];a=0
for x in L: st.append(a); a+=x
W='#ffffff';Y='#ffd400';R='#ff5a4d'
def ln(t,s,c=W): return dict(t=t,s=s,c=c)
def seg(i,f0,f1,v,cap): return dict(a=round(st[i]+L[i]*f0,2),b=round(st[i]+L[i]*f1,2),v=v,cap=cap)
SEG=[
 seg(0,0,1,'title',[ln("ハリガネムシに",36,Y),ln("寄生された",34),ln("人間の1日",40,Y)]),
 seg(1,0,1,'morning',[ln("朝",30),ln("体の中で、育ち切った",34,Y)]),
 seg(2,0,1,'noon',[ln("昼",30),ln("なぜか、水面がまぶしい",34,Y)]),
 seg(3,0,0.4,'polar',[ln("水面に多い光",30),ln("『水平偏光』に引き寄せられる",28,Y)]),
 seg(3,0.4,1,'data',[ln("感染したカマキリ",30),ln("16匹中、14匹が",34,Y),ln("光の強い池へ",30)]),
 seg(4,0,1,'jump',[ln("夕方",30),ln("理由なく、水に飛び込む",34,Y)]),
 seg(5,0,0.38,'emerge',[ln("ハリガネムシは",30),ln("体から出て、水中で暮らす",30,Y)]),
 seg(5,0.38,1,'unknown',[ln("どうやって操るのかは",30),ln("まだ、はっきり分からない",32,Y)]),
 seg(6,0,0.45,'stream',[ln("日本の川では",30),ln("飛び込んだカマドウマが",30,Y),ln("魚のごはん",34)]),
 seg(6,0.45,1,'pie',[ln("渓流の魚の年間エネルギーの",26),ln("約6割",44,Y),ln("(研究者の話)",22)]),
 seg(7,0,1,'end',[ln("本物の宿主は",28),ln("カマキリやカマドウマ",32,Y),ln("人間では、ありません",30),ln("保存して、友達に教えてね",22)])]
h=open('tpl.html',encoding='utf8').read().replace('__SEG__',json.dumps(SEG,ensure_ascii=False))
open('worm.html','w',encoding='utf8').write(h)
json.dump(dict(L=L,st=st,TOT=TOT,SEG=SEG),open('meta.json','w'),ensure_ascii=False)
print(L,TOT)
