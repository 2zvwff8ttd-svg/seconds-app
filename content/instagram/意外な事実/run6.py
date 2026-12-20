import json,subprocess
from mk3 import *
N=json.load(open('../vv/nar4/index.json'))
def C(fr): return f"crop=540:720:(iw-540)*{fr}:0,scale=1080:1440:flags=lanczos"
Y='#ffd400';W='#ffffff';R='#ff5a4d';G='#ffffffa6'
KW=dict(ttop=225,th=520,vy=480,gfile='grad_up.png',gy=480)
def Ln(d,mn=2.6): return round(max(mn,d+0.3),2)
def mux(name,wavs,starts,total):
    inp=[];fl=''
    for i,w in enumerate(wavs):
        inp+=['-i',w]; fl+=f'[{i}:a]adelay={int(starts[i]*1000)}|{int(starts[i]*1000)}[a{i}];'
    fl+=''.join(f'[a{i}]' for i in range(len(wavs)))+f'amix=inputs={len(wavs)}:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=44100[aout]'
    subprocess.run(['ffmpeg','-y','-loglevel','error',*inp,'-filter_complex',fl,'-map','[aout]','-t',str(total),name+'_nar.wav'],check=True)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',name+'.mp4','-i',name+'_nar.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-shortest',name+'_voice.mp4'],check=True)
def go(key,name,cdlab,intro,rest):
    d=N[key]; scenes=[]; starts=[]; wavs=[]; segs=[]
    top,bot,clip,ss,fr=intro; L0=Ln(d[0],3.5); t=0.0
    scenes.append(sc(0,L0,top,bot)); starts.append(0.1); wavs.append(f'../vv/nar4/{key}_0.wav'); t=L0
    for j in range(3):
        scenes.append(sc(round(t,2),round(t+1,2),[("考えて…",64,W),(str(3-j),220,Y)],[(cdlab,54,W)])); starts.append(t+0.05); wavs.append(f'../vv/nar2/v2_cd{j}.wav'); t+=1
    segs.append((clip,ss,round(L0+3,2),C(fr)))
    for i,(top,bot,clip,ss,fr) in enumerate(rest,start=1):
        L=Ln(d[i]); scenes.append(sc(round(t,2),round(t+L,2),top,bot)); starts.append(t+0.1); wavs.append(f'../vv/nar4/{key}_{i}.wav'); segs.append((clip,ss,L,C(fr))); t+=L
    t=round(t,2); build(name,segs,scenes,t,**KW); mux(name,wavs,starts,t); print(name,t,'s')
go('f1','zf1',"A 10 / B 50 / C 200",
 ([("友達になるまで、",62,W),("何時間",100,Y),("いっしょにいる？",76,W)],[("A  10時間",46,W),("B  50時間",46,Y),("C  200時間",46,W)],'8900.mp4',0,0.45),
 [([("答えは",80,W),("B  約50時間",110,R)],[("知り合い → 気軽な友達",54,W)],'5891.mp4',1,0.5),
  ([("90時間で「友達」",84,W),("200時間以上で",70,W),("「親友」",110,Y)],[],'8900.mp4',4,0.7),
  ([("数えやすいのは、",70,W),("雑談と遊びの時間。",84,Y),("仕事の時間は、数えにくい。",56,W)],[],'4709.mp4',0.5,0.5),
  ([("友達は、",96,W),("時間でできる。",110,Y)],[("保存して、友達に送ろう",52,W),("出典 Hall (2018) 友達になる時間の研究",30,G)],'5891.mp4',6,0.5)])
go('f2','zf2',"A 変わらない / B 増す",
 ([("同じポテチ。",86,W),("噛む音を",84,W),("大きくして聞くと？",84,Y)],[("A  変わらない",50,W),("B  パリパリ感が増す",50,Y)],'45505.mp4',1,0.72),
 [([("答えは",80,W),("B  増す",120,R)],[("音が大きいと、",56,W),("パリッと新鮮に感じた",56,W)],'51132.mp4',1,0.5),
  ([("高い音を強めるだけでも",64,W),("同じ結果。",100,Y)],[("2008年 イグ・ノーベル賞",56,W)],'36426.mp4',1,0.1),
  ([("味は、",96,W),("耳でも決まる。",100,Y)],[],'33135.mp4',2,0.55),
  ([("次のお菓子は、",84,W),("音も味わって。",100,Y)],[("保存して、友達に教えよう",52,W),("出典 Zampini & Spence (2004)",32,G)],'45505.mp4',8,0.72)])
