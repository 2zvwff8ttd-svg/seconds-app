import json,subprocess
from mk3 import *
N=json.load(open('../vv/nar3/index.json'))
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
        L=Ln(d[i]); scenes.append(sc(round(t,2),round(t+L,2),top,bot)); starts.append(t+0.1); wavs.append(f'../vv/nar3/{key}_{i}.wav')
        segs.append((clip,ss,L,C(fr))); t+=L
    t=round(t,2); build(name,segs,scenes,t,**KW); mux(name,wavs,starts,t); print(name,t,'s')
A=[
 ([("土曜の朝。",88,W),("友達5人に",96,W),("「今日、暇？」",104,Y),("って送った結果…",70,W)],[],'31413.mp4',1,0.5),
 ([("既読は、5つ。",100,W),("返事は、ゼロ。",110,R)],[],'51395.mp4',1,0.45),
 ([("30分後。",80,Y),("「ごめん、予定ある」",68,W),("「バイト」",68,W),("「今日はちょっと…」",68,W)],[],'4513.mp4',1,0.5),
 ([("あきらめて、",88,W),("一日、天井を見ていた。",70,Y)],[],'48611.mp4',3,0.5),
 ([("夜。インスタを開いた。",70,W),("友達、全員、",92,W),("家にいた。",112,Y)],[],'14798.mp4',1,0.55),
 ([("全員、暇だった。",100,Y),("言えなかった",84,W),("だけだった。",84,W)],[],'48578.mp4',0,0.7),
 ([("暇って、",96,W),("言っていい。",112,Y)],[("保存して、暇な友達に送ろう",52,W),("暇を伝えるアプリ「マジ暇」",40,G)],'39782.mp4',6,0.4),
]
go('a','xa',A)
B=[
 ([("暇なのに",90,W),("「遊ぼ」が言えない",84,Y),("理由、3つ。",90,W),("いくつ当てはまる？",64,W)],[],'31413.mp4',5,0.5),
 ([("1つ目",72,Y),("断られたら、",92,W),("恥ずかしい。",104,Y)],[],'4513.mp4',3,0.5),
 ([("2つ目",72,Y),("暇人だと、",92,W),("思われたくない。",84,Y)],[],'48578.mp4',0,0.7),
 ([("3つ目",72,Y),("向こうも、",92,W),("同じこと思ってそう。",70,Y)],[],'14798.mp4',3,0.55),
 ([("当てはまった数、",76,W),("コメントで教えて。",84,Y)],[],'47972.mp4',3,0.5),
 ([("安心して。",96,W),("みんな、そう。",110,Y),("暇って、言っていい。",70,W)],[("保存して、暇な友達に送ろう",52,W)],'39782.mp4',6,0.4),
]
go('b','xb',B)
