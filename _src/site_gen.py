"""My Perfume Guide static site generator.
Writes a GitHub Pages-ready site to OUT: index.html (long scroll: finder, star map, list),
perfumes/<id>.html (one page per perfume), about.html, 404.html, sitemap.xml, robots.txt.
"""
import html, json, math, os, re, shutil

OUT = os.environ.get('SITE_OUT') or os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))  # the site folder (parent of _src/)
SITE_URL = 'https://myperfumeguide.com/'   # the site's real address
# Affiliate links. Every perfume on the site is sold at one of these shops: Sephora and Nordstrom (Rakuten Advertising) or, through Awin, KIERIN NYC (add_kierin.py) and Future Society (add_future_society.py).
# After your Rakuten publisher account is approved for a shop, paste your publisher ID below. Leave it empty to link straight to the shop.
RAKUTEN_ID = ''                    # your Rakuten publisher ID (the 'id=' value in your Rakuten links)
SHOPS = {
    'sephora':   {'name': 'Sephora',   'mid': '2417', 'search': 'https://www.sephora.com/search?keyword={q}'},    # check the mid in your Rakuten dashboard
    'nordstrom': {'name': 'Nordstrom', 'mid': '1237', 'search': 'https://www.nordstrom.com/sr?keyword={q}'},
}
AWIN_ID = '3205652'               # your Awin publisher ID
AWIN_SHOPS = {'kierin': {'name': 'Kierin NYC', 'mid': '90239', 'sample': 'https://kierin-nyc.com/products/discovery-perfume-sample-set-of-6'},
              'future': {'name': 'Future Society', 'mid': '125890', 'sample': 'https://wearefuturesociety.com/products/discovery-set-01',
                         'in_sample': ['solar-canopy', 'wandering-rain', 'cloud-reverie', 'floating-forest', 'haunted-rose']}}   # the set holds only these five   # approved Awin advertisers
SHOPS.update(AWIN_SHOPS)
TAG = ''
BUILD = os.path.dirname(os.path.abspath(__file__))

e = lambda s: html.escape(str(s), quote=True)
data = json.load(open(os.path.join(BUILD, 'perfumes.json')))
KEEP = ['shop','id','n','b','c','f','t','mx','my','wx','wy','s','p','se','tod','top','mid','base','notes','d','src','img']
data = [{**{k: p[k] for k in KEEP}, **({'url': p['url']} if p.get('url') else {})} for p in data]
for p in data:
    p['sim'] = [q['id'] for q in sorted((q for q in data if q['id'] != p['id'] and q['f'] == p['f']),
                key=lambda q: math.hypot(q['mx']-p['mx'], q['my']-p['my']))[:4]]
BY = {p['id']: p for p in data}

STR = ['', 'light', 'moderate', 'bold']
PR = ['', 'under $60', 'up to $120', 'luxury']
FAM = ['floral', 'amber', 'woody', 'aromatic', 'citrus', 'aquatic', 'green', 'fruity']
SC = {'floral': '#F7A8C4', 'amber': '#FFB36B', 'woody': '#D9B48A', 'aromatic': '#C3B6FF', 'citrus': '#FFE27A', 'aquatic': '#8FE3E8', 'green': '#9BE39B', 'fruity': '#FF9A9A'}
DEEP = {'floral': '#B23A60', 'amber': '#B8641E', 'woody': '#7A5230', 'aromatic': '#6A5AB8', 'citrus': '#B8961A', 'aquatic': '#2A7480', 'green': '#3E8A4A', 'fruity': '#C0484A'}
FN = {'floral': 'Floral', 'amber': 'Amber (Oriental)', 'woody': 'Woody', 'aromatic': 'Aromatic', 'citrus': 'Citrus', 'aquatic': 'Aquatic', 'green': 'Green', 'fruity': 'Fruity'}
AXES = json.load(open(os.path.join(BUILD, 'axes.json')))
FONTS = ''  # fonts are self-hosted in assets/fonts (SIL OFL)

def awin(mid, url, ref):
    from urllib.parse import quote
    return f"https://www.awin1.com/cread.php?awinmid={mid}&awinaffid={AWIN_ID}&clickref={quote(ref)}&ued={quote(url, safe='')}"
def buy_url(p, extra=''):
    from urllib.parse import quote, quote_plus
    sh = SHOPS[p['shop']]
    if p['shop'] in AWIN_SHOPS: return awin(sh['mid'], p['url'], p['id'])
    url = sh['search'].format(q=quote_plus(p['b'] + ' ' + p['n'] + extra))
    if RAKUTEN_ID:
        url = f"https://click.linksynergy.com/deeplink?id={RAKUTEN_ID}&mid={sh['mid']}&murl={quote(url, safe='')}"
    return url
