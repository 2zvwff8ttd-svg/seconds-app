import subprocess
from mk3 import *
def C(fr): return f"crop=540:720:(iw-540)*{fr}:0,scale=1080:1440:flags=lanczos"
Y='#ffd400';W='#ffffff';R='#ff5a4d'
specs=[('ch1','29351.mp4',2,C(0.5),[("宇宙に行くと",84,W),("身長が",100,W),("伸びる",130,Y)]),
       ('ch2','6987.mp4',1,C(0.5),[("ミツバチは",90,W),("ゼロを",120,Y),("理解している",84,W)]),
       ('ch3','49058.mp4',1,C(0.5),[("猫は",100,W),("自分の名前を",84,W),("聞き分けている",96,Y)])]
for name,clip,t,vf,top in specs:
    render_pngs(name,[sc(0,1,top,[])],225,560)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',str(t),'-i',f'clips/{clip}','-frames:v','1','-vf',vf,f'{name}_f.png'],check=True)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','lavfi','-i','color=c=0x101319:s=1080x1920:d=1','-i',f'{name}_f.png','-i','grad_up.png','-i',f'{name}_s0.png','-filter_complex','[0][1]overlay=0:480[a];[a][2]overlay=0:480[b];[b][3]overlay=0:0','-frames:v','1','-q:v','2',f'{name}.jpg'],check=True)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'{name}.jpg','-vf','crop=1080:1440:0:240,scale=360:-1',f'{name}_grid.png'],check=True)
