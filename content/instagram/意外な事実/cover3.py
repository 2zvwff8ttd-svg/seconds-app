import subprocess
from mk3 import *
def C(fr): return f"crop=540:720:(iw-540)*{fr}:0,scale=1080:1440:flags=lanczos"
Y='#ffd400';W='#ffffff';R='#ff5a4d'
specs=[('cz1','8900.mp4',1,C(0.45),[("友達になるまで、",80,W),("何時間？",130,Y),("いっしょにいる",80,W)]),
       ('cz2','45505.mp4',1,C(0.72),[("同じポテチ、",84,W),("音で味が",100,Y),("変わる？",120,Y)])]
for name,clip,t,vf,top in specs:
    render_pngs(name,[sc(0,1,top,[])],225,560)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',str(t),'-i',f'clips/{clip}','-frames:v','1','-vf',vf,f'{name}_f.png'],check=True)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','lavfi','-i','color=c=0x101319:s=1080x1920:d=1','-i',f'{name}_f.png','-i','grad_up.png','-i',f'{name}_s0.png','-filter_complex','[0][1]overlay=0:480[a];[a][2]overlay=0:480[b];[b][3]overlay=0:0','-frames:v','1','-q:v','2',f'{name}.jpg'],check=True)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'{name}.jpg','-vf','crop=1080:1440:0:240,scale=360:-1',f'{name}_grid.png'],check=True)
