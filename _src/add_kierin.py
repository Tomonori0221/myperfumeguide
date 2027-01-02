"""Adds the KIERIN NYC perfumes (sold through Awin, advertiser 90239) to perfumes.json. Safe to run again.
Notes: kierin-nyc.com product pages, checked 2027-01-02. Descriptions are ours.
KIERIN's programme terms: no brand or perfume names in URLs or page metadata without approval, and only brand images
supplied through Awin. So these perfumes get no page of their own (never add them to desc_hand.json) and use the drawn bottle.
"""
import json, math, os
HERE = os.path.dirname(os.path.abspath(__file__)); FN = os.path.join(HERE, 'perfumes.json')
FAM = ['floral', 'amber', 'woody', 'aromatic', 'citrus', 'aquatic', 'green', 'fruity']
SP, SU, AU, WI = 'spring', 'summer', 'autumn', 'winter'; D, E = 'day', 'evening'
# id, name, store page, family, sweet/fresh, strength, price tier, seasons, times, top, heart, base, other notes, map target, description
R = [
 ('10-am-flirt', '10 A.M. Flirt', '10am-flirt-perfume', 'green', 'fresh', 2, 3, [SP, SU], [D], [], [], [], ['Green Fig', 'Tall Grasses', 'Gardenia', 'Pink Berries', 'Sandalwood', 'Cashmere Wood'], (.45, .05),
  'Green fig and tall grass with a little gardenia, set on soft sandalwood. A relaxed daytime green that never turns sharp.'),
 ('cafe-kiss', 'Café Kiss', 'cafe-kiss-collection', 'amber', 'sweet', 3, 3, [AU, WI], [D, E], ['Dulce de Leche', 'Lemon Meringue', 'Praline'], ['Matcha Tea', 'Candied Chestnut', 'Rose'], ['Vanilla', 'Tonka Bean', 'Roasted Coffee', 'Musk'], [], (-.52, -.22),
  'A pastry-shop scent: dulce de leche and praline over whipped vanilla and roasted coffee, with matcha to keep it from getting sticky.'),
 ('nitro-noir', 'Nitro Noir', 'nitro-noir-perfume', 'floral', 'sweet', 2, 3, [AU, WI, SP], [E], ['Bergamot', 'Nashi Pear', 'Pink Berries'], ['Freesia', 'Orris', 'Violet'], ['Patchouli', 'Moss', 'Praline'], [], (-.35, .6),
  'Juicy pear and peppery berries slide into powdery orris and violet, then a patchouli and praline base made for evenings.'),
 ('pier-new-york', 'Pier New York', 'pier-new-york-perfume', 'aquatic', 'fresh', 2, 3, [SP, SU, AU], [D, E], [], [], [], ['Salted Fig', 'Seaweed', 'Eucalyptus', 'Sage', 'Mimosa', 'Tonka Bean', 'Cashmere Wood'], (-.55, .36),
  'Salted fig, seaweed and eucalyptus on a windy pier, warmed up by tonka and cashmere wood as it dries.'),
 ('rose-ink', 'Rose Ink', 'rose-ink-perfume', 'floral', 'fresh', 2, 3, [AU, WI, SP], [D, E], [], [], [], ['Damask Rose', 'Saffron', 'Cassis', 'White Leather', 'Amber', 'Cedarwood'], (-.58, .42),
  'A modern rose with an inky edge: saffron and cassis darken the petals, and pale leather and cedar keep them dry.'),
 ('santal-park', 'Santal Park', 'santal-park-perfume-collection', 'woody', 'fresh', 2, 3, [SP, SU, AU], [D], [], [], [], ['Sandalwood', 'Oakmoss', 'Saffron', 'Freesia', 'Vetiver', 'Gardenia', 'Cardamom'], (-.35, -.5),
  'Sandalwood taken outdoors. Oakmoss and vetiver bring the green, gardenia and freesia the light, and the wood stays creamy underneath.'),
 ('santal-sky', 'Santal Sky', 'santal-sky-perfume-collection', 'woody', 'sweet', 2, 3, [AU, WI, SP], [D, E], ['Cardamom', 'Fig Milk'], ['Orchid', 'Saffron'], ['Sandalwood', 'Vetiver'], [], (-.5, .1),
  'Cardamom and milky fig melt into creamy sandalwood. Spicy at first, then smooth and easy to wear close.'),
 ('scentxme', 'ScentXme', 'scentxme-perfume-collection', 'citrus', 'fresh', 2, 3, [SP, SU], [D, E], [], [], [], ['Grapefruit', 'Passion Fruit', 'Champagne', 'Cinnamon', 'Coconut', 'Dark Rum', 'Palm Wood'], (.45, .72),
  'Grapefruit and passion fruit with a champagne fizz, then coconut, cinnamon and dark rum. A holiday cocktail more than a cologne.'),
 ('scentxone', 'ScentXone', 'scentxone-perfume-collection', 'amber', 'sweet', 3, 3, [AU, WI], [E], ['Cognac', 'Davana', 'Myrrh'], ['Dried Apple', 'Wild Honey', 'Orris'], ['Vetiver', 'Patchouli', 'Oakwood'], [], (.62, .58),
  'Cognac, myrrh and wild honey over oakwood and patchouli: a boozy, resinous scent for cold nights.'),
 ('sunday-brunch', 'Sunday Brunch', 'sunday-brunch-perfume-collection', 'citrus', 'fresh', 2, 3, [SP, SU], [D], [], [], [], ['Bergamot', 'Petitgrain', 'Lemon', 'Earl Grey Tea', 'Jasmine', 'Violet', 'Maté'], (-.28, -.25),
  'Bergamot and lemon poured into a cup of Earl Grey, with a little jasmine and violet. Bright, tidy and easy to like.'),
 ('all-american', 'All American', 'all-american-perfume', 'aromatic', 'fresh', 2, 2, [SP, SU, AU], [D], ['Bergamot', 'Cardamom', 'Thyme', 'Cypress'], ['Violet', 'Jasmine', 'Cedarwood', 'Palo Santo'], ['Oakmoss', 'Amber', 'Musk'], [], (-.5, -.5),
  'Thyme, cypress and bergamot in cold morning air, softened by violet and palo santo over a mossy base.'),
 ('anima-blue', 'Anima Blue', 'anima-blue', 'aromatic', 'sweet', 2, 2, [AU, WI, SP], [D, E], ['Lavender', 'Lemon', 'Cardamom', 'Incense'], ['Lily of the Valley', 'Rose', 'Sweet Pea', 'Cedarwood'], ['Vanilla', 'Patchouli'], [], (-.3, .55),
  'Lavender with a thread of incense, a soft floral middle and a vanilla-patchouli finish. Calm rather than sporty.'),
 ('better-than-you', 'Better Than You', 'better-than-you-perfume', 'aromatic', 'fresh', 2, 2, [AU, WI, SP], [D, E], ['Mandarin', 'Bitter Orange', 'Ginger', 'Gin', 'Juniper Berries'], ['Tobacco', 'Tonka Bean', 'Jasmine'], ['Vetiver', 'Bitter Greens'], [], (.34, .2),
  'A gin-and-ginger opening on a barbershop frame, with tobacco and tonka in the middle and a dry vetiver finish.'),
 ('lucky-number-4', 'Lucky Number 4', 'lucky-4-perfume', 'aromatic', 'fresh', 2, 2, [SP, SU, AU], [D], ['Eucalyptus', 'Petitgrain', 'Bergamot', 'Pineapple'], ['Lavender', 'Rosemary', 'Sea Spray', 'Pepper'], ['Cedarwood', 'Amber', 'Vetiver'], [], (-.5, -.78),
  'Barbershop lavender and rosemary with sea spray and a flash of pineapple, drying down to clean cedar.'),
 ('off-the-radar', 'Off the Radar', 'off-the-radar-perfume', 'amber', 'sweet', 2, 2, [AU, WI, SP], [D, E], ['Neroli', 'Bergamot', 'Grapefruit', 'Saffron', 'Almond'], ['Cypress', 'Black Pepper', 'Nutmeg', 'Peony'], ['Incense', 'Vanilla'], [], (.5, -.48),
  'Neroli and saffron up front, pepper and nutmeg in the middle, then quiet incense and vanilla. Spicy without being heavy.'),
 ('rare-patience', 'Rare Patience', 'rare-patience', 'amber', 'sweet', 2, 2, [AU, WI], [E], ['Yuzu', 'Bergamot', 'Neroli', 'Hazelnut'], ['Praline', 'Licorice', 'Chili Pepper', 'Iris'], ['Cashmere Wood', 'Incense', 'Vetiver'], [], (-.12, .36),
  'Hazelnut and praline with a pinch of chili and licorice, cooled by powdery iris and a little incense.'),
]
data = [p for p in json.load(open(FN, encoding='utf-8')) if p['shop'] != 'kierin']
for sl, n, page, f, t, s, pr, se, tod, top, mid, base, notes, (x, y), d in R:
    near = [(q['mx'], q['my']) for q in data if q['f'] == f]
    best = min(((math.hypot(a / 50 - x, b / 50 - y), a / 50, b / 50) for a in range(-43, 44) for b in range(-43, 44)
                if all(math.hypot(a / 50 - u, b / 50 - v) >= .17 for u, v in near)))
    mx, my = round(best[1], 3), round(best[2], 3)
    print(f'{n:16} {f:9} target {x:+.2f},{y:+.2f} -> {mx:+.2f},{my:+.2f}')
    ang = math.radians(FAM.index(f) * 45 + mx * 16); r = min(.3 + .2 * s + (my + 1) / 2 * .12 - .06, .95)
    data.append(dict(shop='kierin', id='kierin-' + sl, n=n, b='Kierin NYC', c='Eau de Parfum', f=f, t=t, s=s, p=pr, se=se, tod=tod, top=top, mid=mid, base=base,
                     notes=notes or top + mid + base, d=d, src='', img='', mx=mx, my=my, wx=round(math.sin(ang) * r, 3), wy=round(math.cos(ang) * r, 3),
                     url='https://kierin-nyc.com/products/' + page))
data.sort(key=lambda o: (FAM.index(o['f']), o['n']))
json.dump(data, open(FN, 'w', encoding='utf-8'), ensure_ascii=False)
print(len(data), 'perfumes')
