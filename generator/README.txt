1. Edit config.json (site_url, name, phone, email, street, city, hours, facebook, map_embed_src ...).
2. Run:  python build.py   (needs Python 3 and Pillow).
3. The build writes to dist/ and syncs the generated site into the repo root.

Catalogue and FAQ source: data.py (CATS, P, FAQ).
Blog listing metadata: data.py (BLOG).
Full Georgian / English / Russian blog articles: blog_i18n.py (DATA).
Translations for shared interface, product descriptions and metadata: xl_data.json and xlat.py.
Design: style.css | Interactions: js/site.js | UI language strings: js/i18n.js (KA / EN / RU).

Brand logos: src_img/brand/ (logo-color.svg, logo-white.svg, and -en/-ru lockups, favicon and OG assets).
Regenerate brand lockups with:  python brand/build_lockups.py
