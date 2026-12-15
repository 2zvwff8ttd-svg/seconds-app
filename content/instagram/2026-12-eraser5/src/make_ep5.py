import json,re
S=json.load(open('../vv/ep5v/sched.json'))
e=open('ep4.html').read()
head=e[:e.index('<svg id="v"')]
defs=e[e.index('<defs>'):e.index('</defs>')]
js=e[e.index('const NS='):e.index('\nconst SCH=')]
EN=e[e.index('<g id="EN">'):e.index('\n</g>\n<g id="RC"')]
ST='''<g id="ST">
  <rect x="-80" y="-80" width="550" height="860" fill="#cfd6de"/>
  <rect x="-80" y="-80" width="550" height="300" fill="#dde3ea"/>
  <g filter="url(#blur2)"><rect x="-20" y="120" width="170" height="330" fill="#b9c2cc"/><rect x="170" y="170" width="120" height="280" fill="#c4ccd5"/><rect x="300" y="100" width="130" height="350" fill="#aeb8c3"/>
   <g fill="#e9eef3" opacity=".85"><rect x="0" y="150" width="26" height="34"/><rect x="40" y="150" width="26" height="34"/><rect x="80" y="150" width="26" height="34"/><rect x="0" y="230" width="26" height="34"/><rect x="40" y="230" width="26" height="34"/><rect x="80" y="230" width="26" height="34"/><rect x="320" y="130" width="26" height="34"/><rect x="360" y="130" width="26" height="34"/><rect x="320" y="210" width="26" height="34"/><rect x="360" y="210" width="26" height="34"/></g></g>
  <rect x="-80" y="440" width="550" height="14" fill="#8f9aa6"/><g fill="#7a8591"><rect x="-70" y="400" width="6" height="44"/><rect x="-30" y="400" width="6" height="44"/><rect x="10" y="400" width="6" height="44"/><rect x="50" y="400" width="6" height="44"/><rect x="90" y="400" width="6" height="44"/><rect x="130" y="400" width="6" height="44"/><rect x="170" y="400" width="6" height="44"/><rect x="210" y="400" width="6" height="44"/><rect x="250" y="400" width="6" height="44"/><rect x="290" y="400" width="6" height="44"/><rect x="330" y="400" width="6" height="44"/><rect x="370" y="400" width="6" height="44"/></g>
  <rect x="-80" y="402" width="550" height="5" fill="#7a8591"/><rect x="-80" y="425" width="550" height="4" fill="#7a8591"/>
  <rect x="-80" y="454" width="550" height="290" fill="#b8bec6"/><rect x="-80" y="580" width="550" height="4" fill="#9fa6af"/>
  <g id="charsST"></g>
 </g>'''
