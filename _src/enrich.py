# Runs inside site_gen.py after `data` is loaded. Replaces third-party descriptions with our own text
# and adds facts derived from our map: percentiles, who-it-suits, similar perfumes, notes index.
import json, math, os, re

FAMS = ['floral', 'amber', 'woody', 'aromatic', 'citrus', 'aquatic', 'green', 'fruity']
FNAME = {'floral': 'Floral', 'amber': 'Amber', 'woody': 'Woody', 'aromatic': 'Aromatic', 'citrus': 'Citrus', 'aquatic': 'Aquatic', 'green': 'Green', 'fruity': 'Fruity'}
FWORD = {'floral': 'floral', 'amber': 'amber (oriental)', 'woody': 'woody', 'aromatic': 'aromatic', 'citrus': 'citrus', 'aquatic': 'aquatic', 'green': 'green', 'fruity': 'fruity'}
STRW = ['', 'light', 'moderate', 'strong']
HAND = json.load(open(os.path.join(BUILD, 'desc_hand.json'), encoding='utf-8'))
POPULAR = list(HAND.keys()) + [p['id'] for p in data if p['id'].startswith('chanel-')]
PAGED = set(POPULAR)   # perfumes that get their own page; the rest live on the map and quiz only
for p in data: p['pg'] = 1 if p['id'] in PAGED else 0

def lst(a, n=3):
    a = [x for x in a if x][:n]
    if not a: return ''
    return a[0] if len(a) == 1 else ', '.join(a[:-1]) + ' and ' + a[-1]

def lean(p):
    ax = AXES[p['f']]
    xs = ax[0] if p['mx'] < -.25 else ax[1] if p['mx'] > .25 else None
    ys = ax[2] if p['my'] < -.25 else ax[3] if p['my'] > .25 else None
    return xs, ys

def auto_desc(p):
    xs, ys = lean(p)
    fam = FWORD[p['f']]
    side = ' and '.join(w.lower() for w in (xs, ys) if w) or 'balanced'
    if p['top'] and p['base']:
        body = f"It opens with {lst(p['top'])}, moves into {lst(p['mid'])} and dries down to {lst(p['base'])}."
    else:
        body = f"Key notes are {lst(p['notes'], 5)}."
    h = sum(map(ord, p['id'])) % 3
    first = [f"A {STRW[p['s']]} {fam} scent that leans {side}.",
             f"{p['n']} sits on the {side} side of the {FNAME[p['f']].lower()} family, with {STRW[p['s']]} strength.",
             f"Within the {FNAME[p['f']].lower()} family, {p['n']} is {side} and {STRW[p['s']]} in strength."][h]
    return first + ' ' + body

def suits(p):
    se = p['se']; tod = p['tod']
    when = 'day and evening' if ('day' in tod and 'evening' in tod) else 'daytime' if 'day' in tod else 'evenings'
    seas = 'all year' if len(se) >= 3 else ' and '.join(se) if se else 'any season'
    xs, ys = lean(p)
    ws = [w.lower() for w in (xs, ys) if w]
    lead = (f"{FNAME[p['f']].lower()} scents: {', '.join(ws)}") if ws else f"balanced {FNAME[p['f']].lower()} scents"
    reach = {1: 'It stays close to the skin, so it suits the office and warm days.', 2: 'It is noticeable without filling the room.', 3: 'It projects and lasts, so one or two sprays are enough.'}[p['s']]
    return f"For people who like {lead}. Best for {when}, {seas}. {reach}"

for p in data:
    if p['shop'] in ('kierin', 'future'): pass   # own description already in perfumes.json
    elif not p['id'].startswith('chanel-'):
        p['d'] = HAND.get(p['id']) or auto_desc(p)
    elif p['id'] in HAND:
        p['d'] = HAND[p['id']]
    p['suits'] = suits(p)

# percentiles within the family (how sweet/warm, how far toward the right-hand axis)
for f in FAMS:
    g = [p for p in data if p['f'] == f]
    for key, out in (('my', 'py'), ('mx', 'px')):
        order = sorted(g, key=lambda q: q[key])
        for r, q in enumerate(order):
            q[out] = round(100 * r / (len(g) - 1))

