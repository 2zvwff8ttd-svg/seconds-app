import json,re
S=json.load(open('../vv/ep6v/sched.json'))
e=open('ep5.html').read(); e4=open('ep4.html').read()
head=e[:e.index('<svg id="v"')]
defs=e[e.index('<defs>'):e.index('</defs>')]
js=e[e.index('const NS='):e.index('\nconst SCH=')]
ST=e[e.index('<g id="ST">'):e.index('\n</g>\n<g id="WR"')]
RC=e4[e4.index('<g id="RC"'):e4.index('<g id="photoI"')]
# 8行目の下に、7行目の取り消し線を足す
RC=RC.replace('<circle cx="195" cy="462"','<line id="rc7x" x1="90" y1="384.5" x2="90" y2="384.5" stroke="#14171c" stroke-width="3" stroke-linecap="round"/><circle cx="195" cy="462"',1)
RC=RC.replace('<text x="92" y="370" font-size="11" fill="#7b8794" font-family="Noto Sans JP, sans-serif">8\u3000▒▒▒▒ ▒▒▒▒▒▒▒▒</text>','<text x="92" y="370" font-size="11" fill="#e4ebf2" font-weight="500" font-family="Noto Sans JP, sans-serif">8\u300024時間以内に写真を破ると、戻る。</text>')
def R(a,b):
    global js
    assert a in js,'missing '+a[:50]; js=js.replace(a,b,1)
