import json,subprocess
from mk3 import *
N=json.load(open('../vv/nar6/index.json'))
def C(fr): return f"crop=540:720:(iw-540)*{fr}:0,scale=1080:1440:flags=lanczos"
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
        L=Ln(d[i]); scenes.append(sc(round(t,2),round(t+L,2),top,bot)); starts.append(t+0.1); wavs.append(f'../vv/nar6/{key}_{i}.wav'); segs.append((clip,ss,L,C(fr))); t+=L
    t=round(t,2); build(name,segs,scenes,t,**KW); mux(name,wavs,starts,t); print(name,t,'s')
go('h1','vh1',[
 ([("宇宙に行くと",84,W),("身長が",100,W),("伸びる",130,Y)],[],'29351.mp4',1,0.5),
 ([("NASAによると",72,W),("最大 3%",130,Y),("180cmの人で 約5cm",60,W)],[],'45033.mp4',1,0.5),
 ([("地球では、重力で",72,W),("背骨が押し縮められる",64,W),("宇宙では、それがなくなる",64,Y)],[],'29351.mp4',9,0.5),
 ([("代わりに",72,W),("背中が痛くなる",96,R),("半数以上の飛行士が経験",56,W)],[],'49010.mp4',1,0.5),
 ([("地球に戻ると",84,W),("数か月で",96,W),("元に戻る",110,Y)],[],'45033.mp4',12,0.5),
 ([("同じ体でも",90,W),("重力しだいで",84,W),("サイズが変わる",96,Y)],[("保存して、友達に教えよう",48,W),("出典 NASAほか",30,G)],'29351.mp4',14,0.5)])
go('h2','vh2',[
 ([("ミツバチは",90,W),("ゼロを",110,Y),("理解している",84,W)],[],'6987.mp4',1,0.5),
 ([("数が少ないほうを",72,W),("選ぶ練習をした",72,Y),("オーストラリアとフランスの研究",44,W)],[],'1879.mp4',1,0.5),
 ([("何もないカードを見せると",60,W),("ゼロを",100,Y),("一番少ない数に選んだ",60,W)],[],'1879.mp4',5,0.5),
 ([("ゼロと6は選べる",72,W),("ゼロと1は迷いやすい",72,Y)],[],'6987.mp4',1,0.5),
 ([("脳の神経細胞は",72,W),("100万個未満",110,Y),("それでも順番がわかる",60,W)],[],'6987.mp4',7,0.5),
 ([("小さな脳でも",84,W),("できることは意外と多い",64,Y)],[("保存して、友達に教えよう",48,W),("出典 Howardほか (2018) Science",30,G)],'1879.mp4',8,0.5)])
