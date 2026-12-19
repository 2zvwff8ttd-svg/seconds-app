import subprocess
from mk3 import *
def C(fr): return f"crop=540:720:(iw-540)*{fr}:0,scale=1080:1440:flags=lanczos"
Vv="crop=1080:1440:0:300"
Y='#ffd400';W='#ffffff';R='#ff5a4d'
specs=[
 ('c1','28321.mp4',3,C(0.35),[("【保存版】",58,R),("勉強の",90,W),("やる気が出ない日",96,Y),("これだけ決めて",80,W)]),
 ('c2','51406_1080.mp4',3,Vv,[("【保存版】",58,R),("テスト前日、",90,W),("徹夜か睡眠か",112,Y),("覚えるのはどっち？",70,W)]),
 ('c3','50128.mp4',2,C(0.6),[("【保存版】",58,R),("1週間後に残るのは",72,W),("読み直し？",112,Y),("思い出す練習？",112,Y)]),
 ('c4','48733.mp4',2,C(0.65),[("【保存版】",58,R),("暗記は",90,W),("一夜漬け？",112,Y),("日を分ける？",112,Y)]),
]
for name,clip,t,vf,top in specs:
    render_pngs(name,[sc(0,1,top,[])],225,560)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',str(t),'-i',f'clips/{clip}','-frames:v','1','-vf',vf,f'{name}_f.png'],check=True)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','lavfi','-i','color=c=0x101319:s=1080x1920:d=1','-i',f'{name}_f.png','-i','grad_up.png','-i',f'{name}_s0.png','-filter_complex','[0][1]overlay=0:480[a];[a][2]overlay=0:480[b];[b][3]overlay=0:0','-frames:v','1','-q:v','2',f'{name}.jpg'],check=True)
    # プロフィール表示(中央3:4)の確認用
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'{name}.jpg','-vf','crop=1080:1440:0:240,scale=360:-1',f'{name}_grid.png'],check=True)
print('ok')
