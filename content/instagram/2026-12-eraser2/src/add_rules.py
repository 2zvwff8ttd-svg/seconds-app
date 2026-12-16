import re,sys
R={1:'撮られた人は、存在ごと消える。',2:'顔が写っていないと、効かない。',3:'撮った人だけが、覚えている。',4:'写真は24時間で、白紙になる。',5:'消すたび、思い出が1つ消える。',6:'フィルムは、5枚。',8:'24時間以内に写真を破ると、戻る。'}
# (話数): [(ルール番号, 開始(秒を表すJS式), 表示秒数)]
E={
 2:[(1,'SCH.flash2+.4',3.0),(3,'SCH.s5+.5',3.0)],
 3:[(1,'SCH.flash+.4',3.0),(3,'SCH.mem+.3',3.0)],
 4:[(4,'SCH.th1+.4',3.0)],
 6:[(2,'SCH.th5+.2',3.2)],
 7:[(1,'SCH.vanish+.2',2.6),(3,'SCH.vanish+3.0',2.6),(5,'SCH.th5b+.2',3.2)],
 8:[(5,'SCH.th2+.4',3.2),(8,'SCH.flash+.3',3.2)],
 9:[(6,'SCH.cb0+.2',3.3)],
}
def patch(path,n):
    s=open(path).read()
    if 'id="rulebadge"' in s: return
    items=','.join("[%d,%s,%s,%r]"%(no,t,d,R[no]) for no,t,d in E[n])
    code="""(function(){const B=[%s];const d=document.createElement('div');d.id='rulebadge';d.style.cssText='position:absolute;left:24px;right:24px;bottom:150px;z-index:40;pointer-events:none;display:none;font-family:"Noto Sans JP",sans-serif';document.body.appendChild(d);
const orig=window.render;window.render=function(t){const r=orig(t);let hit=null;for(const b of B){if(t>=b[1]&&t<b[1]+b[2])hit=b}
 if(hit){const u=t-hit[1],o=Math.min(1,u/.25,(hit[2]-u)/.3);d.style.display='block';d.style.opacity=Math.max(0,o).toFixed(2);d.innerHTML='<div style="display:flex;align-items:center;gap:10px;background:rgba(20,23,28,.93);border-left:5px solid #D9480F;border-radius:6px;padding:9px 12px;box-shadow:0 2px 10px rgba(0,0,0,.3)"><span style="background:#D9480F;color:#fff;font-weight:700;font-size:12px;letter-spacing:.06em;padding:3px 8px;border-radius:4px;white-space:nowrap">ルール'+hit[0]+'</span><span style="color:#fff;font-weight:700;font-size:15px;line-height:1.35">'+hit[3]+'</span></div>'}else d.style.display='none';return r};})();
"""%items
    i=s.rindex('window.render(0);')
    s=s[:i]+code+s[i:]
    open(path,'w').write(s)
if __name__=='__main__':
    for n in E:
        for p in (f'ep{n}.html',f'ep{n}_nc.html'):
            try: patch(p,n); print('patched',p)
            except FileNotFoundError: print('skip',p)