amazon = buy_url
for p in data:
    p['buy'] = buy_url(p)
    if p['shop'] in AWIN_SHOPS and p['id'].split('-', 1)[1] in SHOPS[p['shop']].get('in_sample', [p['id'].split('-', 1)[1]]): p['smp'] = awin(SHOPS[p['shop']]['mid'], SHOPS[p['shop']]['sample'], p['id'] + '-set')
    p.pop('url', None)
exec(open(os.path.join(BUILD, 'enrich.py'), encoding='utf-8').read())

# ---------- CSS ----------
css = open(os.path.join(BUILD, 'extract_css.css')).read()
for rule in ['.vm,.vl{display:none}', 'body[data-v=map] .vf,body[data-v=all] .vf{display:none!important}', 'body[data-v=map] .vm,body[data-v=all] .vl{display:block}']:
    css = css.replace(rule, '')
BASE = """:root{color-scheme:light dark;--bg:light-dark(#F6F2EC,#141210);--panel:light-dark(#FFFFFF,#221C18);--ink:light-dark(#171513,#F3ECE4);--mut:light-dark(#5F574F,#BDB2A6);--line:light-dark(#E4DACE,#3A302A);--rose:light-dark(#B23A60,#E58BA8);--wood:light-dark(#7A5230,#D2A47A);--fresh:light-dark(#2A7480,#7CC8D2);--amber:light-dark(#A86A12,#E5B45E);--gold:#C9A96E}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
html{scroll-behavior:smooth;scroll-padding-top:20px}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Inter,system-ui,sans-serif;overflow-x:clip}
h1,h2,h3{font-family:'Cormorant Garamond',Georgia,serif;font-weight:500;line-height:1.05;margin:0}
button{font:inherit;color:inherit;cursor:pointer}
button:focus-visible,a:focus-visible,select:focus-visible,input:focus-visible,.dot:focus-visible{outline:3px solid var(--gold);outline-offset:3px}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}*,*::before,*::after{animation:none!important;transition:none!important}}
"""
EXTRA = """
.logo{color:var(--ink);text-decoration:none}
.sechead{max-width:1180px;margin:0 auto;padding:72px 20px 8px}
.sechead h2{font-size:clamp(38px,5.4vw,60px)}
.sechead p{color:var(--mut);font-size:17px;max-width:640px;margin:12px 0 0}
#maphead{background:#0B1026;color:#F3ECE4;--mut:#C9C3DC}
#mapsec{background:#0B1026}
#mapsec #stage{max-width:none;padding:0}
#mapsec #mapbox{border-radius:0}
.reveal{opacity:0;transform:translateY(18px);transition:opacity .8s ease,transform .8s ease}
.reveal.in{opacity:1;transform:none}
#rows td:not(:first-child){white-space:nowrap}
@media(max-width:760px){#rows td{white-space:normal}}
td a.nm{color:var(--ink);text-decoration:none;font-weight:600}
td a.nm:hover{text-decoration:underline}
.more{color:var(--ink);font-weight:500}
/* perfume page */
.crumb{font-size:14px;color:var(--mut);margin:18px 0 0}
.crumb a{color:var(--mut)}
.pp{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,400px),1fr));gap:40px;align-items:center;padding:40px 0 64px}
.pp .bottle{display:flex;justify-content:center;align-items:center;background:#1F1B18;padding:40px;min-height:360px}
.pp .bottle img{max-width:100%;max-height:420px;object-fit:contain}
.pp h1{font-size:clamp(46px,6.5vw,80px);line-height:1}
.pp .brandline{color:var(--mut);margin:10px 0 18px;font-size:17px}
.pp .desc{font-size:19px;line-height:1.6;max-width:560px;margin:0 0 22px}
.band .pyr span{color:var(--ink)}
.band .cta{background:var(--gold);color:#171513}
.facts{display:flex;flex-wrap:wrap;gap:8px;margin:18px 0}
.facts em{font-style:normal;font-size:13px;padding:6px 12px}
.ppsec{max-width:1180px;margin:0 auto;padding:56px 20px 8px}
.ppsec h2{font-size:clamp(32px,4vw,44px);margin-bottom:18px}
.minimap{background:radial-gradient(ellipse at 30% 20%,#1B2550 0%,#0B1026 55%,#05070F 100%);border-radius:2px;overflow:hidden}
.minimap svg{display:block;width:100%;height:auto}
.simgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));gap:16px}
.sim{display:block;background:var(--panel);border:1px solid var(--line);padding:20px;text-decoration:none;color:var(--ink)}
.sim:hover{border-color:var(--ink)}
.sim h3{font-size:26px}
.sim p{margin:6px 0 0;color:var(--mut);font-size:14px}
.prose{max-width:720px;margin:0 auto;padding:40px 20px 72px}
.prose h1{font-size:clamp(40px,6vw,64px);margin:24px 0 18px}
.prose h2{font-size:30px;margin:36px 0 10px}
.prose p,.prose li{font-size:17px;line-height:1.7}
.prose a{color:var(--ink)}

.lead{font-size:18px;line-height:1.65}
.fact{margin:6px 0;color:var(--mut)}
.fact::before{content:"✦ ";color:var(--gold)}
.note{background:var(--panel);border:1px solid var(--line);padding:14px 16px}
.linklist{padding-left:18px;line-height:1.9}
.linklist.cols{columns:2 260px;column-gap:32px}
.linklist a{color:var(--ink)}
.prose.wide{max-width:1100px}
.prose .simgrid{margin:14px 0 8px}
.alts2{display:grid;gap:14px;margin:22px 0}
.alt2{display:flex;gap:18px;justify-content:space-between;align-items:flex-start;flex-wrap:wrap;background:var(--panel);border:1px solid var(--line);padding:18px 20px}
.alt2>div:first-child{flex:1 1 420px}
.alt2 h3{font-size:26px}.alt2 h3 a{color:var(--ink);text-decoration:none}
.alt2 .brand{color:var(--mut);margin:4px 0 8px;font-size:14px}
.alt2 p{margin:6px 0}
.cmp{width:100%;border-collapse:collapse;margin:20px 0;font-size:15px}
.cmp th,.cmp td{border-bottom:1px solid var(--line);padding:10px 8px;text-align:left;vertical-align:top}
.cmp thead th{font-family:'Cormorant Garamond',serif;font-size:24px}
.cmp a{color:var(--ink)}
.ranklist{padding-left:22px}
.ranklist li{margin:0 0 22px}
.ranklist h3{font-size:26px}.ranklist h3 a{color:var(--ink);text-decoration:none}
.ranklist .brand{color:var(--mut);font-size:14px;margin:4px 0 6px}
pre.embed{white-space:pre-wrap;word-break:break-all;background:var(--panel);border:1px solid var(--line);padding:14px;font-size:13px}
.minimap{margin-top:14px}
@media(max-width:640px){.cmp{font-size:13px}.cmp thead th{font-size:18px}}
"""
CSS = BASE + css + EXTRA + open(os.path.join(BUILD, 'design.css'), encoding='utf-8').read()

