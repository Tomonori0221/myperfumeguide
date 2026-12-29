# Runs inside site_gen.py (after enrich.py). Writes perfume pages and the search-landing pages:
# compare/, best/, families/, guides.html, embed.html, plus OG images.
import json, math, os, random

URLS = []
os.makedirs(OUT + '/assets/og', exist_ok=True)

def esc_ld(o): return json.dumps(o, ensure_ascii=False).replace('</', '<\\/')

def shell(title, desc, path, body, crumbs, og='assets/og/home.png', ld=None):
    depth = path.count('/')
    root = '../' * depth
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE_URL + u} for i, (n, u) in enumerate(crumbs)]}
    extra = f'<meta property="og:image" content="{SITE_URL}{og}"><meta property="og:url" content="{SITE_URL}{path}"><meta name="twitter:card" content="summary_large_image">'
    extra += f'<script type="application/ld+json">{esc_ld(bc)}</script>'
    if ld: extra += f'<script type="application/ld+json">{esc_ld(ld)}</script>'
    crumb_html = ' / '.join(f'<a href="{root}{u}">{e(n)}</a>' for n, u in crumbs[:-1]) + f' / {e(crumbs[-1][0])}'
    html_ = head(title, desc, path, extra) + header(root) + f'<p class="crumb">{crumb_html}</p>\n' + body + '\n' + footer(root) + '\n</body>\n</html>\n'
    os.makedirs(os.path.dirname(OUT + '/' + path) or OUT, exist_ok=True)
    open(OUT + '/' + path, 'w', encoding='utf-8').write(html_)
    URLS.append(path)

def first_sentence(t):
    i = t.find('. ')
    return t if i < 0 else t[:i + 1]

def plink(q, root):   # link to a perfume's page if it has one, else to its shop
    return (f'{root}perfumes/{q["id"]}.html', '') if q['pg'] else (q['buy'], ' target="_blank" rel="sponsored noopener"')
def card(q, root, why=''):
    href, attr = plink(q, root)
    return (f'<a class="sim" href="{e(href)}"{attr}><h3>{e(q["n"])}</h3><p>{e(q["b"])} · {FN[q["f"]]} · {PR[q["p"]]}</p>'
            f'<p style="color:var(--ink)">{e(why or first_sentence(q["d"]))}</p><p>{", ".join(e(x) for x in q["notes"][:5])}</p>'
            f'{"" if q["pg"] else "<p style=\"color:var(--gold)\">Check price at " + SHOPS[q["shop"]]["name"] + " →</p>"}</a>')

def shop_btn(q, cls='cta'):
    return f'<a class="{cls}" href="{e(q["buy"])}" target="_blank" rel="sponsored noopener">Check price at {SHOPS[q["shop"]]["name"]}</a>'

def diff_words(base, q):
    """How q differs from base, in the family's own words (only when they share a family)."""
    if base['f'] != q['f']:
        return f"From the {FN[q['f']].split(' (')[0].lower()} family next door"
    ax = AXES[base['f']]; out = []
    dy, dx = q['my'] - base['my'], q['mx'] - base['mx']
    CMPW = {'soft': 'softer', 'fresh': 'fresher', 'warm': 'warmer', 'light': 'lighter'}
    more = lambda w: CMPW.get(w.lower(), 'more ' + w.lower())
    if abs(dy) > .15: out.append(more(ax[3]) if dy > 0 else more(ax[2]))
    if abs(dx) > .15: out.append(('closer to ' + ax[1] if dx > 0 else 'closer to ' + ax[0]).lower())
    if q['p'] < base['p']: out.append('cheaper')
    elif q['p'] > base['p']: out.append('pricier')
    if q['s'] != base['s']: out.append('lighter' if q['s'] < base['s'] else 'stronger')
    return (out and out[0][0].upper() + ', '.join(out)[1:]) or 'Very close in character'

