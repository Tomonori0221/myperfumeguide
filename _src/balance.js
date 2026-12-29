const cp=s=>s?s[0].toUpperCase()+s.slice(1):s;
const bar=(a,b,v)=>`<div class="bal"><span>${esc(a)}</span><i><b style="left:${Math.round(4+v*92)}%"></b></i><span>${esc(b)}</span></div>`;
const bal=p=>{const x=FK[p.f].ax;return `<div class="bals"><p class="pch">Balance</p>${bar(x[0][0],x[1][0],p.mx)}${bar(x[2][0],x[3][0],p.my)}${bar('Light','Bold',(p.s-1)/2)}<p class="pcwhen">${p.tod.map(cp).join(' · ')} &nbsp;|&nbsp; ${p.se.map(cp).join(', ')}</p></div>`};
let LIM=24;const PRS=['','Under $60','Up to $120','Luxury'];
