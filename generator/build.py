# -*- coding: utf-8 -*-
import json,os,shutil,datetime,re
from html import escape as E
from PIL import Image
from storefront import publish
from data import CATS,P,FAQ,BLOG
from xlat import xlat, install_faq, LANGS
install_faq(FAQ)
# Studio assets that did not pass visual comparison against the source catalogue.
# These models stay available via their original catalogue photographs.
WINDOW_STUDIO_EXCLUDED = {'32','55','56','57','58','63','64'}
FLOOR_STUDIO_EXCLUDED = {'98','104','105'} # Visual comparison or incomplete original reference.
ORNAMENT_STUDIO_EXCLUDED = set() # Updated after visual review.
SILL_STUDIO_EXCLUDED = {'129','143'} # Rejected during profile visual comparison.
CROWN_STUDIO_EXCLUDED = set() # All 27 visualizations passed the catalogue comparison.
PARAPET_STUDIO_EXCLUDED = {'214','215','219'} # Incomplete source cross sections; retain original only.
COLUMN_STUDIO_EXCLUDED = set() # Updated after visual review.
BRACKET_STUDIO_EXCLUDED = set() # Updated after visual review.
TILE_STUDIO_EXCLUDED = set() # Updated after visual review.
WOOD_PANEL_STUDIO_EXCLUDED = set() # Updated after visual review.
FACADE_PANEL_STUDIO_EXCLUDED = set() # Updated after visual review.
PANEL_COLLECTIONS = ('khis-panelebi','inqeqciuri-panelebi')
STUDIO_COLLECTIONS = {
    'khis-panelebi': {'start':1, 'excluded':WOOD_PANEL_STUDIO_EXCLUDED},
    'inqeqciuri-panelebi': {'start':11, 'excluded':FACADE_PANEL_STUDIO_EXCLUDED},
    'fanjris-charchoebi': {'start':31, 'excluded':WINDOW_STUDIO_EXCLUDED},
    'sartulis-karnizebi': {'start':65, 'excluded':FLOOR_STUDIO_EXCLUDED},
    'ornamentuli-sartulis-karnizebi': {'start':147, 'excluded':ORNAMENT_STUDIO_EXCLUDED},
    'fanjris-qveda-charchoebi': {'start':106, 'excluded':SILL_STUDIO_EXCLUDED},
    'ornamentuli-gvirgvinebi': {'start':187, 'excluded':CROWN_STUDIO_EXCLUDED},
    'parapetebi': {'start':216, 'excluded':PARAPET_STUDIO_EXCLUDED},
    'svetebi': {'start':219, 'excluded':COLUMN_STUDIO_EXCLUDED},
    'kronshteinebi': {'start':227, 'excluded':BRACKET_STUDIO_EXCLUDED},
    'chiris-filebi': {'start':1, 'excluded':TILE_STUDIO_EXCLUDED},
}

cfg=json.load(open('config.json',encoding='utf-8'))
BASE=cfg['site_url'].rstrip('/')
OUT='dist'; TODAY=datetime.date.today().isoformat()
def ok(v): return bool(v) and not str(v).startswith('[')
NAME=cfg['name']
shutil.rmtree(OUT,ignore_errors=True); os.makedirs(OUT+'/img/products'); os.makedirs(OUT+'/css'); os.makedirs(OUT+'/js'); os.makedirs(OUT+'/fonts')
CAT={c[0]:dict(slug=c[0],title=c[1],single=c[2],intro=c[3],use=c[4],cover=c[5],kind=c[6]) for c in CATS}
# fonts
shutil.copytree('fonts/store', OUT+'/fonts/store')
shutil.copytree('src_img/store', OUT+'/img/store')
shutil.copyfile('js/store.js', OUT+'/js/store.js')
shutil.copyfile('store.css', OUT+'/css/store.css')
for fn in ('DachiLynx.otf','MersadLight.otf'):
    shutil.copy(f'fonts/{fn}',f'{OUT}/fonts/{fn}')
# images
IMG={}
def put_img(key,outname,folder='src_img'):
    src=f'{folder}/{key}.webp' if not key.endswith('.webp') else f'{folder}/{key}'
    if not os.path.exists(src) and folder=='src_img':
        src=f'src_img/{key}.webp'
    dst=f'{OUT}/img/{outname}'
    shutil.copy(src,dst); w,h=Image.open(src).size; IMG[outname]=(w,h); return '/img/'+outname
