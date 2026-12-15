function sceneBK(t,stage){only('BK');
 const gone=clamp((t-SCH.flash)/.55);
 const lab=document.getElementById('lockLabel');const lo=document.getElementById('lockOpen');
 let items='';
 const bag=(x,y)=>`<g transform="translate(${x} ${y})"><path d="M-9 -12 q9 -14 18 0" fill="none" stroke="#5a3a24" stroke-width="3"/><rect x="-17" y="-12" width="34" height="26" rx="4" fill="#8a5a3c" stroke="#1b2230" stroke-width="1.3"/><rect x="-17" y="-3" width="34" height="4" fill="#6e452c"/></g>`;
 if(stage==='a'){
  const mx=235;
  const o=kf(t,[[SCH.s3+.5,0],[SCH.s3+.9,1],[SCH.s3+1.8,1],[SCH.s3+2.1,0]]);
  const inLocker=t>=SCH.s3+1.35&&t<SCH.s3+2.1;
  let door='';
  if(o>0.02){door=`<rect x="138" y="152" width="54" height="326" fill="#3e4f5f"/><rect x="138" y="300" width="54" height="3" fill="#2c3946"/>${inLocker?bag(165,330):''}<polygon points="136,150 ${136-28*o},${160} ${136-28*o},${470} 136,480" fill="#7f95a8" stroke="#5d7285" stroke-width="2"/>`}
  lo.innerHTML=door;
  lab.style.opacity=(t<SCH.flash+.15)?1:Math.max(0,1-(t-SCH.flash-.15)/.5);
  const camUp=t>=SCH.th2;
  const yk=figure({who:'yukiU',x:60,y:640,s:1.0,arms:camUp?'cam':'hang',t,mood:'neutral',eyes:'n',lx:3,brow:camUp?'furrow':'neutral',mouth:speak('yuki',t),wet:false,tilt:0,blink:blinkAt(t,[SCH.s3+3.4])});
  const mg=figure({who:'mgr',x:mx,y:640,s:1.0,arms:'hang',t,flip:true,mood:'neutral',eyes:'n',lx:(t<SCH.s3+1.4)?-3:(t>=SCH.t3+D.t3*0.4?3:-2),brow:'furrow',mouth:speak('mgr',t),wet:false,op:1-gone,tilt:-2});
  const glow=(t>=SCH.flash&&t<SCH.flash+1.0)?`<ellipse cx="${mx}" cy="480" rx="${60+70*clamp((t-SCH.flash)/.5)}" ry="${120+110*clamp((t-SCH.flash)/.5)}" fill="url(#glowg)" opacity="${(1-clamp((t-SCH.flash)/1.0))}"/>`:'';
  let bg='';if(t<SCH.s3+1.35){const k=clamp((t-(SCH.s3+.8))/.55);bg=bag(167+(165-167)*k,540+(330-540)*k)}
  items=glow+mg+bg+yk;
  document.getElementById('cardSlot').style.display=(t>=SCH.flash+.1)?'block':'none';
 }else{
  lo.innerHTML='';lab.style.opacity=0;
  const hx=kf(t,[[SCH.hina_in0,450],[SCH.hina_in1,314]]);const hw=(t>SCH.hina_in0&&t<SCH.hina_in1)?(t-SCH.hina_in0)*10:undefined;
  const pt=t>=SCH.h1-.2;
  const yk=figure({who:'yukiU',x:60,y:640,s:1.0,arms:'hang',t,mood:'neutral',eyes:'n',lx:3,brow:'neutral',mouth:0,wet:false,blink:blinkAt(t,[SCH.s4+1.2,SCH.h2+1])});
  const hn=figure({who:'hina',x:hx,y:640,s:.98,arms:pt?'pointR':'hang',walk:hw,t,flip:true,mood:'smile',eyes:'n',lx:-3,brow:'neutral',mouth:speak('hina',t),wet:false,blink:blinkAt(t,[SCH.h1+1.4])});
  items=yk+hn;document.getElementById('cardSlot').style.display='block'}
 document.getElementById('charsBK').innerHTML=items;
 if(stage==='a')return {x:kf(t,[[SCH.s3,190],[SCH.s3+.6,185],[SCH.s3+2.2,190],[SCH.th2,190],[SCH.flash,215]]),y:400,z:kf(t,[[SCH.s3,1.0],[SCH.s3+.6,1.18],[SCH.s3+2.2,1.1],[SCH.t3,1.05],[SCH.flash-.5,1.5],[SCH.flash+.6,1.7],[SCH.s3_end,1.2]])};
 return {x:kf(t,[[SCH.s4,200],[SCH.h1,225],[SCH.s4_end,225]]),y:350,z:kf(t,[[SCH.s4,1.0],[SCH.h1,1.18],[SCH.s4_end,1.5]])}}
