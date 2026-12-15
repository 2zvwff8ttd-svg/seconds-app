import json, re
S=json.load(open('../vv/ep2v/sched.json'))
e=open('ep1.html').read()
head=e[:e.index('<svg id="v"')]
defs=e[e.index('<defs>'):e.index('</defs>')]
# 追加グラデーション
defs=defs.replace('</defs>','')+' <linearGradient id="memBg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f7e8c6"/><stop offset="1" stop-color="#ecd3a0"/></linearGradient>\n <radialGradient id="vign" cx=".5" cy=".5" r=".75"><stop offset=".55" stop-color="#5b3d1e" stop-opacity="0"/><stop offset="1" stop-color="#5b3d1e" stop-opacity=".5"/></radialGradient>\n <radialGradient id="glowg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset=".6" stop-color="#fff" stop-opacity=".45"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>\n <linearGradient id="day" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#dfe8f0"/><stop offset="1" stop-color="#c9d5e0"/></linearGradient>\n'
# 歩道(W)の背景を昼用に流用
W=e[e.index('<g id="W">'):e.index('<!-- ===== 帰り道')]
W=W.replace('id="W"','id="W2"').replace('id="ripW"','id="ripW2"').replace('id="charsW"','id="charsW2"')
W=re.sub(r'<g id="paper">.*?</g>','',W,flags=re.S)
W=re.sub(r'<g id="curtain"[^>]*></g>','',W); W=re.sub(r'<g id="rainW"[^>]*></g>','',W)
W=re.sub(r'<g><rect x="272" y="492".*?</g>','',W,count=1,flags=re.S)
W=W.replace('<g id="charsW2"></g>','<g id="bgpeople" filter="url(#blur2)"></g><g id="charsW2"></g>')
W=W.replace('</g>\n ','</g>\n ',1)
svg_body='''<g style="display:none"><g id="rainW"></g><g id="rainP"></g><g id="winrain"></g><g id="curtain"></g></g>
<g id="cam">
'''+W.rstrip()+'''
  <rect x="-80" y="-80" width="550" height="400" fill="#ffffff" opacity=".10"/>
 </g>
 <g id="R">
  <rect id="roomBg" x="-80" y="-80" width="550" height="860" fill="url(#day)"/>
  <rect x="236" y="110" width="124" height="176" rx="4" fill="#b9c6d4"/><rect x="242" y="116" width="112" height="164" fill="#eef4fa"/><rect x="296" y="116" width="3" height="164" fill="#b9c6d4"/><rect x="242" y="196" width="112" height="3" fill="#b9c6d4"/>
  <polygon points="242,280 354,280 300,470 130,470" fill="#fff" opacity=".18"/>
  <g transform="translate(60 380)"><rect x="-3" y="-60" width="6" height="86" fill="#8d96a3"/><path d="M-26 -62 L26 -62 L16 -92 L-16 -92Z" fill="#a4adba"/></g>
  <g id="charsR"></g>
  <rect x="-80" y="470" width="550" height="260" fill="#8a6f55"/><rect x="-80" y="466" width="550" height="8" fill="#a98763"/>
  <g transform="translate(262 452)"><rect x="-10" y="-20" width="20" height="22" rx="3" fill="#f2efe8" stroke="#8d887a" stroke-width="1.2"/><path d="M10 -14 q9 0 9 8 q0 8 -9 8" fill="none" stroke="#8d887a" stroke-width="2.4"/><ellipse cx="0" cy="-20" rx="10" ry="2.6" fill="#7a5b43"/></g>

  <g id="photoR" style="display:none"><rect x="-13" y="-16" width="26" height="32" fill="#f7f5f0" stroke="#c9c4b8" stroke-width=".8"/><rect x="-10" y="-13" width="20" height="20" fill="#d9e0e7"/><rect x="-5" y="-4" width="9" height="9" rx="1" fill="#f2efe8" stroke="#8d887a" stroke-width=".6"/></g>
 </g>
 <g id="CL">
  <rect x="-80" y="-80" width="550" height="860" fill="#e8e3d8"/>
  <rect x="60" y="70" width="270" height="150" fill="#3d5a4c" stroke="#8a6f55" stroke-width="6"/><path d="M90 110 q30 -10 60 0 M110 140 q50 8 90 -4 M95 170 q40 6 80 0" stroke="#d9e2dc" stroke-width="2" fill="none" opacity=".5"/>
  <polygon points="-10,60 70,60 120,470 -10,470" fill="#fff" opacity=".22"/>
  <rect x="-10" y="60" width="62" height="360" fill="#cfd9e2" opacity=".0"/>
  <rect x="-80" y="400" width="550" height="330" fill="#c2ae8e"/><rect x="-80" y="396" width="550" height="6" fill="#a88f6c"/>
  <g filter="url(#blur)" opacity=".8"><rect x="40" y="330" width="80" height="50" fill="#b89d78"/><rect x="150" y="330" width="80" height="50" fill="#b89d78"/><rect x="260" y="330" width="80" height="50" fill="#b89d78"/></g>
  <g id="emptyMark" opacity=".55"><rect x="48" y="520" width="104" height="70" rx="6" fill="#d4c3a4"/><circle cx="62" cy="534" r="4" fill="#b59f7c"/><circle cx="138" cy="534" r="4" fill="#b59f7c"/><circle cx="62" cy="578" r="4" fill="#b59f7c"/><circle cx="138" cy="578" r="4" fill="#b59f7c"/></g>
  <g id="charsCL"></g>
  <rect x="-80" y="500" width="550" height="40" fill="#b8956a"/><rect x="-80" y="540" width="550" height="200" fill="#a98763"/><rect x="-80" y="496" width="550" height="6" fill="#d1b085"/>
 </g>
 <g id="EN">
  <rect x="-80" y="-80" width="550" height="860" fill="#d9d2c7"/>
  <rect x="-80" y="520" width="550" height="260" fill="#9c8467"/><rect x="-80" y="516" width="550" height="6" fill="#7e684f"/>
  <rect x="270" y="90" width="130" height="430" fill="#f1ede6" stroke="#bdb5a8" stroke-width="3"/>
  <rect x="284" y="120" width="102" height="300" fill="#D9480F" opacity=".38"/>
  <rect x="20" y="430" width="110" height="90" fill="#8a7358"/><rect x="20" y="425" width="110" height="8" fill="#a68a69"/>
  <g transform="translate(92 520)"><path d="M-22 0 L-18 -64 L18 -64 L22 0Z" fill="#6f7a86" stroke="#4a525c" stroke-width="1.4"/><path d="M-6 -64 L-8 -190 Q-8 -206 -2 -206 L2 -206 Q8 -206 8 -190 L6 -64Z" fill="#b4707e" stroke="#1b2230" stroke-width="1.4"/><path d="M0 -206 q0 -14 -12 -14 q-8 0 -8 6" fill="none" stroke="#2a2f38" stroke-width="4" stroke-linecap="round"/><rect x="-8" y="-150" width="16" height="6" fill="#e8c9cf"/></g>
  <g id="charsEN"></g>
 </g>
 <g id="PH">
  <rect x="-80" y="-80" width="550" height="860" fill="#14171c"/>
  <rect x="85" y="165" width="220" height="470" rx="30" fill="#0b0d11" stroke="#3d4450" stroke-width="3"/>
  <rect x="94" y="178" width="202" height="444" rx="22" fill="#f4f5f7"/>
 </g>
</g>
<g id="MEM" style="display:none;filter:sepia(.55) saturate(1.1) blur(.5px)">
 <rect width="390" height="693" fill="url(#memBg)"/>
 <circle cx="300" cy="150" r="120" fill="#fff4d6" opacity=".55"/>
 <g filter="url(#blur)"><ellipse cx="60" cy="300" rx="90" ry="140" fill="#9db58a"/><ellipse cx="330" cy="280" rx="100" ry="150" fill="#8fae80"/><rect x="-20" y="470" width="430" height="230" fill="#e1d2b0"/></g>
 <rect x="-20" y="548" width="430" height="150" fill="#d9c8a2" opacity=".8"/>
 <g id="bokeh"></g>
 <g id="charsMEM"></g>
 <rect width="390" height="693" fill="url(#vign)"/>
</g>
<g id="flash" style="display:none"><rect width="390" height="693" fill="#fff"/></g>
<g id="photoI" style="display:none"><rect x="-4" y="-4" width="1" height="1" fill="none"/></g>
<rect id="dim" width="390" height="693" fill="#5d7189" opacity=".0"/>
</svg>
<div id="hook"><div class="p"><div class="h">拾ったカメラ。<br>まだ<b>信じていない</b>。</div></div></div>
<div id="sub"></div>
<div id="end"><div class="h">連絡先に、<br><span style="color:#D9480F">りく</span>がいない。</div><div class="s">第2話 おわり｜つづく</div><div class="hd">マジ暇｜@majihima.app</div><div style="position:absolute;left:36px;top:552px;font-size:10px;color:#9a968f;line-height:1.5">VOICEVOX:玄野武宏 / VOICEVOX:白上虎太郎 / VOICEVOX:冥鳴ひまり</div></div>
<div id="scr" style="position:absolute;left:0;top:0;width:390px;height:693px;z-index:3;pointer-events:none;display:none"></div>
<script>
'''
js=e[e.index('const NS='):e.index('// ---------- 台詞')]
# --- キャラクターの拡張 ---
js=js.replace("const PAL={","const PAL={\n kana:{jacket:'#7b8fa6',jd:'#66798f',jarm:'#74879d',jarm2:'#7b8fa6',hood:'#f1efe9',pants:'#3a4150',pants2:'#3f4655',hair:'#1d1b22',hairHi:'#4a4655',shoe:'#e8e9ec',rim:false,hairv:'c',fem:true},\n bg1:{jacket:'#8a95a3',jd:'#7a8593',jarm:'#848f9d',jarm2:'#8a95a3',hood:'#cfd3d8',pants:'#4a505b',pants2:'#505662',hair:'#2a2a30',hairHi:'#555',shoe:'#ddd',rim:false,hairv:'a'},\n bg2:{jacket:'#a79a8a',jd:'#92867a',jarm:'#9d9183',jarm2:'#a79a8a',hood:'#e3dcd0',pants:'#5b5448',pants2:'#615a4e',hair:'#5a4636',hairHi:'#8a7058',shoe:'#ddd',rim:false,hairv:'b'},")
js=js.replace("const hair=pal.hairv==='a'?`","const hair=pal.hairv==='c'?`<path d=\"M131 278 Q115 196 170 185 Q225 196 209 278 Q206 270 202 260 Q204 240 200 233 Q186 224 170 229 Q152 226 142 235 Q137 243 138 260 Q134 270 131 278Z\" fill=\"${pal.hair}\" stroke=\"#1b2230\" stroke-width=\"1.4\" stroke-linejoin=\"round\"/><path d=\"M146 205 Q168 191 194 203\" stroke=\"${pal.hairHi}\" stroke-width=\"2.4\" fill=\"none\" opacity=\".8\" stroke-linecap=\"round\"/><path d=\"M139 248 Q137 262 134 274 M201 248 Q203 262 206 274\" stroke=\"${pal.hairHi}\" stroke-width=\"1.4\" fill=\"none\" opacity=\".5\"/>`:pal.hairv==='a'?`")
js=js.replace("\n else{const w=P.walk","\n else if(P.arms==='cam'){const a=arm(124,306,15,120,pal.jarm,1,1),b=arm(216,306,-15,-120,pal.jarm2,1);armsFront=a.s+b.s}\n else{const w=P.walk")
js=js.replace("return `<g transform=\"translate(${P.x+sway*S}","return `<g opacity=\"${P.op===undefined?1:P.op}\" transform=\"translate(${P.x+sway*S}")
js=js.replace("${mouth}${drops}</g>`;","${mouth}${drops}${P.tear!==undefined?tearSvg(P.tear):''}</g>`;")
js=js.replace("function figure(P){","function tearSvg(u){const y=264+((u*60)%26);const o=Math.min(1,u*3);return `<path d=\"M156 263 Q153 273 156 285\" stroke=\"#bfe0f5\" stroke-width=\"2\" fill=\"none\" opacity=\"${(.85*o).toFixed(2)}\"/><path d=\"M184 263 Q187 273 184 285\" stroke=\"#bfe0f5\" stroke-width=\"2\" fill=\"none\" opacity=\"${(.85*o).toFixed(2)}\"/><circle cx=\"155\" cy=\"${y}\" r=\"2.6\" fill=\"#d7ecfa\" opacity=\"${o.toFixed(2)}\"/><circle cx=\"185\" cy=\"${y+3}\" r=\"2.6\" fill=\"#d7ecfa\" opacity=\"${o.toFixed(2)}\"/>`}\nfunction figure(P){",1)
from patch2 import patch_js
js=patch_js(js)
js=re.sub(r'(arm\(124,306,[^)]*?pal\.jarm,(?:0|1)),1\)',r'\1,pal.watch?1:0)',js)
js=js.replace('yuki:{jacket:','yuki:{watch:true,jacket:',1)
# --- 場面のロジック ---
logic='''
const SCH=%SCH%;
const D=SCH.dur;
const NM={riku:['りく','#4a6fa5'],yuki:['ゆうき','#5b7a4e'],kana:['かなで','#8b6aa0']};
const LINES=[['th1','yuki','…ただのカメラじゃん','th'],['y1','yuki','昨日さ、なんか変だったろ','say'],['r1','riku','…いや。ちょっと、疲れててさ','say'],['y2','yuki','昨日、これ拾ってさ。<br>記念に1枚、撮っていい？','say'],['r2','riku','…いいよ','say'],['r3','riku','また今度、ちゃんと話そう','say'],['th2','yuki','…りく？','th'],['k1','kana','…あれ。なんで私、泣いてるんだろ','say'],['th3','yuki','…おれが、消した？','th'],['th4','yuki','…最初から、いなかったことになってる','th']];
const speak=(who,t)=>{const l=LINES.find(x=>x[1]===who&&x[3]==='say'&&t>=SCH[x[0]]&&t<SCH[x[0]]+D[x[0]]);return l?(.4+.55*Math.abs(Math.sin(t*13))):0};
const show=(id)=>{['cam','R','CL','EN','PH'].forEach(x=>{});};
const GROUPS=['W2','R','CL','EN','PH'];
const only=(id)=>GROUPS.forEach(g=>document.getElementById(g).style.display=g===id?'block':'none');
const blinkAt=(t,list)=>list.some(c=>Math.abs(t-c)<.09);
function sceneR(t){only('R');
 const u=t;const flash=t>=SCH.flash1&&t<SCH.flash1+.18;
 const eyes=t<4.4?'n':'down';
 const ch=figure({who:'yuki',x:150,y:640,s:1.12,arms:'cam',t,cut:true,mood:'neutral',eyes,lx:t<4.4?3:0,ly:t<4.4?0:4,tilt:t<4.4?4:8,wet:false,mouth:0,blink:blinkAt(t,[1.4,5.6])});
 document.getElementById('charsR').innerHTML=ch;
 // 写真が出て机に落ちる
 const ph=document.getElementById('photoR');const p0=SCH.flash1+.35,p1=SCH.flash1+1.4;
 if(t>=p0){ph.style.display='block';const k=clamp((t-p0)/(p1-p0));const y=kf(t,[[p0,430],[p0+.4,448],[p1,470]]);ph.setAttribute('transform',`translate(${160+k*40} ${y-4}) rotate(${-12+k*20})`)}else ph.style.display='none';
  return {x:195,y:400,z:kf(t,[[0,1.0],[SCH.s1_end,1.1]])}}
function sceneW(t){only('W2');document.getElementById('W2').style.display='block';
 ripples('ripW2',t,[[120,600,12],[150,610,7],[60,650,10]]);
 const walkEnd=SCH.yuki_enter1,walkStart=SCH.yuki_enter0;
 let yx=150,ywalk;if(t<walkEnd){yx=kf(t,[[walkStart,-70],[walkEnd,150]]);ywalk=(t>walkStart)?(t-walkStart)*10:undefined}
 const camUp=t>=SCH.y2-.2;
 const gone=clamp((t-SCH.flash2)/.55);
 const benchBack='<g><rect x="244" y="446" width="112" height="7" fill="#4b525b"/><rect x="244" y="460" width="112" height="7" fill="#4b525b"/><rect x="250" y="446" width="5" height="62" fill="#3b424a"/><rect x="345" y="446" width="5" height="62" fill="#3b424a"/></g>';
 const benchSeat='<g><rect x="238" y="504" width="124" height="9" fill="#4b525b"/><rect x="238" y="515" width="124" height="8" fill="#454c55"/><rect x="246" y="523" width="5" height="44" fill="#3b424a"/><rect x="349" y="523" width="5" height="44" fill="#3b424a"/></g>';
 const legsSit='<g stroke="#1b2230" stroke-width="1.3" stroke-linejoin="round"><path d="M268 500 L296 500 L298 536 Q283 546 268 536Z" fill="#2c3646"/><path d="M304 500 L332 500 L332 536 Q317 546 302 536Z" fill="#303b4c"/><path d="M272 538 L294 538 L293 566 L274 566Z" fill="#2c3646"/><path d="M308 538 L330 538 L329 566 L310 566Z" fill="#303b4c"/><path d="M270 563 q0 -4 6 -4 h18 q4 0 4 5 v7 h-28z" fill="#e8e9ec"/><path d="M306 563 q0 -4 6 -4 h18 q4 0 4 5 v7 h-28z" fill="#e8e9ec"/></g><path d="M274 524 Q283 530 292 524 M310 524 Q319 530 328 524" stroke="#1d2838" stroke-width="1.1" fill="none" opacity=".7"/>';
 const paperG='<g transform="translate(228 572) rotate(-14)"><path d="M-11 -4 L-7 -8 L-3 -5 L1 -9 L5 -5 L9 -6 L11 -1 L8 2 L10 6 L4 5 L1 8 L-3 5 L-7 7 L-9 3 L-12 1Z" fill="#f4f1ea" stroke="#c4bfb3" stroke-width=".8"/><path d="M-5 -3 L-1 1 L-4 5" stroke="#d3cec2" stroke-width=".7" fill="none"/><path d="M3 -2 L6 2" stroke="#d3cec2" stroke-width=".6" fill="none"/></g><g transform="translate(244 576) rotate(20)"><path d="M-4 -2 L0 -4 L4 -1 L2 3 L-3 3Z" fill="#f1eee6" stroke="#c4bfb3" stroke-width=".6"/></g>';
 const rk=figure({who:'riku',x:300,y:590,s:1,arms:'pocket',cut:true,flip:true,t,mouth:speak('riku',t),mood:t>=SCH.r3?'smile':'sad',eyes:(t>=SCH.r2&&t<SCH.r3)?'closed':'down',lx:0,blink:blinkAt(t,[8.6,14,19]),brow:'sad'});
 const yk=figure({who:'yuki',x:yx,y:548,s:1.03,arms:camUp?'cam':'hang',walk:ywalk,t,mouth:speak('yuki',t),mood:'neutral',eyes:t>=SCH.flash2+.6?'wide':'n',lx:3,ly:0,brow:t>=SCH.flash2+.6?'up':'neutral',wet:false,blink:blinkAt(t,[9,16.5]),tilt:t>=SCH.flash2+.6?-3:0});
 const glow=(t>=SCH.flash2&&t<SCH.flash2+1.0)?`<ellipse cx="300" cy="420" rx="${60+70*clamp((t-SCH.flash2)/.5)}" ry="${120+110*clamp((t-SCH.flash2)/.5)}" fill="url(#glowg)" opacity="${(1-clamp((t-SCH.flash2)/1.0))}"/>`:'';
 const riku=`<g opacity="${(1-gone).toFixed(3)}">${rk}${legsSit}</g>`;
 document.getElementById('charsW2').innerHTML=paperG+benchBack+benchSeat+glow+riku+yk;
 const pf=SCH.flash2+.35;if(t>=pf&&t<SCH.photo_in0+.4){const k=clamp((t-pf)/.6);document.getElementById('charsW2').insertAdjacentHTML('beforeend',`<g transform="translate(${yx+8} ${330+k*60}) rotate(${-8+k*10})"><rect x="-13" y="-16" width="26" height="32" fill="#f7f5f0" stroke="#c9c4b8" stroke-width=".8"/><rect x="-10" y="-13" width="20" height="20" fill="#d9e0e7"/></g>`)}
 let c;
 if(t<SCH.y2-1)c={x:kf(t,[[SCH.s2,195],[SCH.y1,200]]),y:380,z:1.0};
 else if(t<SCH.r2)c={x:235,y:380,z:kf(t,[[SCH.y2-1,1.0],[SCH.y2+1,1.1]])};
 else if(t<SCH.flash2+.3)c={x:kf(t,[[SCH.r2,260],[SCH.r2+.8,296]]),y:400,z:kf(t,[[SCH.r2,1.15],[SCH.r2+.8,1.55],[SCH.flash2,1.65]])};
 else c={x:kf(t,[[SCH.flash2+.3,260],[SCH.flash2+1.2,200]]),y:380,z:kf(t,[[SCH.flash2+.3,1.5],[SCH.flash2+1.2,1.05]])};
 return c}
function sceneMem(t){
 const g=document.getElementById('MEM');const u=t-SCH.mem0,d=SCH.mem1-SCH.mem0;
 if(u<0||u>d){g.style.display='none';return}
 const fi=clamp(u/.7),fo=clamp((d-u)/.7);g.style.display='block';g.setAttribute('opacity',Math.min(fi,fo).toFixed(3));
 const gone=clamp((u-1.9)/.9);
 const walk=u*8;
 const y1=figure({who:'yuki',x:130,y:640,s:1.0,arms:'hang',walk,t,mood:gone>0.5?'neutral':'smile',eyes:'n',lx:gone>0?3:2,ly:0,brow:'neutral',mouth:gone>0?0:.4+.4*Math.abs(Math.sin(t*9)),wet:false,tilt:2});
 const r1=figure({who:'riku',x:262,y:640,s:1.0,arms:'hang',walk:walk+.5,t,mood:'smile',eyes:'n',lx:-2,ly:0,brow:'neutral',mouth:gone>0?0:.35+.35*Math.abs(Math.sin(t*8+1)),wet:false,op:1-gone,tilt:-2});
 const rglow=gone>0?`<ellipse cx="262" cy="500" rx="${50+30*gone}" ry="${110+30*gone}" fill="url(#glowg)" opacity="${(Math.sin(Math.PI*gone)*.9).toFixed(3)}"/>`:'';
 document.getElementById('charsMEM').innerHTML=y1+rglow+r1;
 let bk='';for(let i=0;i<9;i++){const bx=(i*57+u*10)%420-15,by=120+((i*83)%360),br=10+((i*13)%22);bk+=`<circle cx="${bx}" cy="${by}" r="${br}" fill="#fff4d6" opacity="${(.18+.1*Math.sin(u*1.5+i)).toFixed(3)}"/>`}
 document.getElementById('bokeh').innerHTML=bk}
function scenePhoto(t){
 const g=document.getElementById('photoI');const a=t>=SCH.photo_in0&&t<SCH.photo_in1;
 if(!a){g.style.display='none';return}
 const k=out3(clamp((t-SCH.photo_in0)/.35));const fade=clamp((SCH.photo_in1-t)/.25);
 g.style.display='block';g.setAttribute('opacity',Math.min(1,k*1+0)*fade);
 g.innerHTML=`<rect width="390" height="693" fill="#000" opacity=".35"/><g transform="translate(195 340) rotate(${(-3+Math.sin(t*3)*.4).toFixed(2)}) scale(${(1.6+.4*k).toFixed(2)})"><rect x="-62" y="-80" width="124" height="152" fill="#f7f5f0" stroke="#c9c4b8" stroke-width="1"/><rect x="-54" y="-72" width="108" height="108" fill="#cfd8e1"/><rect x="-54" y="-72" width="108" height="50" fill="#dfe6ec"/><rect x="-54" y="-8" width="108" height="44" fill="#9aa3ad"/><rect x="-30" y="-20" width="70" height="4" fill="#4b525b"/><rect x="-30" y="-8" width="70" height="4" fill="#4b525b"/><rect x="-30" y="4" width="70" height="4" fill="#454c55"/><rect x="-26" y="8" width="3" height="22" fill="#3b424a"/><rect x="34" y="8" width="3" height="22" fill="#3b424a"/></g>`}
function sceneCL(t){only('CL');const u=t-SCH.s5;
 const tear=clamp((u-1.0)/1.2)>0?(u-1.0):undefined;
 const kn=figure({who:'kana',x:315,y:640,s:1.1,arms:'hang',t,cut:true,mood:'sad',eyes:'down',lx:-2,brow:'sad',mouth:speak('kana',t),tear:u>1.0?(u-1.0):undefined,wet:false,blink:blinkAt(t,[SCH.s5+.8]),tilt:3});
 const yk=figure({who:'yuki',x:215,y:640,s:1.12,arms:'hang',t,cut:true,mood:'neutral',eyes:(t>=SCH.k1-.1)?'wide':'n',lx:t<SCH.k1-.1?0:3,brow:t>=SCH.k1-.1?'up':'neutral',wet:false,mouth:0,tilt:t>=SCH.k1?-4:0,blink:blinkAt(t,[SCH.s5+.6,SCH.th3+1])});
 document.getElementById('charsCL').innerHTML=kn+yk;
 return {x:kf(t,[[SCH.s5,230],[SCH.s5_end,270]]),y:430,z:kf(t,[[SCH.s5,1.0],[SCH.s5_end,1.12]])}}
function sceneEN(t){only('EN');const u=t-SCH.s6;
 const x=kf(u,[[0,430],[1.4,300],[2.6,250]]);const walk=(u<2.6)?u*9:undefined;
 const yk=figure({who:'yuki',x,y:552,s:1.0,arms:'hang',walk,t,mood:'neutral',eyes:'down',ly:2,wet:false,mouth:0,tilt:3,blink:blinkAt(t,[SCH.s6+3.0])});
 document.getElementById('charsEN').innerHTML=yk;
 return {x:kf(u,[[0,260],[4.2,200]]),y:360,z:kf(u,[[0,1.0],[4.2,1.1]])}}
function scenePH(t){only('PH');const u=t-SCH.s7;
 const typed=['','り','りく'];const n=u<SCH.th4-SCH.s7+1.2?0:(u<SCH.th4-SCH.s7+1.9?1:2);
 const names=['あおい','いしだ','かなで','けいた','さくら','たいち','なおき','はると','まなみ','らいか','るな','わたなべ'];
 let h=`<div style="position:absolute;left:104px;top:192px;width:182px;font-size:13px;font-weight:700;color:#1A1A1A">連絡先</div><div style="position:absolute;left:104px;top:218px;width:182px;height:30px;border-radius:9px;background:#e6e8ec;font-size:13px;color:#1A1A1A;display:flex;align-items:center;padding:0 10px">${n?typed[n]+'<span style="display:inline-block;width:1.5px;height:15px;background:#3E7BF5;margin-left:1px"></span>':'<span style="color:#9aa0aa">検索</span>'}</div>`;
 if(n===2){h+=`<div style="position:absolute;left:104px;top:330px;width:182px;text-align:center;font-size:14px;font-weight:700;color:#75716A">該当する連絡先は<br>ありません</div>`}
 else{names.forEach((nm,i)=>{const y=262+i*28;h+=`<div style="position:absolute;left:104px;top:${y}px;width:182px;height:26px;font-size:12.5px;color:#1A1A1A;display:flex;align-items:center;gap:8px"><span style="width:18px;height:18px;border-radius:50%;background:#c8ced6;display:inline-block"></span>${nm}</div>`})}
 const sc=document.getElementById('scr');sc.style.display='block';sc.innerHTML=h;
 return {x:195,y:340,z:kf(u,[[0,1.0],[SCH.s7_end-SCH.s7,1.15]])}}
window.render=(t)=>{
 document.getElementById('scr').style.display='none';document.getElementById('scr').innerHTML='';
 document.getElementById('W2').style.display='none';
 let c;
 if(t<SCH.s1_end)c=sceneR(t);else if(t<SCH.s2_end)c=sceneW(t);else if(t<SCH.s5_end)c=sceneCL(t);else if(t<SCH.s6_end)c=sceneEN(t);else if(t<SCH.end)c=scenePH(t);else{c={x:195,y:346,z:1}}
 const cam=document.getElementById('cam');c.x+=Math.sin(t*.9)*1.4;c.y+=Math.cos(t*.7)*1.1;
 cam.setAttribute('transform',`translate(${(195-c.x*c.z).toFixed(2)} ${(346-c.y*c.z).toFixed(2)}) scale(${c.z.toFixed(4)})`);
 document.getElementById('R').setAttribute('transform','');
 // 光(シャッター)
 const fl=document.getElementById('flash');const f1=t>=SCH.flash1&&t<SCH.flash1+.22,f2=t>=SCH.flash2&&t<SCH.flash2+.3;
 fl.style.display=(f1||f2)?'block':'none';fl.setAttribute('opacity',f1?(1-(t-SCH.flash1)/.22):(f2?(1-(t-SCH.flash2)/.3):0));
 scenePhoto(t);sceneMem(t);
 // 字幕
 const sub=document.getElementById('sub');const l=LINES.find(x=>t>=SCH[x[0]]&&t<SCH[x[0]]+D[x[0]]+.15);
 if(l&&t<SCH.end){const[n,col]=NM[l[1]];const th=l[3]==='th';sub.style.display='block';sub.innerHTML=`<div class="box"><div class="by"><i style="background:${col}"></i>${n}${th?'の心の声':''}</div><div class="tx ${th?'th':''}">${l[2]}</div></div>`;sub.style.opacity=clamp((t-SCH[l[0]])/.15)}else sub.style.display='none';
 // 冒頭カード
 const hk=document.getElementById('hook');hk.style.display=t<2.9?'block':'none';hk.style.opacity=t<2.4?clamp(t/.4):clamp((2.9-t)/.5);
 const en=document.getElementById('end');en.style.display=t>=SCH.end?'block':'none';en.style.opacity=out3(clamp((t-SCH.end)/.4));
 return null};
window.EVENTS={duration:SCH.total};
window.render(0);
</script></body></html>'''
logic=logic.replace('%SCH%',json.dumps(S,ensure_ascii=False))
out=head+svg_body.replace('<g id="cam">\n','<g id="cam">\n',1)+'\n'  # placeholder
# svg構造: head + <svg ...> defs ... </defs> + body
svg_open='<svg id="v" width="390" height="693" viewBox="0 0 390 693" xmlns="http://www.w3.org/2000/svg">\n'
html=head+svg_open+defs+'</defs>\n'+svg_body+js+logic
open('ep2.html','w').write(html)
print(len(html))