for p in P:
    name=f"products/eps-{p['cat']}-{p['slug']}.webp"
    p['studio']=False
    if p['cat'] in STUDIO_COLLECTIONS:
        key=f"{p['cat']}-{p['slug']}"
        studio=f"src_img/catalog/studio/{key}.webp"
        reference=f"src_img/catalog/reference/{key}.webp"
        if (p["code"] or p["slug"].rsplit("-",1)[-1]) not in STUDIO_COLLECTIONS[p["cat"]]["excluded"] and os.path.exists(studio) and os.path.exists(reference):
            p['imgurl']=put_img(key,name,folder='src_img/catalog/studio')
            refname=f"products/eps-{p['cat']}-{p['slug']}-reference.webp"
            p['reference']=put_img(key,refname,folder='src_img/catalog/reference')
            p['refwh']=IMG[refname]
            p['studio']=True
        elif os.path.exists(reference):
            p['imgurl']=put_img(key,name,folder='src_img/catalog/reference')
            # Keep the original-reference URL valid for previous versions of the site.
            refname=f"products/eps-{p['cat']}-{p['slug']}-reference.webp"
            p['reference']=put_img(key,refname,folder='src_img/catalog/reference')
            p['refwh']=IMG[refname]
        else:
            p['imgurl']=put_img(p['img'],name)
    else:
        p['imgurl']=put_img(p['img'],name)
    p['wh']=IMG[name]
    p['url']=f"/products/{p['cat']}/{p['slug']}/"
# Renumber only the public gallery labels. The source SKU, URL, image mapping and
# ordering code are deliberately unchanged. Catalogue-only entries have a
# distinct name so their original numbers cannot be mistaken for gallery labels.
display_numbers={c:cfg['start'] for c,cfg in STUDIO_COLLECTIONS.items()}
for p in P:
    c=p['cat']
    if c in STUDIO_COLLECTIONS and c not in (*PANEL_COLLECTIONS,'chiris-filebi'):
        single=CAT[c]['single']
        if p['studio']:
            n=display_numbers[c]
            p['display_number']=n
            p['name']=f'{single} {n}'
            display_numbers[c]+=1
        else:
            p['name']=f'{single} – კატალოგის კოდი {p["code"]}'
# Dedicated generated hero image for the wood-panel category.
wood_panel_cover=put_img('khis-panelebi-cover','products/eps-khis-panelebi-cover.webp',folder='src_img/catalog')
texture_panel_cover=put_img('fakturiani-panelebi-cover','products/eps-inqeqciuri-panelebi-cover.webp',folder='src_img/catalog')
corner_stone_cover=put_img('kutxis-qvebi-cover','products/eps-kutxis-qvebi-cover.webp',folder='src_img/catalog')
window_frame_cover=put_img('fanjris-charchoebi-cover','products/eps-fanjris-charchoebi-cover.webp',folder='src_img/catalog')
floor_cornice_cover=put_img('sartulis-karnizebi-cover','products/eps-sartulis-karnizebi-cover.webp',folder='src_img/catalog')
ornamental_cornice_cover=put_img('ornamentuli-sartulis-karnizebi-cover','products/eps-ornamentuli-sartulis-karnizebi-cover.webp',folder='src_img/catalog')
sill_frame_cover=put_img('fanjris-qveda-charchoebi-cover','products/eps-fanjris-qveda-charchoebi-cover.webp',folder='src_img/catalog')
crown_cover=put_img('ornamentuli-gvirgvinebi-cover','products/eps-ornamentuli-gvirgvinebi-cover.webp',folder='src_img/catalog')
parapet_cover=put_img('parapetebi-cover','products/eps-parapetebi-cover.webp',folder='src_img/catalog')
column_cover=put_img('svetebi-cover','products/eps-svetebi-cover.webp',folder='src_img/catalog')
bracket_cover=put_img('kronshteinebi-cover','products/eps-kronshteinebi-cover.webp',folder='src_img/catalog')
tile_cover=put_img('chiris-filebi-cover','products/eps-chiris-filebi-cover.webp',folder='src_img/catalog')
studio_covers={'khis-panelebi':wood_panel_cover,'inqeqciuri-panelebi':texture_panel_cover,'fanjris-charchoebi':window_frame_cover,'sartulis-karnizebi':floor_cornice_cover,'ornamentuli-sartulis-karnizebi':ornamental_cornice_cover,'fanjris-qveda-charchoebi':sill_frame_cover,'ornamentuli-gvirgvinebi':crown_cover,'parapetebi':parapet_cover,'svetebi':column_cover,'kronshteinebi':bracket_cover,'chiris-filebi':tile_cover}
HERO_W=(640,960,1280)
def hero_variants(name):
    base=name[:-5]; src=f'src_img/arch/{base}.webp'
    if not os.path.exists(src): return []
    im=Image.open(src); out=[]
    for w in HERO_W:
        if w>=im.size[0]: continue
        h=round(im.size[1]*w/im.size[0]); fn=f'{base}-{w}.webp'
        im.resize((w,h),Image.LANCZOS).save(f'{OUT}/img/{fn}','WEBP',quality=72,method=6); out.append((fn,w))
    return out