# ---------- static family map (labelled) ----------
def family_map(f, hi=None, W=1000, H=620):
    pd = 80
    X = lambda v: pd + (v + 1) / 2 * (W - 2 * pd)
    Y = lambda v: pd + (1 - (v + 1) / 2) * (H - 2 * pd)
    c = SC[f]; ax = AXES[f]
    s = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="Map of {FN[f]} perfumes: {e(ax[0])} to {e(ax[1])} left to right, {e(ax[2])} to {e(ax[3])} bottom to top">',
         f'<defs><radialGradient id="g{f}"><stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset=".12" stop-color="{c}" stop-opacity=".7"/><stop offset=".4" stop-color="{c}" stop-opacity=".16"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>'
         '<radialGradient id="hh"><stop offset="0" stop-color="#fff"/><stop offset=".15" stop-color="#F3DDA8" stop-opacity=".8"/><stop offset=".5" stop-color="#E8D3A6" stop-opacity=".15"/><stop offset="1" stop-color="#E8D3A6" stop-opacity="0"/></radialGradient></defs>',
         f'<rect width="{W}" height="{H}" fill="#0B1026"/>']
    r = random.Random(f)
    for _ in range(260):
        s.append(f'<circle cx="{r.random()*W:.0f}" cy="{r.random()*H:.0f}" r="{r.random()*.8+.2:.2f}" fill="#fff" opacity="{r.random()*.45+.1:.2f}"/>')
    s.append(f'<line x1="{pd}" y1="{H/2}" x2="{W-pd}" y2="{H/2}" stroke="#fff" stroke-opacity=".14" stroke-dasharray="2 6"/><line x1="{W/2}" y1="{pd}" x2="{W/2}" y2="{H-pd}" stroke="#fff" stroke-opacity=".14" stroke-dasharray="2 6"/>')
    for t_, x, y, an in [('← ' + ax[0], 24, H / 2 + 30, 'start'), (ax[1] + ' →', W - 24, H / 2 + 30, 'end'), ('↑ ' + ax[3], W / 2 + 12, 40, 'start'), ('↓ ' + ax[2], W / 2 + 12, H - 22, 'start')]:
        s.append(f'<text x="{x}" y="{y}" text-anchor="{an}" font-family="Inter,sans-serif" font-size="20" fill="#C9A96E">{e(t_)}</text>')
    stars = sorted((q for q in data if q['f'] == f), key=lambda q: (q['id'] != hi, -q['s']))
    pts = {q['id']: (X(q['mx']), Y(q['my'])) for q in stars}
    boxes = [(x - 9, y - 9, x + 9, y + 9) for x, y in pts.values()]   # keep labels off other stars
    hit = lambda b: any(not (b[2] < o[0] or b[0] > o[2] or b[3] < o[1] or b[1] > o[3]) for o in boxes)
    dots, labs = [], []
    for q in stars:
        cx, cy = pts[q['id']]; h = q['id'] == hi; fs = 19 if h else 15
        core = 1.6 + q['s'] * .7
        if h:
            dots.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="40" fill="url(#hh)"/><circle cx="{cx:.1f}" cy="{cy:.1f}" r="14" fill="none" stroke="#E8D3A6" stroke-opacity=".8"/>')
        else:
            dots.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{core*6:.1f}" fill="url(#g{f})"/>')
        dots.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{core+(2 if h else 0):.1f}" fill="#fff"/>')
        w = len(q['n']) * fs * .55
        for tx, ty, an in ((cx + 12, cy + 5, 'start'), (cx - 12, cy + 5, 'end'), (cx, cy - 14, 'middle'), (cx, cy + 24, 'middle')):
            x0 = tx if an == 'start' else tx - w if an == 'end' else tx - w / 2
            b = (x0 - 3, ty - fs * .85, x0 + w + 3, ty + fs * .3)
            if b[0] < 4 or b[2] > W - 4 or b[1] < 50 or b[3] > H - 34: continue
            own = [o for o in boxes if not (abs((o[0] + o[2]) / 2 - cx) < .1 and abs((o[1] + o[3]) / 2 - cy) < .1)]
            if not any(not (b[2] < o[0] or b[0] > o[2] or b[3] < o[1] or b[1] > o[3]) for o in own):
                boxes.append(b)
                labs.append(f'<text x="{tx:.1f}" y="{ty:.1f}" text-anchor="{an}" font-family="Inter,sans-serif" font-size="{fs}" font-weight="{600 if h else 400}" fill="{"#F5E6C4" if h else "#E9E4F5"}" fill-opacity="{1 if h else .8}">{e(q["n"])}</text>')
                break
    s += dots + labs
    s.append('</svg>')
    return ''.join(s)

def wheel_svg(W=900, H=900, link=None):
    cx, cy, R = W / 2, H / 2, W / 2 - 120
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="Wheel of eight scent families with {len(data)} perfumes as stars">',
         '<defs>' + ''.join(f'<radialGradient id="w{f}"><stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset=".12" stop-color="{SC[f]}" stop-opacity=".7"/><stop offset=".4" stop-color="{SC[f]}" stop-opacity=".16"/><stop offset="1" stop-color="{SC[f]}" stop-opacity="0"/></radialGradient>' for f in FAMS) + '</defs>',
         f'<rect width="{W}" height="{H}" fill="#0B1026"/>']
    r = random.Random(7)
    for _ in range(320):
        s.append(f'<circle cx="{r.random()*W:.0f}" cy="{r.random()*H:.0f}" r="{r.random()*.8+.2:.2f}" fill="#fff" opacity="{r.random()*.45+.1:.2f}"/>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#fff" stroke-opacity=".12" stroke-dasharray="2 6"/>')
    for i, f in enumerate(FAMS):
        a = math.radians(i * 45)
        lx, ly = cx + math.sin(a) * R * 1.17, cy - math.cos(a) * R * 1.17 + 8
        s.append(f'<text x="{lx:.0f}" y="{ly:.0f}" text-anchor="middle" font-family="Cormorant Garamond,Georgia,serif" font-style="italic" font-size="34" fill="{SC[f]}">{FN[f].split(" (")[0]}</text>')
    for q in data:
        x, y = cx + q['wx'] * R, cy - q['wy'] * R; core = 1.3 + q['s'] * .5
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{core*6:.1f}" fill="url(#w{q["f"]})"/><circle cx="{x:.1f}" cy="{y:.1f}" r="{core:.1f}" fill="#fff"/>')
    s.append('</svg>')
    return ''.join(s)

# ---------- OG images (1200x630 PNG) ----------
try:
    import cairosvg
except ImportError:
    cairosvg = None
def og_png(name, title, sub, svg_inner_fn):
    if not cairosvg: return
    inner = svg_inner_fn()
    i0 = inner.index('>') + 1
    body = inner[i0:inner.rindex('</svg>')]
    vb = inner[inner.index('viewBox="') + 9:].split('"')[0].split()
    w, h = float(vb[2]), float(vb[3])
    sc = min(760 / w, 630 / h)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630"><rect width="1200" height="630" fill="#0B1026"/>'
           f'<g transform="translate({1200-w*sc:.1f},{(630-h*sc)/2:.1f}) scale({sc:.4f})">{body}</g>'
           f'<rect width="470" height="630" fill="#0B1026" opacity=".86"/>'
           f'<text x="48" y="92" font-family="Inter,sans-serif" font-size="24" letter-spacing="4" fill="#C9A96E">MY PERFUME GUIDE</text>'
           + ''.join(f'<text x="48" y="{200+i*70}" font-family="Georgia,serif" font-style="italic" font-size="58" fill="#F3ECE4">{e(line)}</text>' for i, line in enumerate(wrap(title, 15)[:3]))
           + f'<text x="48" y="560" font-family="Inter,sans-serif" font-size="26" fill="#C9C3DC">{e(sub)}</text></svg>')
    cairosvg.svg2png(bytestring=svg.encode('utf-8'), write_to=f'{OUT}/assets/og/{name}.png')
