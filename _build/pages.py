"""Build the Promised Land Property UK concept site (no dependencies).

    python3 _build/pages.py && python3 _build/fonts.py

Traditional Chinese (Hong Kong wording) at /, English at /en/.
Every string is written as L(english, 中文).
"""
import json
import os

BUILD = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BUILD)
V = "5"  # cache-bust: bump on every CSS/JS change

LANG = "zh"


def L(en, zh):
    return zh if LANG == "zh" else en


# ------------------------------------------------------------------ facts (sources in README)
NAME_ZH = "英國彼倫物業顧問"
NAME_EN = "Promised Land Property UK"
LEGAL = "Promised Land Property Consultancy Ltd"
CO_NO = "11963158"
FB = "https://www.facebook.com/plpcluk/"
MSG = "https://m.me/plpcluk"
WA = "https://wa.me/447491138281"
PHONE = "07491 138281"
TEL = "+447491138281"
ZOOPLA = "https://www.zoopla.co.uk/to-rent/details/69039028/"
CH = "https://find-and-update.company-information.service.gov.uk/company/11963158"
GOV_SDLT = "https://www.gov.uk/stamp-duty-land-tax/residential-property-rates"
GOV_NONRES = "https://www.gov.uk/guidance/apply-for-a-repayment-of-the-non-uk-resident-stamp-duty-land-tax-surcharge"
GOV_HIGHER = "https://www.gov.uk/guidance/stamp-duty-land-tax-buying-an-additional-residential-property"
HMRC_CALC = "https://www.tax.service.gov.uk/calculate-stamp-duty-land-tax/"
UXC = "https://ux-circles.com/professionals"
BASE = "https://uxcircles.github.io/promisedland/"
HOME = [-2.98028, 53.39480]  # 46 Jamaica Street, L1 0AF (OpenStreetMap)
ROUTES = json.load(open(os.path.join(BUILD, "routes.json")))

LANGS = [("zh", "", "繁中", "zh-Hant-HK"), ("en", "en/", "English", "en-GB")]
HTML_LANG = {"zh": "zh-Hant-HK", "en": "en-GB"}


def biz():
    return L(NAME_EN, NAME_ZH)


def address():
    return L("46B Jamaica Street, Baltic Creative, Liverpool L1 0AF",
             "Liverpool L1 0AF，Jamaica Street 46B，Baltic Creative")


# ------------------------------------------------------------------ the signature: HKG → LIV · MAN · LDN
def route(cls="route", here=None, label=True):
    """The route line from Hong Kong to the three cities in the firm's name."""
    stops = [("HKG", L("Hong Kong", "香港")), ("LIV", L("Liverpool", "利物浦")),
             ("MAN", L("Manchester", "曼徹斯特")), ("LDN", L("London", "倫敦"))]
    items = []
    for code, name in stops:
        cur = ' class="here"' if code == here else ""
        nm = f'<span class="stop-name">{name}</span>' if label else ""
        items.append(f'<li{cur}><span class="stop-dot"></span><span class="stop-code">{code}</span>{nm}</li>')
    aria = L("Route: Hong Kong to Liverpool, Manchester and London", "路線：香港至利物浦、曼徹斯特及倫敦")
    return f'<ol class="{cls}" aria-label="{aria}">' + "".join(items) + "</ol>"


LOGO_PATHS = ('<path class="r1" d="M41.9 4.6H57.5L26.3 48.4H10.6Z"/><path class="r2" d="M73.4 4.6H89.1L57.8 48.4H42.2Z"/>'
              '<path class="r3" d="M90.6 22.8 108.4 48.4H95L84.1 32.5Z"/>'
              '<path class="plp" d="M21.5 56V108M21.5 58.6H31a12.2 12.2 0 0 1 0 24.4H21.5M54.5 56V105.4H76M86 56V108M86 58.6H95.5a12.2 12.2 0 0 1 0 24.4H86"/>')


def logo(cls="logo", label=None):
    """Simplified PLP logo: the three roof strokes and the letters PLP."""
    aria = f'role="img" aria-label="{label}"' if label else 'aria-hidden="true"'
    return f'<svg class="{cls}" viewBox="0 0 120 112" {aria}>{LOGO_PATHS}</svg>'


def mark(cls="mark"):
    return f'''<svg class="mark {cls}" viewBox="0 0 64 24" aria-hidden="true"><path d="M6 12H58" /><circle cx="6" cy="12" r="4.5" class="m-hk"/><circle cx="25" cy="12" r="4.5"/><circle cx="41" cy="12" r="4.5"/><circle cx="58" cy="12" r="4.5"/></svg>'''


