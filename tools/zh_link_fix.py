# -*- coding: utf-8 -*-
"""Wire EN <-> zh language links once a zh page exists.

1. EN pages: nav-lang "中文" goes to /zh/<slug>/ when that zh page exists (was /zh/ homepage).
   Also injects hreflang alternates into the EN page head.
2. zh pages: internal links to /<slug>/ are rewritten to /zh/<slug>/ when the zh page exists,
   so the Chinese menu never drops the visitor back into English.
3. zh/index.html footer: leftover English legend labels ("Mosaic by material", ...) translated.

Idempotent. Run after adding new zh pages.
"""
import io, os, re

SITE = r"G:/handcut-landing"
DOMAIN = "https://www.artmosaicfactory.com"

ZH_DIR = os.path.join(SITE, "zh")
def _walk_pages(base, skip=()):
    out = []
    for root, dirs, files in os.walk(base):
        if "index.html" in files:
            rel = os.path.relpath(root, base).replace("\\", "/")
            if rel != "." and not any(rel == s or rel.startswith(s + "/") for s in skip):
                out.append(rel)
    return sorted(out)


ZH_SLUGS = set(_walk_pages(ZH_DIR))
EN_SLUGS = _walk_pages(SITE, skip=("zh", "tools", "images", "videos", "reports"))

FOOT_LABELS = [
    ("Mosaic by material", "按材质"),
    ("Mosaic by shape", "按形状"),
    ("Pool &amp; water", "泳池与水景"),
]
FOOT_LINKS = {
    "/glass-mosaic/": "玻璃马赛克", "/marble-mosaic/": "大理石马赛克",
    "/stone-mosaic/": "天然石马赛克", "/ceramic-mosaic/": "陶瓷与瓷质",
    "/smalti-mosaic/": "斯马尔蒂玻璃马赛克", "/recycled-glass-mosaic/": "再生玻璃马赛克",
    "/shell-mosaic/": "贝壳马赛克", "/metal-mosaic/": "金属马赛克",
    "/mosaic-medallion/": "圆形拼花", "/mosaic-panel/": "拼板",
    "/hexagon-mosaic/": "六角形", "/kitkat-mosaic/": "条形马赛克",
    "/penny-round-mosaic/": "圆珠马赛克", "/3d-mosaic-tile/": "立体马赛克",
    "/mosaic-floor/": "地面马赛克", "/spa-mosaic/": "水疗空间",
    "/villa-mosaic-wall/": "别墅墙面", "/mosaic-art/": "马赛克艺术",
    "/pool-tiles/": "泳池砖", "/pool-mosaic-tiles/": "泳池马赛克",
    "/pool-patterns/": "泳池图案", "/pool-design/": "泳池设计",
    "/pool-ideas/": "泳池创意", "/pool-renovation/": "泳池翻新",
}


def zh_href(href):
    m = re.match(r"^/((?:[a-z0-9\-]+/)+)$", href)
    if m and m.group(1).rstrip("/") in ZH_SLUGS:
        return "/zh/" + m.group(1)
    return href


def fix_en_page(slug):
    p = os.path.join(SITE, slug, "index.html")
    h = io.open(p, encoding="utf-8").read().replace("\r\n", "\n")
    orig = h
    target = "/zh/%s/" % slug if slug in ZH_SLUGS else "/zh/"
    h = re.sub(r'(<a class="nav-lang" href=")[^"]*(" hreflang="zh-CN")',
               lambda m: m.group(1) + target + m.group(2), h)

    if slug in ZH_SLUGS:
        en_url = "%s/%s/" % (DOMAIN, slug)
        zh_url = "%s/zh/%s/" % (DOMAIN, slug)
        block = ('<link rel="alternate" hreflang="en" href="%s">\n'
                 '<link rel="alternate" hreflang="zh-CN" href="%s">\n'
                 '<link rel="alternate" hreflang="x-default" href="%s">' % (en_url, zh_url, en_url))
        if '<link rel="alternate" hreflang="zh-CN"' not in h:
            h = h.replace('<link rel="canonical" href="%s">' % en_url,
                          '<link rel="canonical" href="%s">\n%s' % (en_url, block), 1)

    if h != orig:
        io.open(p, "w", encoding="utf-8", newline="\n").write(h)
        return True
    return False


def fix_zh_page(path):
    h = io.open(path, encoding="utf-8").read().replace("\r\n", "\n")
    orig = h
    # internal links -> /zh/ prefix where the zh page exists
    # (the EN language switcher <a class="nav-lang" hreflang="en"> is left untouched)
    def _a(m):
        tag = m.group(0)
        if "nav-lang" in tag:
            return tag
        return re.sub(r'href="(/[a-z0-9\-]+/)"', lambda mm: 'href="%s"' % zh_href(mm.group(1)), tag)
    h = re.sub(r"<a\b[^>]*>", _a, h)
    # footer legend labels + link texts
    i, j = h.find('id="mosaic-by-material"'), h.find("</footer>")
    if i > 0 and j > i:
        seg = h[i:j]
        for a, b in FOOT_LABELS:
            seg = seg.replace(">%s<" % a, ">%s<" % b)
        for href, cn in FOOT_LINKS.items():
            seg = re.sub(r'(<a href="[^"]*%s">)[^<]*(</a>)' % re.escape(href),
                         lambda m, cn=cn: m.group(1) + cn + m.group(2), seg)
        h = h[:i] + seg + h[j:]
    if h != orig:
        io.open(path, "w", encoding="utf-8", newline="\n").write(h)
        return True
    return False


def main():
    print("zh slugs:", sorted(ZH_SLUGS))
    changed = []
    for slug in EN_SLUGS:
        if fix_en_page(slug):
            changed.append("en/" + slug)
    # zh pages
    if fix_zh_page(os.path.join(ZH_DIR, "index.html")):
        changed.append("zh/")
    for slug in sorted(ZH_SLUGS):
        if fix_zh_page(os.path.join(ZH_DIR, slug, "index.html")):
            changed.append("zh/" + slug)
    print("changed:", len(changed))
    for c in changed:
        print("  ", c)


if __name__ == "__main__":
    main()
