import json,subprocess
from mk3 import *
N=json.load(open('../vv/nar8/index.json'))
def C(fr):
    if fr=="V": return "scale=1080:1920:flags=lanczos,crop=1080:1440:0:240"
    return f"crop=540:720:(iw-540)*{fr}:0,scale=1080:1440:flags=lanczos"
Y='#ffd400';W='#ffffff';R='#ff5a4d';G='#ffffffa6'
KW=dict(ttop=225,th=520,vy=480,gfile='grad_up.png',gy=480)
def Ln(d): return round(max(2.6,d+0.3),2)
def mux(name,wavs,starts,total):
    inp=[];fl=''
    for i,w in enumerate(wavs):
        inp+=['-i',w]; fl+=f'[{i}:a]adelay={int(starts[i]*1000)}|{int(starts[i]*1000)}[a{i}];'
    fl+=''.join(f'[a{i}]' for i in range(len(wavs)))+f'amix=inputs={len(wavs)}:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=44100[aout]'
    subprocess.run(['ffmpeg','-y','-loglevel','error',*inp,'-filter_complex',fl,'-map','[aout]','-t',str(total),name+'_nar.wav'],check=True)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',name+'.mp4','-i',name+'_nar.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-shortest',name+'_voice.mp4'],check=True)
def go(key,name,spec):
    d=N[key]; t=0.0; scenes=[]; segs=[]; starts=[]; wavs=[]
    for i,(top,bot,clip,ss,fr) in enumerate(spec):
        L=Ln(d[i]); scenes.append(sc(round(t,2),round(t+L,2),top,bot)); starts.append(t+0.1); wavs.append(f'../vv/nar8/{key}_{i}.wav'); segs.append((clip,ss,L,C(fr))); t+=L
    t=round(t,2); build(name,segs,scenes,t,**KW); mux(name,wavs,starts,t); print(name,t,'s')
go('k1','vk1',[
 ([("生まれたばかりの",66,W),("赤ちゃんの泣き声に",72,W),("言葉のメロディ",100,Y)],[],'47899.mp4',0,0.2),
 ([("フランスとドイツの",70,W),("新生児 各30人の",72,W),("泣き声を分析",90,Y)],[],'22081.mp4',2,0.15),
 ([("フランス → 上がる泣き方",64,W),("ドイツ → 下がる泣き方",64,Y),("が多かった",64,W)],[],'47899.mp4',2,0.2),
 ([("それぞれの言葉の",72,W),("話し方の抑揚と",72,W),("同じ向き",110,Y)],[],'49957.mp4',1,0.35),
 ([("お腹の中で聞いた",72,W),("言葉の抑揚が",72,W),("影響と考えられる",84,Y)],[("ただし、傾向です",44,G)],'49970.mp4',2,0.5),
 ([("赤ちゃんは、",96,W),("生まれる前から",96,Y),("聞いている",96,W)],[("保存して、家族に送ろう",48,W),("出典 Mampeほか (2009) Current Biology",28,G)],'49957.mp4',5,0.35)])
go('k2','vk2',[
 ([("子どものほめ方で",84,W),("次のやる気が",84,W),("変わる",120,Y)],[],'4790.mp4',0,0.45),
 ([("「頭がいいね」",76,W),("「がんばったね」",76,Y),("2組にわけて比べた",58,W)],[],'26229.mp4',2,0.5),
 ([("次の問題を選ぶと",66,W),("頭がいい → 簡単な問題",60,W),("がんばった → 難しい問題",60,Y)],[],'42196.mp4',1,'V'),
 ([("失敗したあとも",72,W),("がんばったと言われた子は",56,W),("成績を保った",84,Y)],[],'5883.mp4',2,0.3),
 ([("能力をほめると",76,W),("「できる自分を見せる」",66,Y),("ことが目的になりやすい",58,W)],[],'4790.mp4',4,0.45),
 ([("ほめるなら、",84,W),("結果より努力",104,Y)],[("保存して、家族に送ろう",48,W),("出典 Mueller & Dweck (1998)",30,G)],'26229.mp4',12,0.5)])
go('k3','vk3',[
 ([("生まれたばかりの赤ちゃんは",58,W),("近くしか",110,Y),("はっきり見えない",84,W)],[],'49974.mp4',1,0.45),
 ([("いちばんよく見える距離",64,W),("20〜30cm",130,Y),("アメリカ小児科学会",56,W)],[],'49962.mp4',1,0.35),
 ([("授乳のときの",76,W),("お母さんの顔までの",76,W),("距離と、ほぼ同じ",84,Y)],[],'49949.mp4',2,0.6),
 ([("それより遠くは",76,W),("かなりぼやけている",90,Y)],[],'49974.mp4',5,0.45),
 ([("顔を近づけると",76,W),("顔がいちばん",84,W),("はっきり見える",100,Y)],[],'49962.mp4',4,0.35),
 ([("目の発達は",84,W),("少しずつ進む",100,Y)],[("保存して、家族に送ろう",48,W),("出典 AAP HealthyChildren.org",30,G)],'49974.mp4',7,0.45)])
