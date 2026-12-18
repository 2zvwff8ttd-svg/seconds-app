import json,sys
# scene: (start,end,[lines],style)  line=(text,size,color,weight) ; style bg
def build(name,scenes,total,bg_cycle):
    html=f'''<!doctype html><meta charset=utf8><style>
html,body{{margin:0;background:#111}}
#c{{position:relative;width:390px;height:693px;overflow:hidden;font-family:IPAGothic,'IPAゴシック',sans-serif}}
.s{{position:absolute;inset:0;display:flex;flex-direction:column;justify-content:center;align-items:center;padding:0 26px;box-sizing:border-box;text-align:center;opacity:0}}
.l{{line-height:1.45;-webkit-text-stroke:0.6px currentColor;margin:5px 0;white-space:pre-wrap;word-break:keep-all;overflow-wrap:anywhere}}
.bar{{position:absolute;left:0;top:0;height:5px;background:#ffd400;width:0}}
.foot{{position:absolute;bottom:34px;left:0;right:0;text-align:center;font-size:12px;color:#fff9;letter-spacing:.05em}}
</style><div id=c><div class=bar id=bar></div><div class=foot>@majihima.app</div></div><script>
const S={json.dumps(scenes,ensure_ascii=False)},T={total},C=document.getElementById('c');
S.forEach((s,i)=>{{const d=document.createElement('div');d.className='s';d.style.background=s.bg;d.style.color=s.fg;
 s.lines.forEach(l=>{{const e=document.createElement('div');e.className='l';e.style.fontSize=l[1]+'px';e.style.color=l[2]||s.fg;e.textContent=l[0];if(l[3])e.style.cssText+=l[3];d.appendChild(e)}});C.appendChild(d);s.el=d}});
const ease=x=>1-Math.pow(1-x,3);
window.render=t=>{{document.getElementById('bar').style.width=(t/T*100)+'%';
 S.forEach(s=>{{const e=s.el;if(t<s.a||t>=s.b){{e.style.opacity=0;return}}
  const k=Math.min(1,(t-s.a)/0.35),o=Math.min(1,(s.b-t)/0.2);e.style.opacity=Math.min(k,o);
  [...e.children].forEach((c,j)=>{{const kk=Math.max(0,Math.min(1,(t-s.a-j*0.25)/0.4));c.style.opacity=ease(kk);c.style.transform=`translateY(${{(1-ease(kk))*14}}px)`}});}})}};
</script>'''
    open(name+'.html','w',encoding='utf8').write(html)
Y='#ffd400';W='#fff';K='#14161f';B='#1d3fd6';R='#ff5a4d'
def sc(a,b,lines,bg=K,fg=W): return dict(a=a,b=b,lines=lines,bg=bg,fg=fg)
# 動画1
v1=[
 sc(0,3.2,[["勉強の",34,W],["やる気が出ない日。",34,Y],["これだけ、決めて。",36,W]]),
 sc(3.2,7.4,[["先に決めるのは",34,W],["3つだけ。",44,W],["いつ",54,Y],["どこで",54,Y],["何を",54,Y]],B),
 sc(7.4,12,[["例",28,Y],["夕食のあと、",44,W],["机で、",44,W],["英単語を10個",44,Y]],K),
 sc(12,16.4,[["「もし 〇〇したら、",32,Y],["△△する」",32,Y],["の形にして、",34,W],["先に決めておく。",34,W]],B),
 sc(16.4,21.2,[["この決め方は、",34,W],["目標を達成しやすい",32,Y],["という研究のまとめが",30,W],["あります。",30,W],["(94件の研究)",20,'#fffb']],K),
 sc(21.2,25.4,[["今日の勉強。",40,W],["「もし」を1つ、",40,W],["決めてみて。",44,Y],["保存して、夜に見返そう",20,'#fffb']],B),
 sc(25.4,28.6,[["出典",20,'#fffc'],["Gollwitzer & Sheeran",24,W],["(2006)",24,W],["効果には個人差があります",18,'#fff9']],K),
]
build('v1',v1,28.6,0)
# 動画2 クイズ
v2=[
 sc(0,3.6,[["テスト前日。",44,W],["覚えたことが",36,W],["残るのは、",36,W],["どっち？",60,Y]]),
 sc(3.6,8.6,[["A",56,W],["徹夜して",40,W],["ギリギリまで勉強",34,W],["",16,W],["B",56,Y],["いつもどおり、寝る",34,Y]],B),
 sc(8.6,9.6,[["考えて…",30,W],["3",150,Y]],K),
 sc(9.6,10.6,[["考えて…",30,W],["2",150,Y]],K),
 sc(10.6,11.6,[["考えて…",30,W],["1",150,Y]],K),
 sc(11.6,14.6,[["答えは",34,W],["B",110,Y],["寝る",60,Y]],R),
 sc(14.6,19.6,[["寝ている間に、",36,W],["脳は覚えたことを",36,W],["整理して、",36,W],["定着させる。",46,Y]],K),
 sc(19.6,24.4,[["勉強の直後の睡眠が、",30,W],["記憶の定着に",34,W],["いちばん大事",44,Y],["とされています。",30,W]],B),
 sc(24.4,28.8,[["前日は、",40,W],["やりきったら、",40,W],["寝る。",56,Y],["保存して、前日に見返そう",20,'#fffb']],K),
 sc(28.8,32.4,[["出典",20,'#fffc'],["ハーバード大学医学部",26,W],["睡眠医学部門",26,W],["徹夜で何点変わるかは、",16,'#fff9'],["数字がはっきりしていません",16,'#fff9']],K),
]
build('v2',v2,32.4,0)
