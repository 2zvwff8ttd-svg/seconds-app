import json,re
S=json.load(open('../vv/ep7v/sched.json'))
e=open('ep6.html').read()
head=e[:e.index('<svg id="v"')]
defs=e[e.index('<defs>'):e.index('</defs>')]
js=e[e.index('const NS='):e.index('\nconst SCH=')]
def R(a,b):
    global js
    assert a in js,'missing '+a[:50]; js=js.replace(a,b,1)
R("const PAL={","const PAL={\n pres:{jacket:'#7a2f3b',jd:'#5e232d',jarm:'#712b36',jarm2:'#7a2f3b',hood:'#f1efe9',pants:'#2f333b',pants2:'#343841',hair:'#25201d',hairHi:'#4a423c',shoe:'#2b2d33',rim:false,hairv:'f'},")
R("const hair=pal.hairv==='d'?`","const hair=pal.hairv==='f'?`<path d=\"M139 244 Q130 198 170 188 Q212 194 201 244 Q200 222 188 214 Q170 206 150 216 Q142 226 139 244Z\" fill=\"${pal.hair}\" stroke=\"#1b2230\" stroke-width=\"1.4\" stroke-linejoin=\"round\"/><path d=\"M156 200 Q176 192 194 206\" stroke=\"${pal.hairHi}\" stroke-width=\"2.2\" fill=\"none\" opacity=\".8\" stroke-linecap=\"round\"/><path d=\"M158 199 Q164 210 160 218\" stroke=\"#15110f\" stroke-width=\"1.4\" fill=\"none\"/>`:pal.hairv==='d'?`")
CL='''<g id="CL">
  <rect x="-80" y="-80" width="550" height="860" fill="#e6dac3"/>
  <rect x="-80" y="470" width="550" height="270" fill="#b29a78"/><rect x="-80" y="466" width="550" height="6" fill="#8f7a5c"/>
  <g><rect x="30" y="110" width="170" height="140" fill="#b88a5a" stroke="#6e4f30" stroke-width="4"/><rect x="36" y="116" width="158" height="128" fill="#c9a06e"/>
   <rect x="46" y="128" width="40" height="30" fill="#f2efe8" transform="rotate(-3 66 143)"/><rect x="52" y="132" width="28" height="18" fill="#8fb6d4" transform="rotate(-3 66 143)"/>
   <rect x="96" y="124" width="38" height="44" fill="#f2efe8" transform="rotate(2 115 146)"/><rect x="101" y="129" width="28" height="26" fill="#d9a57a" transform="rotate(2 115 146)"/>
   <rect x="146" y="130" width="40" height="30" fill="#f2efe8" transform="rotate(4 166 145)"/><rect x="151" y="135" width="30" height="18" fill="#9bc59a" transform="rotate(4 166 145)"/>
   <rect x="50" y="178" width="46" height="34" fill="#f2efe8" transform="rotate(2 73 195)"/><rect x="55" y="183" width="36" height="22" fill="#b9a0cf" transform="rotate(2 73 195)"/>
   <rect x="112" y="182" width="52" height="40" fill="#f2efe8" transform="rotate(-2 138 202)"/><rect x="118" y="188" width="40" height="26" fill="#e0b84f" transform="rotate(-2 138 202)"/></g>
  <g><rect x="226" y="90" width="108" height="160" fill="#f1ede6" stroke="#bdb5a8" stroke-width="4"/><rect x="232" y="96" width="96" height="148" fill="#f4b06a"/><rect x="232" y="96" width="96" height="70" fill="#f7cf93"/><circle cx="296" cy="190" r="22" fill="#ffe3b0" opacity=".8"/><rect x="278" y="96" width="4" height="148" fill="#f1ede6"/><rect x="232" y="168" width="96" height="4" fill="#f1ede6"/></g>
  <g id="chairP" transform="translate(-13 0)"><rect x="212" y="320" width="64" height="150" rx="8" fill="#6a4a30" stroke="#3b2a1b" stroke-width="2"/><rect x="220" y="330" width="48" height="130" rx="5" fill="#7d5a3b"/>
   <g id="jackP"><path d="M222 336 Q244 330 266 336 L270 440 Q244 450 218 440Z" fill="#7a2f3b" stroke="#1b2230" stroke-width="1.6"/><path d="M244 336 L244 446" stroke="#5e232d" stroke-width="2"/></g></g>
  <g id="charsCL"></g>
  <rect x="-80" y="500" width="400" height="240" fill="#8a6a48"/><rect x="-80" y="494" width="400" height="10" fill="#a98462"/><rect x="-80" y="504" width="400" height="3" fill="#6e5236"/>
  <g transform="translate(248 494)"><path d="M-12 -22 L12 -22 L10 0 L-10 0Z" fill="#e8e3d6" stroke="#8d887a" stroke-width="1.4"/><path d="M12 -16 q10 0 10 8 q0 8 -10 8" fill="none" stroke="#8d887a" stroke-width="3"/><ellipse cx="0" cy="-22" rx="12" ry="3" fill="#6b4a36"/></g>
  <g transform="translate(110 494)"><rect x="-22" y="-5" width="44" height="5" fill="#f2efe8" stroke="#bdb5a8" stroke-width="1"/><rect x="-18" y="-9" width="40" height="4" fill="#e7e2d6" stroke="#bdb5a8" stroke-width="1"/></g>
  <rect x="304" y="90" width="150" height="380" fill="#3a3f4a"/><rect x="304" y="90" width="6" height="380" fill="#8f7a5c"/><rect x="304" y="470" width="150" height="270" fill="#a8916f"/>
  <g id="charsHW"></g>
  <g id="dropP" style="display:none"></g>
 </g>'''
