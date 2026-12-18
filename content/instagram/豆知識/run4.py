import json,subprocess
from mk3 import *
N=json.load(open('../vv/nar2/index.json'))
def C(fr): return f"crop=540:720:(iw-540)*{fr}:0,scale=1080:1440:flags=lanczos"
Vv="crop=1080:1440:0:300"
Y='#ffd400';W='#ffffff';R='#ff5a4d';G='#ffffffa6'
def Ln(d,mn=3.0): return round(max(mn,d+0.45),2)
def make(name,key,total_cfg,kw):
    pass
def cdscene(a,n,lab): return sc(a,a+1,[("考えて…",64,W),(str(n),220,Y)],[(lab,54,W)])
def run(key,out,segspec,scenespec,kw,hascd,cdlab=None):
    d=N[key]['lines']; t=0.0; scenes=[]; segs=[]; starts=[]; wavs=[]
    idx=0
    for kind,top,bot,seg in scenespec:
        if kind=='n':
            L=Ln(d[idx]); scenes.append(sc(round(t,2),round(t+L,2),top,bot)); starts.append(t+0.12); wavs.append(f'../vv/nar2/{key}_{idx}.wav'); idx+=1
            segdur=L
        else: # countdown block of 3
            segdur=3.0
            for j in range(3):
                scenes.append(sc(round(t+j,2),round(t+j+1,2),[("考えて…",64,W),(str(3-j),220,Y)],[(cdlab,54,W)]))
                starts.append(t+j+0.05); wavs.append(f'../vv/nar2/{key}_cd{j}.wav')
            L=3.0
        t+=L
        segs.append(seg)
    # セグメント長: 導入+カウントダウンは1本の映像として連続
    return scenes,segs,starts,wavs,t
def finish(name,scenes,segspecs,starts,wavs,total,kw):
    segs=[(f,ss,dur,vf) for f,ss,dur,vf in segspecs]
    build(name,segs,scenes,round(total,2),**kw)
    inp=[];fl=''
    for i,w in enumerate(wavs):
        inp+=['-i',w]; fl+=f'[{i}:a]adelay={int(starts[i]*1000)}|{int(starts[i]*1000)},volume=1.0[a{i}];'
    fl+=''.join(f'[a{i}]' for i in range(len(wavs)))+f'amix=inputs={len(wavs)}:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=44100[aout]'
    subprocess.run(['ffmpeg','-y','-loglevel','error',*inp,'-filter_complex',fl,'-map','[aout]','-t',str(round(total,2)),name+'_nar.wav'],check=True)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',name+'.mp4','-i',name+'_nar.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-shortest',name+'_voice.mp4'],check=True)
    print(name,round(total,1),'s')
KW1=dict(ttop=260,th=560,vy=480,gfile='grad_up.png',gy=480)
KW2=dict(ttop=225,th=520,vy=480,gfile='grad_up.png',gy=480)
# ---- v1
d=N['v1']['lines']; L=[Ln(x) for x in d]
tops=[[("勉強の",90,W),("やる気が出ない日。",88,Y)]+[],[("先に決めるのは",80,W),("いつ・どこで・何を",86,Y)],[("例",56,Y),("夕食のあと、机で、",84,W),("英単語を10個",100,Y)],[("「もし〇〇したら△△する」",64,Y),("と決めた人は",84,W),("達成しやすい",100,Y)],[("今日の勉強に",86,W),("「もし」を1つ。",100,Y)]]
bots=[[("これだけ決めて。",76,W)],[("3つだけ。",84,W)],[("「もし〇〇したら、△△する」",54,W)],[("94件の研究のまとめより",56,W),("出典 Gollwitzer & Sheeran (2006)",36,G)],[("保存して、夜に見返そう",64,W),("効果には個人差があります",36,G)]]
t=0;scenes=[];starts=[];wavs=[]
for i in range(5):
    scenes.append(sc(round(t,2),round(t+L[i],2),tops[i],bots[i])); starts.append(t+0.12); wavs.append(f'../vv/nar2/v1_{i}.wav'); t+=L[i]
