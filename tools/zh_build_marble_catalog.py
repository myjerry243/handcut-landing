# -*- coding: utf-8 -*-
"""Build /zh/marble-mosaic-catalog/index.html from the English catalogue page.

Structure / CSS / 262 cards / inline filter script stay identical; every visible
string (head meta, nav, hero, prose, footer, alt text, JSON-LD) is translated.
Model numbers are never touched.
"""
import io, json, os, re

SITE = r"G:/handcut-landing"
EN = os.path.join(SITE, "marble-mosaic-catalog", "index.html")
OUT_DIR = os.path.join(SITE, "zh", "marble-mosaic-catalog")
OUT = os.path.join(OUT_DIR, "index.html")
DOMAIN = "https://www.artmosaicfactory.com"
SLUG = "marble-mosaic-catalog"

# zh pages that already exist -> internal links get the /zh/ prefix
ZH_EXISTS = {d for d in os.listdir(os.path.join(SITE, "zh"))
             if os.path.isdir(os.path.join(SITE, "zh", d)) and
             os.path.exists(os.path.join(SITE, "zh", d, "index.html"))}
ZH_EXISTS.discard(SLUG)

TITLE = "大理石马赛克目录 — 262 款按型号选购 | Art Mosaic Factory"
DESC = ("Art Mosaic Factory 大理石马赛克完整目录：水刀拼花圆形拼花、异形规格、不锈钢马赛克与常规大理石马赛克图案。"
        "每一款都带工厂型号，把编号发给我们即可报价。")

# ---- (old, new) applied in order; every old string must be found ------------
REPL = [
    ('<html lang="en">', '<html lang="zh-CN">'),
    ('<title>Marble Mosaic Catalogue — 262 Designs by Model Number | Art Mosaic Factory</title>',
     '<title>' + TITLE + '</title>'),
    ('<meta name="description" content="The full Art Mosaic Factory marble mosaic catalogue: waterjet medallions, shaped formats, stainless-steel and conventional marble mosaic designs. Every design carries a model number, so you can send us a code and get a price.">',
     '<meta name="description" content="' + DESC + '">'),
    ('<link rel="canonical" href="' + DOMAIN + '/marble-mosaic-catalog/">',
     '<link rel="canonical" href="' + DOMAIN + '/zh/' + SLUG + '/">\n'
     '<link rel="alternate" hreflang="en" href="' + DOMAIN + '/' + SLUG + '/">\n'
     '<link rel="alternate" hreflang="zh-CN" href="' + DOMAIN + '/zh/' + SLUG + '/">\n'
     '<link rel="alternate" hreflang="x-default" href="' + DOMAIN + '/' + SLUG + '/">'),
    ('<meta property="og:title" content="Marble Mosaic Catalogue — 262 Designs by Model Number | Art Mosaic Factory">',
     '<meta property="og:title" content="' + TITLE + '">'),
    ('<meta property="og:description" content="The full Art Mosaic Factory marble mosaic catalogue: waterjet medallions, shaped formats, stainless-steel and conventional marble mosaic designs. Every design carries a model number, so you can send us a code and get a price.">',
     '<meta property="og:description" content="' + DESC + '">'),
    ('<meta property="og:url" content="' + DOMAIN + '/marble-mosaic-catalog/">',
     '<meta property="og:url" content="' + DOMAIN + '/zh/' + SLUG + '/">'),
    ('<meta property="og:locale" content="en_US">',
     '<meta property="og:locale" content="zh_CN">\n<meta property="og:locale:alternate" content="en_US">'),
    ('<meta name="twitter:title" content="Marble Mosaic Catalogue — 262 Designs by Model Number | Art Mosaic Factory">',
     '<meta name="twitter:title" content="' + TITLE + '">'),
    ('<meta name="twitter:description" content="The full Art Mosaic Factory marble mosaic catalogue: waterjet medallions, shaped formats, stainless-steel and conventional marble mosaic designs. Every design carries a model number, so you can send us a code and get a price.">',
     '<meta name="twitter:description" content="' + DESC + '">'),
]

# ---- header ----------------------------------------------------------------
NAV_MAP = [
    ("/gallery/", "图库", "Gallery"),
    ("/mosaic-murals/", "艺术壁画", "Art Murals"),
    ("/mosaic-tile/", "马赛克单砖", "Mosaic Tile"),
    ("/marble-mosaic-catalog/", "大理石马赛克", "Marble Mosaic"),
    ("/ceramic-mosaic-catalog/", "陶瓷马赛克", "Ceramic Mosaic"),
    ("/glass-mosaic-catalog/", "玻璃马赛克", "Glass Mosaic"),
    ("/pool-design/", "泳池设计", "Pool Design"),
    ("/how-handcut-mosaic-murals-are-made/", "制作过程", "Making of"),
    ("/mosaic-mural-cost/", "价格", "Cost"),
    ("/contact/", "定制壁画", "Commission a Mural"),
]


