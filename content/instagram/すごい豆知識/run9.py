import json,subprocess
from mk3 import *
N=json.load(open('../vv/nar7/index.json'))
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
        L=Ln(d[i]); scenes.append(sc(round(t,2),round(t+L,2),top,bot)); starts.append(t+0.1); wavs.append(f'../vv/nar7/{key}_{i}.wav'); segs.append((clip,ss,L,C(fr))); t+=L
    t=round(t,2); build(name,segs,scenes,t,**KW); mux(name,wavs,starts,t); print(name,t,'s')
go('h3','vh3',[
 ([("猫は、",96,W),("自分の名前を",84,W),("聞き分けている",100,Y)],[],'49058.mp4',1,0.5),
 ([("日本・上智大学の研究",64,W),("78匹の猫に",84,Y),("別の言葉を聞かせて慣れさせた",52,W)],[],'1778.mp4',1,0.5),
 ([("そのあと名前を聞かせると",64,W),("耳や頭を動かして",76,Y),("反応した",96,W)],[],'1779.mp4',2,0.5),
 ([("飼い主ではない人の声でも",64,W),("同じ結果",110,Y)],[],'1779.mp4',8,0.3),
 ([("家で飼われている猫は",64,W),("別の猫の名前とも",72,W),("聞き分けた",100,Y)],[],'1778.mp4',9,0.5),
 ([("返事をしないのは",76,W),("聞こえてないから",76,W),("ではないかも",90,Y)],[("保存して、猫好きの友達に送ろう",44,W),("出典 Saitoほか (2019) Scientific Reports",28,G)],'49058.mp4',7,0.5)])
