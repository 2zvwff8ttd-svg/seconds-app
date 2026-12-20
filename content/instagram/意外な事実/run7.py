import json,subprocess
from mk3 import *
N=json.load(open('../vv/nar5/index.json'))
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
        L=Ln(d[i]); scenes.append(sc(round(t,2),round(t+L,2),top,bot)); starts.append(t+0.1); wavs.append(f'../vv/nar5/{key}_{i}.wav'); segs.append((clip,ss,L,C(fr))); t+=L
    t=round(t,2); build(name,segs,scenes,t,**KW); mux(name,wavs,starts,t); print(name,t,'s')
go('g1','yg1',[
 ([("友達になるには",84,W),("約50時間",130,Y),("かかる",84,W)],[],'8900.mp4',0,0.45),
 ([("アメリカの研究",72,W),("引っ越した大人と",64,W),("大学の新入生を調査",64,Y)],[],'5891.mp4',1,0.5),
 ([("知り合い → 気軽な友達",56,W),("約50時間",84,Y),("友達で 約90時間",64,W),("親友は 200時間以上",64,W)],[],'8900.mp4',4,0.7),
 ([("数えられたのは",70,W),("遊びと雑談の時間",84,Y),("仕事の時間は",64,W),("あまり数えられない",64,W)],[],'4709.mp4',0.5,0.5),
 ([("仲が進む人ほど",72,W),("会う時間を増やす",84,W),("3週間で2〜3倍",100,Y)],[],'8900.mp4',6,0.25),
 ([("友達は、",90,W),("会った時間の積み重ね",70,Y)],[("暇な日に、1回会う",56,W),("保存して、友達に送ろう",48,W),("出典 Hall (2018) 友達になる時間の研究",28,G)],'5891.mp4',6,0.5)])
go('g2','yg2',[
 ([("ポテチは、",90,W),("音で",110,Y),("おいしさが変わる",84,W)],[],'45505.mp4',1,0.72),
 ([("かむ音を録音して",72,W),("ヘッドホンで返す",80,Y),("実験",90,W)],[],'51132.mp4',1,0.5),
 ([("音を大きくすると",72,W),("パリッと",110,Y),("新鮮に感じた",84,W)],[],'36426.mp4',1,0.1),
 ([("高い音を強めるだけでも",64,W),("同じ結果",100,Y)],[],'33135.mp4',2,0.55),
 ([("脳は",96,W),("感触と音を",80,W),("合わせて食感を決める",70,Y)],[],'51132.mp4',6,0.5),
 ([("2008年",84,Y),("イグ・ノーベル賞",84,W),("次は、音も味わって",72,W)],[("保存して、友達に教えよう",48,W),("出典 Zampini & Spence (2004)",30,G)],'45505.mp4',8,0.72)])