# ------------------------------------------------------------------ shared pieces
def head(prefix, slug, title, desc):
    page = "" if slug == "index.html" else slug
    alts = "".join(f'<link rel="alternate" hreflang="{h}" href="{BASE}{d}{page}">\n' for _, d, _, h in LANGS)
    zh_pre = ""
    if LANG == "zh":
        zh_pre = f'<link rel="preload" href="{prefix}assets/fonts/chiron-sung-hk-700.woff2" as="font" type="font/woff2" crossorigin>\n'
    return f'''<!doctype html>
<html lang="{HTML_LANG[LANG]}" class="l-{LANG}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{title}</title>
<meta name="description" content="{desc}">
{alts}<link rel="alternate" hreflang="x-default" href="{BASE}{page}">
<link rel="icon" href="{prefix}assets/img/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{prefix}assets/img/apple-touch-icon.png">
<meta name="theme-color" content="#1e2a22">
<link rel="preload" href="{prefix}assets/fonts/familjen-grotesk.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{prefix}assets/fonts/albert-sans.woff2" as="font" type="font/woff2" crossorigin>
{zh_pre}<link rel="stylesheet" href="{prefix}assets/site.css?v={V}">
<script defer src="{prefix}assets/site.js?v={V}"></script>
</head>
'''


def concept_bar():
    arrow = '<svg viewBox="0 0 24 24" width="12" height="12" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8"/></svg>'
    if LANG == "zh":
        return f'''<div class="concept-bar" role="note">
  <div class="concept-inner">
    <p class="concept-text"><span class="concept-tag">概念</span><span class="concept-long">概念設計展示，並非<a href="{FB}" target="_blank" rel="noopener">{NAME_ZH}官方網站</a>。</span></p>
    <a class="concept-credit" href="{UXC}" target="_blank" rel="noopener"><span class="concept-by">設計：</span><strong>UX CIRCLES</strong>{arrow}</a>
  </div>
</div>'''
    return f'''<div class="concept-bar" role="note">
  <div class="concept-inner">
    <p class="concept-text"><span class="concept-tag">Concept</span><span class="concept-long">Redesign concept. Not the <a href="{FB}" target="_blank" rel="noopener">official {NAME_EN} website</a>.</span></p>
    <a class="concept-credit" href="{UXC}" target="_blank" rel="noopener"><span class="concept-by">Designed by </span><strong>UX CIRCLES</strong>{arrow}</a>
  </div>
</div>'''


def concept_note():
    if LANG == "zh":
        return f'<p class="concept-note">非官方概念設計：<a href="{UXC}" target="_blank" rel="noopener">UX CIRCLES</a></p>'
    return f'<p class="concept-note">Unofficial redesign concept by <a href="{UXC}" target="_blank" rel="noopener">UX CIRCLES</a></p>'


def nav_items():
    return [
        ("index.html#cities", L("Three cities", "三個城市")),
        ("stamp-duty.html", L("Stamp duty", "印花稅")),
        ("index.html#help", L("How we help", "服務")),
        ("contact.html", L("Contact", "聯絡")),
    ]


def lang_links(prefix, slug, cls):
    target = "" if slug in ("index.html", "404.html") else slug
    out = []
    for code, d, label, h in LANGS:
        cur = ' aria-current="true"' if code == LANG else ""
        out.append(f'<a href="{prefix}{d}{target}" lang="{h}" hreflang="{h}"{cur}>{label}</a>')
    return f'<div class="{cls}">' + "".join(out) + "</div>"


def ico(name):
    p = {
        "msg": '<path d="M12 3C7 3 3 6.7 3 11.3c0 2.6 1.3 4.9 3.3 6.4V21l3-1.7c.9.3 1.8.4 2.7.4 5 0 9-3.7 9-8.3S17 3 12 3Z"/><path d="m7.5 13 3-3 2.5 2 3.5-3"/>',
        "tel": '<path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A17 17 0 0 1 3 5a2 2 0 0 1 2-2"/>',
        "wa": '<path d="M4 20l1.3-4A8 8 0 1 1 8.4 19Z"/><path d="M9 8.5c0 3.5 3 6.5 6.5 6.5l1-1.6-2-1-1 .8a5 5 0 0 1-2.2-2.2l.8-1-1-2Z"/>',
        "fb": '<path d="M14 8h3V4h-3a4 4 0 0 0-4 4v2H7v4h3v7h4v-7h3l1-4h-4V8Z"/>',
        "calc": '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 7h8M8 12h2M12 12h2M16 12v5M8 16h2M12 16h2"/>',
    }[name]
    return f'<svg viewBox="0 0 24 24" aria-hidden="true">{p}</svg>'


def header(prefix, pg, slug):
    links = "".join(
        f'<a href="{pg}{h}"{" aria-current=page" if h == slug else ""}>{t}</a>' for h, t in nav_items()
    )
    return f'''<body>
<a class="skip" href="#main">{L("Skip to content", "跳至內容")}</a>
{concept_bar()}
<header class="site-head">
  <div class="wrap head-in">
    <a class="brand" href="{pg}index.html">
      {logo("brand-logo")}
      <span class="brand-words"><span class="brand-zh" lang="zh-Hant-HK">彼倫物業顧問</span><small class="brand-en" lang="en">Promised Land Property UK</small></span>
    </a>
    <nav class="nav" aria-label="{L('Main', '主選單')}">{links}</nav>
    {lang_links(prefix, slug, "langs")}
    <a class="head-msg" href="{WA}" target="_blank" rel="noopener">{ico("wa")}WhatsApp</a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="menu">{L("Menu", "選單")}</button>
  </div>
  <div class="menu" id="menu" hidden>
    <nav class="wrap" aria-label="{L('Menu', '選單')}">
      {links}
      <a href="tel:{TEL}">{L("Call", "致電")} {PHONE}</a>
      <a href="{WA}" target="_blank" rel="noopener">WhatsApp</a>
      <a href="{MSG}" target="_blank" rel="noopener">Messenger</a>
      {lang_links(prefix, slug, "menu-langs")}
    </nav>
  </div>
</header>
<main id="main">
'''


