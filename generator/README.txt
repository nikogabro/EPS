1. Edit config.json (site_url, name, phone, email, street, city, hours, facebook, map_embed_src ...).
2. Run:  python build.py   (needs Python 3 and Pillow)
3. The build writes to dist/ and syncs into the repo root (parent folder).
Products: data.py | Blog posts: data.py (BLOG) | Design: style.css | Interactions: js/site.js | Languages: js/i18n.js (KA / EN / RU)
Brand logos: src_img/brand/ (logo-color.svg, logo-white.svg, and -en/-ru lockups, favicon and OG assets). Regenerate with: python brand/build_lockups.py
