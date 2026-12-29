const SHAPES=[
 {cap:[46,20,28,26],neck:[52,44,16,10],body:'<rect x="20" y="54" width="80" height="104" rx="12"/>',hl:'M30 66 V146'},
 {cap:[48,30,24,22],neck:[53,50,14,10],body:'<circle cx="60" cy="110" r="48"/>',hl:'M28 92 A36 36 0 0 1 48 70'},
 {cap:[44,10,32,30],neck:[52,38,16,8],body:'<rect x="32" y="46" width="56" height="112" rx="9"/>',hl:'M41 58 V146'},
 {cap:[42,22,36,24],neck:[51,44,18,10],body:'<path d="M30 54 H90 L104 70 V146 Q104 158 92 158 H28 Q16 158 16 146 V70 Z"/>',hl:'M28 72 V144'}];
let BID=0;
const hsh=s=>{let h=0;for(const c of s)h=(h*31+c.charCodeAt(0))>>>0;return h};
const bottle=(p,css)=>{const s=SHAPES[hsh(p.n+p.b)%4],c=COL[p.f],id='g'+(BID++),[cx,cy,cw,ch]=s.cap,[nx,ny,nw,nh]=s.neck;
return `<svg viewBox="0 0 120 170" aria-hidden="true" style="${css}"><defs><linearGradient id="${id}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".9"/><stop offset=".45" stop-color="${c}" stop-opacity=".75"/><stop offset="1" stop-color="${c}"/></linearGradient><linearGradient id="${id}c" x1="0" x2="1"><stop offset="0" stop-color="#8A6A3A"/><stop offset=".35" stop-color="#E9D3A4"/><stop offset=".6" stop-color="#C29A5C"/><stop offset="1" stop-color="#7A5A2E"/></linearGradient></defs><ellipse cx="60" cy="162" rx="44" ry="4.5" fill="#2B2320" opacity=".10"/><g fill="url(#${id})" stroke="#fff" stroke-opacity=".8" stroke-width="1.5">${s.body}</g><path d="${s.hl}" stroke="#fff" stroke-width="5" stroke-linecap="round" fill="none" opacity=".55"/><rect x="${nx}" y="${ny}" width="${nw}" height="${nh}" fill="#D9C7A6"/><rect x="${cx}" y="${cy}" width="${cw}" height="${ch}" rx="3" fill="url(#${id}c)"/><rect x="44" y="106" width="32" height="18" rx="2" fill="#fff" opacity=".6"/></svg>`};
