# make_ep2.py から読み込まれる追加パッチ(人物描画・場面ロジックの修正)
def patch_js(js):
    R=lambda a,b: (js.count(a)>=1 or (_ for _ in ()).throw(Exception('missing: '+a[:60]))) and js.replace(a,b,1)
    # 手の円は hand!==0 のときだけ描く
    js=R("""s+=`<circle cx="${hx}" cy="${hy}" r="9.5" fill="#ecccab" stroke="#1b2230" stroke-width="1.3"/>`;return {s,hx,hy}}""","""if(hand!==0)s+=`<circle cx="${hx}" cy="${hy}" r="9.5" fill="#ecccab" stroke="#1b2230" stroke-width="1.3"/>`;return {s,hx,hy}}""")
    # カメラは「袖」ではなく「手」で持つ: 袖 → カメラ → 手(指)の順に描く
    js=R("""else if(P.arms==='cam'){const a=arm(124,306,15,120,pal.jarm,1,1),b=arm(216,306,-15,-120,pal.jarm2,1);armsFront=a.s+b.s}""",
"""else if(P.arms==='cam'){const a=arm(124,306,-5,134.7,pal.jarm,0,1),b=arm(216,306,5,-134.7,pal.jarm2,0);
  const camSvg=`<g transform="translate(170 322)"><rect x="-23" y="-15" width="46" height="30" rx="5" fill="#e9e4d6" stroke="#8d887a" stroke-width="1.3"/><circle cx="7" cy="0" r="9" fill="#222831" stroke="#5b616c" stroke-width="1.3"/><circle cx="5" cy="-2.5" r="2.2" fill="#fff" opacity=".8"/><rect x="-17" y="-11" width="10" height="5" fill="#9aa0aa"/></g>`;
  const hands=`<g stroke="#1b2230" stroke-width="1.3" fill="#ecccab"><ellipse cx="156" cy="328" rx="10" ry="8"/><path d="M149 323 q-3 -9 5 -10" fill="none"/><ellipse cx="184" cy="328" rx="10" ry="8"/><path d="M191 323 q3 -9 -5 -10" fill="none"/></g>`;
  armsFront=a.s+b.s+camSvg+hands}""")
    # 座っている人物は影を描かない
    js=R("""let s=`<ellipse cx="168" cy="532" rx="60" ry="7" fill="#000" opacity=".2"/>`+(P.cut?'':legs);""","""let s=(P.cut?'':`<ellipse cx="168" cy="532" rx="60" ry="7" fill="#000" opacity=".2"/>`+legs);""")
    # かなでの髪: 肩までの髪を顔の後ろ(後ろ髪)と、顔の横の髪、斜めの前髪で描く
    a=js.index("const hair=pal.hairv==='c'?`");b=js.index(":pal.hairv==='a'?`",a)
    newc="""const hairBack=pal.hairv==='c'?`<path d="M133 236 Q125 282 135 300 Q170 312 205 300 Q215 282 207 236 Q170 256 133 236Z" fill="${pal.hair}" stroke="#1b2230" stroke-width="1.4" stroke-linejoin="round"/>`:'';
 const hair=pal.hairv==='c'?`<path d="M140 248 Q130 198 170 188 Q211 192 203 248 Q201 234 194 228 Q182 220 168 229 Q154 236 147 250 Q143 254 140 248Z" fill="${pal.hair}" stroke="#1b2230" stroke-width="1.4" stroke-linejoin="round"/><path d="M140 246 Q137 262 141 276 L146 274 Q144 262 146 248Z" fill="${pal.hair}"/><path d="M202 246 Q205 262 201 276 L196 274 Q198 262 196 248Z" fill="${pal.hair}"/><path d="M150 208 Q168 194 190 204" stroke="${pal.hairHi}" stroke-width="2.4" fill="none" opacity=".8" stroke-linecap="round"/><path d="M172 190 Q166 206 156 224" stroke="${pal.hairHi}" stroke-width="1.5" fill="none" opacity=".5" stroke-linecap="round"/>`"""
    js=js[:a]+newc+js[b:]
    # 後ろ髪を顔より先に描く(頭グループの最初)
    js=R("""<g transform="translate(${P.hx||0} ${(P.hy||0)+nodY}) rotate(${(P.tilt||0)+nod} 170 292)"><ellipse cx="141" cy="252\"""","""<g transform="translate(${P.hx||0} ${(P.hy||0)+nodY}) rotate(${(P.tilt||0)+nod} 170 292)">${hairBack}<ellipse cx="141" cy="252\"""")
    return js
