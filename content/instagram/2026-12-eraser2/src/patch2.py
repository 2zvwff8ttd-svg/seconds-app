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
    newc="""const hairBack=pal.hairv==='c'?`<path d="M134 304 Q123 262 128 222 Q134 189 170 185 Q206 189 212 222 Q217 262 206 304 L188 300 Q191 278 192 252 Q170 240 148 252 Q149 278 152 300Z" fill="${pal.hair}" stroke="#1b2230" stroke-width="1.4" stroke-linejoin="round"/>`:'';
 const hair=pal.hairv==='c'?`<path d="M143 247 Q134 200 170 190 Q208 194 199 247 Q196 233 190 228 Q180 222 168 230 Q155 237 148 251 Q145 253 143 247Z" fill="${pal.hair}"/><path d="M199 247 Q196 233 190 228 Q180 222 168 230 Q155 237 148 251" stroke="#1b2230" stroke-width="1.4" fill="none" stroke-linecap="round"/><path d="M150 208 Q168 195 190 204" stroke="${pal.hairHi}" stroke-width="2.4" fill="none" opacity=".8" stroke-linecap="round"/><path d="M172 191 Q166 206 157 224" stroke="${pal.hairHi}" stroke-width="1.5" fill="none" opacity=".5" stroke-linecap="round"/>`"""
    js=js[:a]+newc+js[b:]
    # 後ろ髪を顔より先に描く(頭グループの最初)
    js=R("""<g transform="translate(${P.hx||0} ${(P.hy||0)+nodY}) rotate(${(P.tilt||0)+nod} 170 292)"><ellipse cx="141" cy="252\"""","""<g transform="translate(${P.hx||0} ${(P.hy||0)+nodY}) rotate(${(P.tilt||0)+nod} 170 292)">${hairBack}<ellipse cx="141" cy="252\"""")
    # 女性らしさ(pal.fem)
    js=R('let neck=`<path d="M158 266 L158 294 Q170 304 182 294 L182 266Z" fill="#d9b594" stroke="#1b2230" stroke-width="1.3"/>`','let neck=pal.fem?`<path d="M162 266 L162 294 Q170 301 178 294 L178 266Z" fill="#e3c3a2" stroke="#1b2230" stroke-width="1.3"/><path d="M158 300 L170 306 L182 300 L176 312 L170 308 L164 312Z" fill="#c98a98" stroke="#1b2230" stroke-width="1.1"/>`:`<path d="M158 266 L158 294 Q170 304 182 294 L182 266Z" fill="#d9b594" stroke="#1b2230" stroke-width="1.3"/>`')
    js=R('<path d="M141 242 Q139 280 170 292 Q201 280 199 242 Q199 208 170 206 Q141 208 141 242Z" fill="#ecccab" stroke="#1b2230" stroke-width="1.5"/>','<path d="${pal.fem?`M143 243 Q143 276 170 289 Q197 276 197 243 Q197 210 170 207 Q143 210 143 243Z`:`M141 242 Q139 280 170 292 Q201 280 199 242 Q199 208 170 206 Q141 208 141 242Z`}" fill="${pal.fem?`#f2d6bb`:`#ecccab`}" stroke="#1b2230" stroke-width="1.5"/>')
    js=R('<path d="${brow[0]}" stroke="${pal.hair}" stroke-width="2.4" fill="none"/><path d="${brow[1]}" stroke="${pal.hair}" stroke-width="2.4" fill="none"/>','<path d="${brow[0]}" stroke="${pal.hair}" stroke-width="${pal.fem?1.8:2.4}" fill="none"/><path d="${brow[1]}" stroke="${pal.hair}" stroke-width="${pal.fem?1.8:2.4}" fill="none"/>${pal.fem?`<path d="M149 254 L145 251 M191 254 L195 251 M150 256 L146 255 M190 256 L194 255" stroke="#17181d" stroke-width="1.8" stroke-linecap="round"/><ellipse cx="152" cy="273" rx="7" ry="4" fill="#f0a3a8" opacity=".35"/><ellipse cx="188" cy="273" rx="7" ry="4" fill="#f0a3a8" opacity=".35"/>`:``}')
    js=R('<g transform="translate(0 ${br}) rotate(${lean.toFixed(2)} 170 500)">${s}${bodyFill}${armsFront}${neck}${head}${umb}</g>','<g transform="translate(0 ${br}) rotate(${lean.toFixed(2)} 170 500)">${s}<g ${pal.fem?`transform="translate(170 0) scale(.9 1) translate(-170 0)"`:``}>${bodyFill}${armsFront}</g>${neck}${head}${umb}</g>')
    return js
