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
