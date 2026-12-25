import subprocess,json,os,sys
Y='#ffd400';W='#ffffff';R='#ff5a4d';G='#ffffffa6'
def render_pngs(name,scenes,ttop,th):
    js=json.dumps(scenes,ensure_ascii=False)
    html=f'''<!doctype html><meta charset=utf8><style>html,body{{margin:0;background:transparent}}
#c{{position:relative;width:1080px;height:1920px;font-family:IPAGothic,sans-serif}}
.z{{position:absolute;left:60px;right:60px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}}
#t{{top:{ttop}px;height:{th}px}}#b{{display:none}}
.l{{line-height:1.35;-webkit-text-stroke:2px currentColor;margin:6px 0;white-space:nowrap;text-shadow:0 4px 14px #000a}}
</style><div id=c><div class=z id=t></div><div class=z id=b></div></div><script>
const S={js};
window.show=i=>{{for(const z of ['t','b']){{const el=document.getElementById(z);el.innerHTML='';(z=='t'?S[i].top.concat(S[i].bot):[]).forEach(l=>{{const d=document.createElement('div');d.className='l';d.style.fontSize=l[1]+'px';d.style.color=l[2];d.textContent=l[0];el.appendChild(d)}})}}}}
</script>'''
    open(name+'_t.html','w',encoding='utf8').write(html)
    js2=f'''const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:1080,height:1920}}}});
await p.goto('file://'+require('path').resolve('{name}_t.html'));await p.evaluate(()=>document.fonts.ready);
for(let i=0;i<{len(scenes)};i++){{await p.evaluate(i=>window.show(i),i);await p.screenshot({{path:'{name}_s'+i+'.png',omitBackground:true}})}}await b.close()}})()'''
    open(name+'_t.js','w').write(js2)
    subprocess.run(['node',name+'_t.js'],check=True,cwd='.')
def build(name,segs,scenes,total,ttop=1120,th=720,vy=0,gfile='grad.png',gy=740):
    render_pngs(name,scenes,ttop,th)
    # band
    parts=[]
    for k,sg in enumerate(segs):
        f,ss,dur,vf=sg[:4]; outdur=sg[4] if len(sg)>4 else dur
        o=f'{name}_seg{k}.mp4'
        subprocess.run(['ffmpeg','-y','-loglevel','error','-stream_loop','-1','-ss',str(ss),'-t',str(dur),'-i',f'clips/{f}','-vf',vf+',fps=30,format=yuv420p','-t',str(outdur),'-an','-c:v','libx264','-crf','16',o],check=True)
        parts.append(o)
    open(name+'_cat.txt','w').write(''.join(f"file '{p}'\n" for p in parts))
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',name+'_cat.txt','-c','copy',name+'_band.mp4'],check=True)
    inp=['-f','lavfi','-i',f'color=c=0x101319:s=1080x1920:r=30:d={total}','-i',name+'_band.mp4','-i',gfile]
    for i in range(len(scenes)): inp+=['-loop','1','-t',str(total),'-i',f'{name}_s{i}.png']
    fc=f'[0][1]overlay=0:{vy}:shortest=0[va];[va][2]overlay=0:{gy}[v0];'
    for i,s in enumerate(scenes):
        fc+=f'[{i+3}:v]format=rgba,fade=in:st={s["a"]}:d=0.25:alpha=1,fade=out:st={s["e"]-0.15}:d=0.15:alpha=1[p{i}];[v{i}][p{i}]overlay=0:0:enable=\'between(t,{s["a"]},{s["e"]})\'[v{i+1}];'
    fc=fc.rstrip(';')
    subprocess.run(['ffmpeg','-y','-loglevel','error',*inp,'-filter_complex',fc,'-map',f'[v{len(scenes)}]','-t',str(total),'-c:v','libx264','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart',name+'.mp4'],check=True)

def sc(a,e,top=None,bot=None): return dict(a=a,e=e,top=top or [],bot=bot or [])
