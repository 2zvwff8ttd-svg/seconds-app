import json,re
S=json.load(open('../vv/ep4v/sched.json'))
e=open('ep3.html').read()
head=e[:e.index('<svg id="v"')]
defs=e[e.index('<defs>'):e.index('</defs>')]
js=e[e.index('const NS='):e.index('\nconst SCH=')]
def R(a,b):
    global js
    assert a in js,'missing '+a[:60]
    js=js.replace(a,b,1)
# 写真を両手で持つ/破る(カメラの代わり)
R("const camSvg=`","const camSvg=(P.hold!==undefined)?holdSvg(P.hold):`")
R("function figure(P){","""function holdSvg(k){
 const L=`<g transform="translate(${-k*18} ${k*7}) rotate(${-k*26} 164 340)"><polygon points="152,303 170,303 167,312 171,321 167,331 170,341 152,341" fill="#f7f5f0" stroke="#8d887a" stroke-width="1.1"/><polygon points="155,306 169,306 167,313 170,321 167,329 169,336 155,336" fill="#cfd8e1"/><rect x="155" y="322" width="14" height="14" fill="#9aa3ad"/><rect x="158" y="318" width="11" height="2.4" fill="#4b525b"/></g>`;
 const Rr=`<g transform="translate(${k*18} ${k*7}) rotate(${k*26} 176 340)"><polygon points="170,303 188,303 188,341 170,341 167,331 171,321 167,312" fill="#f7f5f0" stroke="#8d887a" stroke-width="1.1"/><polygon points="171,306 185,306 185,336 169,336 167,329 170,321 167,313" fill="#cfd8e1"/><rect x="171" y="322" width="14" height="14" fill="#9aa3ad"/><rect x="171" y="318" width="11" height="2.4" fill="#4b525b"/></g>`;
 return L+Rr}
function figure(P){""")
# ---- SVG ----
svg='''<svg id="v" width="390" height="693" viewBox="0 0 390 693" xmlns="http://www.w3.org/2000/svg">
'''+defs+''' <radialGradient id="warm" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffd9a0" stop-opacity=".35"/><stop offset="1" stop-color="#ffd9a0" stop-opacity="0"/></radialGradient>
</defs>
<g style="display:none"><g id="rainW"></g><g id="rainP"></g><g id="winrain"></g><g id="curtain"></g></g>
<g id="cam">
 <g id="RM">
  <rect x="-80" y="-80" width="550" height="860" fill="url(#nightS)"/>
  <rect x="236" y="120" width="124" height="170" rx="4" fill="#232a38"/><rect x="242" y="126" width="112" height="158" fill="#2c3547"/><rect x="296" y="126" width="3" height="158" fill="#232a38"/><rect x="242" y="202" width="112" height="3" fill="#232a38"/>
  <g fill="#f1d58a" opacity=".7"><rect x="252" y="140" width="6" height="8"/><rect x="266" y="168" width="6" height="8"/><rect x="316" y="146" width="6" height="8"/><rect x="330" y="232" width="6" height="8"/><rect x="258" y="238" width="6" height="8"/></g>
  <circle cx="70" cy="362" r="140" fill="url(#lamp)"/>
  <g transform="translate(70 380)"><rect x="-3" y="-60" width="6" height="86" fill="#58606c"/><path d="M-26 -62 L26 -62 L16 -92 L-16 -92Z" fill="#6a7482"/><circle cx="0" cy="-60" r="5" fill="#D9480F"/></g>
  <g transform="translate(180 90)"><circle r="19" fill="#e9e4da" stroke="#6a7482" stroke-width="2"/><path d="M0 0 L0 -11 M0 0 L8 3" stroke="#2a2f38" stroke-width="2" stroke-linecap="round"/></g>
  <rect x="-80" y="540" width="550" height="200" fill="#2b2118"/>
  <g id="bin" transform="translate(48 520)"><path d="M-18 -34 L18 -34 L14 6 L-14 6Z" fill="#59616b" stroke="#2c3239" stroke-width="1.4"/><ellipse cx="0" cy="-34" rx="18" ry="4" fill="#3b424a"/><g id="shards"></g></g>
  <g id="charsRM"></g>
  <rect x="104" y="470" width="400" height="260" fill="#2b2118"/><rect x="104" y="466" width="400" height="8" fill="#4a3a2c"/>
  <g transform="translate(150 454)"><rect x="-16" y="-10" width="32" height="20" rx="4" fill="#e9e4d6" stroke="#8d887a" stroke-width="1"/><circle cx="5" cy="0" r="6.5" fill="#222831" stroke="#5b616c"/><rect x="-11" y="-8" width="8" height="4" fill="#9aa0aa"/></g>
  <g id="deskPhoto" transform="translate(222 462) rotate(-6)"><polygon points="-18,-8 18,-8 20,6 -20,6" fill="#f7f5f0" stroke="#c9c4b8" stroke-width=".8"/><polygon points="-14,-6 14,-6 15,3 -15,3" fill="#cfd8e1"/><rect x="-9" y="-3" width="18" height="2" fill="#4b525b"/></g>
  <g id="deskItems">
   <g transform="translate(314 466)"><rect x="-30" y="-12" width="60" height="12" fill="#3f6fb5" stroke="#1b2230" stroke-width="1.2"/><rect x="-28" y="-9" width="54" height="1.6" fill="#e8edf3"/><rect x="-27" y="-24" width="56" height="12" fill="#c1443b" stroke="#1b2230" stroke-width="1.2"/><rect x="-25" y="-21" width="50" height="1.6" fill="#f1e6e4"/><rect x="-29" y="-35" width="58" height="11" fill="#3f9a6a" stroke="#1b2230" stroke-width="1.2"/><rect x="-27" y="-32" width="52" height="1.6" fill="#e6f1ea"/></g>
   <g transform="translate(112 466)"><path d="M-9 -22 L9 -22 L8 0 L-8 0Z" fill="#6c7a8c" stroke="#1b2230" stroke-width="1.2"/><path d="M-4 -22 L-6 -34 M0 -22 L1 -36 M4 -22 L7 -32" stroke="#3f6fb5" stroke-width="2.4" stroke-linecap="round"/><path d="M-1 -22 L-3 -33" stroke="#c1443b" stroke-width="2.4" stroke-linecap="round"/></g>
   <g transform="translate(250 466)"><rect x="-10" y="-20" width="20" height="20" rx="3" fill="#f2efe8" stroke="#1b2230" stroke-width="1.2"/><path d="M10 -14 q9 0 9 8 q0 8 -9 8" fill="none" stroke="#8d887a" stroke-width="2.4"/><ellipse cx="0" cy="-20" rx="10" ry="2.6" fill="#6b4a36"/></g>
  </g>
  <g id="flyP"></g>
 </g>
 <g id="EN">
  <rect x="-80" y="-80" width="550" height="860" fill="#d9d2c7"/>
  <rect x="-80" y="520" width="550" height="260" fill="#9c8467"/><rect x="-80" y="516" width="550" height="6" fill="#7e684f"/>
  <rect x="270" y="90" width="130" height="430" fill="#f1ede6" stroke="#bdb5a8" stroke-width="3"/>
  <rect id="outside" x="276" y="96" width="118" height="420" fill="#2b3a55"/>
  <g id="charsOut"></g>
  <rect id="doorPanel" x="276" y="96" width="118" height="420" fill="#8a6f55" stroke="#5b4630" stroke-width="3"/>
  <rect x="20" y="430" width="110" height="90" fill="#8a7358"/><rect x="20" y="425" width="110" height="8" fill="#a68a69"/>
  <g transform="translate(92 520)"><path d="M-22 0 L-18 -64 L18 -64 L22 0Z" fill="#6f7a86" stroke="#4a525c" stroke-width="1.4"/><path d="M-6 -64 L-8 -190 Q-8 -206 -2 -206 L2 -206 Q8 -206 8 -190 L6 -64Z" fill="#b4707e" stroke="#1b2230" stroke-width="1.4"/><path d="M0 -206 q0 -14 -12 -14 q-8 0 -8 6" fill="none" stroke="#2a2f38" stroke-width="4" stroke-linecap="round"/></g>
  <g id="charsEN"></g>
  <rect id="nightTint" width="550" height="860" x="-80" y="-80" fill="#1a2233" opacity=".38"/>
 </g>
</g>
<g id="RC" style="display:none;filter:sepia(.35) saturate(.85)">
 <rect width="390" height="693" fill="#14171c"/>
 <rect x="45" y="170" width="300" height="360" rx="30" fill="#e9e4d6" stroke="#8d887a" stroke-width="2"/>
 <rect x="75" y="200" width="240" height="200" rx="10" fill="#181d23" stroke="#3d4450" stroke-width="3"/>
 <text x="92" y="222" font-size="10" fill="#9fb0c3" font-family="Noto Sans JP, sans-serif">このカメラについて</text>
 <g font-size="11" fill="#e4ebf2" font-weight="500" font-family="Noto Sans JP, sans-serif"><text x="92" y="244">1　撮られた人は、存在ごと消える。</text><text x="92" y="265">2　顔が写っていないと、効かない。</text><text x="92" y="286">3　撮った人だけが、覚えている。</text><text x="92" y="307">4　写真は24時間で、白紙になる。</text><text x="92" y="328">5　消すたび、思い出が1つ消える。</text><text x="92" y="349">6　フィルムは、5枚。</text></g>
 <text x="92" y="370" font-size="11" fill="#7b8794" font-family="Noto Sans JP, sans-serif">8　▒▒▒▒ ▒▒▒▒▒▒▒▒</text>
 <rect id="rc7bg" x="86" y="376" width="222" height="20" rx="3" fill="#D9480F"/><text x="92" y="390" font-size="11" fill="#fff" font-weight="700" font-family="Noto Sans JP, sans-serif">7　他人に写真を見られると、消える。</text>
 <circle cx="195" cy="462" r="26" fill="#d6d0c0" stroke="#8d887a"/><circle cx="130" cy="462" r="12" fill="#d6d0c0" stroke="#8d887a"/><circle cx="260" cy="462" r="12" fill="#d6d0c0" stroke="#8d887a"/>
 <g id="scan" stroke="#000" opacity=".1"></g>
 <rect width="390" height="693" fill="url(#vign)"/>
</g>
<g id="photoI" style="display:none"></g>
<g id="flash" style="display:none"><rect width="390" height="693" fill="#fff"/></g>
</svg>
<div id="hook"><div class="p"><div class="h">その夜。<br>写真は、まだ<b>そこにあった</b>。</div></div></div>
<div id="sub"></div>
<div id="end"><div class="h"><span style="color:#D9480F">りく</span>が、<br>戻ってきた。</div><div class="s">第4話 おわり｜つづく</div><div class="hd">マジ暇｜@majihima.app</div><div style="position:absolute;left:36px;top:552px;font-size:10px;color:#9a968f;line-height:1.6">VOICEVOX:玄野武宏 / VOICEVOX:白上虎太郎 / VOICEVOX:冥鳴ひまり</div></div>
<script>
'''
logic='''
const SCH=%SCH%;const D=SCH.dur;
const NM={yuki:['ゆうき','#5b7a4e'],riku:['りく','#4a6fa5'],kana:['かなで','#8b6aa0']};
const LINES=[['th1','yuki','…この写真は、<br>明日の午後には白紙になる','th'],['th2','yuki','…こんな時間に、誰だ','th'],['k0','kana','ゆうき、いる？<br>ちょっとだけ、話したくて','say'],['k1','kana','…あれ。机の上のそれ、何の写真？','say'],['th3','yuki','…見られたら、おれが消える','th'],['y1','yuki','…何でもない','say'],['k2','kana','…なんで、破いたの？','say'],['y2','yuki','…いらないから','say'],['k3','kana','ゆうき、最近へんだよ','say'],['th4','yuki','…これで、いい','th'],['r1','riku','…おれ、撮られた？','say'],['th5','yuki','…りくが、戻った…','th'],['y3','yuki','…りく？ …おまえ、なんで','say'],['r2','riku','…わかんねえ。<br>気づいたら、ここにいた','say'],['th6','yuki','…写真を、破ったから…？','th'],['th7','yuki','…読めなかった8行目が、<br>読めるようになってる','th']];
const speak=(who,t)=>{const l=LINES.find(x=>x[1]===who&&x[3]==='say'&&t>=SCH[x[0]]&&t<SCH[x[0]]+D[x[0]]);return l?(.4+.55*Math.abs(Math.sin(t*13))):0};
const blinkAt=(t,list)=>list.some(c=>Math.abs(t-c)<.09);
const GR=['RM','EN'];const only=(id)=>GR.forEach(g=>document.getElementById(g).style.display=g===id?'block':'none');
// スキャンライン
(function(){let h='';for(let y=0;y<693;y+=4)h+=`<line x1="0" y1="${y}" x2="390" y2="${y}"/>`;document.getElementById('scan').innerHTML=h})();
function sceneRM(t){only('RM');
 const k0=SCH.s3,tearK=clamp((t-SCH.tear0)/(SCH.tear1-SCH.tear0));
 const holding=t>=SCH.y1&&t<SCH.tear1+.7;
 const thrown=t>=SCH.tear1+.35;
 document.getElementById('deskPhoto').style.display=(t<SCH.y1-.2)?'block':'none';
 const sit=t<SCH.s1_end?'down':'n';
 const yk=figure({who:'yuki',x:225,y:640,s:1.12,arms:holding?'cam':'hang',hold:holding?tearK:undefined,t,cut:true,mood:'sad',eyes:(t>=SCH.s3&&t<SCH.s3+1.6)?'n':(t<SCH.s1_end?'down':'wide'),lx:(t>=SCH.s3)?3:0,ly:(t<SCH.s3)?4:0,brow:t>=SCH.th3?'up':'sad',mouth:speak('yuki',t),wet:false,tilt:(t<SCH.s3)?6:0,blink:blinkAt(t,[5.4,20.5])});
 let ks='';
 if(t>=SCH.s3){const kx=kf(t,[[SCH.s3,330],[SCH.s3+1.0,330]]);
  ks=figure({who:'kana',x:340,y:650,s:1.05,arms:'hang',t,cut:true,flip:true,mood:'sad',eyes:'n',lx:(t<SCH.k1)?-3:-3,ly:(t<SCH.k1)?0:3,brow:(t>=SCH.tear0)?'up':'sad',mouth:speak('kana',t),wet:false,tilt:0,blink:blinkAt(t,[SCH.s3+.8,SCH.k2+1])})}
 document.getElementById('charsRM').innerHTML=yk+ks;
 // 破いた写真を、ごみ箱へ
 const fp=document.getElementById('flyP');const sh=document.getElementById('shards');
 if(t>=SCH.tear1+.1&&t<SCH.tear1+.9){const u=clamp((t-SCH.tear1-.1)/.7);const mk=(sx,dx)=>`<g transform="translate(${204+sx*18+(48-(204+sx*18))*u+dx*u} ${420+(520-420)*u-70*Math.sin(Math.PI*u)}) rotate(${sx*(40+260*u)})"><polygon points="-9,-12 9,-12 9,12 -9,12 -6,4 -10,-2 -6,-8" fill="#f7f5f0" stroke="#8d887a" stroke-width="1"/><rect x="-6" y="-8" width="10" height="12" fill="#cfd8e1"/></g>`;fp.innerHTML=mk(-1,0)+mk(1,6)}else fp.innerHTML='';
 sh.innerHTML=(t>=SCH.tear1+.9)?'<polygon points="-10,-34 -2,-42 2,-34" fill="#f7f5f0" stroke="#8d887a" stroke-width="1"/><polygon points="2,-34 8,-40 12,-33" fill="#f1eee6" stroke="#8d887a" stroke-width="1"/>':'';
 return {x:kf(t,[[0,195],[SCH.s1_end,200],[SCH.s3,230],[SCH.tear0,220],[SCH.tear1,210],[SCH.s3_end,190]]),y:410,z:kf(t,[[0,1.0],[SCH.s1_end,1.1],[SCH.tear0-.5,1.1],[SCH.tear0,1.5],[SCH.tear1+.6,1.5],[SCH.tear1+1.3,1.12],[SCH.s3_end,1.05]])}}
function sceneEN(t,stage){only('EN');
 const dawn=stage==='dawn';
 const o=stage==='night'?kf(t,[[SCH.open,0],[SCH.open+.5,1]]):kf(t,[[SCH.open2,0],[SCH.open2+.5,1]]);
 document.getElementById('doorPanel').setAttribute('width',(118*(1-o)+10*o).toFixed(1));
 document.getElementById('outside').setAttribute('fill',dawn?'#e3dccb':'#2b3a55');
 document.getElementById('nightTint').setAttribute('opacity',dawn?0.02:.38);
 const ywx=dawn?kf(t,[[SCH.s4,120],[SCH.bell,140],[SCH.open2,175],[SCH.r1-.1,175],[SCH.r1+.5,138]]):kf(t,[[SCH.s2,150],[SCH.open,170],[SCH.open+.6,225]]);
 const yk=figure({who:'yuki',x:ywx,y:552,s:1.0,arms:'hang',walk:(stage==='night'&&t<SCH.open+.6)?(t-SCH.s2)*8:undefined,t,mood:'neutral',eyes:dawn&&t>=SCH.r1?'wide':'n',lx:3,brow:dawn&&t>=SCH.r1?'up':'neutral',mouth:(dawn&&t>=SCH.r1-.1&&t<SCH.r1+1.6)?.9:speak('yuki',t),tilt:(dawn&&t>=SCH.r1&&t<SCH.r1+.6)?-5:0,wet:false,blink:blinkAt(t,[SCH.s2+3,SCH.s4+2])});
 let out='';
 if(o>0.4){
  if(!dawn)out=figure({who:'kana',x:332,y:552,s:1.0,arms:'hang',t,flip:true,mood:'sad',eyes:'n',lx:-3,brow:'sad',mouth:speak('kana',t),wet:false,blink:blinkAt(t,[SCH.k0+2])});
  else out=figure({who:'riku',x:352,y:552,s:1.0,arms:'pocket',t,flip:true,mood:'sad',eyes:'down',lx:0,brow:'sad',mouth:speak('riku',t),wet:false,blink:blinkAt(t,[SCH.r1+1.8])});
 }
 document.getElementById('charsOut').innerHTML=out;document.getElementById('charsEN').innerHTML=yk;
 const sT=dawn?SCH.s4:SCH.s2,eT=dawn?SCH.s4_end:SCH.s2_end;
 if(dawn)return {x:kf(t,[[sT,220],[SCH.r1-.3,235],[SCH.r1+.6,250],[SCH.th5-.1,250],[SCH.th5+.4,160],[SCH.y3-.4,160],[SCH.y3,255],[eT,255]]),y:370,z:kf(t,[[sT,1.0],[SCH.r1-.3,1.15],[SCH.r1+.6,1.1],[SCH.th5-.1,1.1],[SCH.th5+.4,1.55],[SCH.y3-.4,1.55],[SCH.y3,1.1],[eT,1.1]])};return {x:kf(t,[[sT,220],[eT,260]]),y:370,z:kf(t,[[sT,1.0],[eT,1.15]])}}
function sceneRC(t){const g=document.getElementById('RC');const a=t>=SCH.rc0&&t<SCH.rc1;g.style.display=a?'block':'none';
 if(!a)return;const u=t-SCH.rc0,d=SCH.rc1-SCH.rc0;g.setAttribute('opacity',Math.min(clamp(u/.3),clamp((d-u)/.3)).toFixed(3));
 document.getElementById('rc7bg').setAttribute('opacity',(.75+.25*Math.sin(u*10)).toFixed(2));
 g.setAttribute('transform',`translate(${(Math.sin(t*60)*1.2).toFixed(2)} 0)`)}
window.render=(t)=>{
 document.getElementById('RC').style.display='none';
 let c;
 if(t<SCH.s1_end)c=sceneRM(t);else if(t<SCH.s2_end)c=sceneEN(t,'night');else if(t<SCH.s3_end)c=sceneRM(t);else if(t<SCH.end)c=sceneEN(t,'dawn');else c={x:195,y:346,z:1};
 const cam=document.getElementById('cam');c.x+=Math.sin(t*.9)*1.4;c.y+=Math.cos(t*.7)*1.1;
 cam.setAttribute('transform',`translate(${(195-c.x*c.z).toFixed(2)} ${(346-c.y*c.z).toFixed(2)}) scale(${c.z.toFixed(4)})`);
 sceneRC(t);
 { const g=document.getElementById('photoI');const p0=SCH.k1+.15,p1=SCH.k1+1.7;
   if(t>=p0&&t<p1){const k=out3(clamp((t-p0)/.35)),f=clamp((p1-t)/.25);g.style.display='block';g.setAttribute('opacity',(Math.min(1,k)*f).toFixed(3));
    g.innerHTML=`<rect width="390" height="693" fill="#000" opacity=".4"/><g transform="translate(195 340) rotate(${(-3+Math.sin(t*3)*.4).toFixed(2)}) scale(${(1.6+.4*k).toFixed(2)})"><rect x="-62" y="-80" width="124" height="152" fill="#f7f5f0" stroke="#c9c4b8" stroke-width="1"/><rect x="-54" y="-72" width="108" height="108" fill="#cfd8e1"/><rect x="-54" y="-72" width="108" height="50" fill="#dfe6ec"/><rect x="-54" y="-8" width="108" height="44" fill="#9aa3ad"/><rect x="-30" y="-20" width="70" height="4" fill="#4b525b"/><rect x="-30" y="-8" width="70" height="4" fill="#4b525b"/><rect x="-30" y="4" width="70" height="4" fill="#454c55"/><rect x="-26" y="8" width="3" height="22" fill="#3b424a"/><rect x="34" y="8" width="3" height="22" fill="#3b424a"/></g>`}else g.style.display='none'}
 const sub=document.getElementById('sub');const l=LINES.find(x=>t>=SCH[x[0]]&&t<SCH[x[0]]+D[x[0]]+.15);
 if(l&&t<SCH.end){const[n,col]=NM[l[1]];const th=l[3]==='th';sub.style.display='block';sub.innerHTML=`<div class="box"><div class="by"><i style="background:${col}"></i>${n}${th?'の心の声':''}</div><div class="tx ${th?'th':''}">${l[2]}</div></div>`;sub.style.opacity=clamp((t-SCH[l[0]])/.15);sub.style.zIndex=20}else sub.style.display='none';
 const hk=document.getElementById('hook');hk.style.display=t<2.9?'block':'none';hk.style.opacity=t<2.4?clamp(t/.4):clamp((2.9-t)/.5);
 const en=document.getElementById('end');en.style.display=t>=SCH.end?'block':'none';en.style.opacity=out3(clamp((t-SCH.end)/.4));
 return null};
window.EVENTS={duration:SCH.total};
window.render(0);
</script></body></html>'''
html=head+svg+js+logic.replace('%SCH%',json.dumps(S,ensure_ascii=False))
a=html.index('<g id="RC"');b=html.index('<g id="photoI"')
rc=html[a:b]
G2='<text x="92" y="370" font-size="11" fill="#7b8794" font-family="Noto Sans JP, sans-serif">8　▒▒▒▒ ▒▒▒▒▒▒▒▒</text>'
rc2=rc.replace('id="RC"','id="RC2"').replace('id="rc7bg"','id="rc7bg_x"').replace('id="scan"','id="scan2"')
assert G2 in rc2
rc2=rc2.replace(G2,'<rect id="rc8bg" x="86" y="355" width="222" height="20" rx="3" fill="#D9480F"/><text x="92" y="369" font-size="11" fill="#fff" font-weight="700" font-family="Noto Sans JP, sans-serif">8　24時間以内に写真を破ると、戻る。</text>')
rc2=re.sub(r'<rect id="rc7bg_x"[^>]*/><text x="92" y="390" font-size="11" fill="#fff" font-weight="700"','<text x="92" y="390" font-size="11" fill="#e4ebf2" font-weight="500"',rc2)
html=html[:b]+rc2+html[b:]
JSX=r"""(function(){let h='';for(let y=0;y<693;y+=4)h+=`<line x1="0" y1="${y}" x2="390" y2="${y}"/>`;document.getElementById('scan2').innerHTML=h})();
function sceneRC2(t){const g=document.getElementById('RC2');const a=t>=SCH.rc2_0&&t<SCH.rc2_1;g.style.display=a?'block':'none';
 if(!a)return;const u=t-SCH.rc2_0,d=SCH.rc2_1-SCH.rc2_0;g.setAttribute('opacity',Math.min(clamp(u/.4),clamp((d-u)/.4)).toFixed(3));
 document.getElementById('rc8bg').setAttribute('opacity',(.6+.4*Math.abs(Math.sin(u*4))).toFixed(2));
 g.setAttribute('transform',`translate(${(Math.sin(t*60)*(u<.6?1.6:.2)).toFixed(2)} 0)`)}
window.render=(t)=>{"""
html=html.replace("window.render=(t)=>{",JSX,1)
html=html.replace("sceneRC(t);","sceneRC(t);sceneRC2(t);",1)
G2C='<text x="92" y="370" font-size="11" fill="#7b8794" font-family="Noto Sans JP, sans-serif">8　▒▒▒▒ ▒▒▒▒▒▒▒▒</text>'
open('ep4.html','w').write(html)
print(len(html))