def wrap(t, n):
    words, lines, cur = t.split(), [], ''
    for w_ in words:
        if len(cur) + len(w_) + 1 > n and cur: lines.append(cur); cur = w_
        else: cur = (cur + ' ' + w_).strip()
    return lines + [cur]

og_png('home', 'Find a perfume you’ll actually wear', f'{len(data)} perfumes · 8 families', lambda: wheel_svg())
for f in FAMS:
    og_png(f'family-{f}', f'{FN[f].split(" (")[0]} perfumes, mapped', f'{AXES[f][0]} ↔ {AXES[f][1]}', lambda f=f: family_map(f))
for p in data:
    if p['pg']: og_png(p['id'], p['n'], f'{p["b"]} · {FN[p["f"]].split(" (")[0]}', lambda p=p: family_map(p['f'], p['id']))

# ---------- perfume pages ----------
COMPARES = []   # filled below, used for cross-links
def compare_pairs():
    pairs = set()
    for a, b in [('dior-sauvage-eau-de-toilette', 'chanel-bleu'), ('mfk-baccarat-rouge-540', 'ariana-grande-cloud'), ('creed-aventus', 'parfums-de-marly-layton'),
                 ('ysl-black-opium', 'lancome-la-vie-est-belle-parfum'), ('armani-acqua-di-gio', 'chanel-allure-homme-sport'), ('le-labo-santal-33', 'tom-ford-oud-wood'),
                 ('chanel-n5', 'dior-jadore'), ('chanel-coco-mademoiselle', 'ysl-libre'), ('tom-ford-tobacco-vanille', 'kilian-angels-share'), ('versace-eros-eau-de-toilette', 'jean-paul-gaultier-le-male-toilette')]:
        if a in PAGED and b in PAGED: pairs.add(tuple(sorted((a, b))))
    return sorted(pairs)