def zh_href(href):
    m = re.match(r"^/([a-z0-9\-]+)/$", href)
    if m and m.group(1) in ZH_EXISTS:
        return "/zh/" + m.group(1) + "/"
    return href


def build_nav(html):
    i = html.find('<header class="nav">')
    j = html.find('</header>', i) + len('</header>')
    old = html[i:j]
    rows = []
    for href, cn, en in NAV_MAP:
        if en == "Commission a Mural":
            rows.append('        <li><a class="nav-cta" href="%s">%s</a></li>' % (zh_href(href), cn))
        else:
            rows.append('        <li><a href="%s">%s</a></li>' % (zh_href(href), cn))
    rows.append('        <li><a class="nav-lang" href="/%s/" hreflang="en" lang="en">EN</a></li>' % SLUG)
    new = '''<header class="nav">
  <div class="container nav-inner">
    <a class="brand" href="/zh/">
      <span class="brand-mark"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></span>
      <span class="brand-name">Art Mosaic Factory<em>佛山宜瓷砖 · 手工镶嵌</em></span>
    </a>
    <button class="nav-toggle" aria-label="菜单">&#9776;</button>
    <nav>
      <ul class="nav-links" id="navLinks">
''' + "\n".join(rows) + '''
      </ul>
    </nav>
  </div>
</header>'''
    return html.replace(old, new, 1)


# ---- hero ------------------------------------------------------------------
HERO = '''<section class="page-hero">
  <div class="container cat-hero cat-cover">
    <div class="hero-copy">
      <nav class="crumbs" aria-label="面包屑导航"><a href="/zh/">首页</a><span>/</span><a href="%(mm)s">大理石马赛克</a><span>/</span><b>目录</b></nav>
      <h1>大理石马赛克目录</h1>
      <p class="lede">我们生产的每一款大理石马赛克图案，都标注了工厂型号。共 262 款——水刀拼花圆形拼花、异形规格、不锈钢与常规大理石马赛克，任选一款，把编号和需要的数量发给我们，即可获得固定报价。</p>
      <div class="hero-ctas"><a class="btn btn-gold" href="%(contact)s">按型号索取报价</a><a class="btn btn-ghost" href="%(mm)s">大理石马赛克选购指南</a></div>
    </div>
    <figure class="cat-cover-shot">
      <img src="/images/marble-mosaic/marble-cover.webp" srcset="/images/marble-mosaic/marble-cover-600.webp 600w, /images/marble-mosaic/marble-cover.webp 1000w" sizes="(max-width:880px) 92vw, 460px" width="1000" height="1361" alt="黑白与蜂蜜金色的几何大理石马赛克地面，实装于深色酒吧与厨房空间 — Art Mosaic Factory" fetchpriority="high" decoding="async">
      <figcaption>黑白几何大理石马赛克地面，点缀少量金色，实装于深色酒吧与厨房空间。下方 262 款目录图案均可按任意尺寸裁切，并可按您的石材配色调整。</figcaption>
    </figure>
  </div>
</section>'''

# ---- CTA + prose -----------------------------------------------------------
CTA_PROSE = '''  <div class="cat-cta">
    <h2>找到心仪的图案？把型号发给我们。</h2>
    <p>报价为固定价格，通常 24 小时内回复。我们可以按 Pantone、RAL 色号或石材样板配色，按实际墙面尺寸出效果图，也可按您的图纸加工。每款图案的尺寸与石材搭配均可调整。</p>
    <a class="btn btn-gold" href="%(contact)s">索取报价</a>
  </div>
  <div class="prose">
    <h2>如何在本目录下单</h2>
    <p>每张图片下方都印有工厂型号。询价时告知该型号，并说明您需要的成品尺寸（毫米或英寸）与数量——这些信息足够我们给出固定价格、交期和打样图。</p>
    <p>图案可按网贴片、预拼大板，或按尺寸切好的圆形拼花与边框出货。石材可做哑光磨面（推荐用于地面与湿区）或抛光面（墙面与装饰部位），配色也可按项目使用的石材调整。</p>
    <p>需要技术资料？请先看 <a href="%(mm)s">大理石马赛克选购指南</a>，或了解 <a href="%(pool)s">泳池马赛克砖</a> 与 <a href="%(med)s">马赛克圆形拼花</a>。</p>
  </div>'''

