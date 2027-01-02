"""Adds the Future Society perfumes (sold through Awin, advertiser 125890) to perfumes.json. Safe to run again.
Notes: wearefuturesociety.com product pages, checked 2027-01-02. Descriptions are ours.
The programme's full terms were not checked, so the same careful rules as KIERIN apply: no page of their own
(never add them to desc_hand.json), no brand name in page metadata, and the drawn bottle instead of brand photos.
"""
import json, math, os
HERE = os.path.dirname(os.path.abspath(__file__)); FN = os.path.join(HERE, 'perfumes.json')
FAM = ['floral', 'amber', 'woody', 'aromatic', 'citrus', 'aquatic', 'green', 'fruity']
SP, SU, AU, WI = 'spring', 'summer', 'autumn', 'winter'; D, E = 'day', 'evening'
# id, name, family, sweet/fresh, strength, price tier, seasons, times, top, heart, base, other notes, map target, description
R = [
 ('solar-canopy', 'Solar Canopy', 'fruity', 'sweet', 2, 2, [SP, SU], [D, E], ['Red Currant', 'Bergamot'], ['Rose', 'Lychee', 'Magnolia'], ['Vetiver', 'Amberwood', 'Pink Sugar'], [], (-.4, .3),
  'Red currant and lychee over rose and magnolia, warmed by amberwood and a little sugar. Inspired by a Hawaiian hibiscus relative last recorded in 1912.'),
 ('floating-forest', 'Floating Forest', 'aquatic', 'fresh', 2, 2, [SP, SU], [D], ['Bergamot', 'Black Pepper'], ['Freesia', 'Water Lily', 'Rose'], ['Musk', 'Wet Stones', 'Papyrus'], [], (.5, -.3),
  'Water lily and freesia floating over wet stones and papyrus, with a cool bergamot start. A quiet, green kind of aquatic.'),
 ('wandering-rain', 'Wandering Rain', 'aquatic', 'fresh', 2, 2, [SP, SU, AU], [D, E], ['Mimosa', 'Pear', 'Lemon', 'Incense'], ['Black Tea', 'Blue Lotus', 'Orris', 'Clary Sage'], ['Musk', 'Ambrette', 'Eucalyptus', 'Violet Leaf'], [], (.3, .2),
  'Rain while it is still in the sky: eucalyptus and pear, then blue lotus and black tea, with soft musk underneath.'),
 ('cloud-reverie', 'Cloud Reverie', 'amber', 'sweet', 2, 2, [SP, AU, WI], [D, E], [], [], [], ['Vanilla', 'Iris', 'Sugar', 'Aldehydes', 'Aquatic Flowers', 'Seaweed', 'Musk'], (-.45, -.6),
  'Airy vanilla and powdery iris with a sparkle of aldehydes. Sweet, but light enough to feel like fabric rather than dessert.'),
 ('haunted-rose', 'Haunted Rose', 'floral', 'sweet', 3, 2, [AU, WI], [E], ['Black Pepper', 'Saffron'], ['Rose', 'Passion Fruit'], ['Ambroxan', 'Sandalwood'], [], (-.7, .5),
  'Rose with saffron, black pepper and a splash of passion fruit over sandalwood. Spicy and smoky, for people who find most roses too polite.'),
 ('grassland-opera', 'Grassland Opera', 'green', 'fresh', 2, 2, [SP, SU, AU], [D], ['Clary Sage', 'Ginger', 'Fig Leaf'], ['Ylang Ylang', 'Jasmine', 'Mimosa'], ['Sandalwood', 'Patchouli', 'Guaiac Wood'], [], (-.2, .15),
  'Fig leaf, sage and ginger with yellow flowers behind them, settling into soft woods. Green all the way through, without a bitter edge.'),
 ('reclaimed-flame', 'Reclaimed Flame', 'citrus', 'fresh', 2, 2, [SP, SU, AU], [D, E], ['Bergamot', 'Grapefruit'], ['Geranium', 'Turmeric', 'Eucalyptus'], ['Armoise', 'Chamomile'], [], (-.5, .35),
  'Grapefruit and bergamot with turmeric, geranium and eucalyptus: a dry, herbal citrus with some warmth to it.'),
 ('invisible-woods', 'Invisible Woods', 'woody', 'fresh', 2, 2, [SP, AU], [D], ['Grapefruit', 'Eucalyptus', 'Ginger'], ['Rose', 'Chamomile'], ['Iris', 'Akigalawood'], [], (.1, -.55),
  'Crisp eucalyptus and ginger over iris and a clean, peppery wood. Cool and herbal at first, then soft on the skin.'),
 ('snow-beginnings', 'Snow Beginnings', 'fruity', 'fresh', 2, 2, [AU, WI, SP], [D, E], ['Japanese Mint', 'Mistletoe', 'Pink Grapefruit'], ['Pear Sake', 'Rose', 'Lychee'], ['White Cypress', 'Musk', 'Moss'], [], (.35, -.2),
  'Cold mint and pink grapefruit, then lychee and pear sake, then cypress and moss. Fruit for winter instead of summer.'),
]
data = [p for p in json.load(open(FN, encoding='utf-8')) if p['shop'] != 'future']
for sl, n, f, t, s, pr, se, tod, top, mid, base, notes, (x, y), d in R:
    near = [(q['mx'], q['my']) for q in data if q['f'] == f]
    best = min(((math.hypot(a / 50 - x, b / 50 - y), a / 50, b / 50) for a in range(-43, 44) for b in range(-43, 44)
                if all(math.hypot(a / 50 - u, b / 50 - v) >= .17 for u, v in near)))
    mx, my = round(best[1], 3), round(best[2], 3)
    print(f'{n:16} {f:9} target {x:+.2f},{y:+.2f} -> {mx:+.2f},{my:+.2f}')
    ang = math.radians(FAM.index(f) * 45 + mx * 16); r = min(.3 + .2 * s + (my + 1) / 2 * .12 - .06, .95)
    data.append(dict(shop='future', id='future-' + sl, n=n, b='Future Society', c='Eau de Parfum', f=f, t=t, s=s, p=pr, se=se, tod=tod, top=top, mid=mid, base=base,
                     notes=notes or top + mid + base, d=d, src='', img='', mx=mx, my=my, wx=round(math.sin(ang) * r, 3), wy=round(math.cos(ang) * r, 3),
                     url='https://wearefuturesociety.com/products/' + ('cloud-reverie-fragrance' if sl == 'cloud-reverie' else sl)))
data.sort(key=lambda o: (FAM.index(o['f']), o['n']))
json.dump(data, open(FN, 'w', encoding='utf-8'), ensure_ascii=False)
print(len(data), 'perfumes')
