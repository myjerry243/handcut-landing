# -*- coding: utf-8 -*-
"""Shared template + render helpers for the SEO expansion pages.

Reuses the *current live* markup (CSS / nav / quote block / footer / scripts)
straight out of an existing subpage so new pages are byte-consistent with the
site instead of re-running the stale pages_build.py (which would revert
hand-applied patches such as the Pool Design nav item).
"""
import io, os, re, json, html, datetime
from PIL import Image

SITE = r"G:/handcut-landing"
DOMAIN = "https://www.artmosaicfactory.com"
TODAY = datetime.date.today().isoformat()
TPL_PAGE = os.path.join(SITE, "mosaic-backsplash", "index.html")

raw = io.open(TPL_PAGE, encoding="utf-8").read()

CSS = re.search(r"<style>([\s\S]*?)</style>", raw).group(1)

def _between(start_marker, end_marker):
    i = raw.index(start_marker)
    j = raw.index(end_marker, i)
    return raw[i:j]

NAV = _between('<header class="nav">', "</header>") + "</header>"
_i = raw.index('<section class="cta" id="quote">')
_j = raw.index('<footer class="footer">', _i)
QUOTE = raw[_i:_j].rstrip()
_i = raw.index('<footer class="footer">')
_j = raw.index("</footer>", _i) + len("</footer>")
FOOTER = raw[_i:_j]
SCRIPT = raw[_j:raw.index("</body>")]