svg='''<svg id="v" width="390" height="693" viewBox="0 0 390 693" xmlns="http://www.w3.org/2000/svg">
'''+defs+'''</defs>
<g style="display:none"><g id="rainW"></g><g id="rainP"></g><g id="winrain"></g><g id="curtain"></g></g>
<g id="cam">
 '''+CL+'''
</g>
<g id="photoI" style="display:none"></g>
<g id="flash" style="display:none"><rect width="390" height="693" fill="#fff"/></g>
</svg>
<div id="hook"><div class="p"><div class="h">ゆうきは、<br>4人目を<b>撮った</b>。</div></div></div>
<div id="sub"></div>
<div id="end"><div class="h">部長が、<br><span style="color:#D9480F">いなかったこと</span>に<br>なった。</div><div class="s" style="top:440px">第7話 おわり｜つづく</div><div class="hd">マジ暇｜@majihima.app</div><div style="position:absolute;left:36px;top:552px;font-size:10px;color:#9a968f;line-height:1.6">VOICEVOX:玄野武宏 / VOICEVOX:冥鳴ひまり / VOICEVOX:剣崎雌雄</div></div>
<script>
'''
logic='''
const SCH=%SCH%;const D=SCH.dur;
const NM={yuki:['ゆうき','#5b7a4e'],kana:['かなで','#8b6aa0'],pres:['部長','#a05a3b']};
const LINES=[['th1','yuki','…かなでと、部長が話してる','th'],['b1','pres','かなで。ゆうきのこと、<br>おれも調べるよ','say'],['k1','kana','…ありがとうございます、部長','say'],['th2','yuki','…これ以上は、まずい','th'],['th3','yuki','…ごめん、部長','th'],['k2','kana','…部長？ あれ、いま、<br>誰と話してたんだっけ','say'],['th4','yuki','…あと、1枚','th'],['k3','kana','…この写真。<br>椅子だけが、写ってる','say'],['th5','kana','…誰かが、消されたんだ','th']];
const speak=(who,t)=>{const l=LINES.find(x=>x[1]===who&&x[3]==='say'&&t>=SCH[x[0]]&&t<SCH[x[0]]+D[x[0]]);return l?(.4+.55*Math.abs(Math.sin(t*13))):0};
const blinkAt=(t,list)=>list.some(c=>Math.abs(t-c)<.09);
function sceneCL(t){
 const gone=t>=SCH.vanish;
 const vop=gone?0:1;
 const pr=gone?'':figure({who:'pres',x:232,y:640,s:1.12,arms:'hang',t,cut:true,flip:true,mood:'neutral',eyes:'n',lx:-2,brow:'neutral',mouth:speak('pres',t),wet:false,blink:blinkAt(t,[8,14])});
 const kseated=t<SCH.run;
 const kn=kseated?figure({who:'kana',x:88,y:640,s:1.12,arms:'hang',t,cut:true,mood:'sad',eyes:'n',lx:(t>=SCH.k2?0:3),brow:(t>=SCH.vanish)?'up':'neutral',mouth:speak('kana',t),wet:false,blink:blinkAt(t,[9,22])}):'';
 document.getElementById('charsCL').innerHTML=kn+pr;
 document.getElementById('jackP').style.display=gone?'block':'none';
 document.getElementById('chairP').setAttribute('opacity',1);
 // 廊下
 const aim=t>=SCH.aim&&t<SCH.th4;
 const yx=t<SCH.leave?352:352+Math.min(90,(t-SCH.leave)*48);
 const yw=t>=SCH.leave&&yx<442?(t-SCH.leave)*8:undefined;
 const yk=(yx<440)?figure({who:'yuki',x:yx,y:610,s:1.0,arms:aim?'cam':'pocket',walk:yw,t,flip:true,mood:'sad',eyes:'n',lx:-3,brow:'sad',mouth:speak('yuki',t),wet:false,blink:blinkAt(t,[10.5])}):'';
 let kh='';
 if(t>=SCH.run){const u=clamp((t-SCH.run)/1.4);const kx=kf(t,[[SCH.run,290],[SCH.run+1.4,350]]);const kk=t<SCH.run+1.4;
  kh=figure({who:'kana',x:kx,y:610,s:1.0,arms:(t>=SCH.run+1.4)?'cam':'hang',hold:(t>=SCH.run+1.4)?0:undefined,walk:kk?(t-SCH.run)*9:undefined,t,flip:true,mood:'sad',eyes:'n',lx:-2,ly:(t>=SCH.run+1.4)?4:0,brow:(t>=SCH.k3)?'up':'sad',mouth:speak('kana',t),wet:false,blink:blinkAt(t,[SCH.k3+1.5])})}
 document.getElementById('charsHW').innerHTML=yk+kh;
 // 落ちる写真
 const dp=document.getElementById('dropP');
 if(t>=SCH.shutter+.1&&t<SCH.run+1.4){const u=clamp((t-SCH.shutter-.1)/.8);dp.style.display='block';dp.innerHTML=`<g transform="translate(${(326-6*u).toFixed(1)} ${(430+150*u*u).toFixed(1)}) rotate(${(-14*u).toFixed(1)})"><rect x="-12" y="-14" width="24" height="28" fill="#f7f5f0" stroke="#c9c4b8" stroke-width="1"/><rect x="-9" y="-11" width="18" height="18" fill="#cfd8e1"/></g>`}else dp.style.display='none';
 return {x:kf(t,[[0,190],[SCH.aim,200],[SCH.shutter,260],[SCH.k2,220],[SCH.run,230],[SCH.run+1.4,290],[SCH.end,280]]),y:400,z:kf(t,[[0,1.0],[SCH.aim,1.0],[SCH.shutter-.3,1.25],[SCH.k2,1.15],[SCH.run+1.4,1.25],[SCH.end,1.3]])}}
window.render=(t)=>{
 const c=sceneCL(t);
 const cam=document.getElementById('cam');const shk=(t>=SCH.shutter&&t<SCH.shutter+.5)?Math.sin(t*90)*2:0;c.x+=Math.sin(t*.9)*1.4+shk;c.y+=Math.cos(t*.7)*1.1;
 cam.setAttribute('transform',`translate(${(195-c.x*c.z).toFixed(2)} ${(346-c.y*c.z).toFixed(2)}) scale(${c.z.toFixed(4)})`);
 { const f=document.getElementById('flash');const u=t-SCH.shutter;if(u>=0&&u<.3){f.style.display='block';f.setAttribute('opacity',(1-u/.3).toFixed(2))}else f.style.display='none'}
 { const g=document.getElementById('photoI');const p0=SCH.ph0,p1=SCH.ph1;
   if(t>=p0&&t<p1){const k=out3(clamp((t-p0)/.35)),f=clamp((p1-t)/.25);g.style.display='block';g.setAttribute('opacity',(Math.min(1,k)*f).toFixed(3));
    g.innerHTML=`<rect width="390" height="693" fill="#000" opacity=".5"/><g transform="translate(195 340) rotate(${(-3+Math.sin(t*3)*.4).toFixed(2)}) scale(${(1.6+.4*k).toFixed(2)})"><rect x="-62" y="-80" width="124" height="152" fill="#f7f5f0" stroke="#c9c4b8" stroke-width="1"/><rect x="-54" y="-72" width="108" height="108" fill="#e6dac3"/><rect x="-54" y="14" width="108" height="22" fill="#8a6a48"/><rect x="-54" y="10" width="108" height="5" fill="#a98462"/><rect x="-24" y="-52" width="46" height="62" rx="5" fill="#6a4a30"/><rect x="-18" y="-46" width="34" height="54" rx="3" fill="#7d5a3b"/><path d="M-16 -44 Q0 -48 16 -44 L18 2 Q0 8 -18 2Z" fill="#7a2f3b"/><g transform="translate(34 10)"><path d="M-6 -12 L6 -12 L5 0 L-5 0Z" fill="#e8e3d6" stroke="#8d887a" stroke-width="1"/></g></g>`}else g.style.display='none'}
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