COMPARES = compare_pairs()
CMP_OF = {}
for a, b in COMPARES:
    CMP_OF.setdefault(a, []).append((a, b)); CMP_OF.setdefault(b, []).append((a, b))
cmp_path = lambda a, b: f'compare/{a}-vs-{b}.html'

for p in data:
    if not p['pg']: continue
    root = '../'; fam = FN[p['f']].split(' (')[0]
    title = f"{p['n']} by {p['b']}: notes, similar perfumes and who it suits"
    desc = f"{p['n']} by {p['b']}. {first_sentence(p['d'])} See its notes, where it sits on the {fam.lower()} map and 6 similar perfumes."[:300]
    ld = {"@context": "https://schema.org", "@type": "Product", "name": p['n'], "brand": {"@type": "Brand", "name": p['b']}, "description": p['d'], "category": "Fragrance",
          "image": f"{SITE_URL}assets/og/{p['id']}.png"}
    when = ' · '.join(x.capitalize() for x in p['tod']); seasons = ', '.join(x.capitalize() for x in p['se'])
    facts = fact_lines(p)
    links = [f'<a href="../families/{p["f"]}.html">All {fam.lower()} perfumes</a>']
    links += [f'<a href="../{cmp_path(a, b)}">{e(BY[a]["n"])} vs {e(BY[b]["n"])}</a>' for a, b in CMP_OF.get(p['id'], [])[:4]]
    body = f"""<section class="pp">
<div class="bottle">{bottle_svg(p)}</div>
<div>
<h1>{e(p['n'])}</h1>
<p class="brandline">{e(p['b'])}{(' · ' + e(p['c'])) if p['c'] else ''}</p>
<p class="desc">{e(p['d'])}</p>
{pyramid(p)}
<div class="facts"><em>{FN[p['f']]}</em><em>{STR[p['s']].capitalize()} strength</em>{f'<em>{e(when)}</em>' if when else ''}{f'<em>{e(seasons)}</em>' if seasons else ''}<em>{PR[p['p']].capitalize()}</em></div>
{shop_btn(p)}
<p class="tip">Try a sample or travel size first if you can. Perfume changes on skin over a few hours.</p>
<p class="src">Notes: <a href="{e(p['src'])}" target="_blank" rel="noopener">{'Chanel' if p['id'].startswith('chanel-') else 'Scento'}</a></p>
</div>
</section>
</div></div>
<section class="ppsec"><h2>Who it suits</h2><p class="lead">{e(p['suits'])}</p>{''.join(f'<p class="fact">{e(x)}.</p>' for x in facts)}</section>
<section class="ppsec"><h2>Where it sits among {fam.lower()} perfumes</h2><div class="minimap">{family_map(p['f'], p['id'])}</div><p class="small" style="margin-top:10px">Each family has its own two scales. Stars close together smell alike.</p></section>
<section class="ppsec"><h2>If you like {e(p['n'])}, try</h2><div class="simgrid">{''.join(card(BY[q], root, diff_words(p, BY[q])) for q in p['sim'][:5] + [p['simx']])}</div><p class="small" style="margin-top:12px">The first five are its nearest neighbours on the {fam.lower()} map; the last is the closest match from a neighbouring family.</p></section>
<section class="ppsec"><h2>Keep exploring</h2><ul class="linklist">{''.join(f'<li>{l}</li>' for l in links)}</ul></section>
<section class="ppsec" style="padding-bottom:56px"><p><a class="cta" href="../index.html#finder">Take the 5-question finder</a></p></section>"""
    shell(title, desc, f"perfumes/{p['id']}.html", body, [('Home', 'index.html'), (fam, f'families/{p["f"]}.html'), (p['n'], f"perfumes/{p['id']}.html")], og=f"assets/og/{p['id']}.png", ld=ld)

