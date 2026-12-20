# Build-time translation of Georgian page text into English and Russian.
# Rules are a port of the EN/RU translator that used to live in js/i18n.js.
# Data lives in xl_data.json (generated from the UI strings, FAQ and dictionary).
import json, re, html, os

_here = os.path.dirname(os.path.abspath(__file__))
_D = json.load(open(os.path.join(_here, 'xl_data.json'), encoding='utf-8'))

LANGS = ['ka', 'en', 'ru']
T = _D['T']            # UI strings: T[lang][key]
XL_BRAND = _D['XL_BRAND']
PREF = _D['XL_PREF']
PREF['en']['ფანჯრის ჩარჩო – კატალოგის კოდი'] = 'Window frame – catalogue code'
PREF['ru']['ფანჯრის ჩარჩო – კატალოგის კოდი'] = 'Оконная рама – код каталога'
PREF['en']['სართულის კარნიზი – კატალოგის კოდი'] = 'Floor cornice – catalogue code'
PREF['ru']['სართულის კარნიზი – კატალოგის კოდი'] = 'Карниз этажа – код каталога'
PREF['en']['ორნამენტული კარნიზი – კატალოგის კოდი'] = 'Ornamental cornice – catalogue code'
PREF['ru']['ორნამენტული კარნიზი – კატალოგის კოდი'] = 'Орнаментальный карниз – код каталога'
PREF['en']['ფანჯრის ქვედა ჩარჩო – კატალოგის კოდი'] = 'Window sill frame – catalogue code'
PREF['ru']['ფანჯრის ქვედა ჩარჩო – კატალოგის კოდი'] = 'Нижняя рама окна – код каталога'
PREF['en']['ორნამენტული გვირგვინი – კატალოგის კოდი'] = 'Ornamental crown – catalogue code'
PREF['ru']['ორნამენტული გვირგვინი – კატალოგის კოდი'] = 'Орнаментальный венчающий карниз – код каталога'
PREF['en']['პარაპეტი – კატალოგის კოდი'] = 'Parapet – catalogue code'
PREF['ru']['პარაპეტი – კატალოგის კოდი'] = 'Парапет – код каталога'
PREF['en']['სვეტი – კატალოგის კოდი'] = 'Column – catalogue code'
PREF['ru']['სვეტი – კატალოგის კოდი'] = 'Колонна – код каталога'
PREF['en']['კრონშტეინი – კატალოგის კოდი'] = 'Bracket – catalogue code'
PREF['ru']['კრონშტეინი – კატალოგის კოდი'] = 'Кронштейн – код каталога'
DICT = {'en': dict(_D['XL_DICT']['en']), 'ru': dict(_D['XL_DICT']['ru'])}
BRAND_KA = ' | თერმოპლასტი'
GE = re.compile('[Ⴀ-ჿ]')
PRE_RE = re.compile('^(' + '|'.join(sorted(PREF['en'].keys(), key=len, reverse=True)) + ') (\\d+)([\\s\\S]*)$')
POLY_RE = re.compile('^([\\s\\S]+?) პოლისტირონისგან \\(EPS\\): (\\d+) პროდუქტი, ზომები და შეკვეთა საქართველოში\\. ([\\s\\S]*)$')
TITLE_RE = re.compile('^([\\s\\S]+?) – EPS ფასადის დეკორი$')
MODEL_RE = re.compile('^მოდელი: (\\d+) · კატეგორია:$')
MODEL_LABEL_RE = re.compile('^მოდელი (\\d+)$')
SIZE_RE = re.compile(r'^ზომა \(([^)]*)\)$')


def _faq_pairs(faq_ka, lang):
    """Map the Georgian FAQ questions/answers (data.FAQ) to the translated ones."""
    out = {}
    for (q, a), (tq, ta) in zip(faq_ka, _D['FAQ'][lang]):
        out[q] = tq
        out[a] = ta
    return out


def install_faq(faq_ka):
    for lang in ('en', 'ru'):
        DICT[lang].update(_faq_pairs(faq_ka, lang))