def footer(prefix, pg, slug):
    return f'''</main>
<footer class="site-foot">
  <div class="wrap">
    {route("route route-foot", label=False)}
    <div class="foot-grid">
      <div>
        {logo("foot-logo")}
        <p class="foot-name"><span lang="zh-Hant-HK">{NAME_ZH}</span><br><span lang="en">{NAME_EN}</span></p>
        <p>{L("Liverpool · Manchester · London", "利物浦 · 曼徹斯特 · 倫敦")}</p>
        <p>{address()}</p>
        <p><a href="tel:{TEL}">{PHONE}</a><br><a href="{WA}" target="_blank" rel="noopener">WhatsApp</a> · <a href="{MSG}" target="_blank" rel="noopener">Messenger</a> · <a href="{FB}" target="_blank" rel="noopener">Facebook</a></p>
      </div>
      <div>
        <p>{L(f'{LEGAL}, registered in England and Wales, <a href="{CH}" target="_blank" rel="noopener">company number {CO_NO}</a>. Registered office: 46B Jamaica Street, Liverpool L1 0AF.',
              f'{LEGAL}，於英格蘭及威爾斯註冊，<a href="{CH}" target="_blank" rel="noopener">公司編號 {CO_NO}</a>。註冊辦事處：Liverpool L1 0AF，Jamaica Street 46B。')}</p>
      </div>
      <div class="foot-links">
        <a href="{pg}stamp-duty.html">{L("Stamp duty estimator", "印花稅計算")}</a>
        <a href="{pg}contact.html">{L("Contact", "聯絡")}</a>
        <a href="{pg}privacy.html">{L("Privacy notice", "私隱聲明")}</a>
        <a href="{pg}accessibility.html">{L("Accessibility", "無障礙聲明")}</a>
        {lang_links(prefix, slug, "foot-langs")}
      </div>
    </div>
    {concept_note()}
  </div>
</footer>
<nav class="mbar" aria-label="{L('Quick actions', '快速聯絡')}">
  <a href="{WA}" target="_blank" rel="noopener" class="mbar-main">{ico("wa")}WhatsApp</a>
  <a href="tel:{TEL}">{ico("tel")}{L("Call", "致電")}</a>
  <a href="{pg}stamp-duty.html#calc">{ico("calc")}{L("Stamp duty", "印花稅")}</a>
</nav>
</body>
</html>
'''


# ------------------------------------------------------------------ the tool (hero object)
def sdlt_tool(pg, full=False):
    yes, no = L("Yes", "有"), L("No", "沒有")
    yes2, no2 = L("Yes", "是"), L("No", "否")
    more = "" if full else f'<a class="tk-more" href="{pg}stamp-duty.html">{L("How it works", "計算方法")} →</a>'
    return f'''<form class="ticket" id="calc" novalidate aria-labelledby="tk-title">
  <div class="tk-top">
    <h2 id="tk-title" class="tk-title">{L("Stamp duty", "印花稅估算")}</h2>
  </div>
  <div class="tk-row tk-price">
    <label for="c-price">{L("Purchase price", "樓價")}</label>
    <div class="money"><span aria-hidden="true">£</span><input id="c-price" name="price" inputmode="numeric" autocomplete="off" value="250,000" aria-describedby="c-price-hint"></div>
    <p class="sr" id="c-price-hint">{L("In pounds", "以英鎊計")}</p>
  </div>
  <fieldset class="tk-row tk-q">
    <legend>{L("Still own another home, e.g. in Hong Kong?", "買入後，你在香港或其他地方仍有住宅嗎？")}</legend>
    <div class="seg"><label><input type="radio" name="other" value="1" checked><span>{yes}</span></label><label><input type="radio" name="other" value="0"><span>{no}</span></label></div>
  </fieldset>
  <fieldset class="tk-row tk-q">
    <legend>{L("183+ days in the UK this past year?", "過去一年在英國住滿 183 日？")}</legend>
    <div class="seg"><label><input type="radio" name="res" value="1"><span>{yes2}</span></label><label><input type="radio" name="res" value="0" checked><span>{no2}</span></label></div>
  </fieldset>
  <fieldset class="tk-row tk-q" id="ftb-row">
    <legend>{L("First home anywhere?", "首次置業（世界任何地方）？")}</legend>
    <div class="seg"><label><input type="radio" name="ftb" value="1"><span>{yes2}</span></label><label><input type="radio" name="ftb" value="0" checked><span>{no2}</span></label></div>
  </fieldset>
  <div class="tk-out" aria-live="polite">
    <p class="tk-label">{L("Estimated stamp duty", "估計印花稅")}</p>
    <p class="tk-total" id="c-total">£0</p>
    <p class="tk-extra" id="c-extra"></p>
    {'<table class="tk-bands" id="c-bands"><caption class="sr">' + L("Tax by band", "按稅階計算") + '</caption><thead><tr><th scope="col">' + L("Portion of price", "樓價部分") + '</th><th scope="col">' + L("Rate", "稅率") + '</th><th scope="col">' + L("Tax", "稅款") + '</th></tr></thead><tbody></tbody></table>' if full else ''}
  </div>
  <p class="tk-small"><small>{L("England rates from April 2025. Not tax advice.", "2025 年 4 月起英格蘭稅率，只屬估算，並非稅務意見。")}</small> {more}</p>
</form>'''