# ---------- comparison pages ----------
def verdict(a, b):
    tips = []
    if a['f'] != b['f']: tips.append(f"Pick {a['n']} if you prefer {FN[a['f']].split(' (')[0].lower()} scents, {b['n']} if you lean {FN[b['f']].split(' (')[0].lower()}.")
    else:
        ax = AXES[a['f']]
        hi, lo = (a, b) if a['my'] > b['my'] else (b, a)
        tips.append(f"{hi['n']} is the more {ax[3].lower()} of the two; {lo['n']} is more {ax[2].lower()}.")
        rt, lf = (a, b) if a['mx'] > b['mx'] else (b, a)
        if abs(a['mx'] - b['mx']) > .15: tips.append(f"{rt['n']} leans {ax[1].lower()}, while {lf['n']} leans {ax[0].lower()}.")
    if a['s'] != b['s']:
        st, wk = (a, b) if a['s'] > b['s'] else (b, a)
        tips.append(f"{st['n']} is stronger; {wk['n']} is the easier choice for the office.")
    if a['p'] != b['p']:
        ch = a if a['p'] < b['p'] else b
        tips.append(f"{ch['n']} costs less.")
    return tips
for a_id, b_id in COMPARES:
    a, b = BY[a_id], BY[b_id]
    title = f"{a['n']} vs {b['n']}: which should you buy?"
    desc = f"{a['n']} ({a['b']}) or {b['n']} ({b['b']})? Notes, strength, price and who each one suits, side by side."
    row = lambda lab, fa, fb: f'<tr><th>{lab}</th><td>{fa}</td><td>{fb}</td></tr>'
    notes = lambda q: e(', '.join(q['notes'][:7]))
    shared = sorted(set(a['notes']) & set(b['notes']))
    body = f"""</div></div><article class="prose wide"><h1>{e(a['n'])} vs {e(b['n'])}</h1>
<p class="lead">{' '.join(e(t) for t in verdict(a, b))}</p>
<table class="cmp"><thead><tr><th></th><th><a href="../perfumes/{a['id']}.html">{e(a['n'])}</a></th><th><a href="../perfumes/{b['id']}.html">{e(b['n'])}</a></th></tr></thead><tbody>
{row('Brand', e(a['b']), e(b['b']))}{row('Family', FN[a['f']], FN[b['f']])}{row('Key notes', notes(a), notes(b))}{row('Strength', STR[a['s']], STR[b['s']])}
{row('Best for', e(', '.join(a['tod'])), e(', '.join(b['tod'])))}{row('Seasons', e(', '.join(a['se'])), e(', '.join(b['se'])))}{row('Price', PR[a['p']], PR[b['p']])}
{row('Buy', shop_btn(a, 'go'), shop_btn(b, 'go'))}</tbody></table>
<p>{('They share ' + e(', '.join(shared)) + '.') if shared else 'They share no listed notes, so they feel different even when they sit near each other.'}</p>
<h2>{e(a['n'])}</h2><p>{e(a['d'])}</p><p class="small">{e(a['suits'])}</p>
<h2>{e(b['n'])}</h2><p>{e(b['d'])}</p><p class="small">{e(b['suits'])}</p>
<p style="margin-top:24px"><a href="../perfumes/{a['id']}.html">More about {e(a['n'])}</a> · <a href="../perfumes/{b['id']}.html">More about {e(b['n'])}</a></p></article>"""
    shell(title, desc, cmp_path(a_id, b_id), body, [('Home', 'index.html'), ('Guides', 'guides.html'), (f"{a['n']} vs {b['n']}", cmp_path(a_id, b_id))], og=f"assets/og/{a['id']}.png")

