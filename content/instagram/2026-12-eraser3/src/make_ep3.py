import json,re
S=json.load(open('../vv/ep3v/sched.json'))
e=open('ep2.html').read()
head=e[:e.index('<svg id="v"')]
defs=e[e.index('<defs>'):e.index('</defs>')]
js=e[e.index('const NS='):e.index('\nconst SCH=')]
def R(a,b):
    global js
    assert a in js,'missing '+a[:60]
    js=js.replace(a,b,1)
# --- パレット追加: 店長/ひなた/制服のゆうき ---
R("\n else if(P.arms==='cam'){","\n else if(P.arms==='pointR'){const a=arm(124,306,-6,-6,pal.jarm,1,0),b=arm(216,306,96,-10,pal.jarm2,1);armsFront=a.s+b.s+`<line x1=\"${b.hx}\" y1=\"${b.hy}\" x2=\"${b.hx+16}\" y2=\"${b.hy-3}\" stroke=\"#ecccab\" stroke-width=\"4.5\" stroke-linecap=\"round\"/>`}\n else if(P.arms==='cam'){")
R("const PAL={","const PAL={\n mgr:{jacket:'#3f7a8c',jd:'#336675',jarm:'#3a7283',jarm2:'#3f7a8c',hood:'#e9edf0',pants:'#34383f',pants2:'#393d45',hair:'#8c8f94',hairHi:'#b9bcc0',shoe:'#2b2d33',rim:false,hairv:'d',glasses:true},\n hina:{bow:false,jacket:'#3c8a5c',jd:'#2f7048',jarm:'#388055',jarm2:'#3c8a5c',hood:'#f1efe9',pants:'#3a4150',pants2:'#3f4655',hair:'#5a3b2a',hairHi:'#8a6048',shoe:'#e8e9ec',rim:false,hairv:'e',fem:true},\n yukiU:{watch:true,jacket:'#3c8a5c',jd:'#2f7048',jarm:'#388055',jarm2:'#3c8a5c',hood:'#f1efe9',pants:'#3b3f48',pants2:'#40454f',hair:'#4a3426',hairHi:'#7a5a44',shoe:'#e8e9ec',rim:false,hairv:'b'},")
# 髪: 店長(短髪・額が広い)、ひなた(ボブ)
R("const hair=pal.hairv==='c'?`","const hair=pal.hairv==='d'?`<path d=\"M141 238 Q136 208 170 200 Q204 206 199 238 Q196 224 186 220 Q170 216 154 222 Q144 228 141 238Z\" fill=\"${pal.hair}\" stroke=\"#1b2230\" stroke-width=\"1.4\" stroke-linejoin=\"round\"/><path d=\"M150 214 Q166 206 188 212\" stroke=\"${pal.hairHi}\" stroke-width=\"2\" fill=\"none\" opacity=\".8\" stroke-linecap=\"round\"/>`:pal.hairv==='e'?`<path d=\"M139 250 Q128 198 170 187 Q212 194 203 250 Q203 262 201 276 Q190 270 188 256 Q186 232 170 226 Q154 232 152 256 Q150 270 139 276 Q137 262 139 250Z\" fill=\"${pal.hair}\" stroke=\"#1b2230\" stroke-width=\"1.4\" stroke-linejoin=\"round\"/><path d=\"M150 206 Q168 194 190 204\" stroke=\"${pal.hairHi}\" stroke-width=\"2.4\" fill=\"none\" opacity=\".8\" stroke-linecap=\"round\"/>`:pal.hairv==='c'?`")
# メガネ(店長)
R("${mouth}${drops}${P.tear!==undefined?tearSvg(P.tear):''}</g>`;","${pal.glasses?`<g fill=\"none\" stroke=\"#2a2f38\" stroke-width=\"1.8\"><rect x=\"146\" y=\"248\" width=\"22\" height=\"17\" rx=\"5\"/><rect x=\"172\" y=\"248\" width=\"22\" height=\"17\" rx=\"5\"/><path d=\"M168 255 L172 255\"/></g>`:''}${mouth}${drops}${P.tear!==undefined?tearSvg(P.tear):''}</g>`;")
js=js.replace('M158 300 L170 306 L182 300 L176 312 L170 308 L164 312Z" fill="#c98a98"','M158 300 L170 306 L182 300 L176 312 L170 308 L164 312Z" fill="${pal.bow===false?\'none\':\'#c98a98\'}" stroke-opacity="${pal.bow===false?0:1}"',1)
open('/dev/null','w')
S_json=json.dumps(S,ensure_ascii=False)
svg='''<svg id="v" width="390" height="693" viewBox="0 0 390 693" xmlns="http://www.w3.org/2000/svg">
'''+defs+'''</defs>
<g style="display:none"><g id="rainW"></g><g id="rainP"></g><g id="winrain"></g><g id="curtain"></g></g>
<g id="cam">
 <g id="ST">
  <rect x="-80" y="-80" width="550" height="860" fill="#eef1f4"/>
  <rect x="-80" y="-80" width="550" height="120" fill="#fafbfc"/><rect x="40" y="10" width="300" height="10" rx="5" fill="#fff" opacity=".9"/>
  <g filter="url(#blur2)">
   <rect x="-20" y="150" width="190" height="260" fill="#dbe2e8"/>
   <g><rect x="-10" y="170" width="170" height="8" fill="#b7c0c9"/><rect x="-10" y="250" width="170" height="8" fill="#b7c0c9"/><rect x="-10" y="330" width="170" height="8" fill="#b7c0c9"/></g>
   <g><rect x="0" y="130" width="24" height="40" fill="#e9573f"/><rect x="28" y="136" width="24" height="34" fill="#f2b632"/><rect x="56" y="128" width="24" height="42" fill="#3f8fe9"/><rect x="84" y="136" width="24" height="34" fill="#e9573f"/><rect x="112" y="130" width="24" height="40" fill="#43b37a"/><rect x="0" y="210" width="24" height="40" fill="#f2b632"/><rect x="28" y="216" width="24" height="34" fill="#43b37a"/><rect x="56" y="208" width="24" height="42" fill="#e9573f"/><rect x="84" y="216" width="24" height="34" fill="#3f8fe9"/><rect x="112" y="210" width="24" height="40" fill="#f2b632"/><rect x="0" y="290" width="24" height="40" fill="#3f8fe9"/><rect x="28" y="296" width="24" height="34" fill="#e9573f"/><rect x="56" y="288" width="24" height="42" fill="#43b37a"/><rect x="84" y="296" width="24" height="34" fill="#f2b632"/><rect x="112" y="290" width="24" height="40" fill="#3f8fe9"/></g>
   <rect x="250" y="120" width="150" height="300" fill="#cfe3ee"/><rect x="258" y="128" width="64" height="284" fill="#e9f5fb" opacity=".9"/><rect x="328" y="128" width="64" height="284" fill="#e9f5fb" opacity=".9"/>
  </g>
  <circle cx="318" cy="70" r="20" fill="#fff" stroke="#8d96a1" stroke-width="2"/><path d="M318 70 L318 58 M318 70 L327 72" stroke="#3a4048" stroke-width="2" stroke-linecap="round"/>
  <g id="charsST"></g>
  <rect x="-80" y="508" width="550" height="230" fill="#cfd5dc"/><rect x="-80" y="496" width="550" height="14" fill="#eef0f3"/><rect x="-80" y="508" width="550" height="3" fill="#aab2bb"/><rect x="-80" y="580" width="550" height="14" fill="#3f7a8c"/><rect x="-80" y="600" width="550" height="2" fill="#b3bbc4"/><g fill="#e9573f"><rect x="40" y="478" width="16" height="18" rx="2"/></g><g fill="#f2b632"><rect x="60" y="482" width="14" height="14" rx="2"/></g><g fill="#3f8fe9"><rect x="78" y="476" width="14" height="20" rx="2"/></g>
  <g transform="translate(300 480)"><rect x="-30" y="-34" width="60" height="34" rx="4" fill="#3b424a"/><rect x="-24" y="-28" width="34" height="14" fill="#9fd3b5"/><rect x="14" y="-28" width="10" height="20" fill="#6b747e"/></g>
 </g>
 <g id="BK">
  <rect x="-80" y="-80" width="550" height="860" fill="#dcd5c8"/>
  <g id="lockers"><rect x="20" y="140" width="350" height="340" fill="#8aa0b3" stroke="#5d7285" stroke-width="3"/>
   <g stroke="#5d7285" stroke-width="2"><line x1="78" y1="140" x2="78" y2="480"/><line x1="136" y1="140" x2="136" y2="480"/><line x1="194" y1="140" x2="194" y2="480"/><line x1="252" y1="140" x2="252" y2="480"/><line x1="310" y1="140" x2="310" y2="480"/></g>
   <g fill="#e8eef3"><rect x="28" y="150" width="42" height="14"/><rect x="86" y="150" width="42" height="14"/><rect x="202" y="150" width="42" height="14"/><rect x="260" y="150" width="42" height="14"/><rect x="318" y="150" width="42" height="14"/></g>
   <g fill="#5d7285"><rect x="66" y="300" width="6" height="22" rx="3"/><rect x="124" y="300" width="6" height="22" rx="3"/><rect x="182" y="300" width="6" height="22" rx="3"/><rect x="240" y="300" width="6" height="22" rx="3"/><rect x="298" y="300" width="6" height="22" rx="3"/><rect x="356" y="300" width="6" height="22" rx="3"/></g>
   <circle cx="156" cy="312" r="5" fill="#7a8a99" stroke="#3d4d5c"/><g id="lockLabel"><rect x="144" y="150" width="42" height="14" fill="#e8eef3"/><text x="165" y="161" text-anchor="middle" font-size="10" font-weight="700" fill="#2a2f38" font-family="Noto Sans JP, sans-serif">店長</text></g>
  </g>
  <g id="lockOpen"></g>
  <g id="tclock" transform="translate(340 210)"><rect x="-26" y="-40" width="52" height="84" rx="4" fill="#4a525b"/><rect x="-18" y="-30" width="36" height="22" fill="#9fd3b5"/><rect x="-14" y="6" width="28" height="6" fill="#222831"/><rect id="cardSlot" x="-10" y="12" width="20" height="26" fill="#f4f1ea" stroke="#c4bfb3" stroke-width=".8" style="display:none"/></g>
  <g id="charsBK"></g>
  <rect x="-80" y="540" width="550" height="200" fill="#a3978a"/><rect x="-80" y="536" width="550" height="6" fill="#8a7f72"/>
 </g>
 <g id="SR">
  <rect x="-80" y="-80" width="550" height="860" fill="url(#nightS)"/>
  <g filter="url(#blur)"><rect x="-20" y="260" width="130" height="300" fill="#2b3342"/><rect x="250" y="220" width="180" height="340" fill="#2f3747"/></g>
  <g fill="#3e4a60" opacity=".7"><rect x="268" y="250" width="22" height="30"/><rect x="304" y="250" width="22" height="30"/><rect x="340" y="250" width="22" height="30"/><rect x="268" y="300" width="22" height="30"/><rect x="304" y="300" width="22" height="30"/></g>
  <rect x="56" y="150" width="6" height="400" fill="#4a525b"/><rect x="44" y="146" width="40" height="8" rx="3" fill="#4a525b"/><circle cx="64" cy="170" r="90" fill="url(#lamp)"/><circle cx="64" cy="160" r="7" fill="#D9480F"/>
  <rect x="-80" y="540" width="550" height="200" fill="#3a404c"/><rect x="-80" y="536" width="550" height="5" fill="#2c313b"/>
  <ellipse cx="90" cy="600" rx="110" ry="12" fill="#D9480F" opacity=".12"/>
  <g id="charsSR"></g>
 </g>
</g>
<g id="glitch" style="display:none"></g>
<g id="flash" style="display:none"><rect width="390" height="693" fill="#fff"/></g>
</svg>
<div id="hook"><div class="p"><div class="h">その日の夜。<br>バイト先で、<br><b>二人目</b>を撮った。</div></div></div>
<div id="sub"></div>
<div id="end"><div class="h">歯ブラシが、<br><span style="color:#D9480F">1本</span>多い。</div><div class="s">第3話 おわり｜つづく</div><div class="hd">マジ暇｜@majihima.app</div><div style="position:absolute;left:36px;top:552px;font-size:10px;color:#9a968f;line-height:1.6">VOICEVOX:玄野武宏 / VOICEVOX:剣崎雌雄 / VOICEVOX:春日部つむぎ / VOICEVOX:冥鳴ひまり</div></div>
<script>
'''
defs_extra=''' <linearGradient id="nightS" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1c2230"/><stop offset="1" stop-color="#2d3545"/></linearGradient>
'''
svg=svg.replace('</defs>\n<g style','<'+'/defs>\n<g style',1)
logic='''
const SCH=%SCH%;const D=SCH.dur;
const NM={yuki:['ゆうき','#5b7a4e'],mgr:['店長','#8a6f4e'],hina:['ひなた','#4e8a6a'],kana:['かなで','#8b6aa0']};
const LINES=[['t1','mgr','また違算かよ。やる気あんのか','say'],['th1','yuki','…さっきから、手が震える','th'],['y1','yuki','店長、りくって知ってます？','say'],['t2','mgr','…誰だそれ。<br>くだらん話してないで、品出ししろ','say'],['t3','mgr','おい、聞いてんのか！','say'],['th2','yuki','…本当に、消えるのか。もう1回だけ','th'],['h1','hina','あれ、このロッカー、<br>誰のでしたっけ？','say'],['h2','hina','ずっと開かないんですよ、これ','say'],['k1','kana','小学校の遠足のとき、<br>ゆうきがお弁当ひっくり返したじゃん','say'],['y2','yuki','…そんなこと、あったっけ','say'],['k2','kana','それより、最近うちの歯ブラシが1本多いの。<br>誰のか、分からなくて','say'],['th3','yuki','…りくのだ','th']];
const speak=(who,t)=>{const l=LINES.find(x=>x[1]===who&&x[3]==='say'&&t>=SCH[x[0]]&&t<SCH[x[0]]+D[x[0]]);return l?(.4+.55*Math.abs(Math.sin(t*13))):0};
const GROUPS=['ST','BK','SR'];
const only=(id)=>GROUPS.forEach(g=>document.getElementById(g).style.display=g===id?'block':'none');
const blinkAt=(t,list)=>list.some(c=>Math.abs(t-c)<.09);
function sceneST(t){only('ST');
 const nod=t>=SCH.th1&&t<SCH.th1+D.th1;
 const ym=figure({who:'yukiU',x:130,y:640,s:1.1,arms:'hang',t,cut:true,mood:'sad',eyes:(t>=SCH.s2)?'n':'down',lx:(t>=SCH.s2)?3:0,ly:0,brow:(t>=SCH.s2)?'neutral':'sad',mouth:speak('yuki',t),wet:false,tilt:(t<SCH.s2)?4:0,blink:blinkAt(t,[4.6,11,15])});
 const angry=(t>=SCH.t1&&t<SCH.th1)||(t>=SCH.t2);
 const mg=figure({who:'mgr',x:290,y:650,s:1.16,arms:'hang',t,cut:true,flip:true,mood:'neutral',eyes:'n',lx:-2,brow:angry?'furrow':'neutral',mouth:speak('mgr',t),wet:false,tilt:angry?-2:0,blink:blinkAt(t,[8,14.2])});
 document.getElementById('charsST').innerHTML=ym+mg;
 return {x:kf(t,[[0,195],[SCH.s1_end,200]]),y:370,z:kf(t,[[0,1.0],[SCH.t1+1.5,1.06],[SCH.s2_end,1.1]])}}
function sceneBK(t,stage){only('BK');
 const gone=clamp((t-SCH.flash)/.55);
 const lab=document.getElementById('lockLabel');const lo=document.getElementById('lockOpen');
 let items='';
 const bag=(x,y)=>`<g transform="translate(${x} ${y})"><path d="M-9 -12 q9 -14 18 0" fill="none" stroke="#5a3a24" stroke-width="3"/><rect x="-17" y="-12" width="34" height="26" rx="4" fill="#8a5a3c" stroke="#1b2230" stroke-width="1.3"/><rect x="-17" y="-3" width="34" height="4" fill="#6e452c"/></g>`;
 if(stage==='a'){
  const mx=235;
  const o=kf(t,[[SCH.s3+.5,0],[SCH.s3+.9,1],[SCH.s3+1.8,1],[SCH.s3+2.1,0]]);
  const inLocker=t>=SCH.s3+1.35&&t<SCH.s3+2.1;
  let door='';
  if(o>0.02){door=`<rect x="138" y="152" width="54" height="326" fill="#3e4f5f"/><rect x="138" y="300" width="54" height="3" fill="#2c3946"/>${inLocker?bag(165,330):''}<polygon points="136,150 ${136-28*o},${160} ${136-28*o},${470} 136,480" fill="#7f95a8" stroke="#5d7285" stroke-width="2"/>`}
  lo.innerHTML=door;
  lab.style.opacity=(t<SCH.flash+.15)?1:Math.max(0,1-(t-SCH.flash-.15)/.5);
  const camUp=t>=SCH.th2;
  const yk=figure({who:'yukiU',x:60,y:640,s:1.0,arms:camUp?'cam':'hang',t,mood:'neutral',eyes:'n',lx:3,brow:camUp?'furrow':'neutral',mouth:speak('yuki',t),wet:false,tilt:0,blink:blinkAt(t,[SCH.s3+3.4])});
  const mg=figure({who:'mgr',x:mx,y:640,s:1.0,arms:'hang',t,flip:true,mood:'neutral',eyes:'n',lx:(t<SCH.s3+1.4)?-3:(t>=SCH.t3+D.t3*0.4?3:-2),brow:'furrow',mouth:speak('mgr',t),wet:false,op:1-gone,tilt:-2});
  const glow=(t>=SCH.flash&&t<SCH.flash+1.0)?`<ellipse cx="${mx}" cy="480" rx="${60+70*clamp((t-SCH.flash)/.5)}" ry="${120+110*clamp((t-SCH.flash)/.5)}" fill="url(#glowg)" opacity="${(1-clamp((t-SCH.flash)/1.0))}"/>`:'';
  let bg='';if(t<SCH.s3+1.35){const k=clamp((t-(SCH.s3+.8))/.55);bg=bag(167+(165-167)*k,540+(330-540)*k)}
  items=glow+mg+bg+yk;
  document.getElementById('cardSlot').style.display=(t>=SCH.flash+.1)?'block':'none';
 }else{
  lo.innerHTML='';lab.style.opacity=0;
  const hx=kf(t,[[SCH.hina_in0,450],[SCH.hina_in1,314]]);const hw=(t>SCH.hina_in0&&t<SCH.hina_in1)?(t-SCH.hina_in0)*10:undefined;
  const pt=t>=SCH.h1-.2;
  const yk=figure({who:'yukiU',x:60,y:640,s:1.0,arms:'hang',t,mood:'neutral',eyes:'n',lx:3,brow:'neutral',mouth:0,wet:false,blink:blinkAt(t,[SCH.s4+1.2,SCH.h2+1])});
  const hn=figure({who:'hina',x:hx,y:640,s:.98,arms:pt?'pointR':'hang',walk:hw,t,flip:true,mood:'smile',eyes:'n',lx:-3,brow:'neutral',mouth:speak('hina',t),wet:false,blink:blinkAt(t,[SCH.h1+1.4])});
  items=yk+hn;document.getElementById('cardSlot').style.display='block'}
 document.getElementById('charsBK').innerHTML=items;
 if(stage==='a')return {x:kf(t,[[SCH.s3,190],[SCH.s3+.6,185],[SCH.s3+2.2,190],[SCH.th2,190],[SCH.flash,215]]),y:400,z:kf(t,[[SCH.s3,1.0],[SCH.s3+.6,1.18],[SCH.s3+2.2,1.1],[SCH.t3,1.05],[SCH.flash-.5,1.5],[SCH.flash+.6,1.7],[SCH.s3_end,1.2]])};
 return {x:kf(t,[[SCH.s4,200],[SCH.h1,225],[SCH.s4_end,225]]),y:350,z:kf(t,[[SCH.s4,1.0],[SCH.h1,1.18],[SCH.s4_end,1.5]])}}
function sceneSR(t){only('SR');const u=t-SCH.s5;
 const yx=kf(t,[[SCH.yuki_in0,450],[SCH.yuki_in1,270]]);const yw=(t>SCH.yuki_in0&&t<SCH.yuki_in1)?(t-SCH.yuki_in0)*10:undefined;
 const forgot=t>=SCH.mem&&t<SCH.mem+1.4;
 const kn=figure({who:'kana',x:120,y:640,s:1.0,arms:'hang',t,mood:'neutral',eyes:'n',lx:3,brow:'neutral',mouth:speak('kana',t),wet:false,blink:blinkAt(t,[SCH.s5+1.5,SCH.k2+3]),tilt:2});
 const yk=figure({who:'yukiU',x:yx,y:640,s:1.0,arms:'hang',walk:yw,t,flip:true,mood:'neutral',eyes:(t>=SCH.y2)?'down':'n',lx:-3,ly:t>=SCH.y2?3:0,brow:(t>=SCH.y2)?'sad':'neutral',mouth:speak('yuki',t),wet:false,tilt:(t>=SCH.y2)?5:0});
 const nb='';
 document.getElementById('charsSR').innerHTML=kn+nb+yk;
 // 遠足の思い出が消える(白いもやと小さな画面のゆがみ)
 const g=document.getElementById('glitch');
 if(forgot){const k=(t-SCH.mem)/1.4;let h='';for(let i=0;i<7;i++){const y=(i*97+t*220)%693;h+=`<rect x="0" y="${y}" width="390" height="${4+((i*7)%9)}" fill="#fff" opacity="${(.18*Math.sin(Math.PI*k)).toFixed(3)}" transform="translate(${((i*13)%9-4)*Math.sin(Math.PI*k)*3} 0)"/>`}h+=`<rect width="390" height="693" fill="#fff" opacity="${(.08*Math.sin(Math.PI*k)).toFixed(3)}"/>`;g.innerHTML=h;g.style.display='block'}else g.style.display='none';
 return {x:kf(t,[[SCH.s5,200],[SCH.s5_end,205]]),y:420,z:kf(t,[[SCH.s5,1.0],[SCH.k2,1.1],[SCH.s5_end,1.2]])}}
window.render=(t)=>{
 document.getElementById('glitch').style.display='none';
 let c;
 if(t<SCH.s2_end)c=sceneST(t);else if(t<SCH.s3_end)c=sceneBK(t,'a');else if(t<SCH.s4_end)c=sceneBK(t,'b');else if(t<SCH.end)c=sceneSR(t);else c={x:195,y:346,z:1};
 const cam=document.getElementById('cam');c.x+=Math.sin(t*.9)*1.4;c.y+=Math.cos(t*.7)*1.1;
 cam.setAttribute('transform',`translate(${(195-c.x*c.z).toFixed(2)} ${(346-c.y*c.z).toFixed(2)}) scale(${c.z.toFixed(4)})`);
 // メモリーのゆがみ(glitchはカメラの外)
 if(t>=SCH.s5&&t<SCH.end){const g=document.getElementById('glitch');const forgot=t>=SCH.mem&&t<SCH.mem+1.4;if(!forgot)g.style.display='none'}
 const fl=document.getElementById('flash');const f=t>=SCH.flash&&t<SCH.flash+.3;fl.style.display=f?'block':'none';fl.setAttribute('opacity',f?(1-(t-SCH.flash)/.3):0);
 const sub=document.getElementById('sub');const l=LINES.find(x=>t>=SCH[x[0]]&&t<SCH[x[0]]+D[x[0]]+.15);
 if(l&&t<SCH.end){const[n,col]=NM[l[1]];const th=l[3]==='th';sub.style.display='block';sub.innerHTML=`<div class="box"><div class="by"><i style="background:${col}"></i>${n}${th?'の心の声':''}</div><div class="tx ${th?'th':''}">${l[2]}</div></div>`;sub.style.opacity=clamp((t-SCH[l[0]])/.15)}else sub.style.display='none';
 const hk=document.getElementById('hook');hk.style.display=t<2.9?'block':'none';hk.style.opacity=t<2.4?clamp(t/.4):clamp((2.9-t)/.5);
 const en=document.getElementById('end');en.style.display=t>=SCH.end?'block':'none';en.style.opacity=out3(clamp((t-SCH.end)/.4));
 return null};
window.EVENTS={duration:SCH.total};
window.render(0);
</script></body></html>'''
html=head+svg+js+logic.replace('%SCH%',S_json)
html=html.replace('</defs>\n<g style','__DEFSEND__\n<g style',1)
html=html.replace('__DEFSEND__',defs_extra+'</defs>',1) if '__DEFSEND__' in html else html
open('ep3.html','w').write(html)
print(len(html))
