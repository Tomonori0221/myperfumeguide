# My Perfume Guide

Static perfume-finder site: a 5-question finder, a star map of 160 perfumes, a searchable list and one page per perfume.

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
