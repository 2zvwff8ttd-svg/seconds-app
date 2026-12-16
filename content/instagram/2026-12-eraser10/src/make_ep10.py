import json,re
S=json.load(open('../vv/ep10v/sched.json'))
e9=open('ep9.html').read(); e6=open('ep6.html').read()
head=e9[:e9.index('<svg id="v"')]
defs=e9[e9.index('<defs>'):e9.index('</defs>')]
js=e9[e9.index('const NS='):e9.index('\nconst SCH=')]
ST=e6[e6.index('<g id="ST">'):e6.index('\n</g>\n<g id="RC"')]
def R(a,b):
    global js
    assert a in js,'missing '+a[:50]; js=js.replace(a,b,1)
R("const PAL={","const PAL={\n mom:{bow:false,jacket:'#f1efe9',jd:'#d6d0c4',jarm:'#ebe7de',jarm2:'#f1efe9',hood:'#f7f5f0',pants:'#3a4150',pants2:'#3f4655',hair:'#5a3b2a',hairHi:'#8a6048',shoe:'#e8e9ec',rim:false,hairv:'e',fem:true},")
DN='''<g id="DN">
  <rect x="-80" y="-80" width="600" height="860" fill="#ead7b2"/>
  <rect x="-80" y="330" width="600" height="420" fill="#9a6a3e"/><rect x="-80" y="326" width="600" height="8" fill="#6e4a28"/>
  <g stroke="#865a33" stroke-width="2"><line x1="-80" y1="400" x2="520" y2="400"/><line x1="-80" y1="470" x2="520" y2="470"/></g>
  <rect x="20" y="70" width="120" height="150" fill="#f4efe2" stroke="#8a6a44" stroke-width="4"/><rect x="26" y="76" width="108" height="138" fill="#bcd6ea"/><rect x="78" y="76" width="4" height="138" fill="#f4efe2"/>
  <rect x="20" y="62" width="120" height="30" fill="#b6453a"/><g fill="#f4efe2"><rect x="40" y="70" width="3" height="22"/><rect x="80" y="70" width="3" height="22"/><rect x="120" y="70" width="3" height="22"/></g>
  <rect x="190" y="90" width="130" height="90" fill="#7a4e2a" stroke="#4a2e16" stroke-width="3"/><text x="255" y="124" text-anchor="middle" font-size="17" font-weight="700" fill="#f3e6c8" font-family="Noto Sans JP, sans-serif">本日の定食</text><text x="255" y="154" text-anchor="middle" font-size="13" fill="#f3e6c8" font-family="Noto Sans JP, sans-serif">焼き魚・味噌汁</text>
  <g><line x1="60" y1="-80" x2="60" y2="20" stroke="#4a2e16" stroke-width="3"/><path d="M36 20 L84 20 L74 -4 L46 -4Z" fill="#e8a24a"/><line x1="260" y1="-80" x2="260" y2="20" stroke="#4a2e16" stroke-width="3"/><path d="M236 20 L284 20 L274 -4 L246 -4Z" fill="#e8a24a"/><circle cx="60" cy="28" r="40" fill="#ffd9a0" opacity=".25"/><circle cx="260" cy="28" r="40" fill="#ffd9a0" opacity=".25"/></g>
  <rect x="300" y="330" width="220" height="30" fill="#7e5230"/><g fill="#d9c7a3"><rect x="316" y="296" width="30" height="34"/><rect x="352" y="300" width="22" height="30"/></g>
  <g id="charsDN"></g>
  <rect x="300" y="500" width="240" height="250" fill="#6e4524"/><rect x="296" y="494" width="244" height="12" fill="#a97a4a"/>
  <rect x="-80" y="530" width="390" height="220" fill="#b78a55"/><rect x="-80" y="524" width="390" height="10" fill="#d1a56a"/>
  <g id="dishes" style="display:none">
   <g transform="translate(40 524)"><ellipse cx="0" cy="2" rx="30" ry="6" fill="#8a6a44"/><path d="M-14 -16 L14 -16 L10 0 L-10 0Z" fill="#f7f5f0" stroke="#8d887a" stroke-width="1.2"/><ellipse cx="0" cy="-16" rx="14" ry="4" fill="#fffdf6"/></g>
   <g transform="translate(142 524)"><ellipse cx="0" cy="2" rx="30" ry="6" fill="#8a6a44"/><path d="M-14 -16 L14 -16 L10 0 L-10 0Z" fill="#f7f5f0" stroke="#8d887a" stroke-width="1.2"/><ellipse cx="0" cy="-16" rx="14" ry="4" fill="#fffdf6"/></g>
   <g transform="translate(244 524)"><ellipse cx="0" cy="2" rx="30" ry="6" fill="#8a6a44"/><path d="M-14 -16 L14 -16 L10 0 L-10 0Z" fill="#f7f5f0" stroke="#8d887a" stroke-width="1.2"/><ellipse cx="0" cy="-16" rx="14" ry="4" fill="#fffdf6"/></g>
   <g transform="translate(88 530)"><path d="M-12 -10 L12 -10 L9 0 L-9 0Z" fill="#b6453a"/><ellipse cx="0" cy="-10" rx="12" ry="3" fill="#7a2f23"/></g>
   <g transform="translate(190 530)"><path d="M-12 -10 L12 -10 L9 0 L-9 0Z" fill="#b6453a"/><ellipse cx="0" cy="-10" rx="12" ry="3" fill="#7a2f23"/></g>
   <g transform="translate(60 536)"><ellipse cx="0" cy="0" rx="22" ry="5" fill="#e9e4d6" stroke="#8d887a"/><path d="M-14 -3 Q0 -9 14 -3 Q0 1 -14 -3Z" fill="#d98a52"/></g>
   <g transform="translate(162 536)"><ellipse cx="0" cy="0" rx="22" ry="5" fill="#e9e4d6" stroke="#8d887a"/><path d="M-14 -3 Q0 -9 14 -3 Q0 1 -14 -3Z" fill="#d98a52"/></g>
   <g transform="translate(264 536)"><ellipse cx="0" cy="0" rx="22" ry="5" fill="#e9e4d6" stroke="#8d887a"/><path d="M-14 -3 Q0 -9 14 -3 Q0 1 -14 -3Z" fill="#d98a52"/></g>
  </g>
 </g>'''