FOOT_GROUPS = [
    ("定制项目", [
        ("/handcut-mosaic-murals/", "手工镶嵌艺术壁画"),
        ("/custom-mosaic-wall-art/", "定制马赛克艺术墙"),
        ("/mosaic-from-photo/", "照片定制马赛克"),
        ("/mosaic-feature-wall/", "马赛克主题背景墙"),
        ("/mosaic-backsplash/", "马赛克厨房防溅墙"),
        ("/mosaic-bathroom-wall/", "浴室马赛克"),
        ("/hotel-mosaic-art/", "酒店与餐饮空间"),
        ("/pool-design/", "泳池设计"),
        ("/pool-mosaic-tiles/", "泳池马赛克"),
        ("/mosaic-mural-manufacturer/", "工厂与批发"),
    ]),
    ("了解更多", [
        ("/how-handcut-mosaic-murals-are-made/", "制作过程"),
        ("/mosaic-mural-cost/", "壁画价格"),
        ("/mosaic-installation-guide/", "安装指南"),
        ("/faq/", "常见问题"),
        ("/gallery/", "完整图库"),
        ("/about/", "关于工厂"),
        ("/contact/", "联系我们"),
    ]),
]

MATERIAL_LINKS = [
    ("/glass-mosaic/", "玻璃马赛克"), ("/marble-mosaic/", "大理石马赛克"),
    ("/stone-mosaic/", "天然石马赛克"), ("/ceramic-mosaic/", "陶瓷与瓷质"),
    ("/smalti-mosaic/", "斯马尔蒂玻璃马赛克"), ("/recycled-glass-mosaic/", "再生玻璃马赛克"),
    ("/shell-mosaic/", "贝壳马赛克"), ("/metal-mosaic/", "金属马赛克"),
]
SHAPE_LINKS = [
    ("/mosaic-medallion/", "圆形拼花"), ("/mosaic-panel/", "拼板"),
    ("/hexagon-mosaic/", "六角形"), ("/kitkat-mosaic/", "条形马赛克"),
    ("/penny-round-mosaic/", "圆珠马赛克"), ("/3d-mosaic-tile/", "立体马赛克"),
    ("/mosaic-floor/", "地面马赛克"), ("/spa-mosaic/", "水疗空间"),
    ("/villa-mosaic-wall/", "别墅墙面"), ("/mosaic-art/", "马赛克艺术"),
]
POOL_LINKS = [
    ("/pool-tiles/", "泳池砖"), ("/pool-mosaic-tiles/", "泳池马赛克"),
    ("/pool-patterns/", "泳池图案"), ("/pool-design/", "泳池设计"),
    ("/pool-ideas/", "泳池创意"), ("/pool-renovation/", "泳池翻新"),
    ("/pool-mosaic-tiles/", "泳池马赛克拼花"),
]


def link_row(label, links):
    items = "".join('<a href="%s">%s</a>' % (zh_href(h), t) for h, t in links)
    return ('    <div style="display:flex;flex-wrap:wrap;gap:10px 20px;font-size:12.5px;align-items:baseline">'
            '<span style="color:rgba(255,255,255,.45);text-transform:uppercase;letter-spacing:1.2px;font-size:11px">%s</span>'
            '%s</div>' % (label, items))


def build_footer():
    groups = []
    for head, items in FOOT_GROUPS:
        lis = "\n".join('          <li><a href="%s">%s</a></li>' % (zh_href(h), t) for h, t in items)
        groups.append('''      <div>
        <h4>%s</h4>
        <ul>
%s
        </ul>
      </div>''' % (head, lis))
    contact = '''      <div>
        <h4>联系方式</h4>
        <ul>
          <li>Foshan E-Tile Building Material Co., Ltd.</li>
          <li>中国 广东省 佛山市</li>
          <li><a href="mailto:tinafs618@gmail.com">tinafs618@gmail.com</a></li>
          <li><a href="https://wa.me/8613827780690" target="_blank" rel="noopener">WhatsApp: +86 138 2778 0690</a></li>
          <li><a href="%s">索取报价 →</a></li>
        </ul>
      </div>''' % zh_href("/contact/")
    return '''<footer class="footer">
  <div class="container">
    <div class="footer-grid footer-grid-4">
      <div>
        <a class="brand" href="/zh/">
          <span class="brand-mark"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></span>
          <span class="brand-name">Art Mosaic Factory<em>佛山宜瓷砖 · 马赛克</em></span>
        </a>
        <p style="margin-top:14px">14 年以上马赛克研发与生产经验。手工镶嵌艺术壁画、定制马赛克艺术墙、主题背景墙、泳池马赛克及工程壁画，服务全球项目。</p>
      </div>
%s
%s
    </div>
    <div style="border-top:1px solid rgba(255,255,255,.1);padding:26px 0 4px;margin-bottom:26px">
%s
%s
%s
    </div>
    <div style="display:flex;flex-wrap:wrap;gap:8px 18px;font-size:12.5px;padding-bottom:26px;color:rgba(255,255,255,.6)">
      <span>&copy; 2026 Foshan E-Tile Building Material Co., Ltd. &middot; Art Mosaic Factory &middot; 手工镶嵌艺术壁画 &middot;</span>
      <a href="/sitemap.xml">网站地图</a>
    </div>
  </div>
</footer>''' % (groups[0], groups[1] + "\n" + contact,
                 link_row("按材质", MATERIAL_LINKS), link_row("按形状", SHAPE_LINKS),
                 link_row("泳池与水景", POOL_LINKS))


