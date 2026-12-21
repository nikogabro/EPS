"""Static shop catalogue with an optional, browser-local request list."""
from html import escape as esc
from pathlib import Path
import json, re
from xlat import xlat, LANGS
import blog_i18n
from store_text import COPY
from store_svg import symbol as ic

def js(data):
    return json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')

def photograph(src,label='',classes='',eager=False):
    mode='fetchpriority="high"' if eager else 'loading="lazy"'
    return f'<img class="{classes}" src="{src}" alt="{esc(label)}" {mode} decoding="async">'

def publish(cfg,cat,products,faq,blogs,out,org,og_url,directions,today):
    base=cfg['site_url'].rstrip('/')
    out=Path(out)
    paths=[]
    categories=list(cat)
    order=[3,1,4,2,0,9,6,5,7,8,10,11]
    wa=cfg['whatsapp']
    tel=lambda p:'tel:'+re.sub('[^+0-9]','',p)
    phone=cfg['phone']
    catpath=lambda c:'/products/'+c+'/'
    cover=lambda c:'/img/store/cat/'+c+'.webp'
    fullcover=lambda c:'/img/products/eps-'+c+'-cover.webp'
    def group(c):return [p for p in products if p['cat']==c]
    for lang in LANGS:
        s=COPY[lang]
        brand=s['brand']
        tr=lambda string:xlat(string,lang) if lang!='ka' else string
        url=lambda path:'/'+lang+path
        label={c:tr(cat[c]['title']) for c in cat}
        # Match common terms in all storefront languages without changing the product name.
        synonyms=[
          'wood timber cladding grain wooden дерево древесина под дерево ხის ხე ფიცარი',
          'facade façade brick stone textured panel облицовка кирпич камень фасадная панель აგური ქვა ფაქტურა ფასადის პანელი',
          'quoin corner stone block руст угол камень კუთხის ქვა რუსტი',
          'window trim surround frame molding moulding наличник обрамление оконная рама ფანჯრის საპირე ჩარჩო',
          'cornice belt string course карниз межэтажный კარნიზი სართულის',
          'ornamental cornice frieze межэтажный карниз орнамент ფრიზი კარნიზი ორნამენტი',
          'sill windowsill lower profile подоконник отлив ფანჯრის რაფა ქვედა',
          'cornice crown roof eaves profile карниз кровля венчающий орнамент გვირგვინი კარნიზი სახურავი',
          'parapet coping cap парапет колпак парапетная крышка პარაპეტი ქუდი',
          'column capital base pillar колонна капитель სვეტი კაპიტელი',
          'bracket corbel console кронштейн консоль კონსოლი კრონშტეინი',
          'ceiling tiles tile потолочная плитка ჭერის ფილა'
        ]
        slug_order=['khis-panelebi','inqeqciuri-panelebi','kutxis-qvebi','fanjris-charchoebi','sartulis-karnizebi','ornamentuli-sartulis-karnizebi','fanjris-qveda-charchoebi','ornamentuli-gvirgvinebi','parapetebi','svetebi','kronshteinebi','chiris-filebi']
        aliases=dict(zip(slug_order,synonyms))
        name=lambda p:tr(p['name'])
        sid=lambda p:p['cat']+'/'+p['slug']
        listing={sid(p):{'name':name(p),'code':p['code'],'image':p['imgurl'],'category':p['cat'],'studio':p['studio'],'ref':bool(p.get('reference')) and not p['studio'],'num':str(p.get('display_number') or p['code'] or p['slug'].split('-')[-1])} for p in products}
        categoryData={c:{'name':label[c],'tags':tr(cat[c]['intro'])+' '+aliases.get(c,'')} for c in categories}
        data=dict(items=listing,categories=categoryData,words=s,phone=phone,wa=wa,email=cfg['email'],lang=lang,base=base)
        (out/'js'/f'shop-{lang}.js').write_text('window.ShopData='+js(data)+';',encoding='utf-8')
        def count(n):
            forms=('модель','модели','моделей')
            noun= 'მოდელი' if lang=='ka' else 'models' if lang=='en' else forms[2 if 11<=n%100<=14 else 0 if n%10==1 else 1 if 2<=n%10<=4 else 2]
            return f'{n} {noun}'
        def catlink(c):return url(catpath(c))
        def categories_html():
            return ''.join(f'''<a class="department" href="{catlink(c)}"><div>{photograph(cover(c))}</div>
              <strong>{esc(label[c])}</strong><span>{count(len(group(c)))}</span></a>''' for c in [categories[i] for i in order])
        def phone_link(number=phone):
            return f'<a class="telephone" href="{tel(number)}">{ic("phone")}{esc(number)}</a>'
        def navcats():
            return ''.join(f'<a href="{catlink(c)}">{photograph(cover(c))}<span>{esc(label[c])}</span></a>' for c in [categories[i] for i in order])
        def qbutton(txt='quote',kind='primary',counter=False):
            n='<b class="basket-count" data-count>0</b>' if counter else ''
            return f'<button class="btn {kind}" type="button" aria-label="{s[txt]}" aria-haspopup="dialog" aria-controls="request" data-quote>{ic("quote")}<span>{s[txt]}</span>{n}</button>'
        def route_link(l,path):return '/'+l+('/' if path=='/404.html' else path)
        def logo(white=False):
            file=('logo-white' if white else 'logo-color')+('' if lang=='ka' else '-'+lang)
            return f'<a class="brand" href="{url("/")}"><img src="/img/{file}.svg" alt="{brand}" width="210" height="40"></a>'
        def header(path):
            langs=''.join(f'<a href="{route_link(l,path)}" hreflang="{l}" lang="{l}" data-language="{l}"'+(' aria-current="true"' if lang==l else '')+'>'+{'ka':'ქართული','en':'English','ru':'Русский'}[l]+'</a>' for l in LANGS)
            more=f'<a href="{url("/blog/")}">{s["guides"]}</a><a href="{url("/#faq")}">{s["help"]}</a><a href="{url("/contact/")}">{s["contact"]}</a>'
            return f'''<a class="skip" href="#main">{s['skip']}</a>
            <div class="top"><div class="wrap"><a class="location" href="{url('/contact/')}">{ic('pin')}{esc(s['address'])}</a>
            <span class="hours">{ic('clock')}{s['hours']}</span><nav>{more}</nav>
            <details class="language"><summary aria-label="{s['language']}">{ic('globe')}{lang.upper()}{ic('down')}</summary><div>{langs}</div></details></div></div>
            <header class="head"><div class="wrap row">
            {logo()}
            <details class="catalogue-menu"><summary class="btn navy">{ic('grid')}<span>{s['catalog']}</span>{ic('down')}</summary>
            <div class="mega"><div class="section-top"><strong>{s['cat']}</strong><a class="textlink" href="{url('/products/')}">{s['all']} ({len(products)})</a></div>
            <nav>{navcats()}</nav><div class="more-links">{more}</div></div></details>
            <form role="search" class="search" action="{url('/products/')}" method="get">
            <button type="submit" aria-label="{s['searchButton']}">{ic('search')}</button>
            <input type="search" name="q" maxlength="100" placeholder="{esc(s['search'])}" autocomplete="off" aria-label="{esc(s['search'])}" aria-controls="suggestions" aria-expanded="false"><kbd>/</kbd>
            <section id="suggestions" hidden></section></form>
            <a class="sales" href="{tel(phone)}" aria-label="{s['call']} {phone}">{ic('phone')}<span><small>{s['phone']}</small>{phone}</span></a>
            {qbutton('list','primary header-list',True)}</div></header>'''
        def footer():
            links=''.join(f'<a href="{catlink(c)}">{esc(label[c])}</a>' for c in cat)
            return f'''<footer><div class="wrap bottom">
            <section>{logo(True)}<p>{s['footer']}</p>{phone_link()}<a href="mailto:{cfg['email']}">{cfg['email']}</a>
            <a href="{esc(directions)}" target="_blank" rel="noopener">{s['address']}</a><span>{s['hours']}</span></section>
            <section><h2>{s['catalog']}</h2><div class="footer-cats">{links}</div></section>
            <section><h2>{s['more']}</h2><a href="{url('/products/')}">{s['all']}</a><a href="{url('/blog/')}">{s['guides']}</a><a href="{url('/#faq')}">{s['questions']}</a>
            <a href="{url('/contact/')}">{s['contact']}</a><a href="{wa}" target="_blank" rel="noopener">WhatsApp</a><a href="{esc(cfg['facebook'])}" target="_blank" rel="noopener">Facebook</a></section>
            </div><div class="wrap legal">© {today[:4]} {brand}</div></footer>
            <nav class="mobile-dock"><a href="{url('/products/')}">{ic('grid')}{s['catalog']}</a><a href="{tel(phone)}">{ic('phone')}{s['call']}</a>{qbutton('list','primary',True)}</nav>'''
        def dialogs():
            close=f'<button type="button" class="icon-btn" data-close aria-label="{s["close"]}">{ic("close")}</button>'
            return f'''<dialog class="drawer" id="request" aria-labelledby="request-title">
            <div class="drawer-head"><h2 id="request-title">{s['quote']}</h2>{close}</div>
            <div class="drawer-body"><p class="quote-tip">{s['tip']}</p><div id="quote-lines"></div><a class="textlink shop-link" href="{url('/products/')}">{ic('plus')}{s['emptyAdd']}</a>
            <label for="note">{s['notes']}</label><textarea id="note" rows="3" maxlength="600" placeholder="{s['placeholder']}"></textarea>
            <p id="draft-info">{s['draft']}</p><div class="share"><a class="btn social" target="_blank" rel="noopener noreferrer" id="send-wa" href="{wa}">{ic('wa')}WhatsApp</a>
            <a class="btn outline" id="send-email" href="mailto:{cfg['email']}">{ic('mail')}{s['email']}</a></div>
            <button class="textlink copy-btn" type="button" id="copy-request">{ic('copy')}<span>{s['copy']}</span></button>
            <textarea id="copy-text" readonly rows="5" aria-label="{s['copy']}" hidden></textarea>
            <p class="privacy">{s['private']}</p>{phone_link()}</div></dialog>
            <div class="toast" hidden><span role="status">{s['saved']}</span><button data-quote>{s['edit']}</button>{close}</div>
            <dialog class="zoom" id="photo" aria-label="{s['enlarge']}">{close}<img alt=""></dialog>'''
        bottom=footer()+dialogs()
        def emit(path,title,desc,body,crumbs=None,graph=None,photo=None,kind='website'):
            missing=path=='/404.html'
            if lang=='ka' and not missing:paths.append(path)
            link=base+url(path)
            photo=base+photo if photo else og_url(lang)
            title=title+' | '+brand
            company=org(lang)
            company.update(name=brand,url=base+url('/'))
            schema=[company,{'@type':'WebSite','@id':base+'/#site','name':brand,'url':base+url('/'),'inLanguage':lang}]
            trail=''
            if crumbs:
                trail='<nav class="wrap crumbs" aria-label="'+s['home']+'">'
                parts=[(s['home'],'/')]+crumbs
                trail+=''.join(f'<a href="{url(u)}">{esc(n)}</a><span aria-hidden="true">/</span>' for n,u in parts[:-1])
                trail+=f'<span aria-current="page">{esc(parts[-1][0])}</span></nav>'
                schema.append({'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':i+1,'name':n,'item':base+url(u)} for i,(n,u) in enumerate(parts)]})
            schema+=graph or []
            locale={'en':'en_US','ka':'ka_GE','ru':'ru_RU'}[lang]
            meta='<meta name="robots" content="noindex,follow">' if missing else f'<meta name="robots" content="index,follow,max-image-preview:large"><link rel="canonical" href="{link}">'+''.join(f'<link rel="alternate" hreflang="{l}" href="{base}/{l}{path}">' for l in LANGS)+f'<link rel="alternate" hreflang="x-default" href="{base}/ka{path}">'
            font='Georgian-Bold' if lang=='ka' else 'Inter-700Bold'
            dest=out/'404.html' if missing else out/url(path).strip('/')/'index.html'
            dest.parent.mkdir(exist_ok=True,parents=True)
            page=f'''<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
            <title>{esc(title)}</title><meta name="description" content="{esc(desc)}">{meta}
            <meta name="theme-color" content="#10294b"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon-32.png" sizes="32x32"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
            <meta property="og:type" content="{kind}"><meta property="og:site_name" content="{brand}"><meta property="og:locale" content="{locale}"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{link}"><meta property="og:image" content="{photo}"><meta name="twitter:card" content="summary_large_image">
            <link rel="preload" href="/fonts/store/{font}.woff" as="font" type="font/woff" crossorigin><link rel="stylesheet" href="/css/store.css">
            <script type="application/ld+json">{js({'@context':'https://schema.org','@graph':schema})}</script>
            <script defer src="/js/shop-{lang}.js"></script><script defer src="/js/store.js"></script>
            <noscript><style>.add,.search,.header-list,.mobile-dock,button[data-quote],.sort{{display:none!important}}</style></noscript>
            </head><body>{header(path)}<main id="main">{trail}{body}</main>{bottom}</body></html>'''
            dest.write_text(re.sub(r'\n +<','\n<',page),encoding='utf-8')
        def features():
            parts=''.join(f'<div>{ic(k)}<div><b>{s[k]}</b><span>{s[k+"Desc"]}</span></div></div>' for k in ('factory','custom','delivery','advice'))
            return f'<section class="benefits">{parts}</section>'
        def card(p):
            stock=p['code']
            model=f'{s["skulabel"]} {stock}' if stock else f'{s["model"]} {p["slug"].split("-")[-1]}'
            return f'''<article class="product" data-item="{sid(p)}">
            <a href="{url(p['url'])}"><div class="product-img{" square-item" if p["cat"]=="kutxis-qvebi" else ""}">{photograph(p['imgurl'],name(p))}</div><div class="p-caption"><small>{model}</small><h3>{esc(name(p))}</h3></div></a>
            <button type="button" class="add" data-add="{sid(p)}">{ic('plus')}<span>{s['add']}</span></button></article>'''
        def grid(ps):return '<div class="product-grid">'+''.join(card(p) for p in ps)+'</div>'
        def top(heading,target,txt):
            return f'<div class="section-top"><h2>{heading}</h2><a class="textlink" href="{url(target)}">{txt}</a></div>'
        def help_banner():
            return f'''<aside class="help-banner"><div>{ic('photo')}<div><h2>{s['estimate']}</h2><p>{s['estimateBody']}</p></div></div>
            <a class="btn primary" href="{wa}" target="_blank" rel="noopener">{ic('wa')}{s['wa']}</a></aside>'''
        def articles():
            result=[]
            for i,(slug,*_) in enumerate(blogs):
                t,d,_=blog_i18n.DATA[lang][slug]
                art=f'/img/arch-{["02","03","10","13"][i]}.webp'
                result.append(f'''<a class="story" href="{url('/blog/'+slug+'/')}">{photograph(art)}
                <h3>{esc(t)}</h3><p>{esc(d)}</p></a>''')
            return '<div class="stories">'+''.join(result)+'</div>'
        def hotspot(key,category):
            return f'<a class="spot spot-{key}" aria-label="{s[key]}" href="{catlink(categories[category])}">{ic("plus")}<span>{s[key]}</span></a>'
        def home():
            hero=f'''<section class="hero">
            <div class="scene"><img class="facade" src="/img/store/facade.webp" width="2079" height="756" srcset="/img/store/facade-sm.webp 1120w, /img/store/facade.webp 2079w" sizes="(max-width:700px) 165vw, 100vw" alt="{s['heroAlt']}" fetchpriority="high">
            {hotspot('shortFrames',3)}{hotspot('shortCornice',7)}{hotspot('shortCorners',2)}</div>
            <div class="pitch"><div class="eyeline">{s['eyebrow']}</div>
            <h1>{s['hero']}</h1><p>{s['lead']}</p>
            <div class="actions"><a class="btn primary" href="{url('/products/')}">{ic('grid')}{s['browse']}</a>{qbutton('quote','glass')}</div></div></section>'''
            feature=[group(categories[i])[idx] for i,idx in ((3,4),(1,2),(7,3),(2,2))]
            faqs=[(tr(q),tr(a)) for q,a in faq]
            faqlist=''.join(f'<details><summary>{esc(q)}{ic("plus")}</summary><p>{esc(a)}</p></details>' for q,a in faqs)
            gallery=''.join(f'<a data-zoom href="/img/eps-fasadi-g-{i}.webp">{photograph(f"/img/eps-fasadi-g-{i}.webp",s["inspire"])}{ic("expand")}</a>' for i in [3,2,4,5])
            body=f'''<div class="wrap landing">{hero}{features()}
            <section class="block" id="categories">{top(s['bycat'],'/products/',s['all']+' ('+str(len(products))+')')}
            <div class="departments">{categories_html()}</div></section>
            <section class="block">{top(s['picks'],'/products/',s['shop'])}{grid(feature)}</section>
            {help_banner()}
            <section class="block" id="examples"><h2>{s['inspire']}</h2><div class="gallery">{gallery}</div></section>
            <section class="block faq" id="faq"><div><h2>{s['questions']}</h2>{phone_link()}</div><div>{faqlist}</div></section>
            <section class="block" id="blog">{top(s['guideHead'],'/blog/',s['guides'])}{articles()}</section></div>'''
            emit('/',s['homeSeo'],s['homeDesc'],body,graph=[{'@type':'FAQPage','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}} for q,a in faqs]}],photo='/img/store/facade.webp')
        home()
        catalogue=(s['shop'],'/products/')
        def listpage(c=None):
            ps=group(c) if c else list(products)
            title=label[c] if c else s['shop']
            path=catpath(c) if c else '/products/'
            crumbs=[catalogue,(title,path)] if c else [catalogue]
            intro=tr(cat[c]['intro']) if c else s['homeDesc']
            sidebar=f'<a href="{url("/products/")}"'+(' aria-current="page"' if not c else '')+f'>{s["all"]}<span>{len(products)}</span></a>'
            for key in categories:
                active=' aria-current="page"' if c==key else ''
                sidebar+=f'<a href="{catlink(key)}"{active}>{esc(label[key])}<span>{len(group(key))}</span></a>'
            banner=f'<div class="cat-lead"><div><h1>{esc(title)}</h1><p>{esc(intro)}</p></div>{photograph(fullcover(c),label[c],"",True)}</div>' if c else f'<h1>{esc(title)}</h1>'
            side=f'<aside class="filters"><details open><summary>{s["cat"]}{ic("down")}</summary><nav>{sidebar}</nav></details></aside>'
            originals=[p for p in ps if not p['studio'] and p.get('reference')]
            display=[p for p in ps if p not in originals]
            origblock=''
            if originals:
                refs=''.join(f'<a href="{url(p["url"])}">{esc(name(p))}</a>' for p in originals)
                origblock=f'<section class="originals"><h2>{s["origList"]}</h2><div>{refs}</div></section>'
            sort=''.join(f'<option value="{key}">{s[key]}</option>' for key in ['standard','asc','desc'])
            body=f'''<div class="wrap listing" data-group="{c or ''}">{side}
            <div class="list-body">{banner}<div class="tools"><strong id="match-count" aria-live="polite">{count(len(ps))}</strong>
            <label class="sort"><span>{s['sort']}</span><select id="sort" aria-label="{s['sort']}">{sort}</select>{ic('down')}</label></div>
            <div id="search-tag" hidden><span></span><a class="textlink" href="{url(path)}">{s['reset']}</a></div>
            <p class="empty-results" hidden>{s['none']}</p>
            <div id="items">{grid(display)}</div>
            <button class="btn outline" id="more-items" hidden>{s['next']}</button>{origblock}
            <p class="info">{s['catalogueNote']} {s['ordering']}</p></div></div>
            <div class="wrap">{help_banner()}</div>'''
            schema=[{'@type':'CollectionPage','name':title,'url':base+url(path),'inLanguage':lang},
                    {'@type':'ItemList','numberOfItems':len(ps),'itemListElement':[{'@type':'ListItem','position':i+1,'url':base+url(p['url']),'name':name(p)} for i,p in enumerate(display+originals)]}]
            emit(path,title+' · EPS',intro+' '+s['priceInfo'] if c else intro,body,crumbs,schema,fullcover(c) if c else '/img/store/facade.webp')
        listpage()
        for key in categories:listpage(key)
        def product_page(p):
            c=p['cat']
            code=p['code']
            title=name(p)
            original=p.get('reference')
            catlabel=label[c]
            path=p['url']
            crumbs=[catalogue,(catlabel,catpath(c)),(title,path)]
            related=[i for i in group(c) if i is not p and (i['studio'] or not i.get('reference'))]
            related.sort(key=lambda a:(products.index(a)-products.index(p))%len(products))
            text=tr(cat[c]['use'])
            details=[(s['skulabel'],code) if code else (s['model'],p['slug'].split('-')[-1]),(s['material'],s['eps'])]
            if c==categories[1]:details.append((s['thickness'],s['four']))
            if all(z=='დაზუსტდება შეკვეთისას' for _,z in p['sizes']):
                details.append((s['size'],s['sizing']))
            else:
                details.extend((s['size']+' '+m,tr(z)) for m,z in p['sizes'])
            table=''.join(f'<div><dt>{esc(k)}</dt><dd>{esc(v)}</dd></div>' for k,v in details)
            tabs=''
            if p['studio']:
                tabs=f'''<div class="views"><a href="{p['imgurl']}" aria-pressed="true" data-photo>{photograph(p['imgurl'])}<span>{s['studio']}</span></a>
                <a href="{original}" aria-pressed="false" data-photo>{photograph(original)}<span>{s['original']}</span></a></div>
                <p class="info">{s['notice']}</p>'''
            media=f'''<div class="product-media{" square-item" if c=="kutxis-qvebi" else ""}"><a class="main-photo" data-zoom href="{p['imgurl']}" aria-label="{s['enlarge']}">{photograph(p['imgurl'],title,'',True)}{ic('expand')}</a>{tabs}</div>'''
            content=f'''<div class="wrap"><article class="product-page">{media}
            <div class="buy"><a class="textlink" href="{catlink(c)}">{esc(catlabel)}</a>
            <h1>{esc(title)}</h1><p>{esc(text)}</p><dl>{table}</dl>
            <div class="price"><h2>{s['price']}</h2><p>{s['priceInfo']}</p>
            <div class="actions"><button class="btn primary add" data-add="{sid(p)}" type="button">{ic("plus")}<span>{s["add"]}</span></button>
            <a class="btn outline" data-direct="{sid(p)}" href="{wa}" target="_blank" rel="noopener">{ic('wa')}WhatsApp</a></div>
            {phone_link()}</div>
            <details class="how"><summary>{s['how']}{ic('plus')}</summary><p>{s['howbody']}</p></details></div></article>
            <section class="block">{top(s['related'],catpath(c),s['cat'])}{grid(related[:4])}</section></div>'''
            schema={'@type':'Product','name':title,'url':base+url(path),'category':catlabel,'description':text+' '+s['priceInfo'],'material':s['eps'],'manufacturer':{'@id':base+'/#org'},'brand':{'@type':'Brand','name':brand},'image':[base+p['imgurl']]+([base+original] if p['studio'] else []),'additionalProperty':[{'@type':'PropertyValue','name':k,'value':v} for k,v in details if k!=s['size'] or v!=s['sizing']]}
            if code:schema['sku']=code
            emit(path,title+' · '+catlabel,title+'. '+text+' '+s['priceInfo'],content,crumbs,[schema],p['imgurl'])
        for item in products: product_page(item)
        blog=(s['guides'],'/blog/')
        emit('/blog/',s['guideHead'],s['guideHead']+' · '+s['footer'],f'<div class="wrap"><h1>{s["guideHead"]}</h1>{articles()}{help_banner()}</div>',[blog])
        for slug,*_ in blogs:
            path='/blog/'+slug+'/'
            title,desc,copy=blog_i18n.DATA[lang][slug]
            copy=re.sub(r'href="/(?!/|ka/|ru/|en/|img/)',f'href="/{lang}/',copy)
            date='2026-12-16'
            body=f'''<article class="wrap reading"><h1>{esc(title)}</h1><time datetime="{date}">{date}</time>{copy}
            <div class="actions"><a class="btn navy" href="{url('/products/')}">{s['shop']}</a>{qbutton()}</div></article>'''
            emit(path,title,desc,body,[blog,(title,path)],[{'@type':'Article','headline':title,'description':desc,'inLanguage':lang,'datePublished':date,'dateModified':date,'mainEntityOfPage':base+url(path),'image':og_url(lang),'author':{'@id':base+'/#org'},'publisher':{'@id':base+'/#org'}}],kind='article')
        contact=f'''<div class="wrap"><h1>{s['contact']}</h1>
        <section class="contact-area"><div><h2>{s['phone']}</h2><p>{s['estimateBody']}</p>
        {phone_link()}{phone_link(cfg['phone2'])}
        <a href="mailto:{cfg['email']}">{ic('mail')}{cfg['email']}</a>
        <div class="actions">{qbutton()}<a class="btn outline" href="{wa}" rel="noopener" target="_blank">{ic('wa')}WhatsApp</a></div>
        <h2>{s['visit']}</h2><a href="{esc(directions)}" rel="noopener" target="_blank">{ic('pin')}{s['address']}</a>
        <span>{ic('clock')}{s['hours']}</span><p>{s['visitNote']}</p>
        <a class="textlink" target="_blank" rel="noopener" href="{esc(directions)}">{s['direction']}</a></div>
        <iframe title="{s['visit']}" src="{esc(cfg['map_embed_src'])}" loading="lazy" allowfullscreen referrerpolicy="no-referrer-when-downgrade"></iframe></section>
        <aside class="partner">{s['stone']} <a class="textlink" href="https://www.qutstone.com/">{s['stoneName']}</a></aside></div>'''
        emit('/contact/',s['contact'],s['address']+'. '+s['hours']+'. '+phone,contact,[(s['contact'],'/contact/')],[{'@type':'ContactPage','url':base+url('/contact/'),'inLanguage':lang}])
        if lang=='ka':
            emit('/404.html',s['missing'],s['missing'],f'<div class="wrap lost"><h1>{s["missing"]}</h1><a class="btn primary" href="/ka/products/">{s["shop"]}</a></div>')
    return paths