# ---------- note pages ----------
def rank(qs):
    pop = set(POPULAR)
    return sorted(qs, key=lambda q: (q['id'] not in pop, -q['s'], q['n']))
# ---------- best-for pages ----------
BEST = []
BEST_KEEP = {'date-night-perfumes', 'office-friendly-perfumes', 'long-lasting-perfumes', 'fresh-summer-perfumes', 'warm-winter-perfumes',
             'perfume-gifts-under-120', 'luxury-niche-perfumes', 'sweet-gourmand-perfumes', 'floral-perfumes-for-summer', 'woody-perfumes-for-winter'}
def add_best(sl, h1, lead, pred, desc_extra=''):
    qs = rank([q for q in data if pred(q)])
    if sl in BEST_KEEP and len(qs) >= 5: BEST.append((sl, h1, lead, qs[:16], desc_extra))
for f in FAMS:
    fam = FN[f].split(' (')[0]
    add_best(f'{f}-perfumes-for-summer', f'Best {fam.lower()} perfumes for summer', f'{fam} perfumes that suit warm weather.', lambda q, f=f: q['f'] == f and 'summer' in q['se'])
    add_best(f'{f}-perfumes-for-winter', f'Best {fam.lower()} perfumes for winter', f'{fam} perfumes that suit cold weather.', lambda q, f=f: q['f'] == f and 'winter' in q['se'])
    add_best(f'{f}-perfumes-under-120', f'Best {fam.lower()} perfumes under $120', f'{fam} perfumes in our under-$60 and up-to-$120 price ranges.', lambda q, f=f: q['f'] == f and q['p'] <= 2)