HEAD_TOP = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="p:domain_verify" content="3cd956f6efb1a4d6f01a5479ce662f10"/>
"""
ICON = re.search(r'<link rel="icon"[^>]*>', raw).group(0)
FONTS = re.search(r'<link rel="preconnect" href="https://fonts.googleapis.com">[\s\S]*?rel="stylesheet">', raw).group(0)


def esc(s):
    return html.escape(html.unescape(s), quote=True)


def img(src, alt, cap, lazy=True):
    """Gallery card; width/height read from the real file so CLS stays 0."""
    p = os.path.join(SITE, src.lstrip("/").replace("/", os.sep))
    with Image.open(p) as im:
        w, h = im.size
    return {"src": src, "alt": alt, "cap": cap, "w": w, "h": h}


def gal_section(title, kicker, imgs, note=""):
    cards = "\n".join(
        '<figure class="gal-card"><img src="%s" alt="%s"%s width="%d" height="%d">'
        '<figcaption>%s</figcaption></figure>'
        % (g["src"], esc(g["alt"]), ' loading="lazy"' if True else "", g["w"], g["h"], esc(g["cap"]))
        for g in imgs)
    note_html = '<p class="gal-note">%s</p>' % note if note else ""
    return ('<section class="section" style="background:var(--bg)"><div class="container">'
            '<div class="section-head"><div class="kicker">%s</div><h2>%s</h2></div>'
            '<div class="gal-grid">%s</div>%s</div></section>') % (kicker, title, cards, note_html)


def sec(title, *blocks, bg=False):
    style = ' style="background:var(--bg)"' if bg else ""
    out = ['<section class="section"%s><div class="container prose">' % style]
    if title:
        out.append("<h2>%s</h2>" % title)
    out.extend(blocks)
    out.append("</div></section>")
    return "\n".join(out)


def table(headers, rows, caption=None):
    th = "".join("<th>%s</th>" % c for c in headers)
    trs = "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % c for c in r) for r in rows)
    cap = '<p class="gal-note" style="text-align:left;margin:0 0 8px">%s</p>' % caption if caption else ""
    return '%s<table><thead><tr>%s</tr></thead><tbody>%s</tbody></table>' % (cap, th, trs)


def faq_section(title, items):
    body = "\n".join('<div class="faq-item"><h3>%s</h3><p>%s</p></div>' % (q, a) for q, a in items)
    head = ('<div class="section-head"><div class="kicker">FAQ</div><h2>%s</h2></div>' % title)
    return ('<section class="section"><div class="container">%s'
            '<div class="faq-list" style="margin:0 auto">%s</div></div></section>') % (head, body)


def rel_section(title, links, kicker="Related"):
    items = "\n".join('<a href="%s">%s<span>%s</span></a>' % (u, t, d) for u, t, d in links)
    head = ('<div class="section-head"><div class="kicker">%s</div><h2>%s</h2></div>' % (kicker, title))
    return ('<section class="section" style="background:var(--bg)"><div class="container">%s'
            '<div class="rel-links">%s</div></div></section>') % (head, items)


FAQ_SCHEMA = lambda items: {
    "@context": "https://schema.org", "@type": "FAQPage",
    "mainEntity": [{"@type": "Question", "name": html.unescape(q),
                    "acceptedAnswer": {"@type": "Answer",
                                       "text": html.unescape(re.sub(r"<[^>]+>", "", a))}}
                   for q, a in items],
}

SERVICE_SCHEMA = lambda name, desc, url, img_url: {
    "@context": "https://schema.org", "@type": "Service",
    "name": name, "description": desc, "serviceType": "Handcut mosaic tile and mural production",
    "url": url, "image": img_url,
    "provider": {"@type": "Organization", "@id": DOMAIN + "/#organization",
                 "name": "Art Mosaic Factory"},
    "areaServed": {"@type": "Place", "name": "Worldwide"},
}


def render(pg):
    """pg keys: slug, title, desc, h1, lede, body, faqs, schema_extra"""
    slug = pg["slug"].strip("/")
    url = DOMAIN + "/" + (slug + "/" if slug else "")
    crumbs = '<a href="https://www.artmosaicfactory.com/">Home</a><span>/</span><b>%s</b>' % esc(pg["crumbs"] if pg.get("crumbs") else pg["h1"])
    ld = [{
        "@context": "https://schema.org", "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": DOMAIN + "/"},
            {"@type": "ListItem", "position": 2, "name": pg.get("crumbs") or pg["h1"], "item": url},
        ],
    }]
    ld.extend(pg.get("schema_extra") or [])
    if pg.get("faqs"):
        ld.append(FAQ_SCHEMA(pg["faqs"]))
    jsonld = "\n".join('<script type="application/ld+json">%s</script>' % json.dumps(x, ensure_ascii=False, indent=2)
                       for x in ld)
    title, desc = esc(pg["title"]), esc(pg["desc"])
    head = (HEAD_TOP +
            "<title>%s</title>\n"
            '<meta name="description" content="%s">\n'
            '<meta name="robots" content="index, follow, max-image-preview:large">\n'
            '<link rel="canonical" href="%s">\n'
            '<link rel="alternate" hreflang="en" href="%s">\n'
            '<link rel="alternate" hreflang="x-default" href="%s">\n'
            '<meta property="og:type" content="website">\n'
            '<meta property="og:site_name" content="Art Mosaic Factory">\n'
            '<meta property="og:title" content="%s">\n'
            '<meta property="og:description" content="%s">\n'
            '<meta property="og:url" content="%s">\n'
            '<meta property="og:image" content="%s/images/og.jpg">\n'
            '<meta property="og:image:width" content="1200">\n'
            '<meta property="og:image:height" content="630">\n'
            '<meta property="og:locale" content="en_US">\n'
            '<meta name="twitter:card" content="summary_large_image">\n'
            '<meta name="twitter:title" content="%s">\n'
            '<meta name="twitter:description" content="%s">\n'
            '<meta name="twitter:image" content="%s/images/og.jpg">\n'
            % (title, desc, url, url, url, title, desc, url, DOMAIN, title, desc, DOMAIN)) \
        + ICON + "\n" + FONTS + "\n<style>" + CSS + "</style>\n" + jsonld + "\n</head>\n<body>\n\n"
    hero = ('<section class="page-hero">\n  <div class="container">\n'
            '    <nav class="crumbs" aria-label="Breadcrumb">%s</nav>\n'
            '    <h1>%s</h1>\n    <p class="lede">%s</p>\n'
            '    <div class="hero-ctas"><a class="btn btn-gold" href="#quote">Request a Quote</a>'
            '<a class="btn btn-ghost" href="/gallery/">See the Gallery</a></div>\n'
            '  </div>\n</section>\n' % (crumbs, pg["h1"], pg["lede"]))
    return head + NAV + "\n\n" + hero + "\n" + pg["body"] + "\n\n" + QUOTE + "\n\n" + FOOTER + SCRIPT


def write_page(pg):
    slug = pg["slug"].strip("/")
    d = os.path.join(SITE, slug.replace("/", os.sep)) if slug else SITE
    if slug:
        os.makedirs(d, exist_ok=True)
        p = os.path.join(d, "index.html")
    else:
        p = os.path.join(d, "index.html")
    txt = render(pg)
    io.open(p, "w", encoding="utf-8", newline="\n").write(txt)
    return len(txt)
