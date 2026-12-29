"""Builds perfumes.json for the 8-family version.
Each perfume gets: f (one of 8 families), mx/my (position on that family's own two axes, -1..1),
wx/wy (position on the overview wheel), t (sweet/fresh, for the list), s (strength), p (price tier).
"""
import json, math, random

P = {}
for l in open('/home/claude/dl/scento/repo/perfumes.jsonl'):
    p = json.loads(l); P[p['id']] = p

# family order around the wheel (clockwise from top)
FAM = ['floral', 'amber', 'woody', 'aromatic', 'citrus', 'aquatic', 'green', 'fruity']

ASSIGN = """
floral: lancome-la-vie-est-belle-parfum viktor-rolf-flowerbomb ariana-grande-ari kenzo-flower-by-kenzo-parfum mugler-alien valentino-donna-born-in-roma gucci-flora-gorgeous-gardenia prada-paradoxe dior-jadore chloe-chloe-eau-de-parfum ysl-libre gucci-bloom jo-malone-peony-and-blush-suede byredo-blanche narciso-rodriguez-for-her maison-margiela-replica-lazy-sunday-morning byredo-bal-dafrique lancome-idole givenchy-linterdit
amber: ariana-grande-cloud carolina-herrera-good-girl-parfum ysl-black-opium kayali-vanilla-28 rabanne-olympea viktor-rolf-bonbon viktor-rolf-spicebomb-extreme tom-ford-tobacco-vanille mfk-baccarat-rouge-540 kilian-angels-share valentino-uomo-born-in-roma-intense le-labo-another-13 byredo-mojave-ghost
woody: maison-margiela-replica-by-the-fireplace tom-ford-oud-wood le-labo-santal-33 givenchy-gentleman montblanc-explorer diptyque-tam-dao byredo-gypsy-water creed-aventus guerlain-vetiver hermes-terre-dhermes-eau-intense-vetiver tom-ford-tuscan-leather
aromatic: ysl-y-eau-de-parfum jean-paul-gaultier-le-male-toilette parfums-de-marly-layton versace-eros-eau-de-toilette ysl-la-nuit-de-lhomme dior-sauvage-eau-de-toilette versace-dylan-blue hugo-boss-boss-bottled prada-luna-rossa-carbon guerlain-jicky
citrus: clinique-happy dolce-gabbana-light-blue-toilette tom-ford-neroli-portofino dior-eau-sauvage acqua-di-parma-colonia-essenza atelier-cologne-orange-sanguine creed-neroli-sauvage diptyque-leau-des-hesperides acqua-di-parma-arancia-di-capri jo-malone-tangerine-honey kilian-moonlight-in-heaven
aquatic: issey-miyake-leau-dissey-toilette jo-malone-wood-sage-and-sea-salt issey-miyake-leau-dissey-pour-homme armani-acqua-di-gio davidoff-cool-water-toilette bvlgari-aqva-pour-homme ralph-lauren-polo-blue creed-silver-mountain-water issey-miyake-leau-majeure-dissey armani-acqua-di-gio-profondo-parfum
green: hermes-un-jardin-sur-le-nil creed-green-irish-tweed le-labo-the-noir-29 jo-malone-earl-grey-and-cucumber bvlgari-eau-parfumee-au-the-vert kilian-fievre-verte maison-margiela-replica-when-the-rain-stops maison-margiela-replica-under-the-lemon-trees byredo-mixed-emotions diptyque-philosykos-parfum
fruity: burberry-her ysl-mon-paris marc-jacobs-daisy-eau-so-fresh jo-malone-english-pear-and-freesia carolina-herrera-very-good-girl tom-ford-lost-cherry tom-ford-bitter-peach mugler-angel-nova nina-ricci-nina-toilette juliette-has-a-gun-pear-inc kayali-eden-juicy-apple
"""
FOF = {}
for line in ASSIGN.strip().splitlines():
    k, ids = line.split(':')
    for i in ids.split():
        FOF[i] = k.strip()

# keyword weights per family: x axis (negative side, positive side), y axis (notes + character words)
def kw(s):
    return [w.strip() for w in s.split(',') if w.strip()]