def map_block(prefix):
    names = {"Liverpool Central": ("Liverpool Central", "Liverpool Central 站", "Central"),
             "Liverpool Lime Street": ("Lime Street", "Lime Street 火車站", "Lime St")}
    data = {
        "home": HOME,
        "mark": prefix + "assets/img/pin.svg",
        "label": "Baltic Creative 46B",
        "routes": [{"name": L(names[n][0], names[n][1]), "short": names[n][2], "min": r["min"], "start": r["start"], "coords": r["coords"]}
                   for n, r in ROUTES.items()],
    }
    c, ls = ROUTES["Liverpool Central"]["min"], ROUTES["Liverpool Lime Street"]["min"]
    return f'''<div class="map" data-map>
  <img class="map-fallback" src="{prefix}assets/img/map-sketch.svg" alt="{L("Sketch map: Jamaica Street in the Baltic Triangle, south of Liverpool Central and Lime Street stations", "簡圖：Jamaica Street 位於 Baltic Triangle，在 Liverpool Central 及 Lime Street 火車站以南")}" width="800" height="560" loading="lazy">
</div>
<script type="application/json" id="map-data">{json.dumps(data, ensure_ascii=False)}</script>
<ul class="walks">
  <li><strong>{c} {L("min", "分鐘")}</strong> {L("walk from Liverpool Central (Merseyrail)", "由 Liverpool Central 站（Merseyrail）步行")}</li>
  <li><strong>{ls} {L("min", "分鐘")}</strong> {L("walk from Lime Street, where trains from Manchester and London arrive", "由 Lime Street 火車站步行，曼徹斯特及倫敦的列車在此到站")}</li>
</ul>'''


def img(prefix, name, w, h, alt, cls="", eager=False):
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    c = f' class="{cls}"' if cls else ""
    return f'<img{c} src="{prefix}assets/img/{name}.webp" width="{w}" height="{h}" alt="{alt}" {load} decoding="async">'