EV='''<g id="EV">
  <rect x="-80" y="-80" width="600" height="860" fill="#5b6677"/>
  <g filter="url(#blur2)"><rect x="-40" y="230" width="150" height="300" fill="#6f7a8c"/><rect x="300" y="250" width="200" height="280" fill="#788497"/></g>
  <rect x="-80" y="520" width="600" height="260" fill="#4a525e"/><rect x="-80" y="520" width="600" height="4" fill="#3a414b"/>
  <path d="M-80 -80 L330 -80 L330 120 L-80 150Z" fill="#2d3440"/><path d="M-80 150 L330 120 L330 130 L-80 160Z" fill="#1d222b"/>
  <g transform="translate(330 520)"><rect x="-70" y="-60" width="200" height="14" fill="#6a5a46" stroke="#3b3024" stroke-width="2"/><rect x="-70" y="-118" width="200" height="8" fill="#6a5a46"/><rect x="-70" y="-90" width="200" height="8" fill="#6a5a46"/><rect x="-62" y="-46" width="8" height="46" fill="#3b3024"/><rect x="112" y="-46" width="8" height="46" fill="#3b3024"/></g>
  <g id="paperEV" transform="translate(316 566) rotate(-8)"><rect x="-8" y="-10" width="16" height="20" fill="#cfd4d8" stroke="#8d96a1" stroke-width="1"/><polygon points="-8,-10 0,-10 -3,0 -8,2" fill="#aab2bb"/><circle cx="0" cy="-2" r="2.4" fill="#8f98a3"/></g>
  <g id="charsEV"></g>
  <g id="rainEV" stroke="#dbe5f0" stroke-linecap="round" opacity=".7"></g>
 </g>'''