for k in ['G-1','G-2','G-3','G-4','G-5']: put_img(k,f'eps-fasadi-{k.lower()}.webp')
# premium architectural photos (Unsplash license) — atmospheric, not claimed as company projects
ARCH=['arch-01','arch-02','arch-03','arch-04','arch-05','arch-07','arch-08','arch-09','arch-10','arch-12','arch-13','arch-14','arch-15','arch-16','arch-17','arch-18']
for a in ARCH:
    src=f'src_img/arch/{a}.webp'
    if os.path.exists(src):
        dst=f'{OUT}/img/{a}.webp'; shutil.copy(src,dst); IMG[f'{a}.webp']=Image.open(src).size
# Retain previously indexed architectural image URLs.
hero_variants('arch-15.webp')
# brand logos + favicon (two-tone wordmarks; see brand/build_lockups.py)
for logo in ('logo-color.svg','logo-white.svg','logo-color-en.svg','logo-color-ru.svg','logo-white-en.svg','logo-white-ru.svg','logo-square.png','logo-square.jpg','og-image.jpg','og-image-en.jpg','og-image-ru.jpg'):
    src=f'src_img/brand/{logo}'
    if os.path.exists(src): shutil.copy(src,f'{OUT}/img/{logo}')
for root_asset in ('favicon.ico','favicon-32.png','favicon.svg','apple-touch-icon.png','icon-512.png'):
    src=f'src_img/brand/{root_asset}'
    if os.path.exists(src): shutil.copy(src,f'{OUT}/{root_asset}')
def phones():
    out=[]
    for k in ('phone','phone2'):
        if ok(cfg.get(k,'')): out.append(cfg[k])
    return out
def maps_directions():
    src=cfg.get('map_embed_src') or ''
    m=re.search(r'[?&]q=([^&]+)', src)
    if m: return 'https://www.google.com/maps/dir/?api=1&destination='+m.group(1)
    if ok(cfg.get('lat','')) and ok(cfg.get('lng','')):
        return 'https://www.google.com/maps/dir/?api=1&destination='+str(cfg['lat'])+','+str(cfg['lng'])
    return ''
def og_url(L):
    return BASE+('/img/og-image.jpg' if L=='ka' else f'/img/og-image-{L}.jpg')
def org(L='ka'):
    org_desc="EPS (გაფართოებული პოლისტირონის) დეკორატიული ფასადის ელემენტების მწარმოებელი საქართველოში."
    o={"@type":"LocalBusiness","@id":BASE+"/#org","name":NAME,"url":BASE+"/","image":og_url(L),"areaServed":"GE","description":xlat(org_desc,L) if L!='ka' else org_desc}
    ps=phones()
    if ps: o['telephone']=ps if len(ps)>1 else ps[0]
    if ok(cfg['email']): o['email']=cfg['email']
    if ok(cfg['street']) or ok(cfg['city']):
        ad={"@type":"PostalAddress","addressCountry":"GE"}
        if L=='en':
            if ok(cfg['street']): ad['streetAddress']='19 Akhalgazrdobis Avenue'
            if ok(cfg['city']): ad['addressLocality']='Kutaisi'
            ad['postalCode']='4600'
        elif L=='ru':
            if ok(cfg['street']): ad['streetAddress']='проспект Ахалгазрдобы, 19'
            if ok(cfg['city']): ad['addressLocality']='Кутаиси'
            ad['postalCode']='4600'
        else:
            if ok(cfg['street']): ad['streetAddress']=cfg['street']
            if ok(cfg['city']): ad['addressLocality']=cfg['city']
        o['address']=ad
    if cfg['lat'] and cfg['lng']: o['geo']={"@type":"GeoCoordinates","latitude":cfg['lat'],"longitude":cfg['lng']}
    if cfg.get('gbp'): o['hasMap']=cfg['gbp']
    sa=[cfg[k] for k in ('facebook','instagram','gbp') if cfg.get(k)]
    if sa: o['sameAs']=sa
    return o

def _lp(path, language):return '/'+language+path