# ------------------------------------------------------------------ pages
def page_home(prefix, pg):
    return f'''
<section class="hero">
  {img(prefix, "albert-dock", 1600, 1067, L("Albert Dock, Liverpool, with the Royal Liver Building behind", "利物浦 Albert Dock，後方為皇家利物大廈"), "hero-photo", eager=True)}
  <div class="wrap hero-in">
    <div class="hero-words">
      <h1>{L("Still own a flat in Hong Kong? UK stamp duty goes up 5%", "香港仲有層樓？<br>英國印花稅要<span class=\"nw\">多付 5%</span>")}</h1>
      <p class="lede">{L("Liverpool property consultants for Hong Kong families.", "利物浦物業顧問，陪香港家庭在三個城市置業。")}</p>
      {route("route route-hero", here="LIV", label=False)}
    </div>
    {sdlt_tool(pg)}
  </div>
</section>

<section class="sec" id="cities">
  <div class="wrap">
    <h2 class="sec-title">{L("One team, three cities", "一個團隊，三個城市")}</h2>
    <div class="cities">
      <figure class="city">
        {img(prefix, "liver-bird", 900, 1125, L("The Liver Bird on top of the Royal Liver Building", "皇家利物大廈頂的利物鳥"))}
        <figcaption><span class="city-code">LIV</span><strong>{L("Liverpool", "利物浦")}</strong>{L("Our base, on Jamaica Street in the Baltic Triangle.", "我們的基地，位於 Baltic Triangle 的 Jamaica Street。")}</figcaption>
      </figure>
      <figure class="city">
        {img(prefix, "castlefield", 900, 1125, L("Red-brick warehouses in Castlefield, Manchester, with Beetham Tower behind", "曼徹斯特 Castlefield 的紅磚倉庫，後方為 Beetham Tower"))}
        <figcaption><span class="city-code">MAN</span><strong>{L("Manchester", "曼徹斯特")}</strong>{L("Under an hour from Liverpool Lime Street by train.", "由利物浦 Lime Street 乘火車不用一小時。")}</figcaption>
      </figure>
      <figure class="city city-ldn">
        <div class="ldn-tile" role="img" aria-label="{L('London', '倫敦')}"><span>LDN</span></div>
        <figcaption><span class="city-code">LDN</span><strong>{L("London", "倫敦")}</strong>{L("For families settling in the capital.", "為在首都落腳的家庭。")}</figcaption>
      </figure>
    </div>
  </div>
</section>

<figure class="band">
  {img(prefix, "manchester-street", 1600, 1200, L("A red-brick street in Manchester in autumn", "秋天的曼徹斯特紅磚街道"))}
  <figcaption class="band-quote"><p>{L("“And he hath brought us into this place, and hath given us this land, even a land that floweth with milk and honey.”", "「他……將我們領進這地方，把這流奶與蜜之地賜給我們。」")}</p><cite>{L("Deuteronomy 26:9, the verse behind the name Promised Land", "申命記 26:9，「彼倫」名字的由來")}</cite></figcaption>
</figure>

<section class="sec" id="help">
  <div class="wrap help">
    <div>
      <h2 class="sec-title">{L("From the search to collecting your keys", "由搵樓到收樓，一手包辦")}</h2>
      <p class="motto">{L("“Hong Kong people helping Hong Kong people”", "「香港人互助」的物業顧問")}</p>
      <ol class="svc">
        <li><span class="step-no">01</span>{L("Property search on your behalf", "代辦物業搜尋")}</li>
        <li><span class="step-no">02</span>{L("In-person viewings and a first check of the house", "現場實地睇樓＋初步屋宇檢查")}</li>
        <li><span class="step-no">03</span>{L("Legal process and a surveyor’s inspection arranged", "安排購買法律程序＋測量師檢測屋宇")}</li>
        <li><span class="step-no">04</span>{L("Renovation and repairs arranged", "安排裝修及維修工程")}</li>
        <li><span class="step-no">05</span>{L("Letting and property management", "代客放租及租務物業管理")}</li>
        <li><span class="step-no">06</span>{L("Collecting the keys for you after conveyancing", "Conveyance 完成後代客收樓")}</li>
      </ol>
    </div>
    <figure class="help-photo">
      {img(prefix, "keys", 1200, 800, L("A hand holding the keys to a new home", "手持新居鎖匙"))}
    </figure>
  </div>
</section>

<section class="sec sec-stone" id="to-let">
  <div class="wrap">
    <h2 class="sec-title">{L("To let now: studio flat, Liverpool L8", "現正放租：利物浦 L8 Studio")}</h2>
    <div class="let">
      <div class="let-photos">
        {img(prefix, "flat-living", 613, 610, L("Bright studio room with wooden floor and a large window onto trees", "光猛的主室，木地板，大窗外是綠樹"), "lp-main")}
        {img(prefix, "flat-divider", 617, 610, L("Wooden screen dividing the sleeping area", "木屏風分隔睡眠區"))}
        {img(prefix, "flat-kitchen", 405, 417, L("Separate kitchen with hob, oven and washing machine", "獨立廚房，設電爐、焗爐及洗衣機"))}
        {img(prefix, "flat-bath", 413, 417, L("Bathroom with bath and shower", "浴室設浴缸及花灑"))}
      </div>
      <div class="let-info">
        <p class="let-price"><span>£725</span>{L(" a month, parking included", "／月（連車位）")}</p>
        <ul class="let-list">
          <li>{L("Bills not included", "不包 Bills")}</li>
          <li>{L("Available from 20 January", "1 月 20 日起租")}</li>
          <li>{L("Separate kitchen; near a park", "獨立廚房，鄰近公園")}</li>
          <li>{L("Bus stop about 3 minutes’ walk", "巴士站步行約 3 分鐘")}</li>
        </ul>
        <p class="btns"><a class="btn btn-ink" href="{WA}" target="_blank" rel="noopener">{ico("wa")}{L("Ask on WhatsApp", "WhatsApp 查詢")}</a> <a class="btn btn-line" href="{ZOOPLA}" target="_blank" rel="noopener">{L("See it on Zoopla", "Zoopla 詳情")} ↗</a></p>
        <p class="small"><small>{L("Listed on Facebook on 7 December.", "12 月 7 日於 Facebook 刊登。")}</small></p>
      </div>
    </div>
  </div>
</section>

<section class="sec sec-ink" id="tax">
  <div class="wrap facts">
    <h2 class="sec-title">{L("Three stamp duty rules Hong Kong buyers miss", "香港買家常忽略的三條印花稅規則")}</h2>
    <ul class="fact-list">
      <li><span class="big">+5%</span><p>{L("A flat you still own in Hong Kong counts as another home.", "仍持有的香港住宅，同樣計作另一個物業。")}</p></li>
      <li><span class="big">+2%</span><p>{L("Less than 183 days in the UK in the past year: non-resident rates.", "過去一年在英國住少於 183 日，須付非居民附加稅。")}</p></li>
      <li><span class="big">£300k</span><p>{L("First-time buyer relief only if you have never owned a home anywhere.", "首次置業寬減只適用於從未在任何地方擁有住宅的人。")}</p></li>
    </ul>
    <p><a class="btn btn-amber" href="{pg}stamp-duty.html">{L("See the full breakdown", "查看完整計算")}</a></p>
  </div>
</section>

<section class="sec" id="visit">
  <div class="wrap visit">
    <div>
      <h2 class="sec-title">{L("Baltic Creative, Jamaica Street", "Jamaica Street 的 Baltic Creative")}</h2>
      <p class="addr">{address()}</p>
      <p>{L("Meetings by appointment. WhatsApp or message us and tell us which city you are looking in.", "會面須預約。歡迎 WhatsApp 或 Inbox，告訴我們你想在哪個城市置業。")}</p>
      <p class="btns"><a class="btn btn-ink" href="{WA}" target="_blank" rel="noopener">{ico("wa")}WhatsApp</a> <a class="btn btn-line" href="tel:{TEL}">{ico("tel")}{PHONE}</a></p>
      {img(prefix, "stanley-dock", 1200, 800, L("Swing bridge and the Tobacco Warehouse at Stanley Dock, Liverpool", "利物浦 Stanley Dock 的平旋橋及煙草倉庫"), "visit-photo")}
    </div>
    <div>{map_block(prefix)}</div>
  </div>
</section>
'''