# ---------- shared pieces ----------
def head(title, desc, path, extra=''):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name='impact-site-verification' value='98a6b2da-5109-4625-82bf-40c7389e37b3'>
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE_URL}{path}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="website">
<link rel="preload" href="{'../' * path.count('/')}assets/fonts/bodoni-moda-latin-500-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{'../' * path.count('/')}assets/style.css">
{extra}
</head>
<body>"""

def header(root, home=False):
    nav = [('Finder', f'{root}index.html#finder'), ('Scent map', f'{root}index.html#map'), ('All perfumes', f'{root}index.html#all'), ('Guides', f'{root}guides.html'), ('About', f'{root}about.html')]
    return f"""<div class="band"><div class="wrap">
<header><a class="logo" href="{root}index.html">My Perfume Guide</a><nav class="tabs" aria-label="Site">{''.join(f'<a href="{h}">{n}</a>' for n,h in nav)}</nav></header>"""

def footer(root):
    return f"""<footer><p style="margin:0;max-width:640px">Links to Sephora, Nordstrom, Kierin NYC and Future Society are affiliate links: we may earn a commission if you buy, at no extra cost to you. Skin chemistry varies, so try a sample when you can. Price ranges are rough guides, not current prices. <a href="{root}about.html">About this site</a></p>
<p style="margin:0;max-width:420px">Notes: <a href="https://www.scento.com/perfume-database" target="_blank" rel="noopener">Scento perfume database</a> (CC BY 4.0) and, for Chanel, Kierin NYC and Future Society, the brands' own sites. Descriptions, map positions and price ranges are ours.</p></footer>"""

BSH = [((46,20,28,26),(52,44,16,10),'<rect x="20" y="54" width="80" height="104" rx="12"/>','M30 66 V146'),
 ((48,30,24,22),(53,50,14,10),'<circle cx="60" cy="110" r="48"/>','M28 92 A36 36 0 0 1 48 70'),
 ((44,10,32,30),(52,38,16,8),'<rect x="32" y="46" width="56" height="112" rx="9"/>','M41 58 V146'),
 ((42,22,36,24),(51,44,18,10),'<path d="M30 54 H90 L104 70 V146 Q104 158 92 158 H28 Q16 158 16 146 V70 Z"/>','M28 72 V144')]
