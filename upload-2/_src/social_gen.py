# Runs at the end of site_gen.py (after seo_gen.py). Builds:
#   - tall Pinterest images in OUT/pins/ (hosted on the site, so Pinterest can fetch them)
#   - SOCIAL_OUT/x/queue.json + images for the mini PC X poster
#   - SOCIAL_OUT/pinterest/pins_partN.csv for Pinterest's bulk upload (scheduled, UTC)
import csv, datetime, io, json, os, random, shutil

SOCIAL_OUT = os.environ.get('SOCIAL_OUT') or os.path.join(BUILD, 'social_out')
PIN_DIR = os.path.join(OUT, 'pins')
shutil.rmtree(PIN_DIR, ignore_errors=True); os.makedirs(PIN_DIR)
for sub in ('x/images', 'pinterest'):
    shutil.rmtree(os.path.join(SOCIAL_OUT, sub.split('/')[0]), ignore_errors=True)
for sub in ('x/images', 'pinterest'):
    os.makedirs(os.path.join(SOCIAL_OUT, sub), exist_ok=True)

PAGED = [p for p in data if p['pg']]
FAM = lambda f: FN[f].split(' (')[0]
URL = lambda path='': SITE_URL + path
SERIF = "Lora,'Crimson Text',Georgia,serif"
SANS = 'Inter,sans-serif'

# ---------------------------------------------------------------- pin images (1000x1500)
W, H = 1000, 1500
def stars_bg(seed):
    r = random.Random(seed)
    s = [f'<rect width="{W}" height="{H}" fill="#0B1026"/>']
    for _ in range(420):
        s.append(f'<circle cx="{r.random()*W:.0f}" cy="{r.random()*H:.0f}" r="{r.random()*1.1+.25:.2f}" fill="#fff" opacity="{r.random()*.5+.08:.2f}"/>')
    return ''.join(s)

def txt(x, y, t, size, fill='#F3ECE4', fam=SANS, weight=400, anchor='start', italic=False, ls=0, op=1):
    return (f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{size}" font-weight="{weight}" fill="{fill}" fill-opacity="{op}" '
            f'text-anchor="{anchor}"{" font-style=\"italic\"" if italic else ""}{f" letter-spacing=\"{ls}\"" if ls else ""}>{e(t)}</text>')

def lines(x, y, t, size, width, lh=1.25, **kw):
    out, ls = [], wrap(t, width)
    for i, l in enumerate(ls): out.append(txt(x, y + i * size * lh, l, size, **kw))
    return ''.join(out), y + len(ls) * size * lh

def embed(svg, x, y, w):
    """Place an <svg viewBox=...> string at x,y scaled to width w. Returns (markup, height)."""
    vb = svg[svg.index('viewBox="') + 9:].split('"')[0].split()
    vw, vh = float(vb[2]), float(vb[3]); sc = w / vw
    body = svg[svg.index('>') + 1:svg.rindex('</svg>')]
    return f'<g transform="translate({x},{y}) scale({sc:.4f})">{body}</g>', vh * sc

def frame(inner, seed):
    head = txt(W / 2, 92, 'MY PERFUME GUIDE', 26, fill='#C9A96E', anchor='middle', ls=6)
    foot = (f'<rect x="70" y="{H-200}" width="{W-140}" height="128" rx="64" fill="#C9A96E"/>'
            + txt(W / 2, H - 146, 'Find yours in 5 questions', 38, fill='#141210', weight=600, anchor='middle')
            + txt(W / 2, H - 102, 'myperfumeguide.com', 27, fill='#141210', anchor='middle', op=.8))
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{stars_bg(seed)}{head}{inner}{foot}</svg>'

def save_pin(name, svg):
    from PIL import Image
    png = cairosvg.svg2png(bytestring=svg.encode('utf-8'))
    Image.open(io.BytesIO(png)).convert('RGB').save(os.path.join(PIN_DIR, name + '.jpg'), 'JPEG', quality=86, optimize=False)
    return f'pins/{name}.jpg'

def pin_perfume(p):
    s = txt(W / 2, 190, FN[p['f']].upper(), 26, fill=SC[p['f']], anchor='middle', ls=4)
    t, y = lines(W / 2, 290, p['n'], 84, 16, lh=1.08, fam=SERIF, italic=True, anchor='middle')
    s += t + txt(W / 2, y + 6, p['b'], 34, fill='#C9C3DC', anchor='middle')
    t, y = lines(W / 2, y + 90, first_sentence(p['d']), 33, 44, lh=1.35, fill='#E9E4F5', anchor='middle')
    s += t
    m, mh = embed(family_map(p['f'], p['id']), 60, y + 10, W - 120)
    s += f'<rect x="58" y="{y+8}" width="{W-116}" height="{mh+4:.0f}" fill="none" stroke="#C9A96E" stroke-opacity=".35"/>' + m
    notes = ' · '.join(p['notes'][:4])
    s += txt(W / 2, y + mh + 70, notes, 28, fill='#C9A96E', anchor='middle')
    return frame(s, p['id'])