def page_stamp(prefix, pg):
    return f'''
<section class="page-head page-head-tool">
  <div class="wrap tool-page">
    <div>
      <h1>{L("Stamp duty for Hong Kong buyers", "香港買家的英國印花稅")}</h1>
      <p class="lede">{L("Stamp Duty Land Tax applies in England, which covers Liverpool, Manchester and London. Answer three questions to see each band.", "英格蘭（包括利物浦、曼徹斯特及倫敦）買樓須繳付土地印花稅。回答三條問題，即可看到每個稅階的稅款。")}</p>
      {route("route", here="LIV")}
      {img(prefix, "port-of-liverpool", 1200, 800, L("The Port of Liverpool Building at Pier Head", "Pier Head 的利物浦港口大樓"), "tool-photo", eager=True)}
    </div>
    {sdlt_tool(pg, full=True)}
  </div>
</section>
<section class="sec">
  <div class="wrap prose">
    <h2>{L("The rates", "稅率")}</h2>
    <table class="rates">
      <thead><tr><th scope="col">{L("Portion of the price", "樓價部分")}</th><th scope="col">{L("Main home", "唯一住宅")}</th><th scope="col">{L("Another home", "另有物業")}</th><th scope="col">{L("Plus non-resident", "再加非居民")}</th></tr></thead>
      <tbody>
        <tr><td>£0 – £125,000</td><td>0%</td><td>5%</td><td>7%</td></tr>
        <tr><td>£125,001 – £250,000</td><td>2%</td><td>7%</td><td>9%</td></tr>
        <tr><td>£250,001 – £925,000</td><td>5%</td><td>10%</td><td>12%</td></tr>
        <tr><td>£925,001 – £1.5m</td><td>10%</td><td>15%</td><td>17%</td></tr>
        <tr><td>{L("Over £1.5m", "£1.5m 以上")}</td><td>12%</td><td>17%</td><td>19%</td></tr>
      </tbody>
    </table>
    <h2>{L("A home in Hong Kong counts", "香港的物業也計算在內")}</h2>
    <p>{L(f'The higher rates apply if, after buying, you own more than one home <a href="{GOV_HIGHER}" target="_blank" rel="noopener">anywhere in the world</a>. If the UK home replaces your main home in Hong Kong and you sell that within three years, you can usually claim the extra 5% back.',
          f'如買入後你擁有多於一個住宅物業，<a href="{GOV_HIGHER}" target="_blank" rel="noopener">無論物業位於世界哪裏</a>，都須按較高稅率繳稅。如英國的物業是取代你在香港的主要住所，而你在三年內出售香港物業，一般可申請退回多付的 5%。')}</p>
    <h2>{L("Non-resident surcharge", "非居民附加稅")}</h2>
    <p>{L(f'If you have spent fewer than 183 days in the UK in the 12 months before buying, <a href="{GOV_NONRES}" target="_blank" rel="noopener">2% is added to every band</a>. If you then spend 183 days in the UK within the following year, you may be able to claim it back.',
          f'如你在買樓前 12 個月內在英國逗留少於 183 日，<a href="{GOV_NONRES}" target="_blank" rel="noopener">每個稅階都會加 2%</a>。如你其後一年內在英國住滿 183 日，或可申請退回。')}</p>
    <h2>{L("First-time buyers", "首次置業")}</h2>
    <p>{L(f'No tax up to £300,000 and 5% from £300,001 to £500,000, only if the price is £500,000 or less and nobody buying has ever owned a home, in the UK or abroad. Rates from <a href="{GOV_SDLT}" target="_blank" rel="noopener">GOV.UK</a>; check your figure with <a href="{HMRC_CALC}" target="_blank" rel="noopener">HMRC’s calculator</a>.',
          f'樓價不超過 £500,000，而所有買家從未在英國或海外擁有住宅，£300,000 以下免稅，£300,001 至 £500,000 的部分徵 5%。稅率來自 <a href="{GOV_SDLT}" target="_blank" rel="noopener">GOV.UK</a>；請用 <a href="{HMRC_CALC}" target="_blank" rel="noopener">HMRC 計算機</a>核對。')}</p>
  </div>
</section>
'''