def xl(t, lang):
    D = DICT[lang]
    if t in D:
        return D[t]
    if len(t) > 1 and t.endswith('.') and t[:-1] in D:
        return D[t[:-1]] + '.'
    if len(t) > len(BRAND_KA) and t.endswith(BRAND_KA):
        return xl(t[:-len(BRAND_KA)], lang) + ' | ' + XL_BRAND[lang]
    m = PRE_RE.match(t)
    if m:
        pre = PREF[lang][m.group(1)] + ' ' + m.group(2)
        rest = m.group(3)
        if not rest:
            return pre
        if rest.startswith(' – '):
            return pre + ' – ' + xl(rest[3:], lang)
        lead = re.match(r'^[:.]\s*', rest)
        if lead:
            return pre + lead.group(0) + xl(rest[len(lead.group(0)):], lang)
        return t
    m = POLY_RE.match(t)
    if m:
        if lang == 'ru':
            head = xl(m.group(1), lang) + ' из полистирола (EPS): ' + m.group(2) + ' товаров, размеры и заказ в Грузии. '
        else:
            head = xl(m.group(1), lang) + ' made of polystyrene (EPS): ' + m.group(2) + ' products, sizes and ordering in Georgia. '
        return head + xl(m.group(3), lang)
    m = TITLE_RE.match(t)
    if m:
        return xl(m.group(1), lang) + (' – декор фасадов из EPS' if lang == 'ru' else ' – EPS facade decor')
    m = MODEL_RE.match(t)
    if m:
        return ('Модель: ' if lang == 'ru' else 'Model: ') + m.group(1) + (' · Категория:' if lang == 'ru' else ' · Category:')
    if '. ' in t:
        return ' '.join(xl(s, lang) for s in re.split(r'(?<=\.) ', t))
    m = MODEL_LABEL_RE.match(t)
    if m:
        return ('Model ' if lang == 'en' else 'Модель ') + m.group(1)
    m = SIZE_RE.match(t)
    if m:
        return ('Size (' if lang == 'en' else 'Размер (') + xl(m.group(1), lang) + ')'
    return t


def xlat(s, lang):
    m = re.match(r'^(\s*)([\s\S]*?)(\s*)$', s)
    return m.group(1) + xl(m.group(2), lang) + m.group(3)


def ui(lang, key):
    return T.get(lang, {}).get(key) or T['ka'].get(key) or key


def txl_html(doc, lang):
    """Translate a full built page from Georgian to `lang` (text, attributes, JSON-LD)."""
    if lang == 'ka':
        return doc

    def text_node(m):
        t = html.unescape(m.group(1))
        if not GE.search(t):
            return m.group(0)
        return '>' + html.escape(xlat(t, lang), quote=False) + '<'

    def attr(m):
        v = html.unescape(m.group(2))
        if not GE.search(v):
            return m.group(0)
        translated = None
        for key, ka_value in T.get('ka', {}).items():
            if ka_value == v and key in T.get(lang, {}):
                translated = T[lang][key]
                break
        if translated is None:
            translated = xlat(v, lang)
        return m.group(1) + '="' + html.escape(translated, quote=True) + '"'

    def jsonstr(m):
        raw = m.group(1)
        if not GE.search(raw):
            return m.group(0)
        s = json.loads('"' + raw + '"')
        return '"' + json.dumps(xlat(s, lang), ensure_ascii=False)[1:-1] + '"'

    parts = re.split(r'(<script\b[\s\S]*?</script>|<style\b[\s\S]*?</style>)', doc)
    out = []
    for part in parts:
        if part.startswith('<script'):
            if 'application/ld+json' in part:
                part = re.sub(r'"((?:[^"\\]|\\.)*)"', jsonstr, part)
                part = re.sub(r'("inLanguage"\s*:\s*)"ka"', lambda m: m.group(1) + '"' + lang + '"', part)
            out.append(part)
        elif part.startswith('<style'):
            out.append(part)
        else:
            part = re.sub(r'(<[a-zA-Z][^>]*?\sdata-i18n(?:-street|-hours)?="[^"]*"[^>]*>|<[a-zA-Z][^>]*?\sdata-i18n-(?:street|hours)[^>]*>)([^<]*)', lambda m: _tag_fix(m, lang), part)
            part = re.sub(r'>([^<]+)<', text_node, part)
            part = re.sub(r'\b(alt|title|aria-label|content|data-ka)="([^"]*)"', attr, part)
            out.append(part)
    return ''.join(out)


def _tag_fix(m, lang):
    tag = m.group(1)
    if 'data-i18n-attr' in tag or 'data-i18n-html' in tag:
        return m.group(0)
    if 'data-i18n-street' in tag:
        return tag + html.escape(ui(lang, 'street.value') + ', ' + ui(lang, 'city.value'), quote=False)
    if 'data-i18n-hours' in tag:
        return tag + html.escape(ui(lang, 'hours.value'), quote=False)
    k = re.search(r'\sdata-i18n="([^"]+)"', tag)
    if k and k.group(1) in T.get(lang, {}):
        return tag + html.escape(T[lang][k.group(1)], quote=False)
    return m.group(0)