AX = {
 'floral':  dict(xn=kw('rose,peony,violet,iris,freesia,magnolia,lilac,geranium,pink peony,orris'),
                 xp=kw('jasmine,tuberose,gardenia,orange blossom,ylang,neroli,frangipani,honeysuckle,jasmine sambac'),
                 yp=kw('vanilla,praline,caramel,tonka,honey,brown sugar,patchouli,amber'), cp=kw('sweet,warm,amber,creamy'), cn=kw('fresh,clean,musky,citrusy,green')),
 'amber':   dict(xn=kw('vanilla,praline,caramel,coffee,chocolate,cacao,tonka,honey,almond,coconut,sugar,marshmallow,cocoa,lavender'),
                 xp=kw('saffron,incense,frankincense,myrrh,labdanum,cinnamon,clove,pepper,tobacco,oud,benzoin,cardamom,leather,olibanum,cognac,rum,fir'),
                 yp=kw('tobacco,oud,leather,patchouli,incense,cognac'), cp=kw('smoky,resinous,earthy,leathery,warm'), cn=kw('fresh,fruity,floral,powdery,clean,musky')),
 'woody':   dict(xn=kw('sandalwood,cashmere,iris,tonka,vanilla,musk,cashmeran,violet,lavender,orris'),
                 xp=kw('vetiver,cedar,leather,oud,smoke,birch,incense,cypress,guaiac,pepper,juniper,pine,suede,saffron'),
                 yp=kw('vanilla,tonka,chestnut,amber,leather,oud'), cp=kw('sweet,warm,amber,smoky,resinous'), cn=kw('fresh,citrusy,herbal,green,salty')),
 'aromatic':dict(xn=kw('lavender,sage,rosemary,mint,basil,lavandin,thyme,tarragon,clary sage,fern,liquorice'),
                 xp=kw('pepper,cardamom,ginger,cinnamon,nutmeg,saffron,elemi,apple,juniper'),
                 yp=kw('vanilla,tonka,amber,benzoin,amberwood'), cp=kw('sweet,warm,amber'), cn=kw('fresh,citrusy,salty,clean')),
 'citrus':  dict(xn=kw('lemon,grapefruit,bergamot,lime,petitgrain,bitter orange,yuzu,verbena,rosemary,mint'),
                 xp=kw('orange,mandarin,blood orange,tangerine,honey,mango,caramel,neroli,orange blossom'),
                 yp=kw('sandalwood,cedarwood,vetiver,honey,caramel,tobacco,amber,pepper'), cp=kw('woody,warm,sweet,amber,spicy'), cn=kw('fresh,clean,herbal')),
 'aquatic': dict(xn=kw('sea notes,salt,aquatic,calone,marine,seaweed,ambergris,sea salt,aquatic accord'),
                 xp=kw('cucumber,melon,mint,green,violet leaf,tea,lotus,freesia,yuzu,lemon,mandarin,bergamot'),
                 yp=kw('patchouli,vetiver,cedarwood,sandalwood,amber,musk,woody'), cp=kw('woody,warm,amber,earthy,powdery'), cn=kw('fresh,citrusy,clean')),
 'green':   dict(xn=kw('galbanum,violet leaf,grass,ivy,green leaves,cucumber,vegetal,absinthe,basil,clover,mint,verbena,lemon'),
                 xp=kw('tea,fig,maté,matcha,mango,bay,fig leaf,coconut,beeswax'),
                 yp=kw('vetiver,patchouli,oakmoss,moss,cedarwood,sandalwood,incense,pine'), cp=kw('earthy,woody,resinous,warm'), cn=kw('fresh,citrusy,clean')),
 'fruity':  dict(xn=kw('raspberry,cherry,peach,blackcurrant,plum,lychee,strawberry,mango,blueberry,red currant,apricot,berries,griotte'),
                 xp=kw('apple,pear,green apple,red apple,quince,citrus,lemon,lime,grapefruit'),
                 yp=kw('vanilla,praline,almond,brown sugar,caramel,tonka,sugar,balsam,honey'), cp=kw('sweet,warm,creamy'), cn=kw('fresh,citrusy,green,clean')),
}
AXLABEL = {
 'floral':  ['Rose & peony', 'White flowers', 'Clean & airy', 'Warm & sweet'],
 'amber':   ['Vanilla & gourmand', 'Spice & resin', 'Soft', 'Deep & smoky'],
 'woody':   ['Creamy woods', 'Dry & smoky', 'Fresh', 'Warm'],
 'aromatic':['Herbal', 'Spicy', 'Fresh & bright', 'Sweet & warm'],
 'citrus':  ['Zesty & bitter', 'Juicy & sweet', 'Light splash', 'Warm & lasting'],
 'aquatic': ['Sea & salt', 'Green & airy', 'Cool & light', 'Woody & warm'],
 'green':   ['Leafy & sharp', 'Tea & fig', 'Light & airy', 'Earthy & deep'],
 'fruity':  ['Berries & stone fruit', 'Crisp apple & pear', 'Fresh & juicy', 'Sweet & candied'],
}