def page_contact(prefix, pg):
    return f'''
<section class="page-head">
  <div class="wrap">
    <h1>{L("Contact", "聯絡我們")}</h1>
    <p class="lede">{address()}</p>
    {route("route", here="LIV")}
  </div>
</section>
<section class="sec">
  <div class="wrap contact">
    <div class="contact-ways">
      <a class="way" href="tel:{TEL}"><span>{L("Phone", "電話")}</span><strong>{PHONE}</strong></a>
      <a class="way" href="{WA}" target="_blank" rel="noopener"><span>WhatsApp</span><strong>+44 7491 138281</strong></a>
      <a class="way" href="{MSG}" target="_blank" rel="noopener"><span>Messenger</span><strong>m.me/plpcluk</strong></a>
      <a class="way" href="{FB}" target="_blank" rel="noopener"><span>Facebook</span><strong>facebook.com/plpcluk</strong></a>
      <p>{L("Meetings at Jamaica Street by appointment. Video calls for buyers still in Hong Kong.", "Jamaica Street 會面須預約；人在香港的買家可安排視像通話。")}</p>
    </div>
    <div id="ask">
      <h2>{L("Tell us what you are looking for", "告訴我們你的需要")}</h2>
      <form class="ask" id="ask-form" novalidate>
        <div class="f-row">
          <label for="f-name">{L("Your name", "姓名")}</label>
          <input id="f-name" name="name" autocomplete="name" required>
        </div>
        <div class="f-row">
          <label for="f-city">{L("City", "城市")}</label>
          <select id="f-city" name="city"><option>{L("Liverpool", "利物浦")}</option><option>{L("Manchester", "曼徹斯特")}</option><option>{L("London", "倫敦")}</option><option>{L("Not sure yet", "未決定")}</option></select>
        </div>
        <div class="f-row">
          <label for="f-budget">{L("Budget (£)", "預算（英鎊）")}</label>
          <input id="f-budget" name="budget" inputmode="numeric">
        </div>
        <div class="f-row">
          <label for="f-when">{L("Where are you now?", "你現在身在何處？")}</label>
          <select id="f-when" name="where"><option>{L("Hong Kong", "香港")}</option><option>{L("Already in the UK", "已在英國")}</option><option>{L("Elsewhere", "其他地方")}</option></select>
        </div>
        <div class="f-row f-wide">
          <label for="f-msg">{L("Anything else (optional)", "其他補充（可選填）")}</label>
          <textarea id="f-msg" name="msg" rows="4"></textarea>
        </div>
        <p class="f-err" id="f-err" role="alert" hidden>{L("Please add your name.", "請填寫姓名。")}</p>
        <button class="btn btn-ink" type="submit">{L("Send on WhatsApp", "以 WhatsApp 發送")}</button>
        <p class="f-note"><small>{L("This opens WhatsApp with your answers filled in. Nothing is stored on this website.", "按下後會開啟 WhatsApp 並填好內容。本網站不會儲存任何資料。")}</small></p>
      </form>
    </div>
  </div>
</section>
<section class="sec sec-stone">
  <div class="wrap visit">
    <div>
      <h2>{L("Finding Jamaica Street", "如何前往 Jamaica Street")}</h2>
      <p>{L("Baltic Creative is on Jamaica Street in the Baltic Triangle, between the city centre and the docks. Ask for unit 46B.", "Baltic Creative 位於 Baltic Triangle 的 Jamaica Street，在市中心與碼頭之間。請找 46B 單位。")}</p>
    </div>
    <div>{map_block(prefix)}</div>
  </div>
</section>
'''


def page_privacy(prefix, pg):
    return f'''
<section class="page-head"><div class="wrap"><h1>{L("Privacy notice", "私隱聲明")}</h1>
<p class="lede">{L("Draft for Promised Land Property Consultancy Ltd to review.", "供 Promised Land Property Consultancy Ltd 審閱的草稿。")}</p></div></section>
<section class="sec"><div class="wrap prose">
<h2>{L("Who we are", "我們是誰")}</h2>
<p>{L(f"{LEGAL} (company {CO_NO}), 46B Jamaica Street, Liverpool L1 0AF, is the controller of personal information you give us.",
      f"{LEGAL}（公司編號 {CO_NO}），地址 Liverpool L1 0AF，Jamaica Street 46B，是你所提供個人資料的控制者。")}</p>
<h2>{L("What this website collects", "本網站收集甚麼資料")}</h2>
<p>{L("Nothing. The calculator runs in your browser and the enquiry form only opens WhatsApp with your answers filled in. The site sets no cookies and uses no analytics. The map loads tiles from OpenFreeMap when you scroll to it.",
      "沒有。計算機只在你的瀏覽器內運作，查詢表格只會開啟 WhatsApp 並填好你的資料。本網站不使用 Cookie 或分析工具。地圖在你捲動到該處時才會從 OpenFreeMap 載入。")}</p>
<h2>{L("When you contact us", "聯絡我們之後")}</h2>
<p>{L("Messages sent through WhatsApp or Facebook Messenger are also handled by Meta under its own privacy policy. We use what you send to answer you and, if you instruct us, to search for, buy or let property for you, and to carry out anti-money-laundering checks required by law.",
      "經 WhatsApp 或 Facebook Messenger 傳送的訊息亦會由 Meta 按其私隱政策處理。我們只會用你提供的資料回覆你；如你委託我們，亦會用於物色、購買或出租物業，以及進行法例要求的反洗錢核查。")}</p>
<h2>{L("Your rights", "你的權利")}</h2>
<p>{L("You can ask for a copy of your information, ask us to correct it, and in some cases ask us to delete it. You can also complain to the Information Commissioner's Office at ico.org.uk.",
      "你可以要求取得資料副本、要求更正，並在某些情況下要求刪除。你亦可向資訊專員辦公室（ico.org.uk）投訴。")}</p>
</div></section>
'''