def bottle_svg(p, w='min(100%,240px)'):
    if p['img']:
        return f'<img src="{e(p["img"])}" alt="{e(p["b"]+" "+p["n"])}">'
    h = 0
    for ch in p['n'] + p['b']:
        h = (h * 31 + ord(ch)) & 0xFFFFFFFF
    (cx,cy,cw,chh),(nx,ny,nw,nh),body,hl = BSH[h % 4]
    c = SC[p['f']]; i = 'b' + re.sub(r'[^a-z0-9]', '', p['id'] if 'id' in p else p['n'].lower())
    return (f'<svg viewBox="0 0 120 170" aria-hidden="true" style="width:{w};height:auto"><defs><linearGradient id="{i}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".9"/><stop offset=".45" stop-color="{c}" stop-opacity=".75"/><stop offset="1" stop-color="{c}"/></linearGradient>'
            f'<linearGradient id="{i}c" x1="0" x2="1"><stop offset="0" stop-color="#8A6A3A"/><stop offset=".35" stop-color="#E9D3A4"/><stop offset=".6" stop-color="#C29A5C"/><stop offset="1" stop-color="#7A5A2E"/></linearGradient></defs>'
            f'<ellipse cx="60" cy="162" rx="44" ry="4.5" fill="#2B2320" opacity=".10"/><g fill="url(#{i})" stroke="#fff" stroke-opacity=".8" stroke-width="1.5">{body}</g><path d="{hl}" stroke="#fff" stroke-width="5" stroke-linecap="round" fill="none" opacity=".55"/>'
            f'<rect x="{nx}" y="{ny}" width="{nw}" height="{nh}" fill="#D9C7A6"/><rect x="{cx}" y="{cy}" width="{cw}" height="{chh}" rx="3" fill="url(#{i}c)"/><rect x="44" y="106" width="32" height="18" rx="2" fill="#fff" opacity=".6"/></svg>')

def pyramid(p):
    j = lambda a: ', '.join(e(x) for x in a)
    if p['top'] and p['base']:
        return f'<div class="pyr"><div><b>Top</b><span>{j(p["top"])}</span></div><div><b>Heart</b><span>{j(p["mid"])}</span></div><div><b>Base</b><span>{j(p["base"])}</span></div></div>'
    return f'<div class="pyr"><div><b>Key notes</b><span>{j(p["notes"])}</span></div></div>'

