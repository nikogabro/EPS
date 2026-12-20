# -*- coding: utf-8 -*-
import json,os,shutil,html,datetime,re
from PIL import Image
from data import CATS,P,FAQ,BLOG
from xlat import txl_html, xlat, install_faq, LANGS, DICT
import blog_i18n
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
# Localized, window-specific catalogue labels.
for ka,en,ru in [
    ('პროფილის ნახვა','View profile','Смотреть профиль'),
    ('პანელის ნახვა','View panel','Смотреть панель'),
    ('პანელების ვიზუალიზაციები საილუსტრაციოა. ზუსტი ფაქტურისა და ზომის დასაზუსტებლად იხილეთ პროდუქტის გვერდი.','Studio visualizations are illustrative. Open a product to check the original texture and confirm dimensions.','Студийные визуализации приведены для иллюстрации. Откройте товар, чтобы сверить фактуру с оригиналом и уточнить размеры.'),
    ('სხვა პანელები კატალოგიდან','Other catalogue panels','Другие панели из каталога'),
    ('34 მოდელი','34 models','34 модели'),
    ('27 ვიზუალიზაცია · 7 კატალოგის პროფილი','27 studio profiles · 7 catalogue references','27 визуализаций · 7 профилей из каталога'),
    ('კატალოგის ორიგინალი კოდი:','Original catalogue code:','Исходный код каталога:'),
    ('კატალოგის კოდი','Catalogue code','Код каталога'),
    ('ვიტრინის ნომრები თანმიმდევრულია. შეკვეთისას გამოიყენეთ პროდუქტის გვერდზე მითითებული კატალოგის კოდი.','Gallery numbers are sequential. For ordering, use the catalogue code on the product page.','Номера в галерее идут по порядку. При заказе используйте код каталога на странице товара.'),
    ('სხვა პროფილები კატალოგიდან','Other catalogue profiles','Другие профили из каталога'),
    ('კატალოგის ფოტო','Catalogue photograph','Фото из каталога'),
    ('ვიზუალიზაცია ხელოვნური ინტელექტითაა შექმნილი. შეკვეთამდე შეადარეთ კატალოგის ორიგინალს.','AI-generated product visualization. Check against the original catalogue before ordering.','Визуализация создана с помощью ИИ. Перед заказом сверяйте с оригинальным каталогом.'),
    ('კატალოგის ორიგინალი','Original catalogue reference','Оригинал из каталога'),
    ('ორიგინალი ფოტოს ნახვა','View original image','Открыть оригинал'),
    ('პროფილების ვიზუალიზაციები საილუსტრაციოა. ზუსტი ფორმისა და ზომის დასაზუსტებლად იხილეთ პროდუქტის გვერდი.','Studio visualizations are illustrative. Open a product to check the reference profile and confirm dimensions.','Студийные визуализации приведены для иллюстрации. Откройте товар, чтобы сверить профиль с оригиналом и уточнить размеры.'),
]:
    DICT['en'][ka]=en
    DICT['ru'][ka]=ru

OG_LOC={'ka':'ka_GE','en':'en_US','ru':'ru_RU'}
V=lambda x,L: x(L) if callable(x) else x
cfg=json.load(open('config.json',encoding='utf-8'))
BASE=cfg['site_url'].rstrip('/')
OUT='dist'; TODAY=datetime.date.today().isoformat()
E=lambda s:html.escape(str(s),quote=True)
def ok(v): return bool(v) and not str(v).startswith('[')
NAME=cfg['name']
shutil.rmtree(OUT,ignore_errors=True); os.makedirs(OUT+'/img/products'); os.makedirs(OUT+'/css'); os.makedirs(OUT+'/js'); os.makedirs(OUT+'/fonts')
CAT={c[0]:dict(slug=c[0],title=c[1],single=c[2],intro=c[3],use=c[4],cover=c[5],kind=c[6]) for c in CATS}
# fonts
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
# brand logos + favicon (two-tone wordmarks; see brand/build_lockups.py)
for logo in ('logo-color.svg','logo-white.svg','logo-color-en.svg','logo-color-ru.svg','logo-white-en.svg','logo-white-ru.svg','logo-square.png','logo-square.jpg','og-image.jpg','og-image-en.jpg','og-image-ru.jpg'):
    src=f'src_img/brand/{logo}'
    if os.path.exists(src): shutil.copy(src,f'{OUT}/img/{logo}')
for root_asset in ('favicon.ico','favicon-32.png','favicon.svg','apple-touch-icon.png','icon-512.png'):
    src=f'src_img/brand/{root_asset}'
    if os.path.exists(src): shutil.copy(src,f'{OUT}/{root_asset}')
css=open('style.css',encoding='utf-8').read(); open(OUT+'/css/style.css','w',encoding='utf-8').write(css)
js=open('js/site.js',encoding='utf-8').read(); open(OUT+'/js/site.js','w',encoding='utf-8').write(js)
i18n=open('js/i18n.js',encoding='utf-8').read(); open(OUT+'/js/i18n.js','w',encoding='utf-8').write(i18n)

def phone_href(p=None):
    p=cfg['phone'] if p is None else p
    return 'tel:'+''.join(c for c in p if c.isdigit() or c=='+') if ok(p) else '/contact/'
def phones():
    out=[]
    for k in ('phone','phone2'):
        if ok(cfg.get(k,'')): out.append(cfg[k])
    return out
def phones_html(sep='<br>'):
    return sep.join(f'<a href="{phone_href(p)}">{E(p)}</a>' for p in phones())
def maps_directions():
    src=cfg.get('map_embed_src') or ''
    m=re.search(r'[?&]q=([^&]+)', src)
    if m: return 'https://www.google.com/maps/dir/?api=1&destination='+m.group(1)
    if ok(cfg.get('lat','')) and ok(cfg.get('lng','')):
        return 'https://www.google.com/maps/dir/?api=1&destination='+str(cfg['lat'])+','+str(cfg['lng'])
    return ''