def page_access(prefix, pg):
    return f'''
<section class="page-head"><div class="wrap"><h1>{L("Accessibility", "無障礙聲明")}</h1></div></section>
<section class="sec"><div class="wrap prose">
<p>{L("This concept is built to WCAG 2.2 AA: it works with a keyboard and screen readers, text can be enlarged to 200%, colours meet contrast guidelines, and motion is reduced if your device asks for it.",
      "此概念網站按 WCAG 2.2 AA 標準製作：可用鍵盤及屏幕閱讀器操作，文字可放大至 200%，顏色符合對比度要求，並會按你裝置的設定減少動畫。")}</p>
<p>{L(f'If something does not work for you, call <a href="tel:{TEL}">{PHONE}</a> or <a href="{WA}" target="_blank" rel="noopener">message us on WhatsApp</a>.',
      f'如有任何不便，請致電 <a href="tel:{TEL}">{PHONE}</a> 或<a href="{WA}" target="_blank" rel="noopener">透過 WhatsApp 聯絡我們</a>。')}</p>
</div></section>
'''


def page_404(prefix, pg):
    return f'''
<section class="lost">
  <div class="wrap">
    <p class="lost-code" aria-hidden="true">404</p>
    <h1>{L("Wrong stop", "這一站不存在")}</h1>
    <p class="lede">{L("This page is not on the route. Pick a city instead:", "此頁不在路線上，請選擇一個城市：")}</p>
    {route("route route-lost", here=None)}
    <p><a class="btn btn-ink" href="{pg}index.html">{L("Back to the home page", "返回首頁")}</a></p>
  </div>
</section>
'''


PAGES = [
    ("index.html", page_home,
     lambda: L(f"{NAME_EN} · Liverpool property consultants for Hong Kong buyers", f"{NAME_ZH} · 利物浦物業顧問"),
     lambda: L("Liverpool property consultants for Hong Kong families buying in Liverpool, Manchester and London. Stamp duty estimator included.",
               "以利物浦為基地的物業顧問，服務在利物浦、曼徹斯特及倫敦置業的香港家庭。附英國印花稅估算。")),
    ("stamp-duty.html", page_stamp, lambda: L(f"Stamp duty for Hong Kong buyers · {NAME_EN}", f"香港買家的英國印花稅 · {NAME_ZH}"),
     lambda: L("Estimate UK stamp duty with the higher rates for a home still owned in Hong Kong and the non-resident surcharge.",
               "估算英國印花稅，包括仍持有香港物業的較高稅率及非居民附加稅。")),
    ("contact.html", page_contact, lambda: L(f"Contact · {NAME_EN}", f"聯絡我們 · {NAME_ZH}"),
     lambda: L("46B Jamaica Street, Baltic Creative, Liverpool L1 0AF. Call or WhatsApp 07491 138281.", "利物浦 Jamaica Street 46B，Baltic Creative。電話及 WhatsApp：07491 138281。")),
    ("privacy.html", page_privacy, lambda: L(f"Privacy notice · {NAME_EN}", f"私隱聲明 · {NAME_ZH}"), lambda: L("Privacy notice.", "私隱聲明。")),
    ("accessibility.html", page_access, lambda: L(f"Accessibility · {NAME_EN}", f"無障礙聲明 · {NAME_ZH}"), lambda: L("Accessibility statement.", "無障礙聲明。")),
]


def build():
    global LANG
    for code, d, _, _ in LANGS:
        LANG = code
        prefix = "../" if d else ""
        for slug, fn, title, desc in PAGES:
            out = head(prefix, slug, title(), desc()) + header(prefix, "", slug) + fn(prefix, "") + footer(prefix, "", slug)
            os.makedirs(os.path.join(ROOT, d), exist_ok=True)
            open(os.path.join(ROOT, d, slug), "w", encoding="utf-8").write(out)
    # 404: GitHub Pages serves it from any path, so use absolute links
    LANG = "zh"
    abs_ = "/promisedland/"
    out = head(abs_, "404.html", f"找不到此頁 · {NAME_ZH}", "找不到此頁。") + header(abs_, abs_, "404.html") + page_404(abs_, abs_) + footer(abs_, abs_, "404.html")
    open(os.path.join(ROOT, "404.html"), "w", encoding="utf-8").write(out)
    print("built")


if __name__ == "__main__":
    build()