add_best('date-night-perfumes', 'Best date-night perfumes', 'Evening-friendly perfumes with enough presence to be noticed.', lambda q: 'evening' in q['tod'] and q['s'] >= 2 and q['f'] in ('amber', 'woody', 'floral', 'fruity'))
add_best('office-friendly-perfumes', 'Best office-friendly perfumes', 'Light to moderate daytime perfumes that will not fill a meeting room.', lambda q: 'day' in q['tod'] and q['s'] <= 2 and q['f'] in ('citrus', 'aquatic', 'green', 'floral', 'aromatic'))
add_best('long-lasting-perfumes', 'Best long-lasting perfumes', 'The strongest perfumes on our map: they project and last.', lambda q: q['s'] == 3)
add_best('fresh-summer-perfumes', 'Best fresh perfumes for summer', 'Citrus, aquatic and green perfumes for hot days.', lambda q: q['f'] in ('citrus', 'aquatic', 'green') and 'summer' in q['se'])
add_best('warm-winter-perfumes', 'Best warm perfumes for winter', 'Amber and woody perfumes for cold weather.', lambda q: q['f'] in ('amber', 'woody') and 'winter' in q['se'])
add_best('perfume-gifts-under-120', 'Best perfume gifts under $120', 'Well-known, easy-to-like perfumes in our under-$60 and up-to-$120 ranges.', lambda q: q['p'] <= 2 and q['id'] in POPULAR)
add_best('luxury-niche-perfumes', 'Best luxury and niche perfumes', 'Our luxury price range: niche houses and flagship scents.', lambda q: q['p'] == 3)
add_best('sweet-gourmand-perfumes', 'Best sweet gourmand perfumes', 'Vanilla, praline, caramel and other dessert-like notes.', lambda q: any(norm_note(x) in ('Vanilla', 'Praline', 'Caramel', 'Tonka Bean', 'Chocolate', 'Brown Sugar', 'Almond') for x in q['notes']) and q['t'] == 'sweet')
for sl, h1, lead, qs, _ in BEST:
    title = f"{h1} ({len(qs)} picks)"
    desc = f"{lead} {len(qs)} picks from our scent map, each with notes, strength and where to buy."
    body = f"""</div></div><article class="prose wide"><h1>{e(h1)}</h1><p class="lead">{e(lead)} Best-known picks come first.</p>
<ol class="ranklist">{''.join(f'<li><div><h3>{(f'<a href="../perfumes/{q["id"]}.html">' + e(q["n"]) + '</a>') if q['pg'] else e(q["n"])}</h3><p class="brand">{e(q["b"])} · {FN[q["f"]]} · {STR[q["s"]]} · {PR[q["p"]]}</p><p>{e(q["d"])}</p>{shop_btn(q, "go")}</div></li>' for q in qs)}</ol></article>"""
    shell(title, desc, f"best/{sl}.html", body, [('Home', 'index.html'), ('Guides', 'guides.html'), (h1, f"best/{sl}.html")])

# ---------- family hubs ----------
FDESC = {'floral': 'Flowers at the centre: rose, peony, jasmine, tuberose, orange blossom.', 'amber': 'Warm and rich: vanilla, resins, spices, tobacco. Often called oriental.',
         'woody': 'Woods at the centre: sandalwood, cedar, vetiver, oud, leather.', 'aromatic': 'Herbs and spice: lavender, sage, rosemary, pepper. The classic masculine fougère.',
         'citrus': 'Bright fruit peel: lemon, bergamot, orange, mandarin, grapefruit.', 'aquatic': 'Sea air, salt and clean water, often with citrus or woods.',
         'green': 'Leaves, grass, tea and fig: natural and fresh.', 'fruity': 'Berries, stone fruit, apple and pear, often with flowers.'}
