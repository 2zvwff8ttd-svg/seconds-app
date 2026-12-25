import json,subprocess
from mk3 import *
N=json.load(open('../vv/nar9/index.json'))['m1']
def C(fr): return f"crop=540:720:(iw-540)*{fr}:0,scale=1080:1440:flags=lanczos"
def APP(y,hold): return f"crop=1080:1440:0:{y},tpad=stop_mode=clone:stop_duration={hold}"
Y='#ffd400';W='#ffffff';G='#ffffffa6'
KW=dict(ttop=225,th=520,vy=480,gfile='grad_up.png',gy=480)
L=[round(max(2.6,d+0.3),2) for d in N]
scenes=[];segs=[];starts=[];t=0.0
def S(a,b,top,bot=None): scenes.append(sc(round(a,2),round(b,2),top,bot or []))
def narr(i,at): starts.append(at+0.1)
# 0..4 実写
def MV(y,pad=0,slow=1.0):
    sp=f"setpts={slow}*PTS," if slow!=1.0 else ""
    if pad: return f"{sp}scale=1080:1920:flags=lanczos,pad=1080:{1920+pad}:0:{pad}:color=#101319,crop=1080:1440:0:0"
    return f"{sp}scale=1080:1920:flags=lanczos,crop=1080:1440:0:{y}"
spec=[
 ([("あなた今、",90,W),("暇で、一人で",100,Y),("この動画",84,W),("見てますね",84,W)],'muse_s1.mp4',MV(0)),
 ([("休みの日、",84,W),("家で一人で",96,Y),("このまま終わるのが",66,W),("嫌でした",84,W)],'muse_s2.mp4',MV(300)),
 ([("暇な時間を",72,W),("一人で過ごした",90,Y),("後で聞いたら",70,W),("他にも暇な友達がいた",70,Y)],'muse_s3.mp4',MV(0,pad=300,slow=1.25)),
 ([("暇な時間は、",84,W),("一人で",110,Y),("過ごさなくていい",84,W)],'muse_s4.mp4',MV(480)),
 ([("暇な友達同士が",76,W),("すぐ遊べる",100,Y),("一人の暇を",76,W),("なくしたい",96,Y)],'muse_s5.mp4',MV(350,slow=1.25)),
]
for i,(top,clip,vf) in enumerate(spec):
    S(t,t+L[i],top)
    slow=("setpts=1.25" in vf)
    segs.append((clip,0,7,vf,L[i]) if slow else (clip,0,L[i],vf))
    starts.append(t+0.1); t+=L[i]
# 5 アプリを作りました(ホーム)
S(t,t+L[5],[("暇な友達が",84,W),("すぐ分かる",110,Y),("アプリを作りました",72,W)]); segs.append(('skitA.mp4',41.5,0.1,APP(330,12),L[5])); starts.append(t+0.1); t+=L[5]
# 6 1週間分の暇・重なり(ホームの下)
S(t,t+L[6],[("1週間分の暇が見える",72,W),("重なったら通知",96,Y),("ホームで確認できる",66,W)]); segs.append(('skitA.mp4',41.5,0.1,APP(480,12),L[6])); starts.append(t+0.1); t+=L[6]
# 7 今暇ボタン→通知→チャット (3つに分ける)。押す瞬間を声の「押します」に合わせる
d7=L[7]; a=3.9; b=3.2; c=round(d7-a-b,2)
PRESS_PAD=1.65
S(t,t+a,[("急に暇になったら",72,W),("今暇ボタン",120,Y)]); segs.append(('press_yuki.mp4',0,3.6,f"crop=1080:1440:0:60,tpad=start_mode=clone:start_duration={PRESS_PAD}",a))
S(t+a,t+a+b,[("友達全員に",84,W),("通知がいく",110,Y)]); segs.append(('skitA.mp4',40.0,1.8,APP(250,12),b))
S(t+a+b,t+d7,[("そこから",84,W),("チャットへ",110,Y)]); segs.append(('skitA.mp4',44.3,2.4,APP(300,12),c))
SFX=[(t+PRESS_PAD+0.93,'tick'),(t+PRESS_PAD+1.05,'whoosh'),(t+a+0.35,'ding')]
starts.append(t+0.1); t+=d7
# 8,9
S(t,t+L[8],[("断られるこわさは",72,W),("小さくなる",110,Y),("暇な人同士で",76,W),("遊べる",96,Y)]); segs.append(('muse_s6.mp4',0,L[8],MV(420))); starts.append(t+0.1); t+=L[8]
S(t,t+L[9],[("暇な友達は、",84,W),("きっと近くにいる",96,Y)],[("プロフィールのリンクから",52,W),("マジ暇｜友達に「今暇」を送るアプリ",34,G)]); segs.append(('muse_s7.mp4',0,L[9],MV(480))); starts.append(t+0.1); t+=L[9]
t=round(t,2)
build('rm3',segs,scenes,t,**KW)
wavs=[f'../vv/nar9/m1_{i}.wav' for i in range(10)]
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','lavfi','-i','sine=f=700:d=0.06','-af','afade=t=out:st=0.02:d=0.04,volume=0.9','sfx_tick.wav'],check=True)
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','lavfi','-i','anoisesrc=d=0.6:c=pink:r=44100','-af','highpass=f=500,lowpass=f=6000,afade=t=in:d=0.12,afade=t=out:st=0.2:d=0.4,volume=0.5','sfx_whoosh.wav'],check=True)
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','lavfi','-i','sine=f=1318:d=0.45','-af','afade=t=out:st=0.05:d=0.4,volume=0.6','sfx_ding.wav'],check=True)
sfxfiles={'tick':'sfx_tick.wav','whoosh':'sfx_whoosh.wav','ding':'sfx_ding.wav'}
for tt,k in SFX:
    wavs.append(sfxfiles[k]); starts.append(tt)
inp=[];fl=''
for i,w in enumerate(wavs):
    inp+=['-i',w]; fl+=f'[{i}:a]adelay={int(starts[i]*1000)}|{int(starts[i]*1000)}[a{i}];'
fl+=''.join(f'[a{i}]' for i in range(len(wavs)))+f'amix=inputs={len(wavs)}:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=44100[aout]'
subprocess.run(['ffmpeg','-y','-loglevel','error',*inp,'-filter_complex',fl,'-map','[aout]','-t',str(t),'rm3_nar.wav'],check=True)
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','rm3.mp4','-i','rm3_nar.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-t',str(t),'rm3_voice.mp4'],check=True)
print('rm3',t,'s',len(scenes),'scenes',len(segs),'segs')