def has(notes, w):
    w = w.lower()
    for n in notes:
        n = n.lower()
        if n == w or (len(w) > 3 and w in n.split()) or (len(w) > 4 and w in n):
            # 'orange' should not count for 'bitter orange'
            if w == 'orange' and ('bitter' in n or 'blossom' in n or 'blood' in n):
                continue
            return True
    return False

SY = {'sweet': 1, 'warm': .6, 'amber': .6, 'resinous': .4, 'creamy': .3, 'powdery': .2, 'fruity': .2, 'fresh': -1, 'citrusy': -1, 'green': -.8, 'herbal': -.6, 'salty': -.8, 'clean': -.5}
SYF = {'Velvet Sweet': 1.5, 'Amber & Resin': 1, 'Sunlit Citrus': -1.5, 'Green Leaf': -1, 'Salt & Mineral': -1.5}
BUDGET = {'Ariana Grande', 'Clinique', 'Davidoff', 'Nina Ricci', 'Elizabeth Arden'}
LUX = {'Creed', 'Maison Francis Kurkdjian', 'Le Labo', 'Byredo', 'Diptyque', 'Tom Ford', 'Kilian Paris', 'Parfums de Marly',
       'Maison Margiela Fragrances', 'Jo Malone London', 'Hermès', 'Frédéric Malle', 'Acqua di Parma', 'Atelier Cologne'}
CONC = {'eau-de-toilette': 'Eau de Toilette', 'eau-de-parfum': 'Eau de Parfum', 'parfum': 'Parfum', 'extrait': 'Extrait',
        'elixir': 'Elixir', 'eau-de-cologne': 'Eau de Cologne', '': ''}
HOUSE = {'Giorgio Armani': 'Armani'}

out = []
for i, f in FOF.items():
    p = P[i]; ch = p['character']; notes = p['notes']; A = AX[f]
    x = sum(1 for w in A['xp'] if has(notes, w)) - sum(1 for w in A['xn'] if has(notes, w))
    y = sum(1 for w in A['yp'] if has(notes, w)) * .8 + sum(1 for c in ch if c in A['cp']) - sum(1 for c in ch if c in A['cn'])
    s = {'eau-de-toilette': 1, 'eau-de-cologne': 1, 'eau-de-parfum': 2, '': 2}.get(p['concentration'], 3)
    sy = sum(SY.get(c, 0) for c in ch) + SYF.get(p['family'], 0)
    if sy > 1.2 and s < 3: s += 1
    s = min(s, 3)
    if f in ('amber', 'citrus', 'aquatic'): y += (s - 2) * .7     # depth axis also follows strength
    house = HOUSE.get(p['house'], p['house'])
    tier = 1 if p['house'] in BUDGET else 3 if p['house'] in LUX else 2
    out.append(dict(id=i, n=p['name'], b=house.replace(' Fragrances', '').replace(' London', ''), c=CONC[p['concentration']],
                    f=f, t='sweet' if sy > 0 else 'fresh', rx=x, ry=y, s=s, p=tier, se=p['seasons'], tod=p['times_of_day'],
                    top=p['top_notes'], mid=p['heart_notes'], base=p['base_notes'], notes=notes, d=p['description'], src=p['url'], img=''))