def og_url(L):
    return BASE+('/img/og-image.jpg' if L=='ka' else f'/img/og-image-{L}.jpg')
def svg_size(path):
    m=re.search(r'viewBox="0 0 ([0-9.]+) ([0-9.]+)"', open(path,encoding='utf-8').read())
    return float(m.group(1)), float(m.group(2))
def logo_dims(sfx, target_h):
    w,h=svg_size(f'src_img/brand/logo-color{sfx}.svg')
    return round(w*target_h/h), target_h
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
def crumbs_ld(items):
    return {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":BASE+u} for i,(n,u) in enumerate(items)]}
def crumbs_html(items):
    out=[f'<a href="{u}">{E(n)}</a>' for n,u in items[:-1]]+[f'<span aria-current="page">{E(items[-1][0])}</span>']
    return '<nav class="crumbs wrap" aria-label="ბილიკი">'+' / '.join(out)+'</nav>'
PAGES=[]

SOCIAL=''.join(f'<a class="social-link" href="{E(cfg[k])}" rel="noopener" aria-label="{l}">{l}</a>' for k,l in (('facebook','Facebook'),('instagram','Instagram')) if cfg[k])
SOCIAL=f'<p class="social">{SOCIAL}</p>' if SOCIAL else ''
def _page_L(L,path,title,desc,body,ld=None,og=None,noindex=False,typ='website',home=False):
    url=BASE+path; og=og or og_url(L)
    graph=[org(L),{"@type":"WebSite","@id":BASE+"/#site","url":BASE+"/","name":NAME,"inLanguage":L}]+(ld or [])
    cats=''.join(f'<li><a href="/products/{c}/" data-i18n="cat.{c}">{E(CAT[c]["title"])}</a></li>' for c in CAT)
    addr_ka=E(', '.join(v for v in (cfg['street'],cfg['city']) if v))
    nap=f'<strong data-i18n="brand.name">{E(NAME)}</strong><br><span data-i18n-street data-ka="{addr_ka}">{addr_ka}</span>'
    contact=f'<p>{nap}<br>{phones_html()}<br><a href="mailto:{E(cfg["email"])}">{E(cfg["email"])}</a></p>'
    robots='noindex,follow' if noindex else 'index,follow,max-image-preview:large'
    body_cls='is-home' if home else ''
    hero_pre=HERO_PRELOAD if home else ''
    lang_switch='@@LANGSWITCH@@'
    SFX='' if L=='ka' else '-'+L
    lw,lh=logo_dims(SFX,48)
    fw,fh=logo_dims(SFX,44)
    brand=f'''<a class="brand" href="/" aria-label="{E(NAME)}" data-i18n="brand.name" data-i18n-attr="aria-label"><img class="brand-logo brand-logo--color" data-logo="logo-color" src="/img/logo-color{SFX}.svg" width="{lw}" height="{lh}" alt="{E(NAME)}" data-i18n="brand.name" data-i18n-attr="alt"><img class="brand-logo brand-logo--white" data-logo="logo-white" src="/img/logo-white{SFX}.svg" width="{lw}" height="{lh}" alt="{E(NAME)}" data-i18n="brand.name" data-i18n-attr="alt" aria-hidden="true"></a>'''
    footer_brand=f'''<a class="footer-brand" href="/" aria-label="{E(NAME)}" data-i18n="brand.name" data-i18n-attr="aria-label"><img class="footer-logo" data-logo="logo-white" src="/img/logo-white{SFX}.svg" width="{fw}" height="{fh}" alt="{E(NAME)}" data-i18n="brand.name" data-i18n-attr="alt"></a>'''
    html_=f'''<!DOCTYPE html>
<html lang="{L}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><meta name="robots" content="{robots}">
{"" if noindex else f'<link rel="canonical" href="{url}">'}<meta name="theme-color" content="#0B1F3A">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon-32.png" type="image/png" sizes="32x32"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="shortcut icon" href="/favicon.ico">
<meta property="og:type" content="{typ}"><meta property="og:site_name" content="{E(NAME)}"><meta property="og:locale" content="{OG_LOC[L]}"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{og}">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="/fonts/DachiLynx.otf" as="font" type="font/otf" crossorigin><link rel="preload" href="/fonts/MersadLight.otf" as="font" type="font/otf" crossorigin><link rel="stylesheet" href="/css/style.css">{hero_pre}<noscript><style>.reveal{{opacity:1;transform:none}}</style></noscript>
<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@graph":graph},ensure_ascii=False)}</script></head><body class="{body_cls}">
<header class="site-header"><div class="wrap bar">{brand}<button class="nav-toggle" type="button" aria-label="მენიუ" data-i18n="nav.menu" data-i18n-attr="aria-label" aria-expanded="false" aria-controls="site-nav"><span></span></button><nav id="site-nav" class="site-nav" aria-label="მთავარი მენიუ" data-i18n="nav.main" data-i18n-attr="aria-label"><a href="/products/" data-i18n="nav.products">პროდუქცია</a><a href="/blog/" data-i18n="nav.blog">ბლოგი</a><a class="nav-cta" href="/contact/" data-i18n="nav.contact">კონტაქტი</a>{lang_switch}</nav></div></header>
<main class="page-main">{body}</main>
<footer><div class="wrap fgrid"><div>{footer_brand}<h2 data-i18n="footer.contact">კონტაქტი</h2>{contact}{SOCIAL}</div><div><h2 data-i18n="footer.products">პროდუქცია</h2><ul>{cats}</ul></div><div class="site-col"><h2 data-i18n="footer.site">საიტი</h2><ul><li><a href="/" data-i18n="footer.home">მთავარი</a></li><li><a href="/products/" data-i18n="footer.catalog">კატალოგი</a></li><li><a href="/blog/" data-i18n="nav.blog">ბლოგი</a></li><li><a href="/contact/" data-i18n="nav.contact">კონტაქტი</a></li></ul></div></div><div class="wrap copy">© {datetime.date.today().year} <span data-i18n="brand.name">{E(NAME)}</span>. <span data-i18n="footer.copy">EPS დეკორატიული ფასადის ელემენტები, საქართველო.</span></div></footer>
<script src="/js/i18n.js" defer></script><script src="/js/site.js" defer></script></body></html>'''
    return html_

_ASSET=r'(?:img|css|js|fonts|favicon|apple-touch|icon-512|sitemap|robots|llms|vercel)[-/.]'
def _prefix(h,L):
    return re.sub(r'(href="|'+re.escape(BASE)+r')/(?!'+_ASSET+')', lambda m: m.group(1)+'/'+L+'/', h)
def _lp(path,L):
    return '/'+L+path
def _switch(path,L):
    def href(x):
        return '/'+x+'/' if path.endswith('.html') else _lp(path,x)
    btns=''.join(f'<button type="button" data-lang="{x}" data-href="{href(x)}" aria-pressed="{"true" if x==L else "false"}">{x.upper()}</button>' for x in LANGS)
    return f'<div class="lang-switch" role="group" aria-label="Language">{btns}</div>'
def _hreflang(path):
    links=''.join(f'<link rel="alternate" hreflang="{x}" href="{BASE}{_lp(path,x)}">' for x in LANGS)
    return links+f'<link rel="alternate" hreflang="x-default" href="{BASE}{_lp(path,"ka")}">'
def page(path,title,desc,body,ld=None,og=None,noindex=False,typ='website',home=False):
    if path.endswith('.html'):
        h=_page_L('ka',path,V(title,'ka'),V(desc,'ka'),V(body,'ka'),V(ld,'ka'),og,noindex,typ,home)
        h=_prefix(h,'ka').replace('@@LANGSWITCH@@',_switch(path,'ka'))
        open(OUT+path,'w',encoding='utf-8').write(h)
        return
    for L in LANGS:
        h=_page_L(L,path,V(title,L),V(desc,L),V(body,L),V(ld,L),og,noindex,typ,home)
        if L!='ka': h=txl_html(h,L)
        h=_prefix(h,L).replace('@@LANGSWITCH@@',_switch(path,L)).replace('</head>',_hreflang(path)+'</head>')
        d=OUT+_lp(path,L); os.makedirs(d,exist_ok=True); open(d+'index.html','w',encoding='utf-8').write(h)
    if not noindex: PAGES.append(path)
def img(url,wh,alt,lazy=True,cls=''):
    return f'<img src="{url}" width="{wh[0]}" height="{wh[1]}" alt="{E(alt)}"{" loading=\"lazy\"" if lazy else ""}{" decoding=\"async\"" if lazy else ""}{" class=\""+cls+"\"" if cls else ""}>'
def sizesum(p):
    s=p['sizes']
    if len(s)==1: return s[0][1]
    return f'{len(s)} ზომა'
def card(p,i=None):
    c=CAT[p['cat']]
    if p['cat'] in STUDIO_COLLECTIONS:
        action='პანელის ნახვა' if p['cat'] in PANEL_COLLECTIONS else 'პროფილის ნახვა'
        return f'<a class="card {c["kind"]} window-frame-card reveal" href="{p["url"]}"><span class="ph">{img(p["imgurl"],p["wh"],p["name"]+" – "+c["title"])}</span><span class="cap"><b>{E(p["name"])}</b><span class="window-card-action">{action} <span aria-hidden="true">↗</span></span></span></a>'
    idx=f'<span class="card-index">{i:02d}</span>' if i is not None else ''
    extra=' wood-panel-card' if p['cat']=='khis-panelebi' else (' texture-panel-card' if p['cat']=='inqeqciuri-panelebi' else (' corner-stone-card' if p['cat']=='kutxis-qvebi' else (' window-frame-card' if p['cat']=='fanjris-charchoebi' else '')))
    return f'<a class="card {c["kind"]}{extra} reveal" href="{p["url"]}">{idx}<span class="ph">{img(p["imgurl"],p["wh"],p["name"]+" – "+c["title"])}</span><span class="cap"><b>{E(p["name"])}</b><span>{E(sizesum(p))}</span></span></a>'
CTA=lambda: f'<div class="cta-row"><a class="btn dark" href="/contact/" data-i18n="cta.price">ფასის მოთხოვნა</a>'+(f'<a class="btn line" href="{phone_href()}">{E(cfg["phone"])}</a>' if phones() else '')+'</div>'

# ---------- home
cat_list=list(CAT.keys())
cats_html=''
for i,c in enumerate(cat_list,1):
    first=[x for x in P if x['cat']==c][0]
    count=len([x for x in P if x['cat']==c])
    cover_url=wood_panel_cover if c=='khis-panelebi' else (texture_panel_cover if c=='inqeqciuri-panelebi' else (corner_stone_cover if c=='kutxis-qvebi' else (window_frame_cover if c=='fanjris-charchoebi' else "/img/products/eps-"+c+"-"+first["slug"]+".webp")))
    cover_wh=IMG["products/eps-khis-panelebi-cover.webp"] if c=='khis-panelebi' else (IMG["products/eps-inqeqciuri-panelebi-cover.webp"] if c=='inqeqciuri-panelebi' else (IMG["products/eps-kutxis-qvebi-cover.webp"] if c=='kutxis-qvebi' else (IMG["products/eps-fanjris-charchoebi-cover.webp"] if c=='fanjris-charchoebi' else first["wh"])))
    extra=' wood-panel-category-card' if c=='khis-panelebi' else (' texture-panel-category-card' if c=='inqeqciuri-panelebi' else (' corner-stone-category-card' if c=='kutxis-qvebi' else (' window-frame-category-card' if c=='fanjris-charchoebi' else '')))
    if c in ('sartulis-karnizebi','ornamentuli-sartulis-karnizebi','fanjris-qveda-charchoebi','ornamentuli-gvirgvinebi','parapetebi','svetebi','kronshteinebi','chiris-filebi'):
        cover_url=studio_covers[c]
        cover_wh=IMG[f'products/eps-{c}-cover.webp']
        extra=' floor-cornice-category-card'
    cats_html+=f'<a class="card {CAT[c]["kind"]}{extra} reveal" href="/products/{c}/"><span class="card-index">{i:02d}</span><span class="ph">{img(cover_url,cover_wh,CAT[c]["title"])}</span><span class="cap"><b data-i18n="cat.{c}">{E(CAT[c]["title"])}</b><span><span class="js-count">{count}</span> <span data-i18n="products.count">პროდუქტი</span></span></span></a>'

# company facade examples + premium architectural atmosphere photos
gal_items=[]
for i in (2,3,4,5):
    gal_items.append(f'<a class="gal-item reveal" href="/products/"><span class="sr">ფასადის მაგალითი</span>{img(f"/img/eps-fasadi-g-{i}.webp",IMG[f"eps-fasadi-g-{i}.webp"],"EPS დეკორით მორთული ფასადის მაგალითი")}</a>')
for a,alt in (('arch-01','თანამედროვე საცხოვრებელი ფასადის არქიტექტურა'),('arch-04','კლასიკური ვილის ფასადი დეკორატიული ელემენტებით'),('arch-09','ისტორიული ფასადის არქიტექტურული დეტალები'),('arch-12','თანამედროვე სახლის ფასადი'),('arch-15','თანამედროვე სახლის ექსტერიერი'),('arch-16','მინიმალისტური ვილის ფასადი'),('arch-14','თანამედროვე არქიტექტურის ფასადი'),('arch-18','ქალაქური საცხოვრებელი ფასადი')):
    if f'{a}.webp' in IMG:
        gal_items.append(f'<a class="gal-item reveal" href="/products/"><span class="sr">{E(alt)}</span>{img(f"/img/{a}.webp",IMG[f"{a}.webp"],alt)}</a>')
gal=''.join(gal_items)

blog_thumbs=[t for t in ('arch-02.webp','arch-03.webp','arch-10.webp','arch-13.webp','arch-17.webp') if t in IMG] or ['eps-fasadi-g-2.webp','eps-fasadi-g-3.webp','eps-fasadi-g-4.webp']
posts=''
for i,(s,t,d,_) in enumerate(BLOG):
    th=blog_thumbs[i%len(blog_thumbs)]
    posts+=f'''<li class="reveal reveal-d{i+1}"><a class="blog-card" href="/blog/{s}/"><span class="thumb">{img('/img/'+th,IMG[th],t)}</span><span class="meta-line" data-i18n="home.blog.meta">სტატია</span><h3>{E(t)}</h3><p>{E(d)}</p><span class="read" data-i18n="home.blog.read">წაკითხვა →</span></a></li>'''

fq=''.join(f'<details class="reveal"><summary>{E(q)}</summary><p>{E(a_)}</p></details>' for q,a_ in FAQ)

hero_img='arch-15.webp' if 'arch-15.webp' in IMG else ('arch-04.webp' if 'arch-04.webp' in IMG else ('arch-01.webp' if 'arch-01.webp' in IMG else 'eps-fasadi-g-1.webp'))
_hv=hero_variants(hero_img)
_srcset=', '.join(f'/img/{f} {w}w' for f,w in _hv)+f', /img/{hero_img} {IMG[hero_img][0]}w' if _hv else ''
HERO_PRELOAD=f'<link rel="preload" as="image" href="/img/{hero_img}" imagesrcset="{_srcset}" imagesizes="100vw" fetchpriority="high">' if _srcset else ''
hero_alt='თანამედროვე საცხოვრებელი ფასადის არქიტექტურა' if hero_img.startswith('arch') else 'EPS დეკორით მორთული საცხოვრებელი შენობის ფასადი'
hero_tag=f'<img src="/img/{hero_img}" srcset="{_srcset}" sizes="100vw" width="{IMG[hero_img][0]}" height="{IMG[hero_img][1]}" alt="{E(hero_alt)}" class="heroimg" fetchpriority="high" decoding="async">'
body=f'''<section class="hero" aria-label="მთავარი">
<div class="hero-media" aria-hidden="false">{hero_tag}</div>
<div class="hero-shade" aria-hidden="true"></div>
<div class="hero-frame">
  <div class="hero-copy">
    <div class="hero-kicker"><span class="hero-rule" aria-hidden="true"></span><p class="eyebrow" data-i18n="home.kicker">საქართველო · EPS წარმოება</p></div>
    <h1 data-i18n="home.h1">EPS დეკორატიული ელემენტები ფასადისთვის</h1>
    <p class="hero-lead" data-i18n="home.lead">კარნიზები, სვეტები, პანელები, ჩარჩოები და კრონშტეინები EPS-ისგან. წარმოება საქართველოშია, მიწოდება მთელ ქვეყანაში.</p>
    <div class="cta-row"><a class="btn" href="/contact/" data-i18n="cta.request">მოითხოვეთ ფასი</a><a class="btn alt" href="/products/" data-i18n="cta.catalog">კატალოგის ნახვა</a></div>
  </div>
  <aside class="hero-rail" aria-label="მოკლე მიმოხილვა">
    <div class="hero-meta"><div><b>{len(CAT)}</b><span data-i18n="home.meta.cats">კატეგორია</span></div><div><b>{len(P)}</b><span data-i18n="home.meta.products">პროდუქტი</span></div><div><b>EPS</b><span data-i18n="home.meta.material">მასალა</span></div></div>
  </aside>
</div>
</section>
<section class="sec-stone" id="categories"><div class="wrap"><div class="section-head reveal"><div><p class="eyebrow" data-i18n="home.cat.eyebrow">კატალოგი</p><h2 data-i18n="home.cat.h2">პროდუქციის კატეგორიები</h2></div><p class="lead" data-i18n="home.cat.lead">აირჩიეთ კატეგორია, შემდეგ პროდუქტი – მის გვერდზე ნახავთ ხელმისაწვდომ ზომებს.</p></div><div class="cat-grid">{cats_html}</div></div></section>

<section class="sec-dark" id="why"><div class="wrap"><div class="section-head reveal"><div><p class="eyebrow" data-i18n="home.why.eyebrow">უპირატესობები</p><h2 data-i18n="home.why.h2">რატომ EPS</h2></div></div><div class="facts"><div class="fact reveal"><span class="fact-num">01</span><h3 data-i18n="home.why.1.t">მსუბუქია</h3><p data-i18n="home.why.1.p">ელემენტები ფასადს დიდ დატვირთვას არ უმატებს და მათი აწევა და დამაგრება მარტივია.</p></div><div class="fact reveal reveal-d1"><span class="fact-num">02</span><h3 data-i18n="home.why.2.t">სწრაფი მონტაჟი</h3><p data-i18n="home.why.2.p">დამაგრება ხდება წებოვანი ხსნარით, საჭიროებისამებრ დუბელებით.</p></div><div class="fact reveal reveal-d2"><span class="fact-num">03</span><h3 data-i18n="home.why.3.t">ბევრი ფორმა</h3><p data-i18n="home.why.3.p">პროფილები, სვეტები, კუთხის ქვები, კრონშტეინები და ორნამენტული ელემენტები.</p></div><div class="fact reveal reveal-d3"><span class="fact-num">04</span><h3 data-i18n="home.why.4.t">ადგილობრივი წარმოება</h3><p data-i18n="home.why.4.p">ზომებისა და ვადების დაზუსტება შეგიძლიათ პირდაპირ მწარმოებელთან.</p></div></div></div></section>
<section class="sec-stone" id="order"><div class="wrap"><div class="section-head reveal"><div><p class="eyebrow" data-i18n="home.order.eyebrow">შეკვეთა</p><h2 data-i18n="home.order.h2">როგორ შევუკვეთოთ</h2></div></div><ol class="steps reveal"><li data-i18n="home.order.1">გამოგვიგზავნეთ ფასადის ფოტო, ნახაზი ან სასურველი მოდელების სია.</li><li data-i18n="home.order.2">დავაზუსტებთ ზომებს, რაოდენობასა და ვადას.</li><li data-i18n="home.order.3">გაგიგზავნით ფასს.</li><li data-i18n="home.order.4">დადასტურების შემდეგ ვამზადებთ და გიგზავნით შეკვეთას.</li></ol>{CTA()}</div></section>
<section id="blog"><div class="wrap"><div class="section-head reveal"><div><p class="eyebrow" data-i18n="home.blog.eyebrow">პუბლიკაციები</p><h2 data-i18n="home.blog.h2">ბლოგი</h2></div><p class="lead"><a href="/blog/" data-i18n="home.blog.all">ყველა სტატია →</a></p></div><ul class="blog-grid">{posts}</ul></div></section>
<section class="sec-stone" id="faq"><div class="wrap"><div class="section-head reveal"><div><p class="eyebrow" data-i18n="home.faq.eyebrow">კითხვები</p><h2 data-i18n="home.faq.h2">ხშირად დასმული კითხვები</h2></div></div><div class="faq-list">{fq}</div></div></section>
<section id="contact-cta"><div class="wrap"><div class="contact-band reveal"><div><p class="eyebrow" data-i18n="home.cta.eyebrow">კონტაქტი</p><h2 data-i18n="home.cta.h2">ფასის მოთხოვნა</h2><p class="lead" data-i18n="home.cta.lead">გამოგვიგზავნეთ ფასადის ფოტო, ნახაზი ან მოდელების სია და დაგიზუსტებთ ფასს, ზომებსა და ვადას.</p></div><div>{CTA()}</div></div></div></section>'''
page('/',f'EPS ფასადის დეკორი: კარნიზები, სვეტები, პანელები | {NAME}','ფასადის დეკორატიული ელემენტები პოლისტირონისგან (EPS): კარნიზები, სვეტები, კუთხის ქვები, ფასადის პანელები, კრონშტეინები. წარმოება საქართველოში.',body,
 [{"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a_}} for q,a_ in FAQ]}],home=True)

# ---------- products index
body=crumbs_html([('მთავარი','/'),('პროდუქცია','/products/')])+f'<section><div class="wrap"><div class="page-hero reveal"><p class="eyebrow" data-i18n="products.eyebrow">კატალოგი</p><h1 data-i18n="products.h1">EPS ფასადის დეკორის კატალოგი</h1><p class="lead" data-i18n="products.lead">12 კატეგორია: კარნიზებიდან სვეტებამდე და ფასადის პანელებამდე. თითოეული პროდუქტის გვერდზე ნახავთ ზომებს.</p></div><div class="cat-grid">{cats_html}</div></div></section>'
page('/products/','EPS ფასადის დეკორის კატალოგი – კარნიზები, სვეტები, პანელები | '+NAME,'EPS ფასადის დეკორის სრული კატალოგი: კარნიზები, ფანჯრის ჩარჩოები, სვეტები, კუთხის ქვები, ფასადის პანელები, კრონშტეინები და სხვა.',body,
 [crumbs_ld([('მთავარი','/'),('პროდუქცია','/products/')])])

# ---------- category pages
for c,cd in CAT.items():
    ps=[p for p in P if p['cat']==c]
    others=''.join(f'<li><a href="/products/{o}/" data-i18n="cat.{o}">{E(CAT[o]["title"])}</a></li>' for o in CAT if o!=c)
    cr=[('მთავარი','/'),('პროდუქცია','/products/'),(cd['title'],f'/products/{c}/')]
    cards=''.join(card(p,i+1) for i,p in enumerate(ps))
    grid_class='grid wood-panels-grid' if c=='khis-panelebi' else ('grid texture-panels-grid' if c=='inqeqciuri-panelebi' else ('grid corner-stones-grid' if c=='kutxis-qvebi' else 'grid'))
    body=crumbs_html(cr)+f'<section><div class="wrap"><div class="page-hero reveal"><p class="eyebrow" data-i18n="cat.eyebrow">კატეგორია</p><h1 data-i18n="cat.{c}">{E(cd["title"])}</h1><p class="lead">{E(cd["intro"])} EPS (გაფართოებული პოლისტირონი) მსუბუქია და ფასადზე სწრაფად მაგრდება. აირჩიეთ პროდუქტი ზომების სანახავად.</p></div><div class="{grid_class}">{cards}</div><h2 class="sub reveal" data-i18n="cat.others">სხვა კატეგორიები</h2><ul class="chiplist">{others}</ul></div></section>'
    if c in STUDIO_COLLECTIONS:
        gallery=[p for p in ps if p['studio']]
        original_only=[p for p in ps if not p['studio']]
        cards=''.join(card(p) for p in gallery)
        g,o=len(gallery),len(original_only)
        count_label=f'{g} ვიზუალიზაცია · {o} კატალოგის პროფილი' if o else f'{g} ვიზუალიზაცია'
        DICT['en'][count_label]=f'{g} studio profiles · {o} catalogue references' if o else f'{g} studio profiles'
        DICT['ru'][count_label]=f'{g} визуализаций · {o} профилей из каталога' if o else f'{g} визуализаций'
        if c=='parapetebi' and (g,o)==(3,3): DICT['ru'][count_label]='3 визуализации · 3 профиля из каталога'
        number_note='<p class="window-catalog-note">ვიტრინის ნომრები თანმიმდევრულია. შეკვეთისას გამოიყენეთ პროდუქტის გვერდზე მითითებული კატალოგის კოდი.</p>'
        visual_note='პროფილების ვიზუალიზაციები საილუსტრაციოა. ზუსტი ფორმისა და ზომის დასაზუსტებლად იხილეთ პროდუქტის გვერდი.'
        original_heading='სხვა პროფილები კატალოგიდან'
        if c in PANEL_COLLECTIONS:
            count_label=f'{g} პანელის ვიზუალიზაცია · {o} კატალოგის პანელი' if o else f'{g} პანელის ვიზუალიზაცია'
            DICT['en'][count_label]=f'{g} studio panels · {o} catalogue references' if o else f'{g} studio panels'
            DICT['ru'][count_label]=f'{g} визуализаций панелей · {o} из каталога' if o else f'{g} визуализаций панелей'
            number_note=''
            visual_note='პანელების ვიზუალიზაციები საილუსტრაციოა. ზუსტი ფაქტურისა და ზომის დასაზუსტებლად იხილეთ პროდუქტის გვერდი.'
            original_heading='სხვა პანელები კატალოგიდან'
        if c=='chiris-filebi':
            count_label=f'{g} ფილების ვიზუალიზაცია · {o} კატალოგის მოდელი' if o else f'{g} ფილების ვიზუალიზაცია'
            DICT['en'][count_label]=f'{g} studio tile models · {o} catalogue references' if o else f'{g} studio tile models'
            DICT['ru'][count_label]=f'{g} студийных моделей плит · {o} моделей из каталога' if o else f'{g} студийных моделей плит'
            number_note=''
        if c in ('svetebi','kronshteinebi'):
            def ru_plural(n, forms):
                return forms[2] if 11<=n%100<=14 else forms[0] if n%10==1 else forms[1] if 2<=n%10<=4 else forms[2]
            DICT['ru'][count_label]=f'{g} {ru_plural(g,("визуализация","визуализации","визуализаций"))}'+(f' · {o} {ru_plural(o,("профиль","профиля","профилей"))} из каталога' if o else '')
        original_links=''.join(f'<li><a href="{p["url"]}">{E(p["name"])}</a></li>' for p in original_only)
        original_section=f'<section class="window-original-list"><h2>{original_heading}</h2><ul class="chiplist">{original_links}</ul></section>' if original_links else ''
        body=crumbs_html(cr)+f'<section class="window-catalog"><div class="wrap"><div class="window-collection-hero reveal"><div class="window-collection-copy"><p class="eyebrow" data-i18n="cat.eyebrow">კატეგორია</p><h1 data-i18n="cat.{c}">{E(cd["title"])}</h1><p class="lead">{E(cd["intro"])}</p><span class="window-count">{count_label}</span></div><div class="window-collection-photo">{img(studio_covers[c],IMG[f"products/eps-{c}-cover.webp"],cd["title"],False)}</div></div><p class="window-catalog-note">{visual_note}</p>{number_note}<div class="grid window-frames-grid">{cards}</div>{original_section}<h2 class="sub reveal" data-i18n="cat.others">სხვა კატეგორიები</h2><ul class="chiplist">{others}</ul></div></section>'
    page(f'/products/{c}/',f'{cd["title"]} – EPS ფასადის დეკორი | {NAME}',f'{cd["title"]} პოლისტირონისგან (EPS): {len(ps)} პროდუქტი, ზომები და შეკვეთა საქართველოში. {cd["intro"]}'[:300],body,
     [crumbs_ld(cr),{"@type":"CollectionPage","name":cd['title'],"url":BASE+f'/products/{c}/',"inLanguage":"ka"},{"@type":"ItemList","itemListElement":[{"@type":"ListItem","position":i+1,"url":BASE+p['url'],"name":p['name']} for i,p in enumerate(ps)]}])

# ---------- product pages
for p in P:
    cd=CAT[p['cat']]; sz=p['sizes']
    rows=''.join(f'<tr><td>{E(m)}</td><td>{E(s)}</td></tr>' for m,s in sz)
    multi=len(sz)>1
    if multi: szs=f'ხელმისაწვდომია {len(sz)} ზომაში: '+'; '.join(s for _,s in sz)+'.'
    else: szs=f'ზომა: {sz[0][1]}.'
    d1=f'{p["name"]}. {cd["use"]}'
    if p['note']: d1+=' '+p['note']
    d2='ფასისა და ხელმისაწვდომობის დასაზუსტებლად დაგვიკავშირდით.'
    rel=[x for x in P if x['cat']==p['cat'] and x is not p]
    if p['cat'] in STUDIO_COLLECTIONS:
        rel=[x for x in rel if x['studio']]
    i=P.index(p); rel=(rel[rel.index(next((x for x in rel if P.index(x)>i),rel[0] if rel else None)):]+rel)[:4] if rel else []
    cr=[('მთავარი','/'),('პროდუქცია','/products/'),(cd['title'],f'/products/{p["cat"]}/'),(p['name'],p['url'])]
    meta=(f'მოდელი: {E(p["code"])} · ' if p['code'] else '')+f'კატეგორია: <a href="/products/{p["cat"]}/">{E(cd["title"])}</a> · მასალა: EPS'
    model_header='<th data-i18n="prod.model">მოდელი</th>'
    if p['cat'] in STUDIO_COLLECTIONS and p['code']:
        meta=f'<span>კატალოგის ორიგინალი კოდი:</span> <strong>{E(p["code"])}</strong> · <span>კატეგორია:</span> <a href="/products/{p["cat"]}/">{E(cd["title"])}</a> · მასალა: EPS'
        model_header='<th>კატალოგის კოდი</th>'
    pimg_class='pimg wood-panel-product' if p['cat']=='khis-panelebi' else ('pimg texture-panel-product' if p['cat']=='inqeqciuri-panelebi' else ('pimg corner-stone-product' if p['cat']=='kutxis-qvebi' else 'pimg'))
    photo=img(p["imgurl"],p["wh"],p["name"]+" – "+cd["title"],False).replace('<img ','<img fetchpriority="high" decoding="async" ',1)
    photo_html=f'<div class="{pimg_class}">{photo}</div>'
    article_class='prod reveal'
    if p['cat'] in STUDIO_COLLECTIONS:
        article_class+=' window-product'
        media_class='pimg window-frame-product' if p['studio'] else 'pimg window-frame-product window-original-product'
        photo_html=f'<div class="window-product-media"><div class="{media_class}">{photo}</div>'
        if p['studio']:
            refimg=img(p['reference'],p['refwh'],p["name"],lazy=True)
            photo_html+=f'<p class="window-visual-note">ვიზუალიზაცია ხელოვნური ინტელექტითაა შექმნილი. შეკვეთამდე შეადარეთ კატალოგის ორიგინალს.</p><div class="window-reference"><a href="{p["reference"]}">{refimg}</a><div><strong>კატალოგის ორიგინალი</strong><a href="{p["reference"]}">ორიგინალი ფოტოს ნახვა <span aria-hidden="true">↗</span></a></div></div>'
        else:
            photo_html+=f'<p class="window-visual-note"><span>კატალოგის ფოტო</span> · <a href="{p["imgurl"]}">ორიგინალი ფოტოს ნახვა <span aria-hidden="true">↗</span></a></p>'
        photo_html+='</div>'
    body=crumbs_html(cr)+f'''<section><div class="wrap"><article class="{article_class}">{photo_html}<div><p class="eyebrow" data-i18n="prod.eyebrow">პროდუქტი</p><h1>{E(p["name"])}</h1><p class="meta">{meta}</p><p>{E(d1)}</p><h2 data-i18n="prod.sizes">ზომები</h2><div class="tw"><table><thead><tr>{model_header}<th data-i18n="prod.size">ზომა</th></tr></thead><tbody>{rows}</tbody></table></div><p class="note">{E(szs)} სხვა ზომის საჭიროების შემთხვევაში დაგვიკავშირდით.</p>{CTA()}</div></article>
<h2 class="reveal" data-i18n="prod.desc">აღწერა და გამოყენება</h2><p class="lead reveal">{E(d2)}</p>
<h2 class="sub reveal" data-i18n="prod.related">მსგავსი პროდუქტები</h2><div class="grid">{"".join(card(x) for x in rel)}</div></div></section>'''
    props=[{"@type":"PropertyValue","name":"ზომა ("+m+")","value":s} for m,s in sz]
    prod={"@type":"Product","name":p['name'],"description":d1+' '+szs,"image":BASE+p['imgurl'],"url":BASE+p['url'],"category":cd['title'],"material":"გაფართოებული პოლისტირონი (EPS)","additionalProperty":props,"manufacturer":{"@id":BASE+"/#org"}}
    if p['code']: prod['sku']=p['code']
    if ok(NAME): prod['brand']={"@type":"Brand","name":NAME}
    page(p['url'],f'{p["name"]} – {cd["title"]} | {NAME}',(f'{p["name"]}: {cd["title"]}. {szs} შეკვეთა და მიწოდება საქართველოში.')[:300],body,[crumbs_ld(cr),prod],og=BASE+p['imgurl'])

# ---------- blog
BLOG_KA={s_:(t_,d_,b_) for s_,t_,d_,b_ in BLOG}
def blog_text(s_,L):
    if s_ in blog_i18n.DATA.get(L,{}): return blog_i18n.DATA[L][s_]
    if L=='ka': return BLOG_KA[s_]
    t_,d_,b_=BLOG_KA[s_]; return (xlat(t_,L), xlat(d_,L), b_)
def blog_list(L):
    bl=''.join(f'<li class="reveal"><a href="/blog/{s_}/"><b>{E(blog_text(s_,L)[0])}</b></a><p>{E(blog_text(s_,L)[1])}</p></li>' for s_,_,_,_ in BLOG)
    return crumbs_html([('მთავარი','/'),('ბლოგი','/blog/')])+f'<section><div class="wrap"><div class="page-hero reveal"><p class="eyebrow" data-i18n="blog.eyebrow">პუბლიკაციები</p><h1 data-i18n="blog.h1">ბლოგი: EPS ფასადის დეკორი</h1><p class="lead" data-i18n="blog.lead">რჩევები ფასადის დეკორის არჩევის, გამოყენებისა და მონტაჟის შესახებ.</p></div><ul class="plain big">{bl}</ul></div></section>'
page('/blog/','ბლოგი – EPS ფასადის დეკორის რჩევები | '+NAME,'სტატიები EPS ფასადის დეკორის არჩევის, გამოყენებისა და მონტაჟის შესახებ.',blog_list,[crumbs_ld([('მთავარი','/'),('ბლოგი','/blog/')])])
for s_,_t,_d,_b in BLOG:
    def _cr(L,s_=s_): return [('მთავარი','/'),('ბლოგი','/blog/'),(blog_text(s_,L)[0],f'/blog/{s_}/')]
    def _body(L,s_=s_):
        t_,d_,b_=blog_text(s_,L)
        return crumbs_html(_cr(L))+f'<section><div class="wrap narrow"><article class="reveal"><p class="eyebrow" data-i18n="blog.post">სტატია</p><h1>{E(t_)}</h1><p class="meta"><span data-i18n="blog.published">გამოქვეყნდა:</span> <time datetime="{TODAY}">{TODAY}</time></p>{b_}{CTA()}</article></div></section>'
    def _ld(L,s_=s_):
        t_,d_,_=blog_text(s_,L)
        return [crumbs_ld(_cr(L)),{"@type":"Article","headline":t_,"description":d_,"inLanguage":L,"datePublished":TODAY,"dateModified":TODAY,"mainEntityOfPage":BASE+f'/blog/{s_}/',"image":og_url(L),"author":{"@id":BASE+"/#org"},"publisher":{"@id":BASE+"/#org"}}]
    def _title(L,s_=s_): return f'{blog_text(s_,L)[0]} | {NAME}'
    def _desc(L,s_=s_): return blog_text(s_,L)[1]
    page(f'/blog/{s_}/',_title,_desc,_body,_ld,typ='article')

# ---------- contact
rows=[]
if phones(): rows.append(f'<dt data-i18n="contact.phone">ტელეფონი</dt><dd>{phones_html("<br>")}</dd>')
if cfg['whatsapp']: rows.append(f'<dt data-i18n="contact.whatsapp">WhatsApp</dt><dd><a href="{E(cfg["whatsapp"])}" rel="noopener" data-i18n="contact.write">მოგვწერეთ</a></dd>')
addr=f'{E(cfg["street"])}, {E(cfg["city"])}'
maps=maps_directions()
addr_dd=(f'<dd><a href="{E(maps)}" rel="noopener" data-i18n-street data-ka="{addr}">{addr}</a></dd>' if maps else f'<dd data-i18n-street data-ka="{addr}">{addr}</dd>')
rows.append(f'<dt data-i18n="contact.email">ელფოსტა</dt><dd><a href="mailto:{E(cfg["email"])}">{E(cfg["email"])}</a></dd><dt data-i18n="contact.address">მისამართი</dt>{addr_dd}<dt data-i18n="contact.hours">სამუშაო საათები</dt><dd data-i18n-hours data-ka="{E(cfg["hours"])}">{E(cfg["hours"])}</dd>')
for k,l in (('facebook','Facebook'),('instagram','Instagram')):
    if cfg[k]: rows.append(f'<dt>{l}</dt><dd><a href="{E(cfg[k])}" rel="noopener">{l}</a></dd>')
mp=f'<div class="map"><iframe src="{E(cfg["map_embed_src"])}" title="რუკა: {E(NAME)}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe></div>' if cfg['map_embed_src'] else ''
PARTNER='<aside class="partner reveal"><h2 data-i18n="contact.partner.h">ჩვენი მეზობელი პარტნიორი</h2><p><span data-i18n="contact.partner.p">გჭირდებათ გრანიტის საფეხურები, ქვაფენილი ან ფანჯრის რაფები? გვერდით მდებარე პარტნიორი საწარმო:</span> <a href="https://www.qutstone.com/" rel="noopener" data-i18n="contact.partner.name">ქუთაისის ქვის ქარხანა</a></p></aside>'
body=crumbs_html([('მთავარი','/'),('კონტაქტი','/contact/')])+f'<section class="contact"><div class="wrap"><div class="page-hero reveal"><p class="eyebrow" data-i18n="contact.eyebrow">დაგვიკავშირდით</p><h1 data-i18n="contact.h1">კონტაქტი</h1><p class="lead" data-i18n="contact.lead">გამოგვიგზავნეთ ფასადის ფოტო, ნახაზი ან მოდელების სია და დაგიზუსტებთ ფასს, ზომებსა და ვადას.</p></div><dl class="reveal">{"".join(rows)}</dl>{PARTNER}{mp}</div></section>'
page('/contact/',f'კონტაქტი – {NAME} | EPS ფასადის დეკორი','დაგვიკავშირდით EPS ფასადის დეკორის შეკვეთისთვის: ტელეფონი, ელფოსტა, მისამართი და რუკა.',body,[crumbs_ld([('მთავარი','/'),('კონტაქტი','/contact/')]),{"@type":"ContactPage","url":BASE+"/contact/","inLanguage":"ka"}])

# ---------- 404
page('/404.html','გვერდი ვერ მოიძებნა | '+NAME,'მოთხოვნილი გვერდი ვერ მოიძებნა.','<section><div class="wrap"><div class="page-hero reveal"><h1>გვერდი ვერ მოიძებნა</h1><p class="lead">შეიძლება ბმული შეცვლილია. გადადით <a href="/">მთავარ გვერდზე</a> ან <a href="/products/">კატალოგში</a>.</p></div></div></section>',noindex=True)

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

# sync dist → repo root (parent of generator/)
ROOT=os.path.abspath('..')
for _old in ('products','blog','contact','index.html','404.html','sitemap.xml'):
    _p=os.path.join(ROOT,_old)
    if os.path.isdir(_p): shutil.rmtree(_p)
    elif os.path.exists(_p): os.remove(_p)
SKIP={'generator','.git','.cursor'}
for item in os.listdir(OUT):
    src=os.path.join(OUT,item)
    dst=os.path.join(ROOT,item)
    if os.path.isdir(src):
        if os.path.exists(dst): shutil.rmtree(dst)
        shutil.copytree(src,dst)
    else:
        shutil.copy2(src,dst)

print(len(PAGES),'indexable pages;',len(P),'products; synced to',ROOT)
