import json,re
S=json.load(open('../vv/ep8v/sched.json'))
e=open('ep7.html').read(); e6=open('ep6.html').read()
RC=e6[e6.index('<g id="RC"'):e6.index('<g id="photoI"')]
RC=re.sub(r'<line id="rc7x"[^>]*/>','',RC)
RC=RC.replace('id="rc7bg"','id="rc7bg" style="display:none"').replace('<g id="scan"','<rect x="86" y="314" width="222" height="20" rx="3" fill="#D9480F"/><text x="92" y="328" font-size="11" fill="#fff" font-weight="700" font-family="Noto Sans JP, sans-serif">5　消すたび、思い出が1つ消える。</text><g id="scan"')
head=e[:e.index('<svg id="v"')]
defs=e[e.index('<defs>'):e.index('</defs>')]
js=e[e.index('const NS='):e.index('\nconst SCH=')]
ST=e6[e6.index('<g id="ST">'):e6.index('\n</g>\n<g id="RC"')]
head=head.replace('</style>','#clk{position:absolute;right:20px;top:18px;z-index:12;text-align:right;line-height:1.25;font-size:16px;font-weight:700;color:#fff;background:rgba(20,23,28,.78);padding:6px 12px;border-radius:10px;font-variant-numeric:tabular-nums;letter-spacing:.04em;display:none}#clk b{color:#ff6a3d}</style>',1)
svg='''<svg id="v" width="390" height="693" viewBox="0 0 390 693" xmlns="http://www.w3.org/2000/svg">
'''+defs+'''</defs>
<g style="display:none"><g id="rainW"></g><g id="rainP"></g><g id="winrain"></g><g id="curtain"></g></g>
<g id="cam">
 '''+ST+'''
 <rect id="tint" x="-80" y="-80" width="550" height="860" fill="#f08a45" opacity=".28" style="mix-blend-mode:multiply"/>
</g>
'''+RC+'''<g id="photoI" style="display:none"></g>
</svg>
<div id="clk"></div>
<div id="hook"><div class="p"><div class="h">24時間が、<br>あと<b>1分</b>。</div></div></div>
<div id="sub"></div>
<div id="end"><div class="h"><span style="color:#D9480F">かなで</span>の名前を、<br>忘れた。</div><div class="s">第8話 おわり｜つづく</div><div class="hd">マジ暇｜@majihima.app</div><div style="position:absolute;left:36px;top:552px;font-size:10px;color:#9a968f;line-height:1.6">VOICEVOX:玄野武宏 / VOICEVOX:冥鳴ひまり</div></div>
<script>
'''
logic='''
const SCH=%SCH%;const D=SCH.dur;
const NM={yuki:['ゆうき','#5b7a4e'],kana:['かなで','#8b6aa0']};
const LINES=[['th1','kana','…写真が、白くなってきてる','th'],['k1','kana','ゆうきがりくにしたみたいに、<br>破れば…','say'],['y0','yuki','かなで、待て！','say'],['y1','yuki','…その写真、よこせ','say'],['k2','kana','やめて、ゆうき！','say'],['th3','kana','…白紙になった。間に合わなかった','th'],['y2','yuki','…ごめん。きみの名前、<br>なんだっけ','say'],['th4','yuki','…消すたび、思い出が1つ消える。<br>これだったのか','th'],['k3','kana','…私のことも、覚えてないんだ','say']];
const speak=(who,t)=>{const l=LINES.find(x=>x[1]===who&&x[3]==='say'&&t>=SCH[x[0]]&&t<SCH[x[0]]+D[x[0]]);return l?(.4+.55*Math.abs(Math.sin(t*13))):0};
const blinkAt=(t,list)=>list.some(c=>Math.abs(t-c)<.09);
const photoSvg=(fade)=>`<rect x="-62" y="-80" width="124" height="152" fill="#f7f5f0" stroke="#c9c4b8" stroke-width="1"/><g opacity="${(1-fade).toFixed(3)}"><rect x="-54" y="-72" width="108" height="108" fill="#e6dac3"/><rect x="-54" y="14" width="108" height="22" fill="#8a6a48"/><rect x="-54" y="10" width="108" height="5" fill="#a98462"/><rect x="-24" y="-52" width="46" height="62" rx="5" fill="#6a4a30"/><rect x="-18" y="-46" width="34" height="54" rx="3" fill="#7d5a3b"/><path d="M-16 -44 Q0 -48 16 -44 L18 2 Q0 8 -18 2Z" fill="#7a2f3b"/></g><rect x="-54" y="-72" width="108" height="108" fill="#f4f1ea" opacity="${fade.toFixed(3)}"/>`;
const fadeAt=t=>clamp((t-SCH.th1)/(SCH.blank0-SCH.th1))*0.97;
function sceneST(t){
 const run=t>=SCH.run0&&t<SCH.run1;
 const ru=clamp((t-SCH.run0)/(SCH.run1-SCH.run0));
 const kx=t<SCH.run0?110:(t<SCH.run1?110+ru*190:300);
 const yx=t<SCH.y0-.2?-60:(t<SCH.run1?kf(t,[[SCH.y0-.2,-60],[SCH.run0+.8,-10],[SCH.run1,190]]):190);
 const snatched=t>=SCH.snatch;
 const kr=run;
 const kn=figure({who:'kana',x:kx,y:565,s:1.0,arms:(t>=SCH.snatch)?'hang':'cam',hold:(t>=SCH.snatch)?undefined:0,walk:kr?(t-SCH.run0)*12:undefined,t,mood:'sad',eyes:'n',lx:(t<SCH.run0)?0:3,ly:(t<SCH.run0)?4:0,brow:(t>=SCH.th3)?'sad':'up',mouth:speak('kana',t),wet:false,blink:blinkAt(t,[4.5,SCH.k3+1.5])});
 const yRun=t>=SCH.y0-.2&&t<SCH.run1;
 const ym=figure({who:'yuki',x:yx,y:565,s:1.0,arms:(t>=SCH.snatch)?'cam':'hang',hold:(t>=SCH.snatch&&t<SCH.blank0+3)?0:undefined,walk:yRun?(t-SCH.y0)*12:undefined,t,mood:'sad',eyes:(t>=SCH.y2)?'down':'n',lx:3,brow:(t>=SCH.y2)?'sad':'furrow',mouth:speak('yuki',t),wet:false,blink:blinkAt(t,[SCH.y1+2])});
 document.getElementById('charsST').innerHTML=kn+ym;
 return {x:kf(t,[[0,150],[SCH.run0,170],[SCH.run1,270],[SCH.blank1,248],[SCH.end,245]]),y:400,z:kf(t,[[0,1.15],[SCH.run0,1.0],[SCH.run1,1.05],[SCH.y1,1.2],[SCH.y2,1.35],[SCH.end,1.4]])}}
window.render=(t)=>{
 const c=sceneST(t);
 const cam=document.getElementById('cam');c.x+=Math.sin(t*.9)*1.4;c.y+=Math.cos(t*.7)*1.1;
 cam.setAttribute('transform',`translate(${(195-c.x*c.z).toFixed(2)} ${(346-c.y*c.z).toFixed(2)}) scale(${c.z.toFixed(4)})`);
 const darkness=clamp((t-SCH.blank0)/6);document.getElementById('tint').setAttribute('fill',darkness>0?'#6a6f8f':'#f08a45');document.getElementById('tint').setAttribute('opacity',(.28+darkness*.35).toFixed(3));
 // 残り時間
 const clk=document.getElementById('clk');
 if(t<SCH.y2){let rem;if(t<SCH.th1){const u=clamp((t-.8)/(SCH.th1-1.0));rem=86400-(86400-60)*u*u}else{const u=clamp((t-SCH.th1)/(SCH.blank0-SCH.th1));rem=60*(1-u)}
  rem=Math.max(0,Math.round(rem));const hh=Math.floor(rem/3600),mm=Math.floor(rem%3600/60),ss=rem%60;const p=x=>String(x).padStart(2,'0');
  clk.style.display='block';clk.innerHTML=`<span style="font-size:10px;font-weight:500;opacity:.85">写真が白紙になるまで</span><br><b>${p(hh)}:${p(mm)}:${p(ss)}</b>`}else clk.style.display='none';
 { const g=document.getElementById('RC');const a=t>=SCH.rc0&&t<SCH.rc1;g.style.display=a?'block':'none';
   if(a){const u=t-SCH.rc0,d=SCH.rc1-SCH.rc0;g.setAttribute('opacity',Math.min(clamp(u/.3),clamp((d-u)/.3)).toFixed(3));g.setAttribute('transform',`translate(${(Math.sin(t*60)*1.2).toFixed(2)} 0)`)} }
 { const g=document.getElementById('photoI');
   const i1=[SCH.th1+.1,SCH.th1+2.6],i2=[SCH.blank0,SCH.blank1];
   let a=0,fade=0;
   if(t>=i1[0]&&t<i1[1]){a=Math.min(out3(clamp((t-i1[0])/.35)),clamp((i1[1]-t)/.25));fade=fadeAt(t)}
   else if(t>=i2[0]&&t<i2[1]){a=Math.min(out3(clamp((t-i2[0])/.25)),clamp((i2[1]-t)/.3));fade=1}
   if(a>0){g.style.display='block';g.setAttribute('opacity',a.toFixed(3));g.innerHTML=`<rect width="390" height="693" fill="#000" opacity=".5"/><g transform="translate(195 340) rotate(${(-3+Math.sin(t*3)*.4).toFixed(2)}) scale(1.9)">${photoSvg(fade)}</g>`}else g.style.display='none'}
 const sub=document.getElementById('sub');const l=LINES.find(x=>t>=SCH[x[0]]&&t<SCH[x[0]]+D[x[0]]+.15);
 if(l&&t<SCH.end){const[n,col]=NM[l[1]];const th=l[3]==='th';sub.style.display='block';sub.innerHTML=`<div class="box"><div class="by"><i style="background:${col}"></i>${n}${th?'の心の声':''}</div><div class="tx ${th?'th':''}">${l[2]}</div></div>`;sub.style.opacity=clamp((t-SCH[l[0]])/.15);sub.style.zIndex=20}else sub.style.display='none';
 const hk=document.getElementById('hook');hk.style.display=t<2.9?'block':'none';hk.style.opacity=t<2.4?clamp(t/.4):clamp((2.9-t)/.5);
 const en=document.getElementById('end');en.style.display=t>=SCH.end?'block':'none';en.style.opacity=out3(clamp((t-SCH.end)/.4));
 return null};
window.EVENTS={duration:SCH.total};
window.render(0);
</script></body></html>'''
html=head+svg+js+logic.replace('%SCH%',json.dumps(S,ensure_ascii=False))
open('ep8.html','w').write(html)
open('ep8_nc.html','w').write(re.sub(r'<div style="position:absolute;left:36px;top:552px;[^>]*>VOICEVOX[^<]*</div>','',html))
print(len(html))