def pin_list(kicker, title, rows, seed, sub=None, color='#C9A96E'):
    s = txt(W / 2, 190, kicker.upper(), 26, fill=color, anchor='middle', ls=4)
    t, y = lines(W / 2, 290, title, 70, 20, lh=1.1, fam=SERIF, italic=True, anchor='middle')
    s += t
    if sub:
        t, y = lines(W / 2, y + 20, sub, 31, 46, lh=1.35, fill='#C9C3DC', anchor='middle'); s += t
    block = len(rows) * 172 - 22
    y = max(y + 50, y + 50 + ((H - 250) - (y + 50) - block) / 2)
    for i, (name, line2) in enumerate(rows):
        s += f'<rect x="90" y="{y}" width="{W-180}" height="150" rx="10" fill="#fff" fill-opacity=".05" stroke="#C9A96E" stroke-opacity=".3"/>'
        s += txt(130, y + 62, str(i + 1), 44, fill='#C9A96E', fam=SERIF, italic=True)
        s += txt(190, y + 62, name if len(name) < 34 else name[:32] + '…', 40, fam=SERIF)
        s += txt(190, y + 110, line2 if len(line2) < 52 else line2[:50] + '…', 26, fill='#C9C3DC')
        y += 172
    return frame(s, seed)

def pin_compare(a, b):
    s = txt(W / 2, 190, 'WHICH SHOULD YOU BUY?', 26, fill='#C9A96E', anchor='middle', ls=4)
    bottom = 0
    for i, q in enumerate((a, b)):
        cx = 260 + i * 480
        t, yy = lines(cx, 380, q['n'], 60, 12, lh=1.1, fam=SERIF, italic=True, anchor='middle'); s += t
        s += txt(cx, yy + 4, q['b'], 30, fill='#C9C3DC', anchor='middle')
        s += txt(cx, yy + 58, FN[q['f']], 28, fill=SC[q['f']], anchor='middle')
        s += txt(cx, yy + 104, STR[q['s']].capitalize() + ' · ' + PR[q['p']], 26, fill='#C9C3DC', anchor='middle', op=.85)
        for j, n in enumerate(q['notes'][:4]):
            s += txt(cx, yy + 170 + j * 46, n, 30, fill='#E9E4F5', anchor='middle')
        bottom = max(bottom, yy + 170 + min(4, len(q['notes'])) * 46)
    s += f'<line x1="{W/2}" y1="330" x2="{W/2}" y2="{bottom-20}" stroke="#C9A96E" stroke-opacity=".3"/>'
    s += f'<circle cx="{W/2}" cy="{(330+bottom)/2-30}" r="44" fill="#0B1026" stroke="#C9A96E" stroke-opacity=".6"/>' + txt(W / 2, (330 + bottom) / 2 - 14, 'vs', 46, fill='#C9A96E', fam=SERIF, italic=True, anchor='middle')
    vt = ' '.join(verdict(a, b)[:3])
    t, vy = lines(W / 2, bottom + 110, vt, 34, 44, lh=1.42, fill='#F3ECE4', anchor='middle')
    s += f'<rect x="90" y="{bottom+40}" width="{W-180}" height="{vy-bottom-40:.0f}" rx="12" fill="#fff" fill-opacity=".05" stroke="#C9A96E" stroke-opacity=".3"/>'
    return frame(s + t, a['id'] + b['id'])

def pin_quiz(i, title, sub):
    s = txt(W / 2, 190, 'PERFUME FINDER', 26, fill='#C9A96E', anchor='middle', ls=4)
    t, y = lines(W / 2, 300, title, 78, 15, lh=1.1, fam=SERIF, italic=True, anchor='middle'); s += t
    t, y = lines(W / 2, y + 30, sub, 34, 40, lh=1.35, fill='#C9C3DC', anchor='middle'); s += t
    m, mh = embed(wheel_svg(), 150, y + 20, W - 300); s += m
    return frame(s, 'quiz' + str(i))

# ---------------------------------------------------------------- content
HASH = ['#perfume #fragrance', '#fragrance #perfumecollection', '#perfume #scent', '#fragrancecommunity #perfume']
def x_len(t):   # X counts every URL as 23 characters
    import re
    return len(re.sub(r'https?://\S+', 'x' * 23, t))

pins, xs = [], []   # each: dict(kind, key, ...)
QUIZ = [('Not sure which perfume to buy?', 'Answer 5 quick questions and get one perfume you will actually wear.'),
        ('Find your signature scent', 'Five quick choices, no jargon. One perfume to try first, plus two backups.'),
        ('Stop blind-buying perfume', '160 fragrances from Chanel to Le Labo, matched to you in 5 questions.'),
        ('Which perfume fits you?', 'Sweet or fresh, day or night, soft or bold: tell us and we pick one.')]