def minimap(p):
    W, H, pd = 1000, 560, 70
    X = lambda v: pd + (v+1)/2*(W-2*pd)
    Y = lambda v: pd + (1-(v+1)/2)*(H-2*pd)
    s = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{e(p["n"])} among {FN[p["f"]]} perfumes, with its nearest neighbours">',
         '<defs><radialGradient id="hh"><stop offset="0" stop-color="#fff"/><stop offset=".15" stop-color="#F3DDA8" stop-opacity=".8"/><stop offset=".5" stop-color="#E8D3A6" stop-opacity=".15"/><stop offset="1" stop-color="#E8D3A6" stop-opacity="0"/></radialGradient></defs>']
    import random
    r = random.Random(p['id'])
    for _ in range(240):
        s.append(f'<circle cx="{r.random()*W:.0f}" cy="{r.random()*H:.0f}" r="{r.random()*.8+.2:.2f}" fill="#fff" opacity="{r.random()*.45+.1:.2f}"/>')
    s.append(f'<line x1="{pd}" y1="{H/2}" x2="{W-pd}" y2="{H/2}" stroke="#fff" stroke-opacity=".14" stroke-dasharray="2 6"/><line x1="{W/2}" y1="{pd}" x2="{W/2}" y2="{H-pd}" stroke="#fff" stroke-opacity=".14" stroke-dasharray="2 6"/>')
    ax = AXES[p['f']]
    for t_, x, y, an in [('← '+ax[0], pd, H/2+30, 'start'), (ax[1]+' →', W-pd, H/2+30, 'end'), ('↑ '+ax[3], W/2+12, pd-14, 'start'), ('↓ '+ax[2], W/2+12, H-pd+36, 'start')]:
        s.append(f'<text x="{x}" y="{y}" text-anchor="{an}" font-family="Inter,sans-serif" font-size="22" fill="#C9A96E">{e(t_)}</text>')
    near = set(p['sim'])
    c = SC[p['f']]
    s.insert(1, f'<defs><radialGradient id="gf"><stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset=".12" stop-color="{c}" stop-opacity=".7"/><stop offset=".4" stop-color="{c}" stop-opacity=".16"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient></defs>')
    for q in data:
        if q['id'] == p['id'] or q['f'] != p['f']:
            continue
        k = 'f'
        cx, cy = X(q['mx']), Y(q['my'])
        core = 1.4 + q['s']*.7
        if q['id'] in near:
            s.append(f'<line x1="{X(p["mx"]):.1f}" y1="{Y(p["my"]):.1f}" x2="{cx:.1f}" y2="{cy:.1f}" stroke="#E8D3A6" stroke-opacity=".6" stroke-width="1.4" stroke-dasharray="4 5"/>')
        L = core*5 if q['s'] >= 2 else 0
        spike = f'<path d="M{cx-L:.1f} {cy:.1f}L{cx:.1f} {cy-.6:.1f}L{cx+L:.1f} {cy:.1f}L{cx:.1f} {cy+.6:.1f}ZM{cx:.1f} {cy-L:.1f}L{cx+.6:.1f} {cy:.1f}L{cx:.1f} {cy+L:.1f}L{cx-.6:.1f} {cy:.1f}Z" fill="#fff" opacity=".5"/>' if L else ''
        s.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{core*6.5:.1f}" fill="url(#g{k})"/>{spike}<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{core:.1f}" fill="#fff"/>')
    cx, cy = X(p['mx']), Y(p['my'])
    L = 34
    s.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="40" fill="url(#hh)"/><circle cx="{cx:.1f}" cy="{cy:.1f}" r="15" fill="none" stroke="#E8D3A6" stroke-opacity=".75"/><path d="M{cx-L:.1f} {cy:.1f}L{cx:.1f} {cy-.8:.1f}L{cx+L:.1f} {cy:.1f}L{cx:.1f} {cy+.8:.1f}ZM{cx:.1f} {cy-L:.1f}L{cx+.8:.1f} {cy:.1f}L{cx:.1f} {cy+L:.1f}L{cx-.8:.1f} {cy:.1f}Z" fill="#FFF3D6"/><circle cx="{cx:.1f}" cy="{cy:.1f}" r="5" fill="#fff"/>')
    left = cx > W*.62
    s.append(f'<text x="{cx-24 if left else cx+24:.1f}" y="{cy-16:.1f}" text-anchor="{"end" if left else "start"}" font-family="Inter,sans-serif" font-size="26" font-weight="600" fill="#F5E6C4">{e(p["n"])}</text>')
    s.append('</svg>')
    return ''.join(s)

# ---------- write ----------
for sub in ('assets', 'perfumes', 'similar', 'compare', 'notes', 'best', 'brands', 'families'):          # only regenerate generated folders; never touch _src/
    shutil.rmtree(os.path.join(OUT, sub), ignore_errors=True)
for sub in ('assets', 'perfumes', 'compare', 'best', 'families'):
    os.makedirs(os.path.join(OUT, sub))
open(OUT + '/assets/style.css', 'w', encoding='utf-8').write(CSS)
shutil.copytree(os.path.join(BUILD, 'fonts'), OUT + '/assets/fonts', dirs_exist_ok=True)
open(OUT + '/assets/data.js', 'w', encoding='utf-8').write('window.PERFUMES=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n')

# app.js from the prototype script, adapted for the long page
js = open(os.path.join(BUILD, 'extract_js.js')).read()
js = js.replace("const DATA=/*DATA*/[];", "const DATA=window.PERFUMES||[];")
js = re.sub(r"const bottle=\(p,css\)=>`.*?`;\n", lambda m: open(os.path.join(BUILD,'bottle.js'),encoding='utf-8').read(), js, count=1, flags=re.S)
CARD = '''const NC=innerWidth<=700?2:3,cards=l.slice(0,LIM).map(p=>{const u=p.pg?page(p):link(p),ext=p.pg?'':' target="_blank" rel="sponsored noopener"';return `<article class="pc"><a class="pcimg" href="${u}"${ext} tabindex="-1" aria-hidden="true">${pic(p,'width:58%;height:auto')}</a><div class="pcb"><p class="pcbr">${esc(p.b)}</p><h3><a href="${u}"${ext}>${esc(p.n)}</a></h3><p class="pctag">${esc(p.tag)}</p><button class="pcopen" type="button" aria-expanded="false">Details <span aria-hidden="true">+</span></button><div class="pcover" hidden><button class="pcx" type="button" aria-label="Close details">×</button><p class="pcotitle">${esc(p.n)}</p>${pyramid(p)}${bal(p)}${p.pg?`<a class="pcfull" href="${page(p)}">Full page →</a>`:''}</div><a class="pcbuy" href="${link(p)}" target="_blank" rel="sponsored noopener">Check price</a></div></article>`});const cols=Array.from({length:NC},()=>[]);cards.forEach((c,i)=>cols[i%NC].push(c));document.getElementById('rows').innerHTML=l.length?cards.join('')+(l.length>LIM?`<p class="more-wrap"><button class="ghost" id="morebtn">Show more</button></p>`:''):`<p>No perfumes match. Try another note or clear a filter.</p>`;
 const mb=document.getElementById('morebtn');if(mb)mb.onclick=()=>{LIM+=24;drawList(true)};LASTNC=NC;'''
js = re.sub(r" document\.getElementById\('rows'\)\.innerHTML=.*?\n", lambda m: ' '+CARD+'\n', js, count=1, flags=re.S)
js = js.replace("function drawList(){", open(os.path.join(BUILD,'balance.js'),encoding='utf-8').read()+"let LASTNC=0;addEventListener('resize',()=>{const n=innerWidth<=700?2:3;if(LASTNC&&n!==LASTNC)drawList(true)});"+"function drawList(keep){if(!keep)LIM=24;",1)
js = js.replace("document.getElementById('cnt').textContent=P.length;", "const cntEl=document.getElementById('cnt');if(cntEl)cntEl.textContent=P.length;")
js = js.replace(f"const TAG='yourtag-20';", f"const TAG='{TAG}';")
# results: details links
js = js.replace("""<a class="cta" href="${link(t.p)}" target="_blank" rel="sponsored noopener">Check price at ${SHOPN[t.p.shop]}</a>""",
                """<a class="cta" href="${link(t.p)}" target="_blank" rel="sponsored noopener">Check price at ${SHOPN[t.p.shop]}</a> ${t.p.pg?`<a class="more" href="${page(t.p)}" style="margin-left:14px">Full details →</a>`:''}""")
js = js.replace("""<a class="go" href="${link(r.p)}" target="_blank" rel="sponsored noopener">Check price at ${SHOPN[r.p.shop]} →</a></div></div>`).join('')}</div>""",
                """<a class="go" href="${link(r.p)}" target="_blank" rel="sponsored noopener">Check price at ${SHOPN[r.p.shop]} →</a> ${r.p.pg?`<a class="more" href="${page(r.p)}" style="margin-left:12px">Details</a>`:''}</div></div>`).join('')}</div>""")
js = js.replace(' <p class="tip">Not sure yet?', ' ${t.p.smp?`<p style="margin:12px 0 0"><a class="more" href="${esc(t.p.smp)}" target="_blank" rel="sponsored noopener">Or try the sample set first →</a></p>`:""}\n <p class="tip">Not sure yet?')
# map card: details link
js = js.replace("""<a class="go" href="${link(p)}" target="_blank" rel="sponsored noopener">Check price →</a> <span class="src" style="margin-left:12px">Notes: <a href="${esc(p.src)}" target="_blank" rel="noopener">Scento</a></span>`;el.querySelector""",
                """${p.pg?`<a class="go" href="${page(p)}">Full details →</a> `:''}<a class="go" href="${link(p)}" target="_blank" rel="sponsored noopener" style="margin-left:${p.pg?12:0}px">Check price</a>`;el.querySelector""")
# list: name links to its page
js = js.replace("""<td data-l="Perfume"><strong>${esc(p.n)}</strong>""", """<td data-l="Perfume">${p.pg?`<a class="nm" href="${page(p)}">${esc(p.n)}</a>`:`<strong>${esc(p.n)}</strong>`}""")
# sparkle only while the map is on screen
js = js.replace("const live=()=>!calm.matches&&document.body.dataset.v==='map'&&!document.hidden;",
                "let mapOn=false;new IntersectionObserver(es=>{mapOn=es[0].isIntersecting}).observe(document.getElementById('mapbox'));\nconst live=()=>!calm.matches&&mapOn&&!document.hidden;")
# no tabs/routing on the long page
js = re.sub(r"function route\(\)\{.*?\n", "", js)
js = js.replace("addEventListener('hashchange',route);\n", "")
js = js.replace("const start=d=>{if(d&&typeof d.step==='number'&&d.a)st=d;draw();drawList();route()};",
                "const start=d=>{if(d&&typeof d.step==='number'&&d.a)st=d;draw();drawList();drawMap()};\nconst ro=new IntersectionObserver(es=>es.forEach(x=>{if(x.isIntersecting){x.target.classList.add('in');ro.unobserve(x.target)}}),{threshold:.15});document.querySelectorAll('.reveal').forEach(el=>calm.matches?el.classList.add('in'):ro.observe(el));")
js = js.replace("document.getElementById('quiz').scrollIntoView({behavior:'smooth'})", "document.getElementById('finder').scrollIntoView()")
js = js.replace("if(st.step>=QS.length)rEl.scrollIntoView({behavior:'smooth',block:'start'});", "if(st.step>=QS.length)rEl.scrollIntoView({block:'start'});")
js = js.replace("const meta=(p,a)=>", "const meta=(p,a)=>")
open(OUT + '/assets/app.js', 'w', encoding='utf-8').write('{\n' + js + '\n}\n')

# index
tmpl = open(os.path.join(BUILD, 'template.html'), encoding='utf-8').read()
IMG = 'https://images.unsplash.com/photo-1615108395437-df128ad79e80?auto=format&fit=crop&crop=entropy&q=72'
hero = f'''<section class="hero2">
<div>
<p class="eyebrow">Free 1-minute perfume quiz</p>
<h1>Find a perfume you'll <i>actually</i> wear.</h1>
<p class="sub">Five quick choices, no jargon. We match you to one perfume to try first, show you its notes, and suggest two backups.</p>
<div class="hcta"><a class="btn" href="#quiz">Take the quiz <span aria-hidden="true">→</span></a><a class="lnk" href="#map">Explore the scent map</a></div>
<ul class="trust"><li>{len(data)} perfumes</li><li>8 scent families</li><li>No sign-up</li></ul>
</div>
<figure class="hpic"><img src="{IMG}&w=800&h=1000" srcset="{IMG}&w=560&h=700 560w, {IMG}&w=800&h=1000 800w, {IMG}&w=1120&h=1400 1120w" sizes="(max-width:820px) 420px, 45vw" width="800" height="1000" alt="A cut-glass perfume bottle with a ribbon, surrounded by peach blossoms" fetchpriority="high">
<figcaption>Photo: <a href="https://unsplash.com/@30mshooter?utm_source=my_perfume_guide&utm_medium=referral" rel="noopener">Camille Paralisan</a> on <a href="https://unsplash.com/?utm_source=my_perfume_guide&utm_medium=referral" rel="noopener">Unsplash</a></figcaption></figure>
</section>'''
quiz = '<section id="quiz"><div class="qin"><div id="q"></div></div></section>'
mapmarkup = tmpl[tmpl.index('<div class="mapgrid">'):tmpl.index('</section>', tmpl.index('<div class="mapgrid">'))]
listmarkup = tmpl[tmpl.index('<div class="ctl">'):tmpl.index('</section>', tmpl.index('<div class="ctl">'))]
listmarkup = re.sub(r'<table class="stack">.*?</table>', '<div id="rows" class="pgrid"></div>', listmarkup, flags=re.S)
idx = head('My Perfume Guide · Find a perfume you\'ll actually wear',
           f'Answer five quick questions and get a perfume match with its notes. Explore {len(data)} fragrances across eight scent families on a star map, or filter by family, taste, price and brand.', '',
           f'<meta property="og:image" content="{SITE_URL}assets/og/home.png"><meta name="twitter:card" content="summary_large_image">' + f'<meta name="claude:search" content="A perfume finder website with {len(data)} real fragrances in eight scent families. Visitors take a five-question quiz for a match, open a night-sky wheel of families that zooms into each family\'s own star map with its own two axes, and filter a list that links to a page per perfume with its notes. Black, ivory and gold fragrance-house styling.">')
idx += header('') + '\n</div>\n<div class="wrap" id="finder">\n' + hero + '\n</div></div>\n'
idx += quiz + '\n<section id="res" class="res" hidden></section>\n'
idx += f'<section id="map"><div id="maphead"><div class="sechead reveal"><h2>The scent map</h2><p>Tap a family to open its stars.</p></div></div>\n<div id="mapsec">{mapmarkup}</div></section>\n'
idx += f'<section id="all"><div class="sechead reveal"><h2>All perfumes</h2></div><div class="sec" style="padding-top:20px">{listmarkup}</div></section>\n'
idx += footer('') + '\n<script src="assets/data.js"></script>\n<script src="assets/app.js"></script>\n</body>\n</html>\n'
open(OUT + '/index.html', 'w', encoding='utf-8').write(idx)

# perfume pages and search-landing pages
exec(open(os.path.join(BUILD, 'seo_gen.py'), encoding='utf-8').read())
if not os.environ.get('SKIP_SOCIAL'):   # set SKIP_SOCIAL=1 to rebuild pages only and keep the pins already in use
    exec(open(os.path.join(BUILD, 'social_gen.py'), encoding='utf-8').read())   # Pinterest images + X/Pinterest post files

# about
about = head('About My Perfume Guide', 'How the perfume finder works, where the notes come from, and how this site earns money.', 'about.html') + header('') + '</div></div>'
about += f"""<article class="prose">
<h1>About My Perfume Guide</h1>
<p>My Perfume Guide helps you find a perfume you'll actually wear. Five quick questions point you to one perfume to try first, and the star map shows how {len(data)} fragrances relate to each other.</p>
<h2>How the matching works</h2>
<p>Every perfume belongs to one of eight families: floral, amber (often called oriental), woody, aromatic, citrus, aquatic, green and fruity. On the overview wheel, families that smell alike sit next to each other, and lighter perfumes sit nearer the centre.</p>
<p>Each family then has its own map with two scales that matter inside it. Floral runs from rose to white flowers and from clean to sweet; amber runs from vanilla to spice and from soft to smoky; and so on. Your first answer picks the family, the next two pick a spot on its map, and we then favour perfumes that suit the time of day you chose and fit your budget.</p>
<h2>Where the notes come from</h2>
<p>Top, heart and base notes and fragrance families come from the <a href="https://www.scento.com/perfume-database" target="_blank" rel="noopener">Scento perfume database</a>, published under CC BY 4.0. Scento sources notes from the perfume houses' own pages and authorized retailers. Chanel, Kierin NYC and Future Society notes come from the brands' own sites. Descriptions, positions on our map and price ranges are our own.</p>
<h2>How this site earns money</h2>
<p>We only list perfumes sold at Sephora, Nordstrom, or the Kierin NYC and Future Society stores, and every price link goes to one of them. These are affiliate links: we may earn a commission if you buy, at no extra cost to you. No brand pays to be included, and commissions never decide a perfume's position or match.</p>
<h2>Who makes this</h2>
<p>My Perfume Guide is made in Japan by a perfume lover who also blends his own fragrances at home. Keeping notes on every material and how it behaves on skin is what led to the idea of a map: perfumes that sit close together really do smell alike, and the two scales inside each family describe what you notice first when you smell them.</p>
<h2>Embed the star map</h2>
<p>Writing about perfume? You can put our wheel of {len(data)} perfumes on your own site. Copy this code:</p>
<pre class="embed">&lt;iframe src="{SITE_URL}embed.html" width="100%" height="640" style="border:0;max-width:640px" title="My Perfume Guide star map" loading="lazy"&gt;&lt;/iframe&gt;</pre>
<h2>A note on skin</h2>
<p>The same perfume smells different on different people. Whenever you can, try a sample or a travel size before buying a full bottle.</p>
</article>""" + footer('') + '</body></html>'
open(OUT + '/about.html', 'w', encoding='utf-8').write(about)

# 404, robots, sitemap, nojekyll, README
p404 = head('Page not found · My Perfume Guide', 'This page does not exist.', '404.html') + header('/') + '</div></div><article class="prose"><h1>Lost among the stars</h1><p>That page doesn\'t exist. <a href="/index.html">Back to the finder</a>.</p></article>' + footer('/') + '</body></html>'
open(OUT + '/404.html', 'w', encoding='utf-8').write(p404.replace('href="assets/', 'href="/assets/'))   # served at any path, so links must start at the root
open(OUT + '/robots.txt', 'w').write(f'User-agent: *\nAllow: /\nSitemap: {SITE_URL}sitemap.xml\n')
urls = ['', 'about.html'] + URLS
open(OUT + '/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'<url><loc>{SITE_URL}{u}</loc></url>\n' for u in urls) + '</urlset>\n')
open(OUT + '/.nojekyll', 'w').write('')
open(OUT + '/CNAME', 'w').write('myperfumeguide.com\n')   # custom domain for GitHub Pages
open(OUT + '/README.md', 'w', encoding='utf-8').write(f'''# My Perfume Guide

Static perfume-finder site: a 5-question finder, a star map of {len(data)} perfumes, a searchable list and one page per perfume.

## Publish on GitHub Pages (free)
1. Create a new GitHub repository (e.g. `myperfumeguide`) and upload everything in this folder (the `CNAME` file included).
2. Repository Settings → Pages → Source: "Deploy from a branch", Branch: `main`, Folder: `/ (root)`. Custom domain: `myperfumeguide.com`, then tick "Enforce HTTPS" once it is available.
3. At your domain registrar, point the domain to GitHub Pages (A records 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153, and a CNAME record `www` → `YOUR-NAME.github.io`).

## Before going live
- Set `SITE_URL` (your real address) and `RAKUTEN_ID` (your Rakuten Advertising publisher ID, after Sephora and Nordstrom approve you) at the top of `site_gen.py`, then run `python _src/site_gen.py` to rebuild. Both are used in every page, the sitemap and robots.txt.
- Product images: put a licensed image URL (from the shop's affiliate product feed) in a perfume's `img` field in `perfumes.json` and rebuild. The drawn bottle is replaced automatically.

## Files
- `index.html` — long-scroll home: finder, star map, full list
- `perfumes/*.html` — pages for the best-known perfumes (the rest are on the map and in the quiz; add ids to desc_hand.json to give one a page)
- `compare/`, `best/`, `families/`, `guides.html` — a small set of search-landing pages built from the same data
- `embed.html` — the wheel as an embeddable widget; `assets/og/` — share images
- `about.html` — how matching works, data sources, affiliate disclosure
- `assets/` — style.css, app.js, data.js (perfume data)
- `sitemap.xml`, `robots.txt`, `404.html`

## Credits
Notes and families: Scento perfume database (https://www.scento.com/perfume-database), CC BY 4.0, and chanel.com for Chanel. Descriptions are our own. Keep the credit in the footer.
''')
print('pages:', len(urls), 'out:', OUT)