for f in FAMS:
    fam = FN[f]; ax = AXES[f]
    qs = [q for q in data if q['f'] == f]
    quads = [(f'{ax[0]} · {ax[3]}', lambda q: q['mx'] < 0 and q['my'] >= 0), (f'{ax[1]} · {ax[3]}', lambda q: q['mx'] >= 0 and q['my'] >= 0),
             (f'{ax[0]} · {ax[2]}', lambda q: q['mx'] < 0 and q['my'] < 0), (f'{ax[1]} · {ax[2]}', lambda q: q['mx'] >= 0 and q['my'] < 0)]
    secs = ''.join(f'<h2>{e(t)}</h2><div class="simgrid">{"".join(card(q, "../") for q in rank([q for q in qs if pr(q)]))}</div>' for t, pr in quads if any(pr(q) for q in qs))
    bests = [b for b in BEST if b[0].startswith(f + '-')]
    title = f"{fam} perfumes: {len(qs)} picks on one map"
    desc = f"{FDESC[f]} {len(qs)} {fam.split(' (')[0].lower()} perfumes placed on two scales: {ax[0].lower()} to {ax[1].lower()}, {ax[2].lower()} to {ax[3].lower()}."
    body = f"""</div></div><article class="prose wide"><h1>{e(fam)} perfumes</h1><p class="lead">{e(FDESC[f])} We place every {fam.split(' (')[0].lower()} perfume on two scales that matter inside this family: <strong>{e(ax[0])} ↔ {e(ax[1])}</strong> and <strong>{e(ax[2])} ↔ {e(ax[3])}</strong>.</p>
<div class="minimap">{family_map(f)}</div>
{secs}
{('<h2>Guides</h2><ul class="linklist">' + ''.join(f'<li><a href="../best/{sl}.html">{e(h1)}</a></li>' for sl, h1, *_ in bests) + '</ul>') if bests else ''}
<p style="margin-top:24px"><a class="cta" href="../index.html#map">Open the interactive star map</a></p></article>"""
    shell(title, desc, f"families/{f}.html", body, [('Home', 'index.html'), (fam.split(' (')[0], f"families/{f}.html")], og=f"assets/og/family-{f}.png")

# ---------- guides hub ----------
body = f"""</div></div><article class="prose wide"><h1>Perfume guides</h1><p class="lead">Every list on My Perfume Guide, built from the same map.</p>
<h2>Scent families</h2><ul class="linklist cols">{''.join(f'<li><a href="families/{f}.html">{FN[f]}</a></li>' for f in FAMS)}</ul>
<h2>Best for…</h2><ul class="linklist cols">{''.join(f'<li><a href="best/{sl}.html">{e(h1)}</a></li>' for sl, h1, *_ in BEST)}</ul>
<h2>Head to head</h2><ul class="linklist cols">{''.join(f'<li><a href="{cmp_path(a, b)}">{e(BY[a]["n"])} vs {e(BY[b]["n"])}</a></li>' for a, b in COMPARES)}</ul>
<h2>Popular perfumes</h2><ul class="linklist cols">{''.join(f'<li><a href="perfumes/{p["id"]}.html">{e(p["n"])} <span class="small">({e(p["b"])})</span></a></li>' for p in sorted((q for q in data if q['pg']), key=lambda p: p['n']))}</ul></article>"""
shell('Perfume guides: families, best-of lists and comparisons · My Perfume Guide', 'Every perfume guide on My Perfume Guide: scent families, best-for lists, head-to-head comparisons and the best-known perfumes on our map.', 'guides.html', body, [('Home', 'index.html'), ('Guides', 'guides.html')])

# ---------- embeddable map ----------
open(OUT + '/embed.html', 'w', encoding='utf-8').write(f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>My Perfume Guide star map</title>
<meta name="robots" content="noindex"><link rel="canonical" href="{SITE_URL}"><style>html,body{{margin:0;background:#0B1026}}a{{display:block}}svg{{display:block;width:100%;height:auto}}p{{margin:0;padding:8px 12px;font:13px/1.4 system-ui,sans-serif;color:#C9C3DC;text-align:center}}p a{{display:inline;color:#E8D3A6}}</style></head>
<body><a href="{SITE_URL}#map" target="_blank" rel="noopener">{wheel_svg()}</a><p>{len(data)} perfumes in 8 scent families · <a href="{SITE_URL}" target="_blank" rel="noopener">Find yours on My Perfume Guide</a></p></body></html>""")

print('seo pages:', len(URLS), '| perfumes', sum(p['pg'] for p in data), '| compares', len(COMPARES), '| best', len(BEST))
