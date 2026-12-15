import json,re
S=json.load(open('../vv/ep9b/sched.json'))
e8=open('ep8.html').read(); old=open('ep9_old.html').read(); oldpy=open('make_ep9_old.py').read(); e1=open('ep1.html').read()
head=e8[:e8.index('<svg id="v"')]
defs=e8[e8.index('<defs>'):e8.index('</defs>')]
js=e8[e8.index('const NS='):e8.index('\nconst SCH=')]
RM=old[old.index('<g id="RM">'):old.index('\n</g>\n<g id="photoI"')]
RM=RM.replace('<g transform="translate(150 454)">','<g id="deskCam" transform="translate(150 454)">',1)
tpl=oldpy[oldpy.index("g.innerHTML=`")+13:oldpy.index("`}else g.style.display='none'}")]
tpl=tpl.replace('<rect width="390" height="693" fill="#000" opacity=".55"/>','')
mom=e1[e1.index('<g id="momKid" opacity="0">'):e1.index('<g id="charsP">')].strip()
mom=mom.replace('<g id="momKid" opacity="0">','<g>')
svg='''<svg id="v" width="390" height="693" viewBox="0 0 390 693" xmlns="http://www.w3.org/2000/svg">
'''+defs+'''</defs>
<g style="display:none"><g id="rainW"></g><g id="rainP"></g><g id="winrain"></g><g id="curtain"></g></g>
<g id="cam">
 '''+RM+'''
</g>
<g id="CB" style="display:none"></g>
<g id="TL" style="display:none"></g>
<g id="FB" style="display:none"></g>
<g id="flash" style="display:none"><rect width="390" height="693" fill="#fff"/></g>
</svg>
<div id="hook"><div class="p"><div class="h">ゆうきは、<br><b>2人まとめて</b>撮ろうとした。</div></div></div>
<div id="sub"></div>
<div id="end"><div class="h">ゆうきの母は、<br><span style="color:#D9480F">消されていた</span>。</div><div class="s" style="top:440px">第9話 おわり｜つづく</div><div class="hd">マジ暇｜@majihima.app</div><div style="position:absolute;left:36px;top:552px;font-size:10px;color:#9a968f;line-height:1.6">VOICEVOX:玄野武宏 / VOICEVOX:白上虎太郎 / VOICEVOX:冥鳴ひまり</div></div>
<script>
'''
logic='''
const SCH=%SCH%;const D=SCH.dur;
const NM={yuki:['ゆうき','#5b7a4e'],riku:['りく','#4a6fa5'],kana:['かなで','#8b6aa0']};
const LINES=[['y1','yuki','…もういい。<br>2人まとめて、撮ってやる','say'],['th2','yuki','…あれ？ 撮れない','th'],['y2','yuki','なんで撮れないんだ。<br>まだ1枚あるはずだ','say'],['r1','riku','…ないよ。5枚、全部使った','say'],['y3','yuki','…は？ おれが使ったのは、<br>4枚だけだ','say'],['r2','riku','1枚は、おれが先に使った。<br>…それ、おれが先に拾ったカメラなんだ','say'],['y4','yuki','…りくが、前の持ち主…？','say'],['r3','riku','あの雨の日。<br>…ゆうきの母さんに、使った','say'],['y5','yuki','…母さん？ おれに、母さんなんて…','say'],['f1','yuki','…雨の日の、りくの様子','th'],['f2','yuki','…玄関の、ピンクの傘','th'],['f3','yuki','…料理本の、誰かのメモ','th'],['f4','yuki','…アルバムの、誰もいない手','th'],['f5','yuki','…親子を見て、羨ましかったのは','th'],['f6','yuki','…だからか。<br>おれには、母さんがいたんだ','th'],['k1','kana','…これで、全部つながった','say']];
const speak=(who,t)=>{const l=LINES.find(x=>x[1]===who&&x[3]==='say'&&t>=SCH[x[0]]&&t<SCH[x[0]]+D[x[0]]);return l?(.4+.55*Math.abs(Math.sin(t*13))):0};
const blinkAt=(t,list)=>list.some(c=>Math.abs(t-c)<.09);
const albumSvg=(k,pulse,t,p0)=>`'''+tpl+'''`;
const MOM=`'''+mom+'''`;
function sceneRM(t){
 const aim=t>=SCH.y1+D.y1-.8&&t<SCH.cb1+.5;
 const clickSh=(t>=SCH.click1&&t<SCH.click1+.15)||(t>=SCH.click2&&t<SCH.click2+.15)?2:0;
 const yk=figure({who:'yuki',x:197,y:640,s:1.12,arms:aim?'cam':'hang',t,cut:true,mood:'sad',eyes:'n',lx:0,brow:(t>=SCH.y1&&t<SCH.cb1)?'furrow':((t>=SCH.y5)?'up':'sad'),mouth:speak('yuki',t),wet:false,tilt:t>=SCH.y5?-3:0,blink:blinkAt(t,[SCH.y3+3,SCH.fb1+2])});
 const kn=figure({who:'kana',x:72,y:640,s:1.12,arms:'hang',t,cut:true,mood:'sad',eyes:'n',lx:3,brow:'sad',mouth:speak('kana',t),wet:false,blink:blinkAt(t,[SCH.y2+1,SCH.k1+1.5])});
 const rk=figure({who:'riku',x:322,y:640,s:1.12,arms:'pocket',t,cut:true,flip:true,mood:'sad',eyes:(t>=SCH.r2&&t<SCH.y4)?'down':'n',lx:-3,brow:'sad',mouth:speak('riku',t),wet:false,blink:blinkAt(t,[SCH.y2+2,SCH.y4+1])});
 document.getElementById('charsRM').innerHTML=kn+yk+rk;
 const dc=document.getElementById('deskCam');if(dc)dc.style.display=aim?'none':'block';
 return {x:kf(t,[[0,195],[SCH.y1,200],[SCH.click1,200],[SCH.cb1,205],[SCH.r1,260],[SCH.y3,200],[SCH.r2,290],[SCH.y4,200],[SCH.r3,290],[SCH.y5,205],[SCH.fb1,200],[SCH.k1,110],[SCH.end,110]]),y:420,z:kf(t,[[0,1.0],[SCH.y1,1.1],[SCH.click1,1.3],[SCH.cb1,1.2],[SCH.r1,1.35],[SCH.y3,1.3],[SCH.r2,1.4],[SCH.y4,1.35],[SCH.r3,1.4],[SCH.y5,1.5],[SCH.fb1,1.1],[SCH.k1,1.4],[SCH.end,1.4]])}}
function cardFB(i,u){
 const bg=(c)=>`<rect width="390" height="693" fill="${c}"/>`;
 if(i===0){let rn='';for(let k=0;k<60;k++){const x=(k*73+u*260)%420-15,y=(k*131+u*620)%720-10;rn+=`<line x1="${x}" y1="${y}" x2="${x-5}" y2="${y+26}" stroke="#d6e0ec" stroke-width="1.4" opacity=".6"/>`}
  return bg('#566277')+`<rect y="470" width="390" height="223" fill="#3c4553"/>`+figure({who:'riku',x:195,y:640,s:1.45,arms:'pocket',t:u,cut:true,mood:'sad',eyes:'down',lx:2,ly:3,brow:'sad',mouth:0,wet:true,blink:false})+rn}
 if(i===1)return bg('#cdbfb0')+`<rect y="520" width="390" height="173" fill="#9c8467"/><g transform="translate(195 560) scale(1.6)"><path d="M-22 0 L-18 -64 L18 -64 L22 0Z" fill="#6f7a86" stroke="#4a525c" stroke-width="1.4"/><path d="M-6 -64 L-8 -190 Q-8 -206 -2 -206 L2 -206 Q8 -206 8 -190 L6 -64Z" fill="#c4748a" stroke="#1b2230" stroke-width="1.4"/><path d="M0 -206 q0 -14 -12 -14 q-8 0 -8 6" fill="none" stroke="#2a2f38" stroke-width="4" stroke-linecap="round"/></g>`;
 if(i===2)return bg('#2b2118')+`<g transform="translate(195 340) scale(1.5)"><rect x="-130" y="-120" width="260" height="240" rx="6" fill="#8a4b2b" stroke="#4a2814" stroke-width="2"/><rect x="-122" y="-112" width="244" height="224" fill="#f3e6c8"/><rect x="-1.5" y="-112" width="3" height="224" fill="#b8a27a"/><g fill="#c9bb98"><rect x="-108" y="-96" width="86" height="6"/><rect x="-108" y="-82" width="70" height="4"/><rect x="-108" y="-72" width="80" height="4"/><rect x="-108" y="-62" width="62" height="4"/><rect x="-108" y="-40" width="86" height="40" opacity=".5"/></g><text x="106" y="104" font-size="10" fill="#8d7a56" font-family="Noto Sans JP, sans-serif">88</text><text x="12" y="-86" font-size="10" fill="#2f4a8a" font-family="Noto Sans JP, sans-serif" transform="rotate(-2 12 -86)">ゆうきは、</text><text x="12" y="-72" font-size="10" fill="#2f4a8a" font-family="Noto Sans JP, sans-serif" transform="rotate(-2 12 -72)">にんじんが苦手。</text><text x="12" y="-58" font-size="10" fill="#2f4a8a" font-family="Noto Sans JP, sans-serif" transform="rotate(-2 12 -58)">細かく刻むと食べる。</text></g>`;
 if(i===3)return bg('#1c1814')+`<g transform="translate(0 0)">`+albumSvg(1,.5+.5*Math.sin(u*5),u,0)+`</g>`;
 return bg('#4d5a70')+`<rect y="470" width="390" height="223" fill="#59626f"/><g transform="translate(160 560) scale(2.1)">`+MOM+`</g>`}
function sceneFB(t){const g=document.getElementById('FB');const a=t>=SCH.fb0&&t<SCH.fb1;g.style.display=a?'block':'none';if(!a)return;
 const idx=Math.min(4,Math.max(0,Math.floor((t-SCH.fb0-.2)/3.0)));const u=(t-SCH.fb0-.2)-idx*3.0;
 const fade=Math.min(clamp((t-SCH.fb0)/.5),clamp((SCH.fb1-t)/.5),clamp(u/.3+.001),clamp((3.0-u)/.3));
 g.setAttribute('opacity',Math.max(0,fade).toFixed(3));
 g.innerHTML=`<g style="filter:sepia(.55) saturate(.8)">${cardFB(idx,Math.max(0,u))}</g><rect width="390" height="693" fill="url(#vign)"/>`}
function sceneCB(t){const g=document.getElementById('CB');const a=t>=SCH.cb0&&t<SCH.cb1;g.style.display=a?'block':'none';if(!a)return;
 const u=t-SCH.cb0,d=SCH.cb1-SCH.cb0;g.setAttribute('opacity',Math.min(clamp(u/.25),clamp((d-u)/.3)).toFixed(3));
 const bl=(Math.sin(u*9)>0)?1:.5;
 g.innerHTML=`<rect width="390" height="693" fill="#14171c"/><rect x="45" y="170" width="300" height="360" rx="30" fill="#e9e4d6" stroke="#8d887a" stroke-width="2"/><rect x="75" y="200" width="240" height="200" rx="10" fill="#181d23" stroke="#3d4450" stroke-width="3"/><text x="195" y="262" text-anchor="middle" font-size="14" fill="#9fb0c3" font-family="Noto Sans JP, sans-serif">フィルム</text><text x="195" y="330" text-anchor="middle" font-size="58" font-weight="700" fill="#ff4a3d" opacity="${bl}" font-family="Noto Sans JP, sans-serif">0 / 5</text><text x="195" y="376" text-anchor="middle" font-size="13" fill="#e4ebf2" font-family="Noto Sans JP, sans-serif">これ以上、撮れません。</text><circle cx="195" cy="462" r="26" fill="#d6d0c0" stroke="#8d887a"/><circle cx="130" cy="462" r="12" fill="#d6d0c0" stroke="#8d887a"/><circle cx="260" cy="462" r="12" fill="#d6d0c0" stroke="#8d887a"/><rect width="390" height="693" fill="url(#vign)"/>`}

function sceneTL(t){const g=document.getElementById('TL');const a=t>=SCH.tl0&&t<SCH.tl1;g.style.display=a?'block':'none';if(!a)return;
 const op=Math.min(clamp((t-SCH.tl0)/.3),clamp((SCH.tl1-t)/.4));g.setAttribute('opacity',op.toFixed(3));
 const rows=[['①','ゆうき','りく',''],['②','ゆうき','店長',''],['③','ゆうき','かなで','（失敗）'],['④','ゆうき','りく','（もう一度）']];
 let h=`<rect x="14" y="452" width="362" height="228" rx="16" fill="#14171c" opacity=".92" stroke="#3d4450" stroke-width="2"/><text x="32" y="482" font-size="13" font-weight="700" fill="#9fb0c3" font-family="Noto Sans JP, sans-serif">フィルムの使い道</text>`;
 rows.forEach((r,i)=>{const at=SCH.tl0+.3+i*.55;if(t<at)return;const a2=clamp((t-at)/.2);const fail=r[3]==='（失敗）';
  h+=`<g opacity="${a2.toFixed(2)}"><text x="32" y="${516+i*30}" font-size="15" font-weight="700" fill="${fail?'#8a94a3':'#e4ebf2'}" font-family="Noto Sans JP, sans-serif">${r[0]}　${r[1]}　→　${r[2]}<tspan font-size="12" fill="#8a94a3">　${r[3]}</tspan></text></g>`});
 if(t>=SCH.r2){const a3=clamp((t-SCH.r2)/.25);const to=(t>=SCH.r3)?'ゆうきの母':'？？？';const tail=(t>=SCH.r3)?'（雨の日）':'';
  h+=`<g opacity="${a3.toFixed(2)}"><line x1="30" y1="634" x2="360" y2="634" stroke="#3d4450" stroke-width="1.5"/><text x="32" y="664" font-size="16" font-weight="700" fill="#ff7a45" font-family="Noto Sans JP, sans-serif">⑤　りく　→　${to}<tspan font-size="12" fill="#ffb08c">　${tail}</tspan></text></g>`}
 g.innerHTML=h}
window.render=(t)=>{
 const c=sceneRM(t);
 const cam=document.getElementById('cam');c.x+=Math.sin(t*.9)*1.4;c.y+=Math.cos(t*.7)*1.1;
 cam.setAttribute('transform',`translate(${(195-c.x*c.z).toFixed(2)} ${(346-c.y*c.z).toFixed(2)}) scale(${c.z.toFixed(4)})`);
 sceneCB(t);sceneTL(t);sceneFB(t);
 { const f=document.getElementById('flash');const u1=t-SCH.click1,u2=t-SCH.click2;const u=(u1>=0&&u1<.2)?u1:((u2>=0&&u2<.2)?u2:-1);if(u>=0){f.style.display='block';f.setAttribute('opacity',(.35*(1-u/.2)).toFixed(2))}else f.style.display='none'}
 const sub=document.getElementById('sub');const l=LINES.find(x=>t>=SCH[x[0]]&&t<SCH[x[0]]+D[x[0]]+.15);
 if(l&&t<SCH.end){const[n,col]=NM[l[1]];const th=l[3]==='th';sub.style.display='block';sub.innerHTML=`<div class="box"><div class="by"><i style="background:${col}"></i>${n}${th?'の心の声':''}</div><div class="tx ${th?'th':''}">${l[2]}</div></div>`;sub.style.opacity=clamp((t-SCH[l[0]])/.15);sub.style.zIndex=20}else sub.style.display='none';
 const hk=document.getElementById('hook');hk.style.display=t<3.2?'block':'none';hk.style.opacity=t<2.7?clamp(t/.4):clamp((3.2-t)/.5);
 const en=document.getElementById('end');en.style.display=t>=SCH.end?'block':'none';en.style.opacity=out3(clamp((t-SCH.end)/.4));
 return null};
window.EVENTS={duration:SCH.total};
window.render(0);
</script></body></html>'''
html=head+svg+js+logic.replace('%SCH%',json.dumps(S,ensure_ascii=False))
open('ep9.html','w').write(html)
open('ep9_nc.html','w').write(re.sub(r'<div style="position:absolute;left:36px;top:552px;[^>]*>VOICEVOX[^<]*</div>','',html))
print(len(html))