# ---- JSON-LD ---------------------------------------------------------------
def fix_jsonld(html):
    def repl(m):
        d = json.loads(m.group(1))
        d["name"] = TITLE
        d["description"] = DESC
        d["url"] = DOMAIN + "/zh/" + SLUG + "/"
        if isinstance(d.get("isPartOf"), dict):
            d["isPartOf"]["url"] = DOMAIN + "/zh/"
        me = d.get("mainEntity") or {}
        for it in me.get("itemListElement", []):
            code = it.get("name", "").replace("Marble mosaic design ", "")
            it["name"] = "大理石马赛克图案 " + code
            it["url"] = DOMAIN + "/zh/" + SLUG + "/#" + code
        return '<script type="application/ld+json">\n' + json.dumps(d, ensure_ascii=False, indent=2) + '\n</script>'
    return re.sub(r'<script type="application/ld\+json">(.*?)</script>', repl, html, flags=re.S)


def main():
    html = io.open(EN, encoding="utf-8").read().replace("\r\n", "\n")

    # the EN page may already carry an alternate-hreflang block (added by zh_link_fix.py);
    # drop it so this page writes its own (avoid duplicates on rebuild)
    html = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">\n', '', html)

    for old, new in REPL:
        assert old in html, "missing: " + old[:80]
        html = html.replace(old, new)

    html = build_nav(html)

    # hero
    i = html.find('<section class="page-hero">')
    j = html.find('</section>', i) + len('</section>')
    html = html[:i] + HERO % {"mm": zh_href("/marble-mosaic/"), "contact": zh_href("/contact/")} + html[j:]

    # filter bar + count + JS messages
    html = html.replace('<button class="chip on" data-ser="all">All <b>262</b></button>',
                        '<button class="chip on" data-ser="all">全部 <b>262</b></button>')
    html = html.replace('placeholder="Search a model number, e.g. H-S-121" aria-label="Search model number"',
                        'placeholder="输入型号搜索，例如 H-S-121" aria-label="按型号搜索"')
    html = html.replace('<p class="cat-count" id="catCount">Showing all 262 designs</p>',
                        '<p class="cat-count" id="catCount">显示全部 262 款</p>')
    html = html.replace("('Showing '+show+' of '+cards.length+' designs')",
                        "('显示 '+show+' / '+cards.length+' 款')")
    html = html.replace("('Showing all '+cards.length+' designs')",
                        "('显示全部 '+cards.length+' 款')")
    html = html.replace('var grid=document.getElementById(\'catGrid\')',
                        "var grid=document.getElementById('catGrid')")

    # card alt text
    html, n_alt = re.subn(
        r'alt="Marble mosaic design ([A-Z0-9\-]+) — Art Mosaic Factory"',
        r'alt="大理石马赛克图案 \1 — Art Mosaic Factory"', html)
    assert n_alt == 262, n_alt

    # CTA + prose
    i = html.find('  <div class="cat-cta">')
    j = html.find('</div>\n</div></section>', i)
    assert i > 0 and j > i
    html = html[:i] + CTA_PROSE % {"contact": zh_href("/contact/"),
                                   "mm": zh_href("/marble-mosaic/"),
                                   "pool": zh_href("/pool-tiles/"),
                                   "med": zh_href("/mosaic-medallion/")} + "\n" + html[j + len('</div>'):]

    # footer
    i = html.find('<footer class="footer">')
    j = html.find('</footer>', i) + len('</footer>')
    html = html[:i] + build_footer() + html[j:]

    html = fix_jsonld(html)

    os.makedirs(OUT_DIR, exist_ok=True)
    io.open(OUT, "w", encoding="utf-8", newline="\n").write(html)

    # sanity
    zh_chars = len(re.findall(r"[\u4e00-\u9fff]", html))
    print("wrote", OUT, len(html), "bytes, cjk chars", zh_chars)
    print("cards:", html.count('class="cat-card"'), "jsonld:", html.count('application/ld+json'))
    left = [s for s in ("Showing", "Request a Quote", "Marble Mosaic Catalogue</h1>", "How to order",
                        "Commissions", "Learn") if s in html]
    print("EN leftovers:", left)


if __name__ == "__main__":
    main()