svg='''<svg id="v" width="390" height="693" viewBox="0 0 390 693" xmlns="http://www.w3.org/2000/svg">
'''+defs+'''</defs>
<g style="display:none"><g id="rainW"></g><g id="rainP"></g><g id="winrain"></g><g id="curtain"></g></g>
<g id="cam">
 '''+EN+'''
 '''+ST+'''
</g>
<g id="WR" style="display:none"></g>
<g id="flash" style="display:none"><rect width="390" height="693" fill="#fff"/></g>
</svg>
<div id="hook"><div class="p"><div class="h">戻ってきた<b>りく</b>は、<br>嘘をついた。</div></div></div>
<div id="sub"></div>
<div id="end"><div class="h">言ってないのに、<br>りくは<span style="color:#D9480F">「カメラ」</span>と<br>言った。</div><div class="s" style="top:440px">第5話 おわり｜つづく</div><div class="hd">マジ暇｜@majihima.app</div><div style="position:absolute;left:36px;top:552px;font-size:10px;color:#9a968f;line-height:1.6">VOICEVOX:玄野武宏 / VOICEVOX:白上虎太郎 / VOICEVOX:冥鳴ひまり</div></div>
<script>
'''
logic='''
const SCH=%SCH%;const D=SCH.dur;
const NM={yuki:['ゆうき','#5b7a4e'],riku:['りく','#4a6fa5'],kana:['かなで','#8b6aa0']};
const LINES=[['r2','riku','…ゆうき。おまえ、<br>おれを撮ったよな','say'],['th1','yuki','…覚えてるのか','th'],['y1','yuki','…なに言ってんの。<br>夢でも見たんだろ','say'],['r3','riku','…そっか。そう、だよな','say'],['k1','kana','りく。昨日、<br>ほんとに何もなかった？','say'],['r4','riku','…何もないよ。<br>カメラなんて、知らないし','say'],['tk1','kana','…カメラ？ わたし、言ってない','th'],['tk2','kana','…りく。なにを、知ってるの','th']];
const speak=(who,t)=>{const l=LINES.find(x=>x[1]===who&&x[3]==='say'&&t>=SCH[x[0]]&&t<SCH[x[0]]+D[x[0]]);return l?(.4+.55*Math.abs(Math.sin(t*13))):0};
const blinkAt=(t,list)=>list.some(c=>Math.abs(t-c)<.09);
const GR=['EN','ST'];const only=(id)=>GR.forEach(g=>document.getElementById(g).style.display=g===id?'block':'none');
function sceneEN(t){only('EN');
 const o=kf(t,[[1.5,0],[2.0,1]]);document.getElementById('doorPanel').setAttribute('width',(118*(1-o)+10*o).toFixed(1));
 document.getElementById('outside').setAttribute('fill','#e3dccb');
 document.getElementById('nightTint').setAttribute('opacity',0.02);
 const hide=t>=SCH.th1;const pk=t>=SCH.r3;
 const yx=kf(t,[[0,115],[1.3,175]]);const yk=figure({who:'yuki',x:yx,y:552,s:1.0,arms:t>=SCH.y1?'pocket':'hang',walk:t<1.3?t*8:undefined,t,mood:'neutral',eyes:t>=SCH.th1?'wide':'wide',lx:3,brow:t>=SCH.th1?'up':'up',mouth:speak('yuki',t),wet:false,blink:blinkAt(t,[8.5,14])});
 const rk=figure({who:'riku',x:352,y:552,s:1.0,arms:'pocket',t,flip:true,mood:'sad',eyes:(t<SCH.r3)?'n':'down',lx:(t<SCH.r3)?-3:-4,ly:(t<SCH.r3)?0:4,brow:'sad',mouth:speak('riku',t),wet:false,blink:blinkAt(t,[5.2,10.5])});
 document.getElementById('charsOut').innerHTML=o>.4?rk:'';document.getElementById('charsEN').innerHTML=yk;
 return {x:kf(t,[[0,235],[2.2,235],[SCH.r2+1,240],[SCH.r3-.5,250],[SCH.s1_end,255]]),y:370,z:kf(t,[[0,1.05],[SCH.r3-.5,1.1],[SCH.r3,1.2],[SCH.s1_end,1.18]])}}
function sceneST(t){only('ST');
 const away=t>=SCH.r4&&t<SCH.tk2;
 const kn=figure({who:'kana',x:125,y:640,s:1.12,arms:'hang',t,cut:true,mood:'sad',eyes:(t>=SCH.r4)?'n':'n',lx:(t>=SCH.r4)?3:3,brow:(t>=SCH.tk1)?'up':'sad',mouth:speak('kana',t),wet:false,tilt:0,blink:blinkAt(t,[SCH.k1+1,SCH.tk2+2])});
 const rk=figure({who:'riku',x:275,y:640,s:1.12,arms:'pocket',t,cut:true,flip:true,mood:'sad',eyes:away?'down':'n',lx:away?4:-3,ly:away?4:0,brow:'sad',mouth:speak('riku',t),wet:false,tilt:away?-3:0,blink:blinkAt(t,[SCH.k1+2.2])});
 document.getElementById('charsST').innerHTML=kn+rk;
 return {x:kf(t,[[SCH.s2,200],[SCH.r4,210],[SCH.tk1,150],[SCH.tk2,140]]),y:410,z:kf(t,[[SCH.s2,1.0],[SCH.r4,1.1],[SCH.tk1,1.45],[SCH.s2_end,1.5]])}}
function sceneWR(t){const g=document.getElementById('WR');const a=false;g.style.display=a?'block':'none';if(!a)return;
 const u=t-SCH.wr0,d=SCH.wr1-SCH.wr0;const op=Math.min(clamp(u/.25),clamp((d-u)/.3));g.setAttribute('opacity',op.toFixed(3));
 const z=1+.06*u;
 g.innerHTML=`<rect width="390" height="693" fill="#14171c" opacity=".92"/><g transform="translate(195 340) scale(${(z*1.9).toFixed(3)})"><path d="M-140 -34 L-52 -30 L-52 34 L-140 40Z" fill="#6b7a4e" stroke="#2a2f38" stroke-width="2.5"/><path d="M-120 -30 L-110 36" stroke="#556240" stroke-width="2"/><path d="M-52 -26 L28 -22 Q74 -34 104 -18 Q118 -6 112 8 Q104 28 72 28 L28 26 L-52 30Z" fill="#e9c9a4" stroke="#2a2f38" stroke-width="2.5" stroke-linejoin="round"/><path d="M62 -26 Q90 -12 100 4 M52 6 Q84 8 100 14" fill="none" stroke="#b8946c" stroke-width="1.8"/><rect x="-30" y="-34" width="38" height="68" rx="5" fill="#2a79c9" stroke="#14375e" stroke-width="2.5"/><rect x="-26" y="-31" width="5" height="62" fill="#5aa4ea" opacity=".7"/><circle cx="-11" cy="0" r="25" fill="#e9eef3" stroke="#2a2f38" stroke-width="3"/><circle cx="-11" cy="0" r="19" fill="none" stroke="#9aa3ad" stroke-width="1.5"/><path d="M-11 0 L-11 -13 M-11 0 L-2 5" stroke="#2a2f38" stroke-width="2.6" stroke-linecap="round"/></g><text x="195" y="640" text-anchor="middle" font-size="13" fill="#9fb0c3" font-family="Noto Sans JP, sans-serif" opacity=".85">ゆうきの、手首</text>`}
window.render=(t)=>{
 let c;
 if(t<SCH.s1_end)c=sceneEN(t);else if(t<SCH.end)c=sceneST(t);else c={x:195,y:346,z:1};
 const cam=document.getElementById('cam');c.x+=Math.sin(t*.9)*1.4;c.y+=Math.cos(t*.7)*1.1;
 cam.setAttribute('transform',`translate(${(195-c.x*c.z).toFixed(2)} ${(346-c.y*c.z).toFixed(2)}) scale(${c.z.toFixed(4)})`);
 sceneWR(t);
 const sub=document.getElementById('sub');const l=LINES.find(x=>t>=SCH[x[0]]&&t<SCH[x[0]]+D[x[0]]+.15);
 if(l&&t<SCH.end){const[n,col]=NM[l[1]];const th=l[3]==='th';sub.style.display='block';sub.innerHTML=`<div class="box"><div class="by"><i style="background:${col}"></i>${n}${th?'の心の声':''}</div><div class="tx ${th?'th':''}">${l[2]}</div></div>`;sub.style.opacity=clamp((t-SCH[l[0]])/.15);sub.style.zIndex=20}else sub.style.display='none';
 const hk=document.getElementById('hook');hk.style.display=t<2.9?'block':'none';hk.style.opacity=t<2.4?clamp(t/.4):clamp((2.9-t)/.5);
 const en=document.getElementById('end');en.style.display=t>=SCH.end?'block':'none';en.style.opacity=out3(clamp((t-SCH.end)/.4));
 return null};
window.EVENTS={duration:SCH.total};
window.render(0);
</script></body></html>'''
html=head+svg+js+logic.replace('%SCH%',json.dumps(S,ensure_ascii=False))
open('ep5.html','w').write(html)
open('ep5_nc.html','w').write(re.sub(r'<div style="position:absolute;left:36px;top:552px;[^>]*>VOICEVOX[^<]*</div>','',html))
print(len(html))