for p in PAGED:
    fam = FAM(p['f']); page = URL(f"perfumes/{p['id']}.html")
    sims = [BY[i] for i in p['sim'][:3]]
    img1 = save_pin(p['id'], pin_perfume(p))
    pins.append(dict(kind='perfume', key=p['id'], img=img1, board=f'{fam} Perfumes', link=page,
                     title=f"{p['n']} by {p['b']}: notes and who it suits"[:100],
                     desc=(f"{p['d']} {p['suits']} See where it sits on our {fam.lower()} star map and find your own match in 5 questions.")[:500],
                     kw=f"{p['n']}, {p['b']}, {fam.lower()} perfume, perfume, fragrance"))
    img2 = save_pin(p['id'] + '-like', pin_list(f'If you love {p["n"]}'[:40], 'Try these next', [(q['n'], f"{q['b']} · {diff_words(p, q)}") for q in sims], p['id'] + 'l', color=SC[p['f']]))
    pins.append(dict(kind='like', key=p['id'], img=img2, board='Perfumes Like Your Favorite', link=page,
                     title=f"Perfumes like {p['n']}: 3 to try next"[:100],
                     desc=(f"Love {p['n']} by {p['b']}? These sit closest to it on our star map: " + '; '.join(f"{q['n']} by {q['b']} ({diff_words(p, q).lower()})" for q in sims) + '. Find your own match in 5 questions.')[:500],
                     kw=f"perfumes like {p['n']}, {p['n']} alternative, {fam.lower()} perfume"))
    hook = random.Random(p['id']).choice(['', 'Worth knowing: ', 'Scent profile: '])
    ss = p['suits'].split('. ')
    who = (ss[1] if 'balanced' in ss[0] else ss[0]).rstrip('.') + '.'
    t1 = f"{hook}{p['n']} by {p['b']}\n\n{first_sentence(p['d'])}\n\n{who}\n\nNotes + similar picks: {page}"
    if x_len(t1) > 270: t1 = f"{p['n']} by {p['b']}\n\n{first_sentence(p['d'])}\n\nNotes + similar picks: {page}"
    xs.append(dict(kind='perfume', key=p['id'], image=f"og/{p['id']}.png", text=t1))
    t2 = f"Love {p['n']}? Try these next:\n\n" + '\n'.join(f"• {q['n']} ({q['b']})" for q in sims) + f"\n\nHow they compare: {page}"
    xs.append(dict(kind='like', key=p['id'], image=img2, text=t2))

for f in FAMS:
    page = URL(f'families/{f}.html'); fam = FAM(f)
    best3 = [q for q in PAGED if q['f'] == f][:3] or [q for q in data if q['f'] == f][:3]
    img = save_pin('family-' + f, pin_list(f'{fam} perfumes', f'{len([q for q in data if q["f"] == f])} {fam.lower()} perfumes, mapped', [(q['n'], q['b']) for q in best3], 'fam' + f, sub=FDESC[f], color=SC[f]))
    pins.append(dict(kind='family', key=f, img=img, board='Perfume Guides', link=page, title=f'{FN[f]} perfumes: 20 picks on one star map'[:100],
                     desc=f"{FDESC[f]} We placed 20 {fam.lower()} perfumes on two scales: {AXES[f][0].lower()} to {AXES[f][1].lower()}, {AXES[f][2].lower()} to {AXES[f][3].lower()}. Stars close together smell alike.", kw=f'{fam.lower()} perfume, perfume guide, fragrance families'))
    xs.append(dict(kind='family', key=f, image=f'og/family-{f}.png',
                   text=f"{fam} perfumes, mapped ✨\n\n{FDESC[f]}\n\n20 picks on one star map, from {AXES[f][0].lower()} to {AXES[f][1].lower()}: {page}"))

for sl, h1, lead, qs, _ in BEST:
    page = URL(f'best/{sl}.html'); top = qs[:4]
    img = save_pin('best-' + sl, pin_list('Perfume guide', h1.replace('Best ', 'Best ').strip(), [(q['n'], f"{q['b']} · {FAM(q['f'])}") for q in top], sl, sub=lead))
    pins.append(dict(kind='best', key=sl, img=img, board='Perfume Guides', link=page, title=h1[:100],
                     desc=f"{lead} Top picks: " + ', '.join(f"{q['n']} by {q['b']}" for q in top) + '. Full list with notes and strength on My Perfume Guide.', kw=f'{h1.lower()}, perfume, fragrance'))
    xs.append(dict(kind='best', key=sl, image=img, text=f"{h1}:\n\n" + '\n'.join(f"• {q['n']} ({q['b']})" for q in top[:3]) + f"\n\nFull list: {page}"))

