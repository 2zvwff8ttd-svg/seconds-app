import json,re
S=json.load(open('../vv/ep9v/sched.json'))
e=open('ep8.html').read(); e4=open('ep4.html').read()
head=e[:e.index('<svg id="v"')]
head=head.replace('#clk{','#clkX{',1)
defs=e[e.index('<defs>'):e.index('</defs>')]
js=e[e.index('const NS='):e.index('\nconst SCH=')]
RM=e4[e4.index('<g id="RM">'):e4.index('<g id="EN">')]
RM=RM.rstrip()
assert RM.endswith('</g>')
# 夜→昼
RM=RM.replace('fill="url(#nightS)"','fill="#cfd9e2"').replace('fill="#232a38"/><rect x="242" y="126" width="112" height="158" fill="#2c3547"/>','fill="#7f9db5"/><rect x="242" y="126" width="112" height="158" fill="#bcd6ea"/>').replace('fill="#232a38"/><rect x="242" y="202"','fill="#7f9db5"/><rect x="242" y="202"')
RM=re.sub(r'<g fill="#f1d58a" opacity="\.7">.*?</g>','',RM,flags=re.S)
RM=re.sub(r'<circle cx="70" cy="362" r="140" fill="url\(#lamp\)"/>','',RM)
RM=RM.replace('<g id="deskPhoto"','<g id="deskPhoto" style="display:none"')
RM=RM.replace('<g id="charsRM"></g>','<g id="charsRM"></g>')
svg='''<svg id="v" width="390" height="693" viewBox="0 0 390 693" xmlns="http://www.w3.org/2000/svg">
'''+defs+'''</defs>
<g style="display:none"><g id="rainW"></g><g id="rainP"></g><g id="winrain"></g><g id="curtain"></g></g>
<g id="cam">
 '''+RM+'''
</g>
<g id="photoI" style="display:none"></g>
</svg>
<div id="hook"><div class="p"><div class="h">ゆうきの部屋で、<br>りくが<b>口を開いた</b>。</div></div></div>
<div id="sub"></div>
<div id="end"><div class="h">ゆうきの家に、<br><span style="color:#D9480F">誰か</span>がいた。</div><div class="s">第9話 おわり｜つづく</div><div class="hd">マジ暇｜@majihima.app</div><div style="position:absolute;left:36px;top:552px;font-size:10px;color:#9a968f;line-height:1.6">VOICEVOX:白上虎太郎 / VOICEVOX:冥鳴ひまり</div></div>
<script>
'''
logic='''
const SCH=%SCH%;const D=SCH.dur;
const NM={riku:['りく','#4a6fa5'],kana:['かなで','#8b6aa0']};
const LINES=[['k0','kana','ゆうきは、いまバイト。<br>…入るよ','say'],['r0','riku','…勝手に、いいのかよ','say'],['r1','riku','…それ。おれが先に、<br>拾ったやつだ','say'],['k1','kana','…え？ りく、<br>カメラなんて知らないって','say'],['r2','riku','…ごめん。言えなかった','say'],['k2','kana','…話は、あとで聞く。<br>いまは、手がかりを探そう','say'],['th1','kana','…この写真。子どものゆうきの影が、2つある','th'],['k3','kana','手も、誰かと繋いでるみたい。<br>…ゆうきの家に、誰かがいた','say'],['r3','riku','…やめろ。それ、見たくない','say']];
const speak=(who,t)=>{const l=LINES.find(x=>x[1]===who&&x[3]==='say'&&t>=SCH[x[0]]&&t<SCH[x[0]]+D[x[0]]);return l?(.4+.55*Math.abs(Math.sin(t*13))):0};
const blinkAt=(t,list)=>list.some(c=>Math.abs(t-c)<.09);
function sceneRM(t){
 const sees=t>=SCH.r1-.6;
 const kn=figure({who:'kana',x:120,y:640,s:1.12,arms:'hang',t,cut:true,mood:'sad',eyes:'n',lx:(t>=SCH.th1)?3:(t>=SCH.k1?-3:2),ly:(t>=SCH.th1)?4:0,brow:(t>=SCH.k1&&t<SCH.k2)?'up':'sad',mouth:speak('kana',t),wet:false,tilt:0,blink:blinkAt(t,[5,16.5,24])});
 const rk=figure({who:'riku',x:275,y:640,s:1.12,arms:'pocket',t,cut:true,flip:true,mood:'sad',eyes:(t>=SCH.r3-.2)?'down':(sees?'wide':'n'),lx:sees?-5:-3,ly:sees?5:0,brow:(sees&&t<SCH.k2)?'up':'sad',mouth:speak('riku',t),wet:false,tilt:(t>=SCH.r3)?-3:0,blink:blinkAt(t,[8,SCH.r2+1.5])});
 document.getElementById('charsRM').innerHTML=kn+rk;
 return {x:kf(t,[[0,195],[SCH.r0,200],[SCH.r1-.6,200],[SCH.r1,225],[SCH.k1,170],[SCH.k1+2,215],[SCH.k2,200],[SCH.th1,190],[SCH.end,200]]),y:kf(t,[[0,410],[SCH.r1-.6,410],[SCH.r1,420],[SCH.k1+2,420],[SCH.end,410]]),z:kf(t,[[0,1.0],[SCH.r1-.6,1.0],[SCH.r1,1.3],[SCH.k1,1.4],[SCH.k1+2,1.1],[SCH.th1,1.2],[SCH.end,1.3]])}}
window.render=(t)=>{
 const c=sceneRM(t);
 const cam=document.getElementById('cam');c.x+=Math.sin(t*.9)*1.4;c.y+=Math.cos(t*.7)*1.1;
 cam.setAttribute('transform',`translate(${(195-c.x*c.z).toFixed(2)} ${(346-c.y*c.z).toFixed(2)}) scale(${c.z.toFixed(4)})`);
 { const g=document.getElementById('photoI');const p0=SCH.al0,p1=SCH.al1;
   if(t>=p0&&t<p1){const k=out3(clamp((t-p0)/.4)),f=clamp((p1-t)/.3);g.style.display='block';g.setAttribute('opacity',(Math.min(1,k)*f).toFixed(3));
    const pulse=(.5+.5*Math.sin((t-p0)*5)).toFixed(2);
    g.innerHTML=`<rect width="390" height="693" fill="#000" opacity=".55"/><g transform="translate(195 330) scale(${(1.55+.1*k).toFixed(2)})"><rect x="-84" y="-104" width="168" height="208" rx="6" fill="#5a4a3a" stroke="#2f261c" stroke-width="2"/><rect x="-74" y="-94" width="148" height="188" fill="#f1ece0"/><rect x="-66" y="-86" width="132" height="132" fill="#9fcdea"/><rect x="-66" y="-30" width="132" height="76" fill="#9ac27a"/><path d="M-66 -30 Q-30 -44 0 -32 Q40 -44 66 -30 L66 -26 L-66 -26Z" fill="#7aa85f"/><circle cx="46" cy="-62" r="12" fill="#ffe27a"/>
    <path d="M-20 -22 L-14 -2 L4 -2 L10 -22Z" fill="#e0884b" stroke="#2a2f38" stroke-width="1.2"/><circle cx="-5" cy="-34" r="9" fill="#f2d6bb" stroke="#2a2f38" stroke-width="1.2"/><path d="M-13 -38 Q-5 -48 3 -38 Q0 -42 -5 -42 Q-10 -42 -13 -38Z" fill="#6b4a36"/><rect x="-16" y="-2" width="5" height="16" fill="#3a4150"/><rect x="-2" y="-2" width="5" height="16" fill="#3a4150"/>
    <path d="M10 -20 Q24 -34 20 -48" fill="none" stroke="#f2d6bb" stroke-width="5" stroke-linecap="round"/><path d="M10 -20 Q24 -34 20 -48" fill="none" stroke="#2a2f38" stroke-width=".8" stroke-linecap="round" opacity=".6"/><circle cx="20" cy="-50" r="5.5" fill="#f2d6bb" stroke="#2a2f38" stroke-width="1.2"/><path d="M17 -53 q3 -2 6 0 M17 -50 q3 -1 6 0" fill="none" stroke="#b58d70" stroke-width="1"/>
    <g opacity=".85" fill="#26311e"><g transform="translate(-9 15) matrix(1,0,-1.25,-.34,0,0)"><circle cx="0" cy="-33" r="5.5"/><rect x="-6" y="-27" width="12" height="16" rx="2"/><rect x="-5" y="-12" width="4.5" height="12"/><rect x="1" y="-12" width="4.5" height="12"/><path d="M5 -25 Q14 -34 10 -44 L14 -45 Q18 -32 8 -21Z"/></g><g transform="translate(10 17) matrix(1,0,-1.25,-.34,0,0)"><circle cx="0" cy="-60" r="7"/><rect x="-8" y="-52" width="16" height="26" rx="3"/><rect x="-6.5" y="-27" width="5.5" height="27"/><rect x="1" y="-27" width="5.5" height="27"/><path d="M-6 -50 Q-17 -40 -15 -30 L-11 -30 Q-12 -38 -4 -45Z"/></g></g>
    <circle cx="20" cy="-50" r="${(9+4*pulse).toFixed(1)}" fill="none" stroke="#D9480F" stroke-width="2" opacity="${(0.5+.4*pulse).toFixed(2)}"/><ellipse cx="34" cy="30" rx="${(56).toFixed(0)}" ry="${(15+3*pulse).toFixed(1)}" fill="none" stroke="#D9480F" stroke-width="2" opacity="${(0.5+.4*pulse).toFixed(2)}"/></g>`}else g.style.display='none'}
 const sub=document.getElementById('sub');const l=LINES.find(x=>t>=SCH[x[0]]&&t<SCH[x[0]]+D[x[0]]+.15);
 if(l&&t<SCH.end){const[n,col]=NM[l[1]];const th=l[3]==='th';sub.style.display='block';sub.innerHTML=`<div class="box"><div class="by"><i style="background:${col}"></i>${n}${th?'の心の声':''}</div><div class="tx ${th?'th':''}">${l[2]}</div></div>`;sub.style.opacity=clamp((t-SCH[l[0]])/.15);sub.style.zIndex=20}else sub.style.display='none';
 const hk=document.getElementById('hook');hk.style.display=t<2.9?'block':'none';hk.style.opacity=t<2.4?clamp(t/.4):clamp((2.9-t)/.5);
 const en=document.getElementById('end');en.style.display=t>=SCH.end?'block':'none';en.style.opacity=out3(clamp((t-SCH.end)/.4));
 return null};
window.EVENTS={duration:SCH.total};
window.render(0);
</script></body></html>'''
html=head+svg+js+logic.replace('%SCH%',json.dumps(S,ensure_ascii=False))
open('ep9.html','w').write(html)
open('ep9_nc.html','w').write(re.sub(r'<div style="position:absolute;left:36px;top:552px;[^>]*>VOICEVOX[^<]*</div>','',html))
print(len(html))
