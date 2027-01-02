{

const DATA=window.PERFUMES||[];
const TAG='';
const P=DATA;
const cntEl=document.getElementById('cnt');if(cntEl)cntEl.textContent=P.length;
const ICON={
floral:'<svg viewBox="0 0 48 48" aria-hidden="true"><g fill="var(--rose)"><circle cx="24" cy="14" r="7"/><circle cx="34" cy="22" r="7"/><circle cx="30" cy="34" r="7"/><circle cx="18" cy="34" r="7"/><circle cx="14" cy="22" r="7"/></g><circle cx="24" cy="25" r="5" fill="var(--amber)"/></svg>',
woody:'<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M24 4 L38 30 H10 Z" fill="var(--wood)"/><rect x="21" y="30" width="6" height="12" fill="var(--wood)"/></svg>',
sweet:'<svg viewBox="0 0 48 48" aria-hidden="true"><rect x="12" y="14" width="24" height="20" rx="10" fill="var(--amber)"/><path d="M12 24 L4 18 V30 Z M36 24 L44 18 V30 Z" fill="var(--amber)"/></svg>',
fresh:'<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M24 6 C32 18 36 24 36 30 A12 12 0 0 1 12 30 C12 24 16 18 24 6 Z" fill="var(--fresh)"/></svg>',
day:'<svg viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="9" fill="var(--amber)"/><g stroke="var(--amber)" stroke-width="3" stroke-linecap="round"><path d="M24 5v6M24 37v6M5 24h6M37 24h6M10 10l4 4M34 34l4 4M38 10l-4 4M14 34l-4 4"/></g></svg>',
evening:'<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M30 6 A18 18 0 1 0 42 30 A14 14 0 0 1 30 6 Z" fill="var(--ink)"/></svg>',
both:'<svg viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="16" fill="var(--amber)"/><path d="M24 8 A16 16 0 0 1 24 40 Z" fill="var(--ink)"/></svg>',
warm:'<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M8 40 C14 22 22 14 40 8 C36 26 28 36 8 40 Z" fill="var(--fresh)"/><path d="M8 40 L30 18" stroke="var(--bg)" stroke-width="2"/></svg>',
cold:'<svg viewBox="0 0 48 48" aria-hidden="true"><g stroke="var(--wood)" stroke-width="3" stroke-linecap="round"><path d="M24 6v36M8 15l32 18M8 33l32-18"/></g></svg>',
all:'<svg viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="16" fill="none" stroke="var(--ink)" stroke-width="3"/><path d="M24 8 A16 16 0 0 1 40 24 H24 Z" fill="var(--amber)"/></svg>',
b1:'<svg viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="15" fill="none" stroke="var(--ink)" stroke-width="2"/><text x="24" y="30" text-anchor="middle" font-size="16" font-weight="600" fill="var(--ink)">$</text></svg>',
b2:'<svg viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="15" fill="none" stroke="var(--ink)" stroke-width="2"/><text x="24" y="30" text-anchor="middle" font-size="15" font-weight="600" fill="var(--ink)">$$</text></svg>',
b3:'<svg viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="15" fill="none" stroke="var(--ink)" stroke-width="2"/><text x="24" y="29" text-anchor="middle" font-size="12" font-weight="600" fill="var(--ink)">$$$</text></svg>'
};
const FAMS=[
 {k:'floral',n:'Floral',c:'#F7A8C4',d:'Bouquets and petals, pretty and romantic',ax:[['Rose & peony','Rosy, petal-soft, a little powdery'],['White flowers','Jasmine, tuberose, orange blossom'],['Clean & airy','Soapy, sheer, close to the skin'],['Warm & sweet','Vanilla, honey, a cozy trail']]},
 {k:'amber',n:'Amber',sub:'Oriental',c:'#FFB36B',d:'Warm vanilla, spice and resin',ax:[['Vanilla & gourmand','Vanilla, caramel, coffee, praline'],['Spice & resin','Saffron, incense, tobacco, cinnamon'],['Soft','Smooth and easy to wear'],['Deep & smoky','Dark, rich and long-lasting']]},
 {k:'woody',n:'Woody',c:'#D9B48A',d:'Sandalwood, cedar, vetiver, grounded',ax:[['Creamy woods','Sandalwood and iris, soft and smooth'],['Dry & smoky','Vetiver, cedar, leather, smoke'],['Fresh','Crisp and outdoorsy'],['Warm','Cozy, ambery, enveloping']]},
 {k:'aromatic',n:'Aromatic',c:'#C3B6FF',d:'Lavender and herbs, classic and clean',ax:[['Herbal','Lavender, sage, mint, rosemary'],['Spicy','Pepper, cardamom, ginger'],['Fresh & bright','Clean and energetic'],['Sweet & warm','Tonka and vanilla on the finish']]},
 {k:'citrus',n:'Citrus',c:'#FFE27A',d:'Lemon, bergamot, orange, bright and sunny',ax:[['Zesty & bitter','Lemon, grapefruit, bergamot'],['Juicy & sweet','Orange, mandarin, a hint of honey'],['Light splash','Cologne-light, a quick lift'],['Warm & lasting','Citrus over woods, stays longer']]},
 {k:'aquatic',n:'Aquatic',c:'#8FE3E8',d:'Sea air and clean water, cool and fresh',ax:[['Sea & salt','Sea spray, salt, mineral air'],['Green & airy','Cucumber, melon, tea, lotus'],['Cool & light','Clean and breezy'],['Woody & warm','A deeper woody base']]},
 {k:'green',n:'Green',c:'#9BE39B',d:'Cut grass, leaves and tea, natural',ax:[['Leafy & sharp','Cut grass, galbanum, crushed leaves'],['Tea & fig','Green tea and fig, a softer green'],['Light & airy','Sheer and dewy'],['Earthy & deep','Moss, vetiver, damp earth']]},
 {k:'fruity',n:'Fruity',c:'#FF9A9A',d:'Berries, peach and pear, juicy and fun',ax:[['Berries & stone fruit','Raspberry, cherry, peach, blackcurrant'],['Crisp apple & pear','Apple and pear, bright and crunchy'],['Fresh & juicy','Light and playful'],['Sweet & candied','Syrupy, gourmand, almond']]}
];
const FK={};FAMS.forEach((f,i)=>{f.i=i;FK[f.k]=f});
const famName=k=>FK[k]?FK[k].n:'';
const starIc=c=>`<svg viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="15" fill="${c}" opacity=".28"/><path d="M24 5L26.2 21.8L43 24L26.2 26.2L24 43L21.8 26.2L5 24L21.8 21.8Z" fill="${c}"/><circle cx="24" cy="24" r="3.6" fill="#fff"/></svg>`;
const axIc=(dir,v,c)=>{const pt={l:[11,24],r:[37,24],b:[24,37],t:[24,11],m:[24,24]}[v];return `<svg viewBox="0 0 48 48" aria-hidden="true"><path d="${dir==='x'?'M6 24H42':'M24 6V42'}" stroke="var(--mut)" stroke-opacity=".5" stroke-width="2" stroke-dasharray="2 4"/><circle cx="${pt[0]}" cy="${pt[1]}" r="8" fill="${c}"/><circle cx="${pt[0]}" cy="${pt[1]}" r="2.6" fill="#fff"/></svg>`};
const QS=[
{k:'family',q:'Which scent world pulls you in?',o:()=>FAMS.map(f=>[f.k,f.n+(f.sub?` (${f.sub})`:''),f.d]),ic:v=>starIc(FK[v].c)},
{k:'x',q:a=>`Which kind of ${famName(a.family).toLowerCase()}?`,o:a=>{const x=FK[a.family].ax;return [['l',...x[0]],['r',...x[1]],['m','Somewhere in between','A little of both']]},ic:(v,a)=>axIc('x',v,FK[a.family].c)},
{k:'y',q:'And how should it feel?',o:a=>{const x=FK[a.family].ax;return [['b',...x[2]],['t',...x[3]],['m','In between','Not too much either way']]},ic:(v,a)=>axIc('y',v,FK[a.family].c)},
{k:'when',q:'Day or night?',o:[['day','Daytime','Office, errands, close quarters'],['evening','Evenings','Dinners, dates, going out'],['both','Both','One bottle for everything']],ic:v=>ICON[v]},
{k:'budget',q:'Roughly how much for a bottle?',o:[['1','Under $60','Great value picks'],['2','Up to $120','Designer houses'],['3','Open budget','Include niche and luxury']],ic:v=>ICON['b'+v]}
];
const val=(x,a)=>typeof x==='function'?x(a):x;
const COL={};FAMS.forEach(f=>COL[f.k]=f.c);
const TC={sweet:'var(--amber)',fresh:'var(--fresh)'};
const STR=['','light','moderate','bold'];
const PR=['','under $60','up to $120','luxury'];
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const cap=s=>s.charAt(0).toUpperCase()+s.slice(1);
const SHAPES=[
 {cap:[46,20,28,26],neck:[52,44,16,10],body:'<rect x="20" y="54" width="80" height="104" rx="12"/>',hl:'M30 66 V146'},
 {cap:[48,30,24,22],neck:[53,50,14,10],body:'<circle cx="60" cy="110" r="48"/>',hl:'M28 92 A36 36 0 0 1 48 70'},
 {cap:[44,10,32,30],neck:[52,38,16,8],body:'<rect x="32" y="46" width="56" height="112" rx="9"/>',hl:'M41 58 V146'},
 {cap:[42,22,36,24],neck:[51,44,18,10],body:'<path d="M30 54 H90 L104 70 V146 Q104 158 92 158 H28 Q16 158 16 146 V70 Z"/>',hl:'M28 72 V144'}];
let BID=0;
const hsh=s=>{let h=0;for(const c of s)h=(h*31+c.charCodeAt(0))>>>0;return h};
const bottle=(p,css)=>{const s=SHAPES[hsh(p.n+p.b)%4],c=COL[p.f],id='g'+(BID++),[cx,cy,cw,ch]=s.cap,[nx,ny,nw,nh]=s.neck;
return `<svg viewBox="0 0 120 170" aria-hidden="true" style="${css}"><defs><linearGradient id="${id}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".9"/><stop offset=".45" stop-color="${c}" stop-opacity=".75"/><stop offset="1" stop-color="${c}"/></linearGradient><linearGradient id="${id}c" x1="0" x2="1"><stop offset="0" stop-color="#8A6A3A"/><stop offset=".35" stop-color="#E9D3A4"/><stop offset=".6" stop-color="#C29A5C"/><stop offset="1" stop-color="#7A5A2E"/></linearGradient></defs><ellipse cx="60" cy="162" rx="44" ry="4.5" fill="#2B2320" opacity=".10"/><g fill="url(#${id})" stroke="#fff" stroke-opacity=".8" stroke-width="1.5">${s.body}</g><path d="${s.hl}" stroke="#fff" stroke-width="5" stroke-linecap="round" fill="none" opacity=".55"/><rect x="${nx}" y="${ny}" width="${nw}" height="${nh}" fill="#D9C7A6"/><rect x="${cx}" y="${cy}" width="${cw}" height="${ch}" rx="3" fill="url(#${id}c)"/><rect x="44" y="106" width="32" height="18" rx="2" fill="#fff" opacity=".6"/></svg>`};
// Real product images: set p.img to a licensed image URL (from the shop's affiliate product feed) and it replaces the drawn bottle.
const pic=(p,css)=>p.img?`<img src="${esc(p.img)}" alt="${esc(p.b+' '+p.n)}" loading="lazy">`:bottle(p,css);
const SHOPN={sephora:'Sephora',nordstrom:'Nordstrom',kierin:'Kierin NYC',future:'Future Society'};
const link=p=>p.buy||`https://www.sephora.com/search?keyword=${encodeURIComponent(p.b+' '+p.n)}`;
const join=a=>a.map(esc).join(', ');
const pyramid=p=>(p.top.length&&p.base.length)?`<div class="pyr"><div><b>Top</b><span>${join(p.top)}</span></div><div><b>Heart</b><span>${join(p.mid)}</span></div><div><b>Base</b><span>${join(p.base)}</span></div></div>`:`<div class="pyr"><div><b>Key notes</b><span>${join(p.notes)}</span></div></div>`;
const meta=(p,a)=>`${esc(p.b)}${p.c?' · '+esc(p.c):''} · ${famName(p.f)} · ${STR[p.s]} · ${PR[p.p]}${a&&p.p>+a.budget?' <span class="warn">· above your budget</span>':''}`;

let st={step:0,a:{}},lastTop=null,picked=null;
const qEl=document.getElementById('q'),rEl=document.getElementById('res');
const TX={l:-.6,r:.6,m:0},TY={b:-.6,t:.6,m:0};
function score(p,a){
 const F=FK[a.family],tx=TX[a.x]??0,ty=TY[a.y]??0,why=[];let s;
 if(p.f===a.family){
  s=10-5*Math.hypot(p.mx-tx,p.my-ty);why.push(F.n);
  if(a.x&&a.x!=='m'&&Math.sign(p.mx)===Math.sign(tx))why.push(F.ax[a.x==='l'?0:1][0]);
  if(a.y&&a.y!=='m'&&Math.sign(p.my)===Math.sign(ty))why.push(F.ax[a.y==='b'?2:3][0]);
 }else{const d=Math.min((FK[p.f].i-F.i+8)%8,(F.i-FK[p.f].i+8)%8);s=d===1?2:-6}
 if(a.when==='both'?(p.tod.includes('day')&&p.tod.includes('evening')):p.tod.includes(a.when)){s+=1.5;why.push(a.when==='day'?'Daytime':a.when==='evening'?'Evening':'Day to night')}
 if(a.when==='day'?p.s<=2:a.when==='evening'?p.s>=2:p.s===2)s+=1;
 if(p.p<=+a.budget){s+=2;why.push('In budget')}else s-=2.5*(p.p-+a.budget);
 return {p,s,why};
}

function drawQ(){
 rEl.hidden=true;
 const Q=QS[st.step],a=st.a,opts=val(Q.o,a);
 qEl.innerHTML=`<div class="steps" aria-hidden="true">${QS.map((_,i)=>`<i class="${i<=st.step?'on':''}"></i>`).join('')}</div>
 <div class="qtop"><span class="small">Question ${st.step+1} of ${QS.length}</span><button class="back" id="back" ${st.step?'':'hidden'}>← Back</button></div>
 <div class="q"><h2>${esc(val(Q.q,a))}</h2><div class="opts${opts.length>4?' many':''}">${opts.map(([v,t,s])=>`<button class="opt ${a[Q.k]===v?'sel':''}" data-v="${v}">${Q.ic(v,a)}<div><b>${esc(t)}</b><span>${esc(s)}</span></div></button>`).join('')}</div></div>`;
}

function drawR(){
 const a=st.a,F=FK[a.family];
 const list=P.map(p=>score(p,a)).sort((x,y)=>y.s-x.s);
 const [t,...rest]=list,alts=rest.slice(0,2);lastTop=t.p;window._alts=alts.map(r=>r.p);
 const prof=[F.n,a.x==='m'?'balanced':F.ax[a.x==='l'?0:1][0].toLowerCase(),a.y==='m'?'in between':F.ax[a.y==='b'?2:3][0].toLowerCase(),a.when==='both'?'day to night':a.when==='day'?'for daytime':'for evenings'].join(', ');
 qEl.innerHTML=`<div class="steps" aria-hidden="true">${QS.map(()=>'<i class="on"></i>').join('')}</div><p class="small" style="margin:0">All done. Your profile: <strong style="color:var(--ink)">${esc(prof)}</strong></p>`;
 rEl.innerHTML=`<h2>Your best match</h2>
 <div class="top"><div class="pic">${pic(t.p,'width:min(100%,220px);height:auto')}</div>
 <div class="txt"><h3>${esc(t.p.n)}</h3><p class="brand">${meta(t.p,a)}</p>
 <p style="margin:0;font-size:17px">${esc(t.p.d)}</p>
 ${pyramid(t.p)}
 <div class="chips">${t.why.map(w=>`<em>✓ ${esc(w)}</em>`).join('')}</div>
 <a class="cta" href="${link(t.p)}" target="_blank" rel="sponsored noopener">Check price at ${SHOPN[t.p.shop]}</a> ${t.p.pg?`<a class="more" href="${page(t.p)}" style="margin-left:14px">Full details →</a>`:''}
 ${t.p.smp?`<p style="margin:12px 0 0"><a class="more" href="${esc(t.p.smp)}" target="_blank" rel="sponsored noopener">Or try the sample set first →</a></p>`:""}
 <p class="tip">Not sure yet? Look for a travel size or sample first. Perfume changes on skin over a few hours.</p>
 <p class="src">${t.p.src?`Notes: <a href="${esc(t.p.src)}" target="_blank" rel="noopener">Scento</a>`:`Notes: ${esc(t.p.b)}`} · Shop links are affiliate links: we may earn a commission.</p></div></div>
 <h2 style="font-size:32px;margin-top:8px">Also worth trying</h2>
 <div class="alts">${alts.map(r=>`<div class="alt"><div class="pic">${pic(r.p,'width:70px;height:96px')}</div><div><h3>${esc(r.p.n)}</h3><p class="brand" style="margin:4px 0 8px">${meta(r.p,a)}</p><p style="margin:0 0 8px;font-size:15px">${esc(r.p.d)}</p><p class="small" style="margin:0 0 10px">Notes: ${join(r.p.notes.slice(0,6))}</p><a class="go" href="${link(r.p)}" target="_blank" rel="sponsored noopener">Check price at ${SHOPN[r.p.shop]} →</a> ${r.p.pg?`<a class="more" href="${page(r.p)}" style="margin-left:12px">Details</a>`:''}</div></div>`).join('')}</div>
 <div class="again"><a class="cta" href="#map" id="tomap">See it on the scent map</a><button class="ghost" id="restart">Start over</button><button class="ghost" id="edit">Change my last answer</button></div>`;
 rEl.hidden=false;
}
function draw(){st.step>=QS.length?drawR():drawQ()}

qEl.addEventListener('click',e=>{
 const o=e.target.closest('.opt');
 if(o){st.a[QS[st.step].k]=o.dataset.v;st.step++;draw();if(st.step>=QS.length)rEl.scrollIntoView({block:'start'});return}
 if(e.target.closest('#back')){st.step=Math.max(0,st.step-1);draw()}
});
rEl.addEventListener('click',e=>{
 if(e.target.closest('#tomap')){setTimeout(()=>{if(lastTop){openFam(lastTop.f,false);focusOn(lastTop,2.4)}},80)}
 if(e.target.closest('#restart')){st={step:0,a:{}};lastTop=null;window._alts=null;draw();document.getElementById('finder').scrollIntoView()}
 if(e.target.closest('#edit')){st.step=QS.length-1;draw();document.getElementById('finder').scrollIntoView()}
});

/* map */
const mapsvg=document.getElementById('mapsvg');
const SC=COL;
const sc=p=>SC[p.f];
function rng(seed){return()=>{seed=(seed*16807)%2147483647;return(seed-1)/2147483646}}
const calm=matchMedia('(prefers-reduced-motion: reduce)');
const page=p=>`perfumes/${p.id}.html`;
let Z={k:1,x:0,y:0},G=null,raf=0,view=null,flying=false;
const KMAX=8,LABEL_FROM=1.5;
const PX=p=>view?p.mx:p.wx,PY=p=>view?p.my:p.wy;
const shown=()=>P.map((p,i)=>i).filter(i=>!view||P[i].f===view);
const famhead=document.getElementById('famtitle'),mback=document.getElementById('mback'),hint=document.getElementById('hint'),pickEl=document.getElementById('pick');
function setHead(){
 if(view){const F=FK[view],n=P.filter(p=>p.f===view).length;famhead.innerHTML=`<b style="color:${F.c}">${esc(F.n)}</b>${F.sub?` <span>(${esc(F.sub)})</span>`:''} <span>· ${n} perfumes</span>`;mback.hidden=false;hint.textContent='Pinch or scroll to zoom'}
 else{famhead.innerHTML=`<b>Eight scent families</b> <span>· tap one to open</span>`;mback.hidden=true;hint.textContent='Tap a family to open its sky'}
 hint.style.opacity=1;
}
function drawMap(){
 if(!mapsvg.clientWidth)return;
 const W=mapsvg.clientWidth,H=mapsvg.clientHeight,sm=W<560,pd=Math.max(30,Math.min(64,W*.06));
 let X,Y,R=0,cx=W/2,cy=H/2;
 if(view){const top=sm?64:28,rt=sm?34:16;X=v=>pd+(v+1)/2*(W-2*pd-rt);Y=v=>pd+top+(1-(v+1)/2)*(H-2*pd-top)}
 else{R=Math.min(W,H-40)/2-(sm?72:92);cy=H/2+14;X=v=>cx+v*R;Y=v=>cy-v*R}
 G={W,H,pd,sm,X,Y,R,cx,cy};
 mapsvg.setAttribute('viewBox',`0 0 ${W} ${H}`);
 let o=`<defs><filter id="glow" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation="3.2"/></filter><radialGradient id="neb"><stop offset="0" stop-color="#C9A96E" stop-opacity=".22"/><stop offset="1" stop-color="#C9A96E" stop-opacity="0"/></radialGradient>${FAMS.map(f=>`<radialGradient id="h-${f.k}"><stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset=".12" stop-color="${f.c}" stop-opacity=".7"/><stop offset=".4" stop-color="${f.c}" stop-opacity=".16"/><stop offset="1" stop-color="${f.c}" stop-opacity="0"/></radialGradient><radialGradient id="n-${f.k}"><stop offset="0" stop-color="${f.c}" stop-opacity=".18"/><stop offset="1" stop-color="${f.c}" stop-opacity="0"/></radialGradient>`).join('')}<radialGradient id="h-hi"><stop offset="0" stop-color="#fff" stop-opacity="1"/><stop offset=".14" stop-color="#F3DDA8" stop-opacity=".8"/><stop offset=".45" stop-color="#E8D3A6" stop-opacity=".18"/><stop offset="1" stop-color="#E8D3A6" stop-opacity="0"/></radialGradient><linearGradient id="meteor" x1="1" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="1"/><stop offset="1" stop-color="#C8C2FF" stop-opacity="0"/></linearGradient><linearGradient id="mw" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9FB4FF" stop-opacity="0"/><stop offset=".5" stop-color="#C8C2FF" stop-opacity=".07"/><stop offset="1" stop-color="#9FB4FF" stop-opacity="0"/></linearGradient></defs>`;
 // fixed sky (does not zoom, gives depth)
 o+=`<ellipse cx="${W*.55}" cy="${H*.45}" rx="${W*.75}" ry="${H*.16}" transform="rotate(-24 ${W*.55} ${H*.45})" fill="url(#mw)" filter="url(#glow)"/>`;
 const r=rng(view?FK[view].i*97+5:42);for(let k=0;k<Math.round(W*H/1900);k++){const x=r()*W,y=r()*H,big=r()<.04,s=big?.9:r()*.75+.15,a=(big?.8:r()*.45+.1).toFixed(2);const tw=!big&&r()<.35;o+=`<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${s.toFixed(2)}" fill="#fff" opacity="${a}"${tw?` class="bt" style="--d:${(2+r()*4).toFixed(1)}s;animation-delay:-${(r()*5).toFixed(1)}s"`:''}/>`;if(big)o+=`<path d="M${x-5} ${y}L${x} ${y-.4}L${x+5} ${y}L${x} ${y+.4}ZM${x} ${y-5}L${x+.4} ${y}L${x} ${y+5}L${x-.4} ${y}Z" fill="#fff" opacity=".45"/>`}
 let w=`<g id="world">`;const ids=shown(),line=(a,b,op,col='#fff',wd=1,dash='')=>`<line x1="${X(PX(a)).toFixed(1)}" y1="${Y(PY(a)).toFixed(1)}" x2="${X(PX(b)).toFixed(1)}" y2="${Y(PY(b)).toFixed(1)}" stroke="${col}" stroke-opacity="${op}" stroke-width="${wd}"${dash?` stroke-dasharray="${dash}"`:''} vector-effect="non-scaling-stroke" pointer-events="none"/>`;
 let txt='';
 if(!view){
  // wheel: rings, sector glows, clickable sectors, a constellation per family
  w+=`<circle cx="${cx}" cy="${cy}" r="${R}" fill="none" stroke="#fff" stroke-opacity=".12" stroke-dasharray="2 6" vector-effect="non-scaling-stroke"/><circle cx="${cx}" cy="${cy}" r="${R*.5}" fill="none" stroke="#fff" stroke-opacity=".08" stroke-dasharray="2 6" vector-effect="non-scaling-stroke"/>`;
  FAMS.forEach(f=>{const a0=(f.i*45-22.5)*Math.PI/180,a1=(f.i*45+22.5)*Math.PI/180,am=f.i*Math.PI/4;
   w+=`<circle cx="${X(Math.sin(am)*.66)}" cy="${Y(Math.cos(am)*.66)}" r="${R*.42}" fill="url(#n-${f.k})" pointer-events="none"/>`;
   w+=`<line x1="${X(Math.sin(a0)*.2)}" y1="${Y(Math.cos(a0)*.2)}" x2="${X(Math.sin(a0)*1.02)}" y2="${Y(Math.cos(a0)*1.02)}" stroke="#fff" stroke-opacity=".07" vector-effect="non-scaling-stroke" pointer-events="none"/>`;
   const ro=1.16,ri=.12;w+=`<path class="famw" data-f="${f.k}" d="M${X(Math.sin(a0)*ri)} ${Y(Math.cos(a0)*ri)}L${X(Math.sin(a0)*ro)} ${Y(Math.cos(a0)*ro)}A${R*ro} ${R*ro} 0 0 1 ${X(Math.sin(a1)*ro)} ${Y(Math.cos(a1)*ro)}L${X(Math.sin(a1)*ri)} ${Y(Math.cos(a1)*ri)}Z" fill="#fff" fill-opacity="0"/>`;
   const g=P.filter(p=>p.f===f.k).sort((a,b)=>b.s-a.s||a.n.localeCompare(b.n)),left=g.slice(1),path=[g[0]];
   while(left.length){const a=path[path.length-1];let bi=0,bd=1e9;left.forEach((q,k)=>{const d=Math.hypot(q.wx-a.wx,q.wy-a.wy);if(d<bd){bd=d;bi=k}});const q=left.splice(bi,1)[0];if(bd<.3)w+=line(a,q,.2);path.push(q)}
   const lx=X(Math.sin(am)*1.17),ly=Y(Math.cos(am)*1.17)+5,n=g.length;
   txt+=`<text class="mv fl" data-f="${f.k}" data-x="${lx.toFixed(1)}" data-y="${ly.toFixed(1)}" text-anchor="middle" tabindex="0" role="button" aria-label="Open ${f.n}, ${n} perfumes" font-family="'Cormorant Garamond',serif" font-style="italic" font-size="${sm?18:26}" fill="${f.c}">${f.n}<tspan font-family="Inter,sans-serif" font-style="normal" font-size="${sm?10:12}" fill="#C9C3DC" dx="5">${n}</tspan></text>`});
  txt+=`<text class="mv" data-x="${cx}" data-y="${cy-6}" text-anchor="middle" font-size="${sm?10:11}" letter-spacing=".12em" fill="#C9A96E" opacity=".8">LIGHT</text><text class="mv" data-x="${cx}" data-y="${cy+9}" text-anchor="middle" font-size="${sm?9:10}" fill="#C9C3DC" opacity=".6">centre</text>`;
 }else{
  const F=FK[view],qw=(W-2*pd)/2,qh=(H-2*pd)/2;
  [[-.45,.45,.9],[.5,.4,.7],[-.4,-.5,.6],[.45,-.45,.75]].forEach(([vx,vy,op])=>{w+=`<ellipse cx="${X(vx)}" cy="${Y(vy)}" rx="${qw*.75}" ry="${qh*.7}" fill="url(#n-${view})" opacity="${op}" pointer-events="none"/>`});
  {const g=ids.map(i=>P[i]).sort((a,b)=>b.s-a.s||a.n.localeCompare(b.n)),left=g.slice(1),path=[g[0]];while(left.length){const a=path[path.length-1];let bi=0,bd=1e9;left.forEach((q,k)=>{const d=Math.hypot(q.mx-a.mx,q.my-a.my);if(d<bd){bd=d;bi=k}});const q=left.splice(bi,1)[0];if(bd<.55)w+=line(a,q,.13);path.push(q)}}
  w+=`<line x1="${pd}" y1="${Y(0)}" x2="${W-pd}" y2="${Y(0)}" stroke="#fff" stroke-opacity=".14" stroke-dasharray="2 6" vector-effect="non-scaling-stroke"/><line x1="${X(0)}" y1="${Y(1)}" x2="${X(0)}" y2="${Y(-1)}" stroke="#fff" stroke-opacity=".14" stroke-dasharray="2 6" vector-effect="non-scaling-stroke"/>`;
  if(st.step>=QS.length&&st.a.family===view)w+=`<ellipse cx="${X(TX[st.a.x]??0)}" cy="${Y(TY[st.a.y]??0)}" rx="${qw*.5}" ry="${qh*.48}" fill="url(#neb)" pointer-events="none"/>`;
  const byB={};ids.forEach(i=>(byB[P[i].b]=byB[P[i].b]||[]).push(P[i]));
  Object.values(byB).forEach(g=>{for(let k=1;k<g.length;k++)if(Math.hypot(g[k].mx-g[k-1].mx,g[k].my-g[k-1].my)<.9)w+=line(g[k-1],g[k],.22)});
  if(lastTop&&window._alts&&lastTop.f===view)window._alts.filter(q=>q.f===view).forEach(q=>{w+=line(lastTop,q,.75,'#E8D3A6',1.2,'3 4')});
  const a=F.ax;
  txt+=[['← '+a[0][0],pd,Y(0)+20,'start'],[a[1][0]+' →',W-pd,Y(0)+20,'end'],['↑ '+a[3][0],X(0)+8,Y(1)-10,'start'],['↓ '+a[2][0],X(0)+8,Y(-1)+22,'start']].map(([t,x,y,an])=>`<text class="mv" data-x="${x}" data-y="${y}" text-anchor="${an}" font-size="${sm?11:13}" fill="#C9A96E">${esc(t)}</text>`).join('');
 }
 w+=`</g>`;o+=w+txt;
 // stars, drawn at the origin and moved by place()
 const rr=rng(7);let stars='',labels='';
 ids.forEach(i=>{const p=P[i],hi=i===picked||p===lastTop,big=!!view,core=(sm?.9:1.1)+p.s*(sm?.45:.55)+(hi?.6:0)+(big?.35:0),halo=core*(hi?9:6.5),L=(hi?26:p.s>=3?13:p.s===2?8:big?6:0)*(sm?.7:1),dl=(rr()*4).toFixed(2);
  const spk=hi?' class="hisp"':` class="sp" style="--d:${(2.6+rr()*3).toFixed(1)}s;animation-delay:-${(rr()*5).toFixed(1)}s"`;
  const spike=L?`<path${spk} pointer-events="none" d="M${-L} 0L0 -.55L${L} 0L0 .55ZM0 ${-L}L.55 0L0 ${L}L-.55 0Z" fill="${hi?'#FFF3D6':'#fff'}" opacity="${hi?.9:.55}"/>`:'';
  const ring=hi?`<circle pointer-events="none" r="${core*4.2}" fill="none" stroke="#E8D3A6" stroke-opacity=".7" stroke-width=".8"/>`:'';
  stars+=`<g class="dot" data-i="${i}" tabindex="0" role="button" aria-label="${esc(p.n)} by ${esc(p.b)}"><circle r="${sm?13:12}" fill="transparent"/><circle r="${halo}" fill="url(#h-${hi?'hi':p.f})" pointer-events="none" class="hl ${calm.matches||hi?'':'tw'}" style="animation-delay:-${dl}s"/>${spike}${ring}<circle class="core" r="${core}" fill="#fff" pointer-events="none"/></g>`;
  labels+=`<text class="lb${hi?' hi':''}" data-i="${i}" font-size="${sm?11:12}" font-weight="${hi?600:400}" fill="${hi?'#F5E6C4':'#E9E4F5'}" fill-opacity="${hi?1:.78}" letter-spacing=".02em" pointer-events="none" opacity="0">${esc(p.n+(p===lastTop?' ★':''))}</text>`});
 mapsvg.innerHTML=o+stars+labels;
 place();
}
function place(){
 if(!G)return;const {W,H,X,Y}=G,{k,x,y}=Z;
 mapsvg.querySelector('#world').setAttribute('transform',`matrix(${k} 0 0 ${k} ${x} ${y})`);
 mapsvg.querySelectorAll('.mv').forEach(t=>{const tx=+t.dataset.x*k+x,ty=+t.dataset.y*k+y;t.setAttribute('x',tx);t.setAttribute('y',ty);if(view)t.setAttribute('opacity',ty<62&&tx<W*.6?0:1)});
 const pos={};shown().forEach(i=>{pos[i]=[X(PX(P[i]))*k+x,Y(PY(P[i]))*k+y]});
 mapsvg.querySelectorAll('.dot').forEach(g=>{const [sx,sy]=pos[+g.dataset.i];g.setAttribute('transform',`translate(${sx.toFixed(1)} ${sy.toFixed(1)})`)});
 // names: only when zoomed in, never overlapping, strongest stars first
 const lbs=[...mapsvg.querySelectorAll('.lb')],boxes=[],fs=G.sm?11:12;
 mapsvg.querySelectorAll('.fl').forEach(t=>{const bw=t.textContent.length*(G.sm?9:13);boxes.push([+t.getAttribute('x')-bw/2,+t.getAttribute('y')-(G.sm?16:22),+t.getAttribute('x')+bw/2,+t.getAttribute('y')+4])});
 lbs.sort((a,b)=>(b.classList.contains('hi')-a.classList.contains('hi'))||(P[+b.dataset.i].s-P[+a.dataset.i].s));
 lbs.forEach(t=>{const i=+t.dataset.i,[sx,sy]=pos[i],hi=t.classList.contains('hi'),w=t.textContent.length*fs*.56,left=sx>W*.7;
  const bx=left?sx-12-w:sx+12,b=[bx-3,sy-fs*.8,bx+w+3,sy+fs*.5];
  const inView=sx>4&&sx<W-4&&sy>8&&sy<H-8&&(left?bx>2:bx+w<W-60);
  const ok=!flying&&(hi||(k>=LABEL_FROM&&inView&&!boxes.some(q=>!(b[2]<q[0]||b[0]>q[2]||b[3]<q[1]||b[1]>q[3]))));
  t.setAttribute('x',left?sx-12:sx+12);t.setAttribute('y',sy+4);t.setAttribute('text-anchor',left?'end':'start');
  t.setAttribute('opacity',ok?1:0);if(ok)boxes.push(b)});
 mapsvg.style.touchAction=k>1.01?'none':'pan-y';
}
const schedule=()=>{if(!raf)raf=requestAnimationFrame(()=>{raf=0;place()})};
function clampPan(){const {W,H}=G;Z.x=Math.min(0,Math.max(W-W*Z.k,Z.x));Z.y=Math.min(0,Math.max(H-H*Z.k,Z.y))}
function zoomAt(px,py,f){if(!G||flying)return;const k2=Math.max(1,Math.min(KMAX,Z.k*f));Z.x=px-(px-Z.x)*(k2/Z.k);Z.y=py-(py-Z.y)*(k2/Z.k);Z.k=k2;clampPan();schedule();hint.style.opacity=0}
function focusOn(p,k){if(!G)return;Z.k=k;Z.x=G.W/2-G.X(PX(p))*k;Z.y=G.H/2-G.Y(PY(p))*k;clampPan();schedule()}
function resetPick(){picked=null;pickEl.innerHTML=`<p class="empty">${view?'Tap a star to see its notes. Zoom in to see names.':'Tap a family on the wheel to open its own star map.'}</p>`}
function openFam(k,anim=true,then){
 if(view===k){then&&then();return}
 const go=()=>{flying=false;view=k;Z={k:1,x:0,y:0};resetPick();drawMap();setHead();mapsvg.style.opacity='';then&&then()};
 if(!anim||calm.matches||!G||view){go();return}
 const f=FK[k],am=f.i*Math.PI/4,tx=G.X(Math.sin(am)*.62),ty=G.Y(Math.cos(am)*.62),from={...Z},k2=3.2,to={k:k2,x:G.W/2-tx*k2,y:G.H/2-ty*k2},t0=performance.now(),dur=560;
 flying=true;hint.style.opacity=0;
 const step=t=>{const u=Math.min(1,(t-t0)/dur),e=u*u*(3-2*u);Z={k:from.k+(to.k-from.k)*e,x:from.x+(to.x-from.x)*e,y:from.y+(to.y-from.y)*e};place();mapsvg.style.opacity=String(1-Math.max(0,(u-.5)/.5));
  if(u<1)requestAnimationFrame(step);else{go();mapsvg.animate?.([{opacity:0,transform:'scale(.9)'},{opacity:1,transform:'none'}],{duration:480,easing:'cubic-bezier(.2,.7,.2,1)'})}};
 requestAnimationFrame(step);
}
function closeFam(){if(!view)return;view=null;Z={k:1,x:0,y:0};resetPick();drawMap();setHead();if(!calm.matches)mapsvg.animate?.([{opacity:0,transform:'scale(1.15)'},{opacity:1,transform:'none'}],{duration:480,easing:'cubic-bezier(.2,.7,.2,1)'})}
mback.addEventListener('click',closeFam);
const local=e=>{const r=mapsvg.getBoundingClientRect();return [e.clientX-r.left,e.clientY-r.top]};
mapsvg.addEventListener('wheel',e=>{e.preventDefault();const [px,py]=local(e);zoomAt(px,py,Math.exp(-e.deltaY*(e.ctrlKey?.01:.0018)))},{passive:false});
mapsvg.addEventListener('dblclick',e=>{if(e.target.closest('.dot,.famw,.fl'))return;const [px,py]=local(e);zoomAt(px,py,2)});
const ptr=new Map();let drag=null,moved=0,pinch=null;
mapsvg.addEventListener('pointerdown',e=>{ptr.set(e.pointerId,local(e));moved=0;
 if(ptr.size===1)drag={p:local(e),x:Z.x,y:Z.y};
 if(ptr.size===2){const [a,b]=[...ptr.values()];pinch={d:Math.hypot(a[0]-b[0],a[1]-b[1]),k:Z.k};drag=null}});
mapsvg.addEventListener('pointermove',e=>{if(!ptr.has(e.pointerId))return;const p=local(e);ptr.set(e.pointerId,p);
 if(pinch&&ptr.size===2){const [a,b]=[...ptr.values()],d=Math.hypot(a[0]-b[0],a[1]-b[1]);zoomAt((a[0]+b[0])/2,(a[1]+b[1])/2,(pinch.k*d/pinch.d)/Z.k);moved=99;return}
 if(drag&&Z.k>1.01&&!flying){const dx=p[0]-drag.p[0],dy=p[1]-drag.p[1];moved=Math.max(moved,Math.hypot(dx,dy));if(moved>4){Z.x=drag.x+dx;Z.y=drag.y+dy;clampPan();schedule();mapsvg.classList.add('dragging');if(!mapsvg.hasPointerCapture(e.pointerId))mapsvg.setPointerCapture(e.pointerId)}}});
const endPtr=e=>{ptr.delete(e.pointerId);if(ptr.size<2)pinch=null;if(!ptr.size){drag=null;mapsvg.classList.remove('dragging')}};
mapsvg.addEventListener('pointerup',endPtr);mapsvg.addEventListener('pointercancel',endPtr);
document.getElementById('zin').addEventListener('click',()=>zoomAt(G.W/2,G.H/2,1.6));
document.getElementById('zout').addEventListener('click',()=>zoomAt(G.W/2,G.H/2,1/1.6));
document.getElementById('zreset').addEventListener('click',()=>{Z={k:1,x:0,y:0};schedule()});
function showPick(i){picked=i;const p=P[i];drawMap();pickEl.innerHTML=`<p class="fam" style="color:${COL[p.f]}">${esc(famName(p.f))}</p><h3>${esc(p.n)}</h3><p class="brand" style="margin:6px 0 10px">${meta(p)}</p><p style="margin:0;font-size:15px">${esc(p.d)}</p>${pyramid(p)}${p.pg?`<p style="margin:0 0 10px"><a class="go" href="${page(p)}">Full details →</a></p>`:''}<p style="margin:0 0 10px"><a class="go" href="${link(p)}" target="_blank" rel="sponsored noopener">Check price at ${SHOPN[p.shop]}</a></p><p class="src" style="margin:0">Notes: <a href="${esc(p.src)}" target="_blank" rel="noopener">Scento</a></p>`;if(innerWidth<=940)pickEl.scrollIntoView({block:'nearest'})}
const act=t=>{const g=t.closest('.dot');if(g){const i=+g.dataset.i;view?showPick(i):openFam(P[i].f,true,()=>showPick(i));return true}
 const f=t.closest('.famw,.fl');if(f&&!view){openFam(f.dataset.f);return true}return false};
mapsvg.addEventListener('click',e=>{if(moved>4||flying)return;act(e.target)});
mapsvg.addEventListener('keydown',e=>{if((e.key==='Enter'||e.key===' ')&&act(e.target))e.preventDefault()});
document.getElementById('mapbox').addEventListener('keydown',e=>{if(e.key==='Escape'&&view){closeFam();mback.focus?.()}});
const mapRO=new ResizeObserver(()=>{if(flying)return;Z={k:1,x:0,y:0};drawMap()});mapRO.observe(mapsvg);
setHead();resetPick();
calm.addEventListener?.('change',drawMap);
let mapOn=false;new IntersectionObserver(es=>{mapOn=es[0].isIntersecting}).observe(document.getElementById('mapbox'));
const live=()=>!calm.matches&&mapOn&&!document.hidden;
const sparkle=setInterval(()=>{if(!live())return;const hs=mapsvg.querySelectorAll('.dot .hl:not(.flash)');if(!hs.length)return;const h=hs[Math.floor(Math.random()*hs.length)];h.classList.add('flash');h.addEventListener('animationend',()=>h.classList.remove('flash'),{once:true})},700);
const meteor=setInterval(()=>{if(!live()||Math.random()<.45)return;const W=mapsvg.clientWidth,H=mapsvg.clientHeight;if(!W)return;
 const x=W*(.15+Math.random()*.7),y=H*(.05+Math.random()*.35),len=90+Math.random()*120,dx=len*.85,dy=len*.5;
 const ns='http://www.w3.org/2000/svg',l=document.createElementNS(ns,'line');
 l.setAttribute('x1',x);l.setAttribute('y1',y);l.setAttribute('x2',x-dx);l.setAttribute('y2',y+dy);l.setAttribute('stroke','url(#meteor)');l.setAttribute('stroke-width','1.4');l.setAttribute('stroke-linecap','round');l.setAttribute('class','shoot');l.style.setProperty('--len',len);
 mapsvg.appendChild(l);l.addEventListener('animationend',()=>l.remove(),{once:true})},4200);

/* list */
const fb=document.getElementById('fBrand');
[...new Set(P.map(p=>p.b))].sort((a,b)=>a.localeCompare(b)).forEach(b=>{const o=document.createElement('option');o.value=b;o.textContent=b;fb.appendChild(o)});
const F=['fQ','fFam','fTaste','fPrice','fBrand','fSort'].map(id=>document.getElementById(id));
const cp=s=>s?s[0].toUpperCase()+s.slice(1):s;
const bar=(a,b,v)=>`<div class="bal"><span>${esc(a)}</span><i><b style="left:${Math.round(4+v*92)}%"></b></i><span>${esc(b)}</span></div>`;
const bal=p=>{const x=FK[p.f].ax;return `<div class="bals"><p class="pch">Balance</p>${bar(x[0][0],x[1][0],(p.mx+.86)/1.72)}${bar(x[2][0],x[3][0],(p.my+.86)/1.72)}${bar('Light','Bold',(p.s-1)/2)}<p class="pcwhen">${p.tod.map(cp).join(' · ')} &nbsp;|&nbsp; ${p.se.map(cp).join(', ')}</p></div>`};
let LIM=24;const PRS=['','Under $60','Up to $120','Luxury'];
document.addEventListener('click',ev=>{const o=ev.target.closest('.pcopen'),x=ev.target.closest('.pcx');if(!o&&!x)return;const c=ev.target.closest('.pc'),ov=c.querySelector('.pcover'),b=c.querySelector('.pcopen');if(o){document.querySelectorAll('.pc .pcover:not([hidden])').forEach(e=>{e.hidden=true;e.closest('.pc').querySelector('.pcopen').setAttribute('aria-expanded','false')});ov.hidden=false;b.setAttribute('aria-expanded','true');ov.querySelector('.pcx').focus()}else{ov.hidden=true;b.setAttribute('aria-expanded','false');b.focus()}});
document.addEventListener('keydown',ev=>{if(ev.key==='Escape'){const ov=document.querySelector('.pc .pcover:not([hidden])');if(ov)ov.querySelector('.pcx').click()}});
let LASTNC=0;addEventListener('resize',()=>{const n=innerWidth<=700?2:3;if(LASTNC&&n!==LASTNC)drawList(true)});function drawList(keep){if(!keep)LIM=24;
 const [q,fam,tas,pr,br,so]=F.map(e=>e.value);const ql=q.trim().toLowerCase();
 let l=P.filter(p=>(!fam||p.f===fam)&&(!tas||p.t===tas)&&(!pr||p.p===+pr)&&(!br||p.b===br)&&(!ql||(p.n+' '+p.b+' '+p.notes.join(' ')).toLowerCase().includes(ql)));
 const by={pa:(a,b)=>a.p-b.p||a.n.localeCompare(b.n),pd:(a,b)=>b.p-a.p||a.n.localeCompare(b.n),b:(a,b)=>a.b.localeCompare(b.b)||a.n.localeCompare(b.n),n:(a,b)=>a.n.localeCompare(b.n),s:(a,b)=>a.s-b.s||a.n.localeCompare(b.n),sw:(a,b)=>(b.t==='sweet')-(a.t==='sweet')||b.s-a.s||a.n.localeCompare(b.n),fr:(a,b)=>(b.t==='fresh')-(a.t==='fresh')||a.s-b.s||a.n.localeCompare(b.n),f:(a,b)=>FK[a.f].i-FK[b.f].i||a.n.localeCompare(b.n)}[so];
 l.sort(by);
 document.getElementById('count').textContent=`Showing ${l.length} of ${P.length}`;
 const NC=innerWidth<=700?2:3,cards=l.slice(0,LIM).map(p=>{const u=p.pg?page(p):link(p),ext=p.pg?'':' target="_blank" rel="sponsored noopener"';return `<article class="pc"><a class="pcimg" href="${u}"${ext} tabindex="-1" aria-hidden="true">${pic(p,'width:58%;height:auto')}</a><div class="pcb"><p class="pcbr">${esc(p.b)}</p><h3><a href="${u}"${ext}>${esc(p.n)}</a></h3><p class="pctag">${esc(p.tag)}</p><button class="pcopen" type="button" aria-expanded="false">Details <span aria-hidden="true">+</span></button><div class="pcover" hidden><button class="pcx" type="button" aria-label="Close details">×</button><p class="pcotitle">${esc(p.n)}</p>${pyramid(p)}${bal(p)}${p.pg?`<a class="pcfull" href="${page(p)}">Full page →</a>`:''}</div><a class="pcbuy" href="${link(p)}" target="_blank" rel="sponsored noopener">Check price</a></div></article>`});const cols=Array.from({length:NC},()=>[]);cards.forEach((c,i)=>cols[i%NC].push(c));document.getElementById('rows').innerHTML=l.length?cards.join('')+(l.length>LIM?`<p class="more-wrap"><button class="ghost" id="morebtn">Show more</button></p>`:''):`<p>No perfumes match. Try another note or clear a filter.</p>`;
 const mb=document.getElementById('morebtn');if(mb)mb.onclick=()=>{LIM+=24;drawList(true)};LASTNC=NC;
}
F.forEach(e=>e.addEventListener(e.tagName==='INPUT'?'input':'change',drawList));


const start=d=>{if(d&&typeof d.step==='number'&&d.a)st=d;draw();drawList();drawMap()};
const ro=new IntersectionObserver(es=>es.forEach(x=>{if(x.isIntersecting){x.target.classList.add('in');ro.unobserve(x.target)}}),{threshold:.15});document.querySelectorAll('.reveal').forEach(el=>calm.matches?el.classList.add('in'):ro.observe(el));
window.claude?.hot?.snapshot?.(()=>st);
window.claude?.hot?.ready?window.claude.hot.ready(start):start(window.claude?.hot?.data??{});

}