def fact_lines(p):
    ax = AXES[p['f']]; fam = FNAME[p['f']].lower(); out = []
    def one(pct, hi_word, lo_word):
        if pct >= 95: return f"Further toward \u201c{hi_word}\u201d than any other {fam} perfume on our map"
        if pct <= 5: return f"Further toward \u201c{lo_word}\u201d than any other {fam} perfume on our map"
        if pct >= 60: return f"Further toward \u201c{hi_word}\u201d than {pct}% of the {fam} perfumes here"
        if pct <= 40: return f"Further toward \u201c{lo_word}\u201d than {100 - pct}% of the {fam} perfumes here"
    for x in (one(p['py'], ax[3].lower(), ax[2].lower()), one(p['px'], ax[1].lower(), ax[0].lower())):
        if x: out.append(x)
    return out

# similar: 5 nearest in the family + the nearest star from a neighbouring family on the wheel
def fam_dist(a, b): return math.hypot(a['mx'] - b['mx'], a['my'] - b['my'])
def wheel_dist(a, b): return math.hypot(a['wx'] - b['wx'], a['wy'] - b['wy'])
for p in data:
    same = sorted((q for q in data if q['id'] != p['id'] and q['f'] == p['f']), key=lambda q: fam_dist(p, q))
    p['sim'] = [q['id'] for q in same[:5]]
    other = sorted((q for q in data if q['f'] != p['f']), key=lambda q: wheel_dist(p, q))
    p['simx'] = other[0]['id']

# notes index (merge spelling variants)
SYN = {'jasmine sambac': 'Jasmine', 'cedar': 'Cedarwood', 'ambrox': 'Ambroxan', 'bitter orange': 'Bitter Orange', 'orange blossom': 'Orange Blossom',
       'may rose': 'Rose', 'turkish rose': 'Rose', 'tonka': 'Tonka Bean', 'madagascar vanilla': 'Vanilla', 'white musk': 'Musk', 'sea salt': 'Salt',
       'pink peony': 'Peony', 'woody notes': None, 'floral notes': None, 'white flowers': None, 'spice': None, 'fruit': None, 'aquatic notes': 'Sea Notes', 'aquatic accord': 'Sea Notes', 'wood': None}
def norm_note(n):
    k = n.strip().lower()
    if k in SYN: return SYN[k]
    return n.strip().title().replace("'S", "'s")
NOTES = {}
for p in data:
    for n in set(filter(None, (norm_note(x) for x in p['notes']))):
        NOTES.setdefault(n, []).append(p['id'])
NOTE_PAGES = {n: ids for n, ids in sorted(NOTES.items(), key=lambda kv: -len(kv[1])) if len(ids) >= 6}
slug = lambda s: re.sub(r'[^a-z0-9]+', '-', s.lower().replace('&', 'and').replace('ô', 'o').replace('è', 'e').replace('é', 'e').replace('ï', 'i').replace('ç', 'c')).strip('-')
for p in data:
    p['notepages'] = [n for n in sorted(set(filter(None, (norm_note(x) for x in p['notes'])))) if n in NOTE_PAGES]

BRANDS = {}
for p in data: BRANDS.setdefault(p['b'], []).append(p['id'])
BRAND_PAGES = {b: ids for b, ids in BRANDS.items() if len(ids) >= 2}

# one-line card tagline: two key notes + a mood
MOOD = {('sweet',1):'soft and sweet',('sweet',2):'warm and cosy',('sweet',3):'rich and glowing',
        ('fresh',1):'light and airy',('fresh',2):'clean and bright',('fresh',3):'crisp and bold'}
for p in data:
    ns = [n for n in p['notes'] if len(n) < 18][:2] or p['notes'][:2]
    a = ns[0].capitalize(); b = ns[1].lower() if len(ns) > 1 else ''
    p['tag'] = (f"{a} & {b}, " if b else f"{a}, ") + MOOD.get((p['t'], p['s']), 'easy to wear')