svg='''<svg id="v" width="390" height="693" viewBox="0 0 390 693" xmlns="http://www.w3.org/2000/svg">
'''+defs+'''</defs>
<g style="display:none"><g id="rainW"></g><g id="rainP"></g><g id="winrain"></g><g id="curtain"></g></g>
<g id="cam">
 '''+DN+'''
 '''+ST+'''
 '''+EV+'''
</g>
<g id="PH" style="display:none"></g>
</svg>
<div id="tt" style="position:absolute;inset:0;background:#0f1218;z-index:30;display:none"><div style="position:absolute;left:0;right:0;top:300px;text-align:center;font-size:44px;font-weight:700;color:#f4efe2;letter-spacing:.08em">3ヶ月後</div></div>
<div id="hook"><div class="p"><div class="h">母は、何事もなく<br><b>そこにいた</b>。</div></div></div>
<div id="sub"></div>
<div id="end"><div class="h">母は、雨に濡れて<br><span style="color:#D9480F">戻っていた</span>。</div><div class="s" style="top:440px">最終話 おわり</div><div class="hd">マジ暇｜@majihima.app</div><div style="position:absolute;left:36px;top:552px;font-size:10px;color:#9a968f;line-height:1.6">VOICEVOX:玄野武宏 / VOICEVOX:白上虎太郎 / VOICEVOX:冥鳴ひまり / VOICEVOX:春日部つむぎ</div></div>
<script>
'''
logic='''
const SCH=%SCH%;const D=SCH.dur;
const NM={yuki:['ゆうき','#5b7a4e'],riku:['りく','#4a6fa5'],kana:['かなで','#8b6aa0'],mom:['お店の人','#b5543f']};
const LINES=[['d1','kana','ここ、よさそうなお店。入ろう','say'],['d2','yuki','おれ、お腹すいた','say'],['th0','yuki','…この3ヶ月、母さんを探した。<br>でも、手がかりは見つからなかった','th'],['m1','mom','お待たせしました。<br>日替わり定食です','say'],['rt1','riku','…あの人は','th'],['rt2','riku','…ゆうきの、母さん…','th'],['rt2b','riku','…あの人は、ゆうきを覚えてない','th'],['rt2c','riku','…おれ以外みんな、<br>記憶が消えちゃってるんだ','th'],['rt2d','riku','…言えない。<br>あの人は、ゆうきを覚えてないから','th'],['y1','yuki','いただきます。…おいしいね','say'],['k1','kana','ほんと。落ち着く味','say'],['m2','mom','ふふ、ありがとうございます。<br>ごゆっくり','say'],['k2','kana','りく、泣いてるの？','say'],['yw','yuki','…え、りく？<br>なんで泣いてんだよ（笑）','say'],['r2','riku','…ご飯が、おいしくて','say'],['y2','yuki','ごちそうさまでした。<br>…また来よう','say'],['ty','yuki','…なんでだろう。<br>あの店、少し懐かしかった','th'],['fy','yuki','今日バイトなんだよ。<br>また今度でいい？','fl'],['fr','riku','…そっか。また今度、な','fl'],['rt3','riku','…あのとき落とした写真は、<br>雨で破れてた','th'],['rt4','riku','…だから、あの人だけ、戻ったんだ','th']];
const speak=(who,t)=>{const l=LINES.find(x=>x[1]===who&&x[3]!=='th'&&t>=SCH[x[0]]&&t<SCH[x[0]]+D[x[0]]);return l?(.4+.55*Math.abs(Math.sin(t*13))):0};
const blinkAt=(t,list)=>list.some(c=>Math.abs(t-c)<.09);
const GR=['DN','ST','EV'];const only=(id)=>GR.forEach(g=>document.getElementById(g).style.display=g===id?'block':'none');
const apron=(x,y,s)=>`<g transform="translate(${x} ${y}) scale(${s} ${s}) translate(-170 -522)"><path d="M156 330 L160 304 M184 330 L180 304" stroke="#b6453a" stroke-width="4" stroke-linecap="round"/><path d="M150 330 L190 330 L194 440 L146 440Z" fill="#c1443b" stroke="#7a2630" stroke-width="1.6" stroke-linejoin="round"/><rect x="157" y="396" width="26" height="18" rx="3" fill="#a83a35" stroke="#7a2630" stroke-width="1.2"/></g>`;
function sceneDN(t){only('DN');
 const served=t>=SCH.m1+1.6;document.getElementById('dishes').style.display=served?'block':'none';
 const tearK=clamp((t-SCH.rt2)/1.4);
 const kn=figure({who:'kana',x:40,y:640,s:1.0,arms:'hang',t,cut:true,mood:'neutral',eyes:'n',lx:3,brow:(t>=SCH.k2&&t<SCH.y2-3)?'up':'neutral',mouth:speak('kana',t),wet:false,blink:blinkAt(t,[6,22])});
 const yk=figure({who:'yuki',x:142,y:640,s:1.0,arms:'hang',t,cut:true,mood:(t>=SCH.y1)?'smile':'neutral',eyes:'n',lx:(t>=SCH.yw&&t<SCH.r2)?4:3,brow:'neutral',mouth:speak('yuki',t),wet:false,blink:blinkAt(t,[8,26])});
 const rk=figure({who:'riku',x:244,y:640,s:1.0,arms:'hang',t,cut:true,flip:true,mood:(t<SCH.rt1)?'neutral':'sad',eyes:(t>=SCH.m1+1.6)?'wide':'n',lx:(t>=SCH.m1)?4:-3,brow:(t>=SCH.rt1)?'up':'neutral',tear:(t>=SCH.rt2)?tearK:undefined,mouth:speak('riku',t),wet:false,blink:false});
 const mm=figure({who:'mom',x:358,y:640,s:1.12,arms:'hang',t,cut:true,flip:true,mood:'smile',eyes:'n',lx:-3,brow:'neutral',mouth:speak('mom',t),wet:false,blink:blinkAt(t,[SCH.m1-.5,SCH.m2+2])})+apron(358,640,1.12);
 document.getElementById('charsDN').innerHTML=kn+yk+rk+mm;
 const mom=(t>=SCH.m1-.3&&t<SCH.m1+D.m1+.4)||(t>=SCH.m2-.3&&t<SCH.m2+D.m2+.4);
 const rk2=(t>=SCH.rt1-.3&&t<SCH.rt2d+D.rt2d+.8)||(t>=SCH.k2-.3&&t<SCH.r2+D.r2+.8);
 let tx=190,ty=420,tz=.95;
 if(mom){tx=340;ty=430;tz=1.45}else if(rk2){tx=244;ty=420;tz=1.65}else if(t>=SCH.th0-.2&&t<SCH.th0+D.th0+.4){tx=142;ty=420;tz=1.55}else if(t>=SCH.y1-.2&&t<SCH.m2-.3){tx=110;ty=420;tz=1.3}
 const sm=window.__c||(window.__c={x:tx,y:ty,z:tz,t:t});
 const dt=Math.min(.1,Math.abs(t-sm.t));const k=Math.min(1,dt*7);if(t<sm.t){sm.x=tx;sm.y=ty;sm.z=tz}else{sm.x+=(tx-sm.x)*k;sm.y+=(ty-sm.y)*k;sm.z+=(tz-sm.z)*k}sm.t=t;
 return {x:sm.x,y:sm.y,z:sm.z}}
function sceneST(t){only('ST');
 const kn=figure({who:'kana',x:80,y:640,s:1.12,arms:'hang',t,cut:true,mood:'neutral',eyes:'n',lx:3,brow:'neutral',mouth:speak('kana',t),wet:false,blink:blinkAt(t,[SCH.sB+2])});
 const yk=figure({who:'yuki',x:200,y:640,s:1.12,arms:'hang',t,cut:true,mood:'smile',eyes:'n',lx:3,brow:'neutral',mouth:speak('yuki',t),wet:false,blink:blinkAt(t,[SCH.ty+1.5])});
 const rk=figure({who:'riku',x:320,y:640,s:1.12,arms:'pocket',t,cut:true,flip:true,mood:'smile',eyes:'n',lx:-3,brow:'neutral',mouth:0,wet:false,blink:false});
 document.getElementById('charsST').innerHTML=kn+yk+rk;
 return {x:195,y:410,z:kf(t,[[SCH.sB,1.0],[SCH.sB_end,1.12]])}}
function sceneEV(t){only('EV');
 const u=t-SCH.sC;
 let rn='';for(let k=0;k<70;k++){const x=((k*73+u*300)%560)-80,y=((k*131+u*760)%860)-80;rn+=`<line x1="${x}" y1="${y}" x2="${x-6}" y2="${y+28}" stroke-width="1.6"/>`}
 document.getElementById('rainEV').innerHTML=rn;
 const yk=figure({who:'yuki',x:105,y:560,s:1.0,arms:'stick',t,mood:'neutral',eyes:'n',lx:3,brow:'neutral',mouth:speak('yuki',t),wet:false,blink:blinkAt(t,[SCH.fy+1.2])});
 const rk=figure({who:'riku',x:215,y:560,s:1.0,arms:'pocket',t,flip:true,mood:(t>=SCH.fr)?'smile':'sad',eyes:'down',lx:-3,brow:'sad',mouth:speak('riku',t),wet:true,blink:false});
 document.getElementById('charsEV').innerHTML=yk+rk;
 const z=kf(t,[[SCH.sC,1.0],[SCH.fz0,1.0],[SCH.fz0+2.4,3.6]]);
 return {x:kf(t,[[SCH.sC,200],[SCH.fz0,200],[SCH.fz0+2.4,316]]),y:kf(t,[[SCH.sC,400],[SCH.fz0,400],[SCH.fz0+2.4,566]]),z}}
function sceneEnding(t){const g=document.getElementById('PH');const a=t>=SCH.ph0&&t<SCH.end+.3;g.style.display=a?'block':'none';if(!a)return;
 const u=t-SCH.ph0;const op=Math.min(clamp(u/.6),1);g.setAttribute('opacity',op.toFixed(3));
 let rn='';for(let k=0;k<26;k++){const x=((k*97+u*200)%420)-15,y=((k*151+u*700)%720)-10;rn+=`<line x1="${x}" y1="${y}" x2="${x-5}" y2="${y+24}" stroke="#dbe5f0" stroke-width="1.4" opacity=".5"/>`}
 g.innerHTML=`<rect width="390" height="693" fill="#2a303a" opacity=".92"/><g filter="url(#none)" transform="translate(195 330) rotate(-4) scale(1.7)"><g transform="translate(-6 0)"><path d="M-70 -92 L56 -92 L50 -70 L60 -50 L52 -28 L62 -8 L54 14 L58 38 L50 62 L-70 62Z" fill="#f4f1ea" stroke="#9aa3ad" stroke-width="1.2"/><rect x="-62" y="-84" width="104" height="104" fill="#dfc7a2"/><ellipse cx="-12" cy="-34" rx="30" ry="34" fill="#f2d6bb"/><path d="M-46 -34 Q-48 -78 -12 -78 Q26 -76 22 -30 Q22 -52 -12 -58 Q-34 -52 -46 -34Z" fill="#5a3b2a"/><path d="M-44 -34 Q-48 -8 -40 6 L-34 -18Z" fill="#5a3b2a"/><circle cx="-24" cy="-32" r="2.6" fill="#2a2f38"/><circle cx="0" cy="-32" r="2.6" fill="#2a2f38"/><path d="M-22 -16 Q-12 -8 -2 -16" fill="none" stroke="#b25a52" stroke-width="2.2" stroke-linecap="round"/><path d="M-50 20 Q-12 -4 30 20 L30 20 L-50 20Z" fill="#f1efe9"/><rect x="-62" y="12" width="104" height="8" fill="#f1efe9"/><g fill="#a9c4de" opacity=".65"><circle cx="-40" cy="-60" r="3"/><circle cx="14" cy="-44" r="2.4"/><circle cx="-30" cy="8" r="2.6"/><circle cx="20" cy="-14" r="2"/></g><path d="M-70 -92 L56 -92 L50 -70 L60 -50" fill="none" stroke="#ffffff" stroke-width="1" opacity=".5"/></g><g transform="translate(38 12) rotate(11)"><path d="M0 -84 L26 -84 L26 54 L8 54 L-2 30 L6 6 L-4 -18 L4 -44 L-2 -66Z" fill="#e8e3d6" stroke="#9aa3ad" stroke-width="1.1"/><path d="M0 -76 L20 -76 L20 14 L2 14 L8 -6 L-2 -30Z" fill="#dfc7a2"/><path d="M0 -60 Q12 -66 20 -52 L20 -20 Q8 -26 0 -18Z" fill="#5a3b2a" opacity=".9"/></g></g>${rn}`}
window.render=(t)=>{
 let c;const cam=document.getElementById('cam');
 if(t<SCH.sA_end){c=sceneDN(t);cam.style.filter=''}else if(t<SCH.sB_end){c=sceneST(t);cam.style.filter=''}else{c=sceneEV(t);cam.style.filter='sepia(.5) saturate(.85)'}
 c.x+=Math.sin(t*.9)*1.4;c.y+=Math.cos(t*.7)*1.1;
 cam.setAttribute('transform',`translate(${(195-c.x*c.z).toFixed(2)} ${(346-c.y*c.z).toFixed(2)}) scale(${c.z.toFixed(4)})`);
 sceneEnding(t);
 const sub=document.getElementById('sub');const l=LINES.find(x=>t>=SCH[x[0]]&&t<SCH[x[0]]+D[x[0]]+.15);
 if(l&&t<SCH.end){const[n,col]=NM[l[1]];const th=l[3]==='th';sub.style.display='block';sub.innerHTML=`<div class="box"><div class="by"><i style="background:${col}"></i>${n}${th?'の心の声':''}${l[3]==='fl'?'（あの日）':''}</div><div class="tx ${th?'th':''}">${l[2]}</div></div>`;sub.style.opacity=clamp((t-SCH[l[0]])/.15);sub.style.zIndex=20}else sub.style.display='none';
 const tt=document.getElementById('tt');tt.style.display=t<2.0?'block':'none';tt.style.opacity=t<1.4?clamp(t/.4):clamp((2.0-t)/.6);
 const hk=document.getElementById('hook');hk.style.display=(t>=1.7&&t<3.3)?'block':'none';hk.style.opacity=t<2.2?clamp((t-1.7)/.4):clamp((3.3-t)/.4);
 const en=document.getElementById('end');en.style.display=t>=SCH.end?'block':'none';en.style.opacity=out3(clamp((t-SCH.end)/.4));
 return null};
window.EVENTS={duration:SCH.total};
window.render(0);
</script></body></html>'''
html=head+svg+js+logic.replace('%SCH%',json.dumps(S,ensure_ascii=False))
open('ep10.html','w').write(html)
open('ep10_nc.html','w').write(re.sub(r'<div style="position:absolute;left:36px;top:552px;[^>]*>VOICEVOX[^<]*</div>','',html))
print(len(html))
