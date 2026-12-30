# -*- coding: utf-8 -*-
"""Shared Chinese chrome (nav + footer) for the /zh/ subtree."""
import os, re

SITE = r"G:/handcut-landing"
ZH_DIR = os.path.join(SITE, "zh")

NAV_MAP = [
    ("/gallery/", "图库"),
    ("/mosaic-murals/", "艺术壁画"),
    ("/mosaic-tile/", "马赛克单砖"),
    ("/marble-mosaic-catalog/", "大理石马赛克"),
    ("/ceramic-mosaic-catalog/", "陶瓷马赛克"),
    ("/glass-mosaic-catalog/", "玻璃马赛克"),
    ("/pool-design/", "泳池设计"),
    ("/how-handcut-mosaic-murals-are-made/", "制作过程"),
    ("/mosaic-mural-cost/", "价格"),
    ("/contact/", "定制壁画"),
]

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


def zh_slugs():
    """All slugs that already have a Chinese page (top level and one level deep)."""
    out = set()
    for root, dirs, files in os.walk(ZH_DIR):
        if "index.html" in files:
            rel = os.path.relpath(root, ZH_DIR).replace("\\", "/")
            if rel != ".":
                out.add(rel)
    return out


def zh_href(href):
    m = re.match(r"^/((?:[a-z0-9\-]+/)+)$", href)
    if m and m.group(1).rstrip("/") in zh_slugs():
        return "/zh/" + m.group(1)
    return href


def nav_html(slug):
    rows = []
    for href, cn in NAV_MAP:
        cls = ' class="nav-cta"' if href == "/contact/" else ""
        rows.append('        <li><a%s href="%s">%s</a></li>' % (cls, zh_href(href), cn))
    rows.append('        <li><a class="nav-lang" href="/%s/" hreflang="en" lang="en">EN</a></li>' % slug)
    return '''<header class="nav">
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


def _link_row(label, links):
    items = "".join('<a href="%s">%s</a>' % (zh_href(h), t) for h, t in links)
    return ('    <div style="display:flex;flex-wrap:wrap;gap:10px 20px;font-size:12.5px;align-items:baseline">'
            '<span style="color:rgba(255,255,255,.45);text-transform:uppercase;letter-spacing:1.2px;font-size:11px">%s</span>'
            '%s</div>' % (label, items))


def footer_html():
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
                 _link_row("按材质", MATERIAL_LINKS), _link_row("按形状", SHAPE_LINKS),
                 _link_row("泳池与水景", POOL_LINKS))