segsp=[('28321.mp4',2,L[0],C(0.35)),('9011.mp4',1,L[1],C(0.4)),('50133.mp4',1,L[2],C(0.5)),('9011.mp4',8,L[3],C(0.4)),('28321.mp4',8,L[4],C(0.35))]
finish('w1',scenes,segsp,starts,wavs,t,KW1)
# ---- v2,v3,v4 共通(導入+カウントダウン+3場面)
def quiz(key,name,intro_top,intro_bot,cdlab,tops,bots,clips,kw):
    d=N[key]['lines']; L=[Ln(x) for x in d]
    L0=Ln(d[0],3.5)
    scenes=[sc(0,round(L0,2),intro_top,intro_bot)]; starts=[0.12]; wavs=[f'../vv/nar2/{key}_0.wav']
    t=L0
    for j in range(3):
        scenes.append(sc(round(t,2),round(t+1,2),[("考えて…",64,W),(str(3-j),220,Y)],[(cdlab,54,W)])); starts.append(t+0.05); wavs.append(f'../vv/nar2/{key}_cd{j}.wav'); t+=1
    segsp=[(clips[0][0],clips[0][1],round(L0+3,2),clips[0][2])]
    for i in range(1,4):
        Li=L[i]; scenes.append(sc(round(t,2),round(t+Li,2),tops[i-1],bots[i-1])); starts.append(t+0.12); wavs.append(f'../vv/nar2/{key}_{i}.wav'); t+=Li
        segsp.append((clips[i][0],clips[i][1],Li,clips[i][2]))
    finish(name,scenes,segsp,starts,wavs,t,kw)
AB2=[("A  徹夜して勉強",70,W),("B  いつもどおり寝る",70,Y)]
quiz('v2','w2',[("テスト前日。",96,W),("覚えたことが残るのは、",70,W),("どっち？",120,Y)],AB2,"A 徹夜 / B 寝る",
 [[("答えは",80,W),("B  寝る",150,R)],[("寝ている間に、",84,W),("脳が覚えたことを",84,W),("定着させる。",100,Y)],[("前日は、",90,W),("やりきったら、",90,W),("寝る。",130,Y)]],
 [[("勉強の直後の睡眠が",60,W),("大事とされています",60,W)],[],[("保存して、前日に見返そう",60,W),("出典 ハーバード大学医学部 睡眠医学部門",36,G)]],
 [('51406_1080.mp4',1,Vv),('33550.mp4',0,C(0.6)),('48731.mp4',0,C(0.5)),('33455.mp4',0,C(0.8))],KW1)
AB3=[("A  教科書を読み直す",54,W),("B  問題を解いて思い出す",54,Y)]
quiz('v3','w3',[("テスト勉強。",86,W),("1週間後に残るのは、",62,W),("どっち？",108,Y)],AB3,"A 読み直す / B 思い出す",
 [[("答えは",80,W),("B  思い出す練習",110,R)],[("5分後は、読み直しが上。",66,W),("2日後・1週間後は、",76,W),("逆転しました。",100,Y)],[("勉強の最後は、",70,W),("本を閉じて",90,W),("思い出す。",120,Y)]],
 [[("テスト形式で覚えたほうが",56,W),("1週間後の記憶が多かった",56,W)],[],[("保存して、勉強前に見返そう",52,W),("出典 Roediger & Karpicke (2006)",32,G)]],
 [('50128.mp4',0,C(0.6)),('4761.mp4',0,C(0.5)),('4510.mp4',3,C(0.55)),('28326.mp4',6,C(0.5))],KW2)
AB4=[("A  前日に一気にやる",54,W),("B  日を分けてやる",54,Y)]
quiz('v4','w4',[("暗記の勉強。",86,W),("長く覚えやすいのは、",62,W),("どっち？",108,Y)],AB4,"A 一気に / B 分ける",
 [[("答えは",80,W),("B  日を分ける",110,R)],[("言葉の暗記では、",72,W),("多くの研究で",80,W),("分ける利点が出ました。",72,Y)],[("今日覚えたことを、",70,W),("明日も少し",90,W),("見返そう。",120,Y)]],
 [[("同じ時間なら、分けたほうが",56,W),("長く覚えやすい",56,W)],[("317件の実験のまとめより",52,W)],[("保存して、明日見返そう",52,W),("出典 Cepeda ほか (2006)",32,G)]],
 [('48733.mp4',2,C(0.65)),('4531.mp4',2,C(0.7)),('9011.mp4',1,C(0.4)),('28326.mp4',2,C(0.5))],KW2)