PAGES=publish(cfg,CAT,P,FAQ,BLOG,OUT,org,og_url,maps_directions(),TODAY)
# ---------- root landing page (works on any host; no server redirect needed)
_alts=''.join(f'<link rel="alternate" hreflang="{x}" href="{BASE}/{x}/">' for x in LANGS)+f'<link rel="alternate" hreflang="x-default" href="{BASE}/ka/">'
open(OUT+'/index.html','w',encoding='utf-8').write(f'''<!DOCTYPE html>
<html lang="ka"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(NAME)} | EPS ფასადის დეკორი</title><meta name="description" content="EPS ფასადის დეკორატიული ელემენტები: კარნიზები, სვეტები, პანელები. წარმოება საქართველოში.">
<link rel="canonical" href="{BASE}/ka/"><meta name="robots" content="index,follow"><meta http-equiv="refresh" content="0;url=/ka/">{_alts}
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon-32.png" type="image/png" sizes="32x32"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
</head>
<body style="font-family:sans-serif;text-align:center;padding:48px"><h1>{E(NAME)}</h1><p><a href="/ka/">ქართული</a> · <a href="/en/">English</a> · <a href="/ru/">Русский</a></p></body></html>''')
# ---------- sitemap, robots, llms, vercel
urls=''.join(f'<url><loc>{BASE}{_lp(u,L)}</loc><lastmod>{TODAY}</lastmod>'+''.join(f'<xhtml:link rel="alternate" hreflang="{x}" href="{BASE}{_lp(u,x)}"/>' for x in LANGS)+'</url>' for u in PAGES for L in LANGS)
open(OUT+'/sitemap.xml','w',encoding='utf-8').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">{urls}</urlset>')
open(OUT+'/robots.txt','w',encoding='utf-8').write(f'User-agent: *\nAllow: /\n\nUser-agent: GPTBot\nAllow: /\nUser-agent: ClaudeBot\nAllow: /\nUser-agent: PerplexityBot\nAllow: /\nUser-agent: Google-Extended\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n')
ll=[f'# {NAME}','',f'> EPS (გაფართოებული პოლისტირონის) დეკორატიული ფასადის ელემენტების მწარმოებელი საქართველოში: კარნიზები, სვეტები, კუთხის ქვები, ფასადის პანელები, კრონშტეინები.','','## კატალოგი']
ll+=[f'- [{CAT[c]["title"]}]({BASE}/ka/products/{c}/): {CAT[c]["intro"]}' for c in CAT]
ll+=['','## ბლოგი']+[f'- [{t}]({BASE}/ka/blog/{s}/): {d}' for s,t,d,_ in BLOG]+['','## კონტაქტი',f'- [კონტაქტი]({BASE}/ka/contact/)']
open(OUT+'/llms.txt','w',encoding='utf-8').write('\n'.join(ll)+'\n')
json.dump({"cleanUrls":True,"trailingSlash":True,"redirects":[
  {"source":"/products","destination":"/ka/products/","permanent":True},
 {"source":"/products/:path*","destination":"/ka/products/:path*","permanent":True},
 {"source":"/blog","destination":"/ka/blog/","permanent":True},
 {"source":"/blog/:path*","destination":"/ka/blog/:path*","permanent":True},
 {"source":"/contact","destination":"/ka/contact/","permanent":True},
 {"source":"/contact/:path*","destination":"/ka/contact/:path*","permanent":True}],"headers":[
 {"source":"/img/(.*)","headers":[{"key":"Cache-Control","value":"public, max-age=31536000, immutable"}]},
 {"source":"/fonts/(.*)","headers":[{"key":"Cache-Control","value":"public, max-age=31536000, immutable"},{"key":"Access-Control-Allow-Origin","value":"*"}]},
 {"source":"/css/(.*)","headers":[{"key":"Cache-Control","value":"public, max-age=86400"}]},
 {"source":"/js/(.*)","headers":[{"key":"Cache-Control","value":"public, max-age=86400"}]},
 {"source":"/(.*)","headers":[{"key":"X-Content-Type-Options","value":"nosniff"},{"key":"Referrer-Policy","value":"strict-origin-when-cross-origin"},{"key":"X-Frame-Options","value":"SAMEORIGIN"}]}]},open(OUT+'/vercel.json','w'),indent=1)

# Overlay published files without deleting other repository content.
ROOT=os.path.abspath('..')
shutil.copytree(OUT,ROOT,dirs_exist_ok=True)
print(len(PAGES)*len(LANGS),'indexable pages;',len(P),'products; synced to',ROOT)