for a_id, b_id in COMPARES:
    a, b = BY[a_id], BY[b_id]; page = URL(f'compare/{a_id}-vs-{b_id}.html')
    img = save_pin(f'{a_id}-vs-{b_id}', pin_compare(a, b))
    v = verdict(a, b)
    pins.append(dict(kind='compare', key=a_id + b_id, img=img, board='Perfume Comparisons', link=page, title=f"{a['n']} vs {b['n']}: which should you buy?"[:100],
                     desc=f"{' '.join(v)} Notes, strength, price and who each one suits, side by side.", kw=f"{a['n']} vs {b['n']}, perfume comparison"))
    xs.append(dict(kind='compare', key=a_id + b_id, image=img, text=f"{a['n']} vs {b['n']} 🤔\n\n{v[0]}\n\nSide by side: {page}"))

for i, (t, sub) in enumerate(QUIZ):
    img = save_pin(f'quiz-{i+1}', pin_quiz(i, t, sub))
    pins.append(dict(kind='quiz', key=str(i), img=img, board='Perfume Finder Quiz', link=URL(), title=f'{t} Take the 5-question perfume quiz'[:100],
                     desc=f'{sub} Free perfume finder with 160 fragrances across eight scent families. No sign-up.', kw='perfume quiz, perfume finder, signature scent'))
    xs.append(dict(kind='quiz', key=str(i), image='og/home.png', text=f"{t}\n\n{sub}\n\n👉 {URL()}"))

# ---------------------------------------------------------------- ordering: mix kinds, keep the same perfume apart
def mix(items, gap=12, seed=11):
    r = random.Random(seed)
    pool = {}
    for it in items: pool.setdefault(it['kind'], []).append(it)
    for v in pool.values(): r.shuffle(v)
    weights = {'perfume': 5, 'like': 5, 'family': 1, 'best': 1.2, 'compare': 1.2, 'quiz': .6}
    out, recent = [], []
    while any(pool.values()):
        kinds = [k for k in pool if pool[k]]
        k = r.choices(kinds, [weights[x] * len(pool[x]) for x in kinds])[0]
        pick = next((it for it in pool[k] if it['key'] not in recent), pool[k][0])
        pool[k].remove(pick); out.append(pick)
        recent = (recent + [pick['key']])[-gap:]
    return out

xs = mix(xs)
for h, it in zip(range(len(xs)), xs):
    tag = HASH[h % len(HASH)]
    if x_len(it['text'] + '\n' + tag) <= 280: it['text'] += '\n' + tag
    assert x_len(it['text']) <= 280, (x_len(it['text']), it['text'])
    it['id'] = f'{h+1:03d}-{it["kind"]}-{it["key"]}'[:60]
    src = os.path.join(OUT, 'assets', it['image']) if it['image'].startswith('og/') else os.path.join(OUT, it['image'])
    dst = os.path.join(SOCIAL_OUT, 'x', 'images', os.path.basename(src))
    shutil.copyfile(src, dst); it['image'] = 'images/' + os.path.basename(src)
json.dump([{k: it[k] for k in ('id', 'text', 'image')} for it in xs], open(os.path.join(SOCIAL_OUT, 'x', 'queue.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# Pinterest: 3 a day at US-friendly times (UTC), 15 days per file
pins = mix(pins, seed=5)
START = datetime.date.fromisoformat(os.environ.get('PIN_START', '2026-12-30'))
SLOTS = ['14:00:00', '19:00:00', '01:00:00']   # 9am, 2pm, 8pm US Eastern (the last one is the next UTC day)
part = []
for i, pn in enumerate(pins):
    day, slot = divmod(i, 3)
    d = START + datetime.timedelta(days=day + (1 if slot == 2 else 0))
    pn['when'] = f'{d.isoformat()}T{SLOTS[slot]}'
    part.append(pn)
files = []
for n in range(0, len(part), 45):
    chunk = part[n:n + 45]
    fn = os.path.join(SOCIAL_OUT, 'pinterest', f'pins_part{n//45+1}.csv')
    with open(fn, 'w', encoding='utf-8', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['Title', 'Media URL', 'Pinterest board', 'Thumbnail', 'Description', 'Link', 'Publish date', 'Keywords'])
        for pn in chunk:
            w.writerow([pn['title'], URL(pn['img']), pn['board'], '', pn['desc'], pn['link'], pn['when'], pn['kw']])
    files.append((os.path.basename(fn), chunk[0]['when'][:10], chunk[-1]['when'][:10], len(chunk)))
json.dump(files, open(os.path.join(SOCIAL_OUT, 'pinterest', 'parts.json'), 'w'), indent=1)
print('social: pins', len(pins), '| x posts', len(xs), '| csv parts', [(f[0], f[1], f[2], f[3]) for f in files])