# hand corrections where keyword counting can't see the character (raw x, raw y nudges)
NUDGE = {
 'ysl-black-opium': (-1, 0), 'tom-ford-tobacco-vanille': (1.5, 1.5), 'kayali-vanilla-28': (-2, -.5), 'ariana-grande-cloud': (-1, -1.5),
 'le-labo-another-13': (0, -2.5), 'byredo-mojave-ghost': (0, -2), 'mfk-baccarat-rouge-540': (1, 0), 'maison-margiela-replica-by-the-fireplace': (1, 1.5),
 'diptyque-tam-dao': (-1.5, -.5), 'le-labo-santal-33': (-1, 0), 'tom-ford-tuscan-leather': (1.5, 1), 'creed-aventus': (.5, -1),
 'dior-sauvage-eau-de-toilette': (1, -1), 'jean-paul-gaultier-le-male-toilette': (-1, 2), 'guerlain-jicky': (-1, 1), 'versace-eros-eau-de-toilette': (-.5, 1.5),
 'jo-malone-wood-sage-and-sea-salt': (-1, .5), 'armani-acqua-di-gio': (-1, 0), 'davidoff-cool-water-toilette': (-.5, 0), 'issey-miyake-leau-dissey-toilette': (1.5, -.5),
 'jo-malone-tangerine-honey': (1, 1.5), 'dior-eau-sauvage': (-1, 0), 'kilian-moonlight-in-heaven': (1.5, .5), 'clinique-happy': (.5, -.5),
 'hermes-un-jardin-sur-le-nil': (1.5, 0), 'diptyque-philosykos-parfum': (1.5, .5), 'kilian-fievre-verte': (-1, 1), 'creed-green-irish-tweed': (-1, 0),
 'tom-ford-lost-cherry': (-1, 2), 'tom-ford-bitter-peach': (-1, 1.5), 'kayali-eden-juicy-apple': (1.5, .5), 'juliette-has-a-gun-pear-inc': (1.5, 0),
 'dior-jadore': (1, -.5), 'gucci-bloom': (1.5, -.5), 'chloe-chloe-eau-de-parfum': (-1.5, -.5), 'lancome-idole': (-1.5, -.5),
 'byredo-blanche': (0, -1.5), 'maison-margiela-replica-lazy-sunday-morning': (0, -1.5), 'mugler-alien': (1.5, .5), 'viktor-rolf-flowerbomb': (-.5, .5),
}
for o in out:
    dx, dy = NUDGE.get(o['id'], (0, 0)); o['rx'] += dx; o['ry'] += dy

FIX = {'chloe-chloe-eau-de-parfum': (-.75, -.4), 'ysl-libre': (.7, .3), 'hugo-boss-boss-bottled': (.8, .3),
 'davidoff-cool-water-toilette': (-.3, -.2), 'ralph-lauren-polo-blue': (.5, -.05), 'maison-margiela-replica-when-the-rain-stops': (-.45, -.3),
 'hermes-un-jardin-sur-le-nil': (.65, -.2), 'diptyque-philosykos-parfum': (.6, .55)}
# normalise within each family: half by value, half by rank, so every map is evenly spread
rnd = random.Random(11)
for f in FAM:
    g = [o for o in out if o['f'] == f]
    for ax, key in (('rx', 'mx'), ('ry', 'my')):
        vals = [o[ax] for o in g]; m = max(abs(v) for v in vals) or 1
        order = sorted(range(len(g)), key=lambda k: (vals[k], g[k]['id']))
        rank = {k: (r / (len(g) - 1) * 2 - 1) if len(g) > 1 else 0 for r, k in enumerate(order)}
        for k, o in enumerate(g):
            o[key] = .5 * vals[k] / m + .5 * rank[k] + rnd.uniform(-.06, .06)
    for o in g:
        if o['id'] in FIX:
            fx, fy = FIX[o['id']]
            if fx is not None: o['mx'] = fx
            if fy is not None: o['my'] = fy
    # push apart stars that sit on top of each other
    for _ in range(60):
        for a in g:
            for b in g:
                if a is b: continue
                dx, dy = a['mx'] - b['mx'], a['my'] - b['my']; d = math.hypot(dx, dy)
                if d < .2:
                    k = (.2 - d) / 2 / (d or 1)
                    a['mx'] += dx * k; a['my'] += dy * k
    for o in g:
        o['mx'] = round(max(-.86, min(.86, o['mx'])), 3); o['my'] = round(max(-.86, min(.86, o['my'])), 3)

# overview wheel: angle by family (+ lean along its own x axis), distance by strength
for o in out:
    a0 = FAM.index(o['f']) * 45
    ang = math.radians(a0 + o['mx'] * 16)
    r = .3 + .2 * o['s'] + (o['my'] + 1) / 2 * .12 - .06 + rnd.uniform(-.03, .03)
    r = min(r, .95)
    o['wx'] = round(math.sin(ang) * r, 3); o['wy'] = round(math.cos(ang) * r, 3)
    del o['rx'], o['ry']

# keep a stable, readable order: by family then name
out.sort(key=lambda o: (FAM.index(o['f']), o['n']))
json.dump(out, open('perfumes.json', 'w'), ensure_ascii=False)
json.dump(AXLABEL, open('axes.json', 'w'))
for f in FAM:
    g = [o for o in out if o['f'] == f]
    print(f'== {f} ({len(g)})  x: {AXLABEL[f][0]} ← → {AXLABEL[f][1]}   y: {AXLABEL[f][2]} ↓ ↑ {AXLABEL[f][3]}')
    for o in sorted(g, key=lambda o: o['mx']):
        print(f"   x{o['mx']:+.2f} y{o['my']:+.2f} s{o['s']} p{o['p']} {o['b']} — {o['n']}")
print(len(out))
