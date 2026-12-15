import json,re
S=json.load(open('../vv/ep7b/sched.json'))
e=open('ep8.html').read(); e6=open('ep6.html').read(); e9=open('ep9.html').read()
head=e[:e.index('<svg id="v"')]
defs=e[e.index('<defs>'):e.index('</defs>')]
js=e[e.index('const NS='):e.index('\nconst SCH=')]
ST=e6[e6.index('<g id="ST">'):e6.index('\n</g>\n<g id="RC"')]
RM=e9[e9.index('<g id="RM">'):e9.index('\n</g>\n<g id="photoI"')]
RM=RM.replace('<g transform="translate(150 454)">','<g id="deskCam" transform="translate(150 454)">',1)
svg='''<svg id="v" width="390" height="693" viewBox="0 0 390 693" xmlns="http://www.w3.org/2000/svg">
'''+defs+'''</defs>
<g style="display:none"><g id="rainW"></g><g id="rainP"></g><g id="winrain"></g><g id="curtain"></g></g>
<g id="cam">
 '''+ST+'''
 '''+RM+'''
</g>
<g id="memo" style="display:none"></g>
<g id="book" style="display:none"></g>
<g id="flash" style="display:none"><rect width="390" height="693" fill="#fff"/></g>
</svg>
<div id="hook"><div class="p"><div class="h">撮られても、<br>かなでは<b>忘れる</b>。</div></div></div>
<div id="sub"></div>
<div id="end"><div class="h"><span style="color:#D9480F">かなで</span>は、<br>りくを忘れた。</div><div class="s">第7話 おわり｜つづく</div><div class="hd">マジ暇｜@majihima.app</div><div style="position:absolute;left:36px;top:552px;font-size:10px;color:#9a968f;line-height:1.6">VOICEVOX:玄野武宏 / VOICEVOX:白上虎太郎 / VOICEVOX:冥鳴ひまり</div></div>
<script>
'''
logic='''
const SCH=%SCH%;const D=SCH.dur;
const NM={yuki:['ゆうき','#5b7a4e'],riku:['りく','#4a6fa5'],kana:['かなで','#8b6aa0']};
const LINES=[['k1','kana','ゆうきは、きっとまた使う。<br>そのときは、りくを撮らせる','say'],['r1','riku','…おれが忘れられても、いいのか','say'],['k2','kana','忘れても、この字は信じる。<br>…自分の字だから','say'],['r2','riku','…わかった。やろう','say'],['th1','yuki','…かなでとりくが、2人でうちに来た','th'],['th2','yuki','…何か、企んでる','th'],['th3','yuki','…でも、りくを消せば、<br>かなではりくを忘れる','th'],['th4','yuki','…そうなれば、企みごと消える','th'],['thH1','yuki','…かなでは、おれの癖を知ってる。<br>大事な紙は、いつも料理本に挟む','th'],['thH2','yuki','…写真も、そこだと読まれてる。<br>だから、別の場所に隠そう','th'],['y1','yuki','…ごめん、りく','say'],['k3','kana','…あれ？ いま、<br>誰と話してたんだっけ','say'],['th5','yuki','…ほんとに、忘れてる','th'],['th5b','yuki','…でも、おれも何か、<br>大事なことを忘れた気がする','th'],['th6','yuki','…まだ何か、持ってるかもしれない','th'],['y2','yuki','玄関に荷物、届いてるかも。<br>受け取ってきて','say'],['k4','kana','…うん、いいよ','say'],['th7','yuki','…いまのうちに、写真を隠そう','th']];
const speak=(who,t)=>{const l=LINES.find(x=>x[1]===who&&x[3]==='say'&&t>=SCH[x[0]]&&t<SCH[x[0]]+D[x[0]]);return l?(.4+.55*Math.abs(Math.sin(t*13))):0};
const blinkAt=(t,list)=>list.some(c=>Math.abs(t-c)<.09);
const GR=['ST','RM'];const only=(id)=>GR.forEach(g=>document.getElementById(g).style.display=g===id?'block':'none');
function sceneST(t){only('ST');
 const kn=figure({who:'kana',x:120,y:640,s:1.12,arms:'hang',t,cut:true,mood:'sad',eyes:'n',lx:(t<SCH.k2)?3:0,ly:(t>=SCH.m0&&t<SCH.m1)?4:0,brow:'sad',mouth:speak('kana',t),wet:false,blink:blinkAt(t,[6,15])});
 const rk=figure({who:'riku',x:275,y:640,s:1.12,arms:'pocket',t,cut:true,flip:true,mood:'sad',eyes:'n',lx:-3,brow:'sad',mouth:speak('riku',t),wet:false,blink:blinkAt(t,[10,19])});
 document.getElementById('charsST').innerHTML=kn+rk;
 return {x:kf(t,[[0,195],[SCH.k2,150],[SCH.m1,150],[SCH.r2,230],[SCH.sA_end,230]]),y:410,z:kf(t,[[0,1.0],[SCH.k2,1.2],[SCH.m1,1.2],[SCH.r2,1.25],[SCH.sA_end,1.25]])}}
function sceneRM(t){only('RM');
 const gone=t>=SCH.vanish;
 const aiming=t>=SCH.aim&&t<SCH.shutter+1.2;
 const kx=t<SCH.leave?72:72-(t-SCH.leave)*190;
 const kn=(kx>-110)?figure({who:'kana',x:kx,y:640,s:1.12,arms:'hang',t,cut:true,mood:'sad',eyes:'n',lx:3,brow:(t>=SCH.k3&&t<SCH.th5)?'up':'neutral',mouth:speak('kana',t)+speak('kana',t)*0,wet:false,blink:blinkAt(t,[24,40])}):'';
 const yk=figure({who:'yuki',x:197,y:640,s:1.12,arms:aiming?'cam':'hang',hold:(t>=SCH.shutter+.6&&t<SCH.k4)?0:undefined,t,cut:true,mood:'sad',eyes:'n',lx:(t<SCH.aim)?-3:2,ly:0,brow:(t>=SCH.th2&&t<SCH.y1)?'furrow':'sad',mouth:speak('yuki',t),wet:false,blink:blinkAt(t,[23,29,49])});
 const rk=gone?'':figure({who:'riku',x:322,y:640,s:1.12,arms:'pocket',t,cut:true,flip:true,mood:'sad',eyes:'n',lx:-3,brow:'sad',mouth:0,wet:false,blink:blinkAt(t,[26,31])});
 document.getElementById('charsRM').innerHTML=kn+yk+rk;
 const dc=document.getElementById('deskCam');if(dc)dc.style.display=(t>=SCH.aim-.3&&t<SCH.k4)?'none':'block';
 return {x:kf(t,[[SCH.sB,195],[SCH.th3,195],[SCH.aim,250],[SCH.shutter,260],[SCH.k3,150],[SCH.th5,200],[SCH.leave,200],[SCH.end,200]]),y:420,z:kf(t,[[SCH.sB,1.0],[SCH.aim-.4,1.1],[SCH.aim,1.4],[SCH.shutter+.8,1.4],[SCH.k3,1.25],[SCH.th5,1.35],[SCH.end,1.3]])}}
window.render=(t)=>{
 const c=(t<SCH.sA_end)?sceneST(t):sceneRM(t);
 const cam=document.getElementById('cam');const shk=(t>=SCH.shutter&&t<SCH.shutter+.5)?Math.sin(t*90)*2:0;c.x+=Math.sin(t*.9)*1.4+shk;c.y+=Math.cos(t*.7)*1.1;
 cam.setAttribute('transform',`translate(${(195-c.x*c.z).toFixed(2)} ${(346-c.y*c.z).toFixed(2)}) scale(${c.z.toFixed(4)})`);
 { const f=document.getElementById('flash');const u=t-SCH.shutter;if(u>=0&&u<.3){f.style.display='block';f.setAttribute('opacity',(1-u/.3).toFixed(2))}else f.style.display='none'}
 { const g=document.getElementById('memo');const a=t>=SCH.m0&&t<SCH.m1;
   if(a){const u=t-SCH.m0,d=SCH.m1-SCH.m0;const op=Math.min(clamp(u/.3),clamp((d-u)/.4));g.style.display='block';g.setAttribute('opacity',op.toFixed(3));
    const T=['これは、わたしの字。','りくが、消える。','ゆうきの料理本に、','大事なものがある。','それを、破って。'];
    let L='';T.forEach((tx,i)=>{const p=clamp((u-.3-i*.95)/.85);const w=190*p;L+=`<clipPath id="mc${i}"><rect x="-92" y="${-82+i*28}" width="${w.toFixed(1)}" height="30"/></clipPath><text x="-88" y="${-62+i*28}" font-size="15" font-weight="500" fill="#2f3a52" clip-path="url(#mc${i})" font-family="Noto Sans JP, sans-serif">${tx}</text>`});
    g.innerHTML=`<rect width="390" height="693" fill="#000" opacity=".55"/><g transform="translate(195 330) rotate(-2) scale(1.5)"><rect x="-100" y="-100" width="200" height="236" rx="6" fill="#f6f1e3" stroke="#bdb5a8" stroke-width="1.5"/><g stroke="#cfd8e1" stroke-width="1">${[-58,-30,-2,26,54].map(y=>`<line x1="-90" y1="${y}" x2="90" y2="${y}"/>`).join('')}</g>${L}<text x="30" y="96" font-size="11" fill="#6b6a7a" font-family="Noto Sans JP, sans-serif" opacity="${clamp((u-4.8)/.5).toFixed(2)}">かなで</text><circle cx="-70" cy="96" r="11" fill="#f4b9c4" opacity=".85"/></g>`}else g.style.display='none'}

 { const g=document.getElementById('book');const a=t>=SCH.thH1&&t<SCH.thH1+D.thH1+.4;
   if(a){const u=t-SCH.thH1,d=D.thH1+.4;const op=Math.min(clamp(u/.3),clamp((d-u)/.3));g.style.display='block';g.setAttribute('opacity',op.toFixed(3));
    const sl=[[-70,'#f6f1e3',-14],[-30,'#cfe1f4',8],[14,'#f4c8d0',-6],[56,'#f6f1e3',12]].map((s,i)=>{const k=clamp((u-.3-i*.35)/.3);return `<g transform="translate(${s[0]} ${(-96+(1-k)*20).toFixed(1)}) rotate(${s[2]})" opacity="${k.toFixed(2)}"><rect x="-16" y="-34" width="32" height="40" fill="${s[1]}" stroke="#8d887a" stroke-width="1.2"/><rect x="-10" y="-26" width="20" height="3" fill="#9aa3ad"/><rect x="-10" y="-19" width="20" height="3" fill="#9aa3ad"/></g>`}).join('');
    g.innerHTML=`<rect width="390" height="693" fill="#000" opacity=".5"/><g transform="translate(195 380) scale(1.5)">${sl}<rect x="-96" y="-96" width="192" height="150" rx="6" fill="#8a4b2b" stroke="#4a2814" stroke-width="2.5"/><rect x="-90" y="-90" width="180" height="138" rx="3" fill="#a55d37"/><rect x="-60" y="-60" width="120" height="44" fill="#f3e6c8" stroke="#6b3d22" stroke-width="1.5"/><text x="0" y="-31" text-anchor="middle" font-size="18" font-weight="700" fill="#5a2f18" font-family="Noto Sans JP, sans-serif">家庭の料理</text><rect x="-96" y="-96" width="12" height="150" fill="#6b3a1f"/></g>`}else g.style.display='none'}
 const sub=document.getElementById('sub');const l=LINES.find(x=>t>=SCH[x[0]]&&t<SCH[x[0]]+D[x[0]]+.15);
 if(l&&t<SCH.end){const[n,col]=NM[l[1]];const th=l[3]==='th';sub.style.display='block';sub.innerHTML=`<div class="box"><div class="by"><i style="background:${col}"></i>${n}${th?'の心の声':''}</div><div class="tx ${th?'th':''}">${l[2]}</div></div>`;sub.style.opacity=clamp((t-SCH[l[0]])/.15);sub.style.zIndex=20}else sub.style.display='none';
 const hk=document.getElementById('hook');hk.style.display=t<2.9?'block':'none';hk.style.opacity=t<2.4?clamp(t/.4):clamp((2.9-t)/.5);
 const en=document.getElementById('end');en.style.display=t>=SCH.end?'block':'none';en.style.opacity=out3(clamp((t-SCH.end)/.4));
 return null};
window.EVENTS={duration:SCH.total};
window.render(0);
</script></body></html>'''
html=head+svg+js+logic.replace('%SCH%',json.dumps(S,ensure_ascii=False))
open('ep7.html','w').write(html)
open('ep7_nc.html','w').write(re.sub(r'<div style="position:absolute;left:36px;top:552px;[^>]*>VOICEVOX[^<]*</div>','',html))
print(len(html))