# 後ろ姿: 髪で顔をおおう
R("${mouth}${drops}${P.tear!==undefined?tearSvg(P.tear):''}</g>`;","${mouth}${drops}${P.tear!==undefined?tearSvg(P.tear):''}${P.back?`<path d=\"M133 304 Q121 262 127 222 Q133 186 170 182 Q207 186 213 222 Q219 262 207 304 Q190 297 170 299 Q150 297 133 304Z\" fill=\"${pal.hair}\" stroke=\"#1b2230\" stroke-width=\"1.4\" stroke-linejoin=\"round\"/><path d=\"M146 206 Q170 194 196 208\" stroke=\"#5a6270\" stroke-width=\"2.4\" fill=\"none\" opacity=\".7\" stroke-linecap=\"round\"/>`:''}</g>`;")
svg='''<svg id="v" width="390" height="693" viewBox="0 0 390 693" xmlns="http://www.w3.org/2000/svg">
'''+defs+'''</defs>
<g style="display:none"><g id="rainW"></g><g id="rainP"></g><g id="winrain"></g><g id="curtain"></g></g>
<g id="cam">
 '''+ST+'''
</g>
'''+RC+'''
<g id="photoI" style="display:none"></g>
<g id="flash" style="display:none"><rect width="390" height="693" fill="#fff"/></g>
</svg>
<div id="hook"><div class="p"><div class="h">見られても、<br>おれは<b>消えなかった</b>。</div></div></div>
<div id="sub"></div>
<div id="end"><div class="h"><span style="color:#D9480F">かなで</span>を、<br>撮ろうとした。</div><div class="s">第6話 おわり｜つづく</div><div class="hd">マジ暇｜@majihima.app</div><div style="position:absolute;left:36px;top:552px;font-size:10px;color:#9a968f;line-height:1.6">VOICEVOX:玄野武宏 / VOICEVOX:冥鳴ひまり</div></div>
<script>
'''
logic='''
const SCH=%SCH%;const D=SCH.dur;
const NM={yuki:['ゆうき','#5b7a4e'],kana:['かなで','#8b6aa0']};
const LINES=[['th1','yuki','…かなでには、写真を見られた','th'],['th2','yuki','…でも、おれは消えてない','th'],['th3','yuki','…ルール7は、嘘だったのか','th'],['k1','kana','ゆうき、さっきから黙ってるね','say'],['y1','yuki','…ちょっと、考えごと','say'],['th4','yuki','…ごめん、かなで','th'],['th5','yuki','…顔が、写ってない','th'],['k2','kana','いまの音、なに？','say'],['y2','yuki','…何でも、ない','say'],['k3','kana','…やっぱり、あなたなんだ','say']];
const speak=(who,t)=>{const l=LINES.find(x=>x[1]===who&&x[3]==='say'&&t>=SCH[x[0]]&&t<SCH[x[0]]+D[x[0]]);return l?(.4+.55*Math.abs(Math.sin(t*13))):0};
const blinkAt=(t,list)=>list.some(c=>Math.abs(t-c)<.09);
function sceneST(t){
 const walking=t>=SCH.turn&&t<SCH.turn+1.6;
 const away=t>=SCH.turn&&t<SCH.k2;
 const kx=t<SCH.turn?255:(t<SCH.turn+1.6?255+(t-SCH.turn)/1.6*45:300);
 const aim=t>=SCH.th4-.2&&t<SCH.shutter+1.2;
 const yk=figure({who:'yuki',x:110,y:640,s:1.12,arms:aim?'cam':'pocket',t,cut:true,mood:'sad',eyes:(t>=SCH.th5)?'wide':'n',lx:3,ly:0,brow:(t>=SCH.th5)?'up':'sad',mouth:speak('yuki',t),wet:false,tilt:0,blink:blinkAt(t,[5,10.5,16.5])});
 const kn=figure({who:'kana',x:kx,y:640,s:1.12,arms:'hang',t,cut:!walking,walk:walking?(t-SCH.turn)*8:undefined,back:away,flip:true,mood:'sad',eyes:'n',lx:-3,ly:0,brow:(t>=SCH.k3)?'sad':'neutral',mouth:speak('kana',t),wet:false,tilt:0,blink:blinkAt(t,[SCH.k1+1.5,SCH.k2+2])});
 document.getElementById('charsST').innerHTML=yk+kn;
 return {x:kf(t,[[0,190],[SCH.turn,200],[SCH.th4,175],[SCH.shutter,170],[SCH.k2,215],[SCH.end,215]]),y:410,z:kf(t,[[0,1.0],[SCH.rc1,1.05],[SCH.th4,1.2],[SCH.shutter+1,1.2],[SCH.k2,1.1],[SCH.k3,1.3],[SCH.end,1.35]])}}
function sceneRC(t){const g=document.getElementById('RC');const a=t>=SCH.rc0&&t<SCH.rc1;g.style.display=a?'block':'none';
 if(!a)return;const u=t-SCH.rc0,d=SCH.rc1-SCH.rc0;g.setAttribute('opacity',Math.min(clamp(u/.3),clamp((d-u)/.3)).toFixed(3));
 document.getElementById('rc7bg').setAttribute('opacity',(.75+.25*Math.sin(u*10)).toFixed(2));
 const k=clamp((u-1.4)/.8);document.getElementById('rc7x').setAttribute('x2',(90+k*215).toFixed(1));
 g.setAttribute('transform',`translate(${(Math.sin(t*60)*1.2).toFixed(2)} 0)`)}
window.render=(t)=>{
 document.getElementById('RC').style.display='none';
 const c=sceneST(t);
 const cam=document.getElementById('cam');c.x+=Math.sin(t*.9)*1.4;c.y+=Math.cos(t*.7)*1.1;
 cam.setAttribute('transform',`translate(${(195-c.x*c.z).toFixed(2)} ${(346-c.y*c.z).toFixed(2)}) scale(${c.z.toFixed(4)})`);
 sceneRC(t);
 { const f=document.getElementById('flash');const u=t-SCH.shutter;if(u>=0&&u<.3){f.style.display='block';f.setAttribute('opacity',(1-u/.3).toFixed(2))}else f.style.display='none'}
 { const g=document.getElementById('photoI');const p0=SCH.ph0,p1=SCH.ph1;
   if(t>=p0&&t<p1){const k=out3(clamp((t-p0)/.35)),f=clamp((p1-t)/.25);g.style.display='block';g.setAttribute('opacity',(Math.min(1,k)*f).toFixed(3));
    g.innerHTML=`<rect width="390" height="693" fill="#000" opacity=".45"/><g transform="translate(195 340) rotate(${(-3+Math.sin(t*3)*.4).toFixed(2)}) scale(${(1.6+.4*k).toFixed(2)})"><rect x="-62" y="-80" width="124" height="152" fill="#f7f5f0" stroke="#c9c4b8" stroke-width="1"/><rect x="-54" y="-72" width="108" height="108" fill="#cfd6de"/><rect x="-54" y="-72" width="108" height="44" fill="#dde3ea"/><rect x="-54" y="-8" width="108" height="44" fill="#b8bec6"/><path d="M-30 36 Q-34 6 -30 -14 Q-28 -34 0 -36 Q28 -34 30 -14 Q34 6 30 36Z" fill="#1d1f26"/><path d="M-30 36 L-34 8 L34 8 L30 36Z" fill="#7b8fa8"/><path d="M-34 8 Q-34 -2 -26 -4 L26 -4 Q34 -2 34 8Z" fill="#7b8fa8"/></g>`}else g.style.display='none'}
 const sub=document.getElementById('sub');const l=LINES.find(x=>t>=SCH[x[0]]&&t<SCH[x[0]]+D[x[0]]+.15);
 if(l&&t<SCH.end){const[n,col]=NM[l[1]];const th=l[3]==='th';sub.style.display='block';sub.innerHTML=`<div class="box"><div class="by"><i style="background:${col}"></i>${n}${th?'の心の声':''}</div><div class="tx ${th?'th':''}">${l[2]}</div></div>`;sub.style.opacity=clamp((t-SCH[l[0]])/.15);sub.style.zIndex=20}else sub.style.display='none';
 const hk=document.getElementById('hook');hk.style.display=t<2.9?'block':'none';hk.style.opacity=t<2.4?clamp(t/.4):clamp((2.9-t)/.5);
 const en=document.getElementById('end');en.style.display=t>=SCH.end?'block':'none';en.style.opacity=out3(clamp((t-SCH.end)/.4));
 return null};
window.EVENTS={duration:SCH.total};
window.render(0);
</script></body></html>'''
html=head+svg+js+logic.replace('%SCH%',json.dumps(S,ensure_ascii=False))
open('ep6.html','w').write(html)
open('ep6_nc.html','w').write(re.sub(r'<div style="position:absolute;left:36px;top:552px;[^>]*>VOICEVOX[^<]*</div>','',html))
print(len(html))
