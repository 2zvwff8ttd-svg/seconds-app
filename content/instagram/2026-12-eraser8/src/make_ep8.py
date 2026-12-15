import json,re
S=json.load(open('../vv/ep8b/sched.json'))
e7=open('ep7.html').read(); e9=open('ep9.html').read(); e5=open('ep5.html').read()
head=e7[:e7.index('<svg id="v"')]
defs=e7[e7.index('<defs>'):e7.index('</defs>')]
js=e7[e7.index('const NS='):e7.index('\nconst SCH=')]
RM=e9[e9.index('<g id="RM">'):e9.index('\n</g>\n<g id="photoI"')]
RM=RM.replace('<g transform="translate(150 454)">','<g id="deskCam" transform="translate(150 454)">',1)
CB='<g id="cbook" transform="translate(262 466)"><rect x="-34" y="-14" width="68" height="14" fill="#8a4b2b" stroke="#4a2814" stroke-width="1.4"/><rect x="-32" y="-12" width="64" height="3" fill="#f3e6c8"/><rect x="-26" y="-11" width="40" height="8" fill="#f3e6c8" opacity="0"/><rect x="-34" y="-14" width="6" height="14" fill="#6b3a1f"/></g>'
RM=RM.replace('<g id="charsRM"></g>','<g id="charsRM"></g>\n  '+CB,1) if False else RM
RM=RM.replace('<g id="flyP"></g>','<g id="flyP"></g>'+CB,1)
EN=e5[e5.index('<g id="EN">'):e5.index('<g id="ST">')].strip()
svg='''<svg id="v" width="390" height="693" viewBox="0 0 390 693" xmlns="http://www.w3.org/2000/svg">
'''+defs+'''</defs>
<g style="display:none"><g id="rainW"></g><g id="rainP"></g><g id="winrain"></g><g id="curtain"></g></g>
<g id="cam">
 '''+RM+'''
 '''+EN+'''
</g>
<g id="page" style="display:none"></g>
<g id="memo" style="display:none"></g>
<g id="flash" style="display:none"><rect width="390" height="693" fill="#fff"/></g>
</svg>
<div id="hook"><div class="p"><div class="h">写真を隠す。<br>ゆうきは、何かを<b>忘れていた</b>。</div></div></div>
<div id="sub"></div>
<div id="end"><div class="h"><span style="color:#D9480F">かなで</span>のメモが、<br>りくを連れ戻した。</div><div class="s" style="top:440px">第8話 おわり｜つづく</div><div class="hd">マジ暇｜@majihima.app</div><div style="position:absolute;left:36px;top:552px;font-size:10px;color:#9a968f;line-height:1.6">VOICEVOX:玄野武宏 / VOICEVOX:白上虎太郎 / VOICEVOX:冥鳴ひまり</div></div>
<script>
'''
logic='''
const SCH=%SCH%;const D=SCH.dur;
const NM={yuki:['ゆうき','#5b7a4e'],riku:['りく','#4a6fa5'],kana:['かなで','#8b6aa0']};
const LINES=[['th2','yuki','…あれ？ なんで料理本は<br>だめだと思ってたんだっけ','th'],['th3','yuki','…思い出せない。<br>いつもの場所が、いちばん安全だ','th'],['th4','yuki','…この88ページのメモ、<br>誰が書いたんだろう','th'],['th5','yuki','…まあいい。ここに挟もう','th'],['k1','kana','…本当に、荷物があった','say'],['k2','kana','…このメモ。わたしの字だ','say'],['k3','kana','りくって、誰？ …でも、信じる','th'],['k4','kana','ゆうきの料理本…！','say'],['y1','yuki','…おかえり。荷物、あった？','say'],['k5','kana','ゆうき、ごめん','say'],['th6','yuki','…まずい。料理本を','th'],['r1','riku','…ここは？','say'],['k6','kana','…りく！ 思い出した','say'],['th7','yuki','…なんで、見つかったんだ','th']];
const speak=(who,t)=>{const l=LINES.find(x=>x[1]===who&&x[3]==='say'&&t>=SCH[x[0]]&&t<SCH[x[0]]+D[x[0]]);return l?(.4+.55*Math.abs(Math.sin(t*13))):0};
const blinkAt=(t,list)=>list.some(c=>Math.abs(t-c)<.09);
const GR=['RM','EN'];const only=(id)=>GR.forEach(g=>document.getElementById(g).style.display=g===id?'block':'none');
const boxSvg=(x,y,s)=>`<g transform="translate(${x} ${y}) scale(${s})"><rect x="-32" y="-44" width="64" height="44" fill="#c9a06e" stroke="#6e4f30" stroke-width="2"/><rect x="-4" y="-44" width="8" height="44" fill="#e3c694" opacity=".8"/><rect x="-24" y="-30" width="18" height="10" fill="#f6f1e3" opacity=".9"/></g>`;
function sceneRM(t,stage){only('RM');
 const A=stage==='A';
 const aiming=false;
 const yx=A?197:100;
 const yk=figure({who:'yuki',x:yx,y:640,s:1.12,arms:'hang',t,cut:true,mood:'sad',eyes:A?(t>=SCH.th2&&t<SCH.th3?'n':'down'):(t>=SCH.th6?'wide':'n'),lx:3,ly:A?3:0,brow:(!A&&t>=SCH.th6)?'up':'sad',mouth:speak('yuki',t),wet:false,tilt:0,blink:blinkAt(t,[9,15,SCH.y1+1.2])});
 let kn='';
 if(!A){const kx=kf(t,[[SCH.sC,-90],[SCH.sC+.9,40],[SCH.k5,40],[SCH.k5+1.2,222]]);const tearK=clamp((t-SCH.tear0)/(SCH.tear1-SCH.tear0));const hold=t>=SCH.tear0-.2&&t<SCH.flash+.1;
  kn=figure({who:'kana',x:kx,y:640,s:1.12,arms:hold?'cam':'hang',hold:hold?tearK:undefined,t,cut:true,mood:'sad',eyes:'n',lx:3,ly:hold?4:0,brow:(t>=SCH.tear0)?'furrow':'sad',mouth:speak('kana',t),wet:false,blink:blinkAt(t,[SCH.k6+1])})}
 const rk=(!A&&t>=SCH.flash)?figure({who:'riku',x:350,y:640,s:1.12,arms:'pocket',t,cut:true,flip:true,mood:'sad',eyes:'n',lx:-3,brow:'up',op:clamp((t-SCH.flash)/.4),mouth:speak('riku',t),wet:false,blink:false}):'';
 document.getElementById('charsRM').innerHTML=yk+kn+rk;
 const dc=document.getElementById('deskCam');if(dc)dc.style.display='block';
 if(A)return {x:kf(t,[[0,195],[SCH.th3,200],[SCH.open,235],[SCH.hide+1,235]]),y:kf(t,[[0,420],[SCH.open,440]]),z:kf(t,[[0,1.05],[SCH.th3,1.1],[SCH.open,1.5],[SCH.hide+1,1.5]])};
 return {x:kf(t,[[SCH.sC,170],[SCH.k5,180],[SCH.tear0,225],[SCH.r1,235],[SCH.end,235]]),y:430,z:kf(t,[[SCH.sC,1.0],[SCH.k5,1.05],[SCH.tear0,1.4],[SCH.tear1+.7,1.4],[SCH.r1,1.05],[SCH.end,1.1]])}}
function sceneEN(t){only('EN');
 const o=kf(t,[[SCH.sB+.4,0],[SCH.sB+.9,1]]);document.getElementById('doorPanel').setAttribute('width',(118*(1-o)+10*o).toFixed(1));
 document.getElementById('outside').setAttribute('fill','#e3dccb');document.getElementById('nightTint').setAttribute('opacity',0.02);
 const lift=clamp((t-(SCH.k1+1.2))/.8);
 const kx=t<SCH.k4?kf(t,[[SCH.sB,150],[SCH.sB+1.4,215],[SCH.k4,215]]):215-(t-SCH.k4)*260;
 const walking=t>=SCH.k4;
 const kn=figure({who:'kana',x:kx,y:552,s:1.0,arms:'hang',walk:walking?(t-SCH.k4)*14:undefined,t,flip:t<SCH.k4?false:true,mood:'sad',eyes:'n',lx:2,brow:(t>=SCH.k2&&t<SCH.k4)?'up':'neutral',mouth:speak('kana',t),wet:false,blink:blinkAt(t,[SCH.k3+1.5])});
 let box='';
 if(o>.3&&lift<1)box=boxSvg(kf(t,[[SCH.k1+1.2,335],[SCH.k1+2.0,kx+34]]),kf(t,[[SCH.k1+1.2,552],[SCH.k1+2.0,500]]),1.0);
 else if(lift>=1)box=boxSvg(kx+(t<SCH.k4?34:-34),500,1.0);
 document.getElementById('charsOut').innerHTML=(o>.3&&lift<=0)?boxSvg(335,552,1.0):'';
 document.getElementById('charsEN').innerHTML=kn+((lift>0)?box:'');
 return {x:kf(t,[[SCH.sB,230],[SCH.k1+1.2,255],[SCH.k2,215],[SCH.k4,215],[SCH.sB_end,200]]),y:380,z:kf(t,[[SCH.sB,1.05],[SCH.k1+1.2,1.15],[SCH.k2,1.35],[SCH.k4,1.2],[SCH.sB_end,1.1]])}}
window.render=(t)=>{
 let c;
 if(t<SCH.sA_end)c=sceneRM(t,'A');else if(t<SCH.sB_end)c=sceneEN(t);else c=sceneRM(t,'C');
 const cam=document.getElementById('cam');const shk=(t>=SCH.flash&&t<SCH.flash+.5)?Math.sin(t*90)*2:0;c.x+=Math.sin(t*.9)*1.4+shk;c.y+=Math.cos(t*.7)*1.1;
 cam.setAttribute('transform',`translate(${(195-c.x*c.z).toFixed(2)} ${(346-c.y*c.z).toFixed(2)}) scale(${c.z.toFixed(4)})`);
 { const f=document.getElementById('flash');const u=t-SCH.flash;if(u>=0&&u<.35){f.style.display='block';f.setAttribute('opacity',(1-u/.35).toFixed(2))}else f.style.display='none'}
 // 料理本の88ページ
 { const g=document.getElementById('page');const a=t>=SCH.pg0&&t<SCH.pg1;
   if(a){const u=t-SCH.pg0,d=SCH.pg1-SCH.pg0;const op=Math.min(clamp(u/.3),clamp((d-u)/.35));g.style.display='block';g.setAttribute('opacity',op.toFixed(3));
    const ph=clamp((t-SCH.hide)/.7);
    g.innerHTML=`<rect width="390" height="693" fill="#000" opacity=".5"/><g transform="translate(195 340) scale(1.5)"><rect x="-130" y="-120" width="260" height="240" rx="6" fill="#8a4b2b" stroke="#4a2814" stroke-width="2"/><rect x="-122" y="-112" width="244" height="224" fill="#f3e6c8"/><rect x="-1.5" y="-112" width="3" height="224" fill="#b8a27a"/><g fill="#c9bb98"><rect x="-108" y="-96" width="86" height="6"/><rect x="-108" y="-82" width="70" height="4"/><rect x="-108" y="-72" width="80" height="4"/><rect x="-108" y="-62" width="62" height="4"/><rect x="-108" y="-40" width="86" height="40" opacity=".5"/></g><text x="106" y="104" font-size="10" fill="#8d7a56" font-family="Noto Sans JP, sans-serif">88</text><text x="12" y="-86" font-size="10" fill="#2f4a8a" font-family="Noto Sans JP, sans-serif" transform="rotate(-2 12 -86)">ゆうきは、</text><text x="12" y="-72" font-size="10" fill="#2f4a8a" font-family="Noto Sans JP, sans-serif" transform="rotate(-2 12 -72)">にんじんが苦手。</text><text x="12" y="-58" font-size="10" fill="#2f4a8a" font-family="Noto Sans JP, sans-serif" transform="rotate(-2 12 -58)">細かく刻むと食べる。</text><g transform="translate(${(70+60*(1-ph)).toFixed(1)} ${(30-14*(1-ph)).toFixed(1)}) rotate(${(8-8*ph).toFixed(1)})" opacity="${clamp((t-SCH.hide)/.2+.001).toFixed(2)}"><rect x="-22" y="-26" width="44" height="52" fill="#f7f5f0" stroke="#c9c4b8" stroke-width="1"/><rect x="-18" y="-22" width="36" height="34" fill="#cfd8e1"/></g></g>`}else g.style.display='none'}
 // かなでのメモ
 { const g=document.getElementById('memo');const a=t>=SCH.mm0&&t<SCH.mm1;
   if(a){const u=t-SCH.mm0,d=SCH.mm1-SCH.mm0;const op=Math.min(clamp(u/.3),clamp((d-u)/.35));g.style.display='block';g.setAttribute('opacity',op.toFixed(3));
    const T=['これは、わたしの字。','りくが、消える。','ゆうきの料理本に、','大事なものがある。','それを、破って。'];
    let L='';T.forEach((tx,i)=>{L+=`<text x="-88" y="${-62+i*28}" font-size="15" font-weight="500" fill="#2f3a52" font-family="Noto Sans JP, sans-serif">${tx}</text>`});
    g.innerHTML=`<rect width="390" height="693" fill="#000" opacity=".55"/><g transform="translate(195 330) rotate(-2) scale(1.5)"><rect x="-100" y="-100" width="200" height="236" rx="6" fill="#f6f1e3" stroke="#bdb5a8" stroke-width="1.5"/><g stroke="#cfd8e1" stroke-width="1">${[-58,-30,-2,26,54].map(y=>`<line x1="-90" y1="${y}" x2="90" y2="${y}"/>`).join('')}</g>${L}<text x="30" y="96" font-size="11" fill="#6b6a7a" font-family="Noto Sans JP, sans-serif">かなで</text><circle cx="-70" cy="96" r="11" fill="#f4b9c4" opacity=".85"/></g>`}else g.style.display='none'}
 const sub=document.getElementById('sub');const l=LINES.find(x=>t>=SCH[x[0]]&&t<SCH[x[0]]+D[x[0]]+.15);
 if(l&&t<SCH.end){const[n,col]=NM[l[1]];const th=l[3]==='th';sub.style.display='block';sub.innerHTML=`<div class="box"><div class="by"><i style="background:${col}"></i>${n}${th?'の心の声':''}</div><div class="tx ${th?'th':''}">${l[2]}</div></div>`;sub.style.opacity=clamp((t-SCH[l[0]])/.15);sub.style.zIndex=20}else sub.style.display='none';
 const hk=document.getElementById('hook');hk.style.display=t<3.2?'block':'none';hk.style.opacity=t<2.7?clamp(t/.4):clamp((3.2-t)/.5);
 const en=document.getElementById('end');en.style.display=t>=SCH.end?'block':'none';en.style.opacity=out3(clamp((t-SCH.end)/.4));
 return null};
window.EVENTS={duration:SCH.total};
window.render(0);
</script></body></html>'''
html=head+svg+js+logic.replace('%SCH%',json.dumps(S,ensure_ascii=False))
open('ep8.html','w').write(html)
open('ep8_nc.html','w').write(re.sub(r'<div style="position:absolute;left:36px;top:552px;[^>]*>VOICEVOX[^<]*</div>','',html))
print(len(html))
