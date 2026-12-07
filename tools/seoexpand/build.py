# -*- coding: utf-8 -*-
"""Build the keyword-expansion pages, then wire them into the live site.

Steps
 1. render 19 new pages from pages_hubs/pages_materials/pages_forms
 2. append their URLs to sitemap.xml (existing entries untouched)
 3. add "Mosaic Tile" to the main nav on every page (idempotent)
 4. add a sitewide footer "Mosaic by material / shape" link band (idempotent)
 5. validate: title/meta/H1/canonical present, every internal link resolves

Run:  python tools/seoexpand/build.py [--dry]
"""
import io, os, re, sys, json, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from common import SITE, DOMAIN, TODAY, img, gal_section, rel_section, sec, render, write_page
import pages_hubs, pages_materials, pages_forms

PAGES = pages_hubs.PAGES + pages_materials.PAGES + pages_forms.PAGES

# ---------------------------------------------------------------- galleries
GALLERIES = {
    "mosaic-tile": ("The range, in situ", "Recent work", [
        ("/images/artmurals/am_01.jpg", "Byzantine icon mosaic panel in smalti and gold", "Smalti and gold icon"),
        ("/images/backsplash/bs_08_mothereofpearl.jpg", "Mother-of-pearl mosaic panel detail", "Mother-of-pearl panel"),
        ("/images/gallery/handcut_06.jpg", "Craftsman hand-cutting gold glass tesserae with a hammer and hardie", "Hand-cutting tesserae"),
        ("/images/pool/insitu-13-luxury-spa-medallion.jpg", "Spa floor mosaic medallion in stone and glass", "Spa medallion"),
        ("/images/artmurals/am_16.jpg", "Geometric mosaic floor in a stone hall", "Geometric stone floor"),
        ("/images/backsplash/bs_09_scaleblue.jpg", "Blue scale-pattern glass mosaic wall", "Glass scale pattern"),
    ]),
    "mosaic-art": ("Mosaic art from the studio", "Collection", [
        ("/images/artmurals/am_04.jpg", "Floral bird roundel mosaic artwork", "Floral bird roundel"),
        ("/images/artmurals/am_02.jpg", "Koi fish mosaic mural in a dining room", "Koi dining mural"),
        ("/images/artmurals/am_08.jpg", "Phoenix mosaic mural in a grand salon", "Phoenix in the salon"),
        ("/images/artmurals/am_34.jpg", "Abstract mosaic artwork in pink tones", "Abstract forms"),
        ("/images/artmurals/am_36.jpg", "Blue ridge landscape mosaic with gold rings", "Blue ridge with gold"),
        ("/images/artmurals/am_33.jpg", "Equestrian procession mosaic mural", "Equestrian procession"),
    ]),
    "glass-mosaic": ("Glass mosaic work", "Recent projects", [
        ("/images/backsplash/bs_09_scaleblue.jpg", "Blue glass mosaic wall in a scale pattern", "Scale-pattern glass wall"),
        ("/images/backsplash/bs_02_peacock.jpg", "Peacock glass mosaic backsplash panel", "Peacock backsplash"),
        ("/images/gallery/handcut_05.jpg", "Ocean wave glass mosaic mural in blue, turquoise and gold", "Ocean wave mural"),
        ("/images/gallery/handcut_06.jpg", "Hand-cutting gold glass tesserae", "Cutting gold tesserae"),
        ("/images/backsplash/bs_03_lotus.jpg", "Tall lotus glass mosaic panel", "Lotus panel"),
        ("/images/backsplash/bs_06_phoenix.jpg", "Phoenix glass mosaic backsplash in warm tones", "Phoenix backsplash"),
    ]),
    "marble-mosaic": ("Stone medallions and floors", "In situ", [
        ("/images/artmurals/am_17.jpg", "Classical floor medallion in marble and stone with a concentric border", "Classical medallion"),
        ("/images/artmurals/am_16.jpg", "Geometric stone mosaic floor in a hall", "Geometric floor"),
        ("/images/pool/insitu-06-indoor-lotus-medallion.jpg", "Indoor floor medallion with a lotus motif", "Lotus floor medallion"),
        ("/images/backsplash/bs_10_whitearc.jpg", "White arched marble-look mosaic panel", "White arc panel"),
    ]),
    "stone-mosaic": ("Natural stone work", "In situ", [
        ("/images/artmurals/am_16.jpg", "Geometric natural stone mosaic floor", "Geometric stone floor"),
        ("/images/pool/insitu-09-garden-leaf-scroll.jpg", "Garden wall mosaic with a leaf scroll", "Garden leaf scroll"),
        ("/images/pool/insitu-14-freeform-backyard.jpg", "Freeform pool and terrace with stone mosaic", "Freeform terrace"),
        ("/images/artmurals/am_26.jpg", "Golden mountain range mosaic wall panel", "Mountain range panel"),
    ]),
    "smalti-mosaic": ("Smalti and gold", "Studio work", [
        ("/images/artmurals/am_01.jpg", "Byzantine icon in smalti with a gold ground", "Byzantine icon"),
        ("/images/gallery/handcut_06.jpg", "Hand-cutting gold smalti with hammer and hardie", "Cutting gold smalti"),
        ("/images/artmurals/am_06.jpg", "Sacred Heart devotional mosaic panel", "Sacred Heart panel"),
        ("/images/artmurals/am_27.jpg", "Golden peony arch mosaic panel", "Golden peony arch"),
    ]),
    "recycled-glass-mosaic": ("Recycled glass in use", "Projects", [
        ("/images/backsplash/bs_09_scaleblue.jpg", "Recycled glass mosaic wall in blue", "Blue glass wall"),
        ("/images/gallery/handcut_05.jpg", "Ocean wave glass mosaic in blue and turquoise", "Ocean wave"),
        ("/images/pool/insitu-11-indoor-wave-currents.jpg", "Indoor pool wall in flowing glass mosaic currents", "Wave currents"),
    ]),
    "shell-mosaic": ("Shell and pearl", "Detail", [
        ("/images/backsplash/bs_08_mothereofpearl.jpg", "Mother-of-pearl mosaic panel detail", "Mother-of-pearl"),
        ("/images/pool/insitu-13-luxury-spa-medallion.jpg", "Spa medallion floor with iridescent mosaic detail", "Spa medallion"),
        ("/images/artmurals/am_36.jpg", "Iridescent mosaic wall panel with gold rings", "Iridescent panel"),
    ]),
    "metal-mosaic": ("Metal and gold tones", "Projects", [
        ("/images/artmurals/am_08.jpg", "Gold-toned mosaic mural in a grand salon", "Gold-toned salon mural"),
        ("/images/artmurals/am_36.jpg", "Blue ridge mosaic with gold rings", "Gold ring detail"),
        ("/images/backsplash/bs_06_phoenix.jpg", "Metallic warm-toned mosaic backsplash", "Metallic backsplash"),
    ]),
    "mosaic-medallion": ("Medallions in place", "Floors and ceilings", [
        ("/images/artmurals/am_17.jpg", "Classical marble mosaic floor medallion with concentric border", "Classical floor medallion"),
        ("/images/pool/insitu-06-indoor-lotus-medallion.jpg", "Indoor mosaic medallion with lotus motif", "Lotus medallion"),
        ("/images/pool/insitu-13-luxury-spa-medallion.jpg", "Spa floor medallion in stone and glass", "Spa medallion"),
        ("/images/artmurals/am_16.jpg", "Geometric stone mosaic floor with a central medallion", "Geometric floor"),
    ]),
    "mosaic-panel": ("Art panels", "Studio work", [
        ("/images/artmurals/am_19.jpg", "White lily mosaic wall panel", "White lily panel"),
        ("/images/artmurals/am_11.jpg", "Arched blossom mosaic panel", "Arched blossom"),
        ("/images/artmurals/am_21.jpg", "Roosters and blossom mosaic panel", "Roosters and blossom"),
        ("/images/gallery/handcut_04.jpg", "White blossom with a gold core mosaic panel", "Blossom with gold core"),
    ]),
    "3d-mosaic-tile": ("Relief and texture", "Surfaces", [
        ("/images/artmurals/am_15.jpg", "Curved tropical leaf mosaic panels with relief", "Curved leaf panels"),
        ("/images/artmurals/am_29.jpg", "Coral fantasy mosaic wall with sculpted relief", "Coral relief wall"),
        ("/images/artmurals/am_37.jpg", "Fluid waterfall mosaic wall with depth-set tesserae", "Fluid waterfall"),
    ]),
    "penny-round-mosaic": ("Small-format fields", "Patterns", [
        ("/images/pool/pp-04-bubble-tide-repeat.jpg", "Bubble and tide repeating mosaic pattern", "Bubble and tide repeat"),
        ("/images/pool/pp-02-flowing-current-spiral.jpg", "Flowing current spiral mosaic pattern", "Current spiral"),
        ("/images/pool/insitu-02-water-lily-floor.jpg", "Water lily mosaic pool floor in a small format", "Water lily floor"),
    ]),
    "mosaic-floor": ("Mosaic floors", "In situ", [
        ("/images/artmurals/am_16.jpg", "Geometric stone mosaic floor in a hall", "Geometric hall floor"),
        ("/images/artmurals/am_17.jpg", "Classical mosaic floor medallion", "Floor medallion"),
        ("/images/pool/insitu-05-coral-reef-floor.jpg", "Coral reef mosaic floor around a pool", "Coral reef floor"),
    ]),
    "spa-mosaic": ("Spa and wellness", "In situ", [
        ("/images/pool/insitu-01-spa-wave-mural.jpg", "Spa wall with a flowing wave mosaic mural", "Spa wave mural"),
        ("/images/pool/insitu-13-luxury-spa-medallion.jpg", "Luxury spa floor medallion", "Spa medallion"),
        ("/images/pool/pp-09-baroque-lotus-medallion.jpg", "Baroque lotus medallion mosaic pattern", "Baroque lotus medallion"),
        ("/images/pool/insitu-11-indoor-wave-currents.jpg", "Indoor pool wall in flowing mosaic currents", "Wave currents"),
    ]),
    "villa-mosaic-wall": ("Villa commissions", "Residences", [
        ("/images/artmurals/am_26.jpg", "Golden mountain range mosaic wall in a villa", "Mountain range wall"),
        ("/images/artmurals/am_30.jpg", "Blue mountain mosaic mural in a dining room", "Blue mountain dining"),
        ("/images/artmurals/am_25.jpg", "Pastel garden arch mosaic panel", "Pastel garden arch"),
        ("/images/artmurals/am_33.jpg", "Equestrian procession mosaic mural", "Equestrian procession"),
    ]),
}

RELATED = {
    "mosaic-tile": [("/glass-mosaic/", "Glass Mosaic", "The workhorse material"),
                    ("/marble-mosaic/", "Marble Mosaic", "Floors and medallions"),
                    ("/mosaic-mural-manufacturer/", "Factory &amp; Wholesale", "Container volumes"),
                    ("/mosaic-mural-cost/", "Cost Guide", "What drives the price")],
    "mosaic-art": [("/mosaic-murals/", "Mural Collection", "21 designs to adapt"),
                   ("/custom-mosaic-wall-art/", "Custom Wall Art", "Your image, your size"),
                   ("/mosaic-mural-cost/", "Cost Guide", "Price drivers explained"),
                   ("/mosaic-medallion/", "Medallions", "Floors and ceilings")],
    "glass-mosaic": [("/pool-mosaic-tiles/", "Pool Mosaics", "Pool-rated glass work"),
                     ("/mosaic-backsplash/", "Kitchen Backsplash", "Heat and grease proof"),
                     ("/mosaic-bathroom-wall/", "Bathroom Walls", "Wet-area detail"),
                     ("/recycled-glass-mosaic/", "Recycled Glass", "Documented content")],
    "marble-mosaic": [("/mosaic-medallion/", "Mosaic Medallions", "Waterjet or handcut"),
                      ("/mosaic-floor/", "Mosaic Floors", "Borders and inlays"),
                      ("/stone-mosaic/", "Natural Stone", "Slate and basalt"),
                      ("/mosaic-bathroom-wall/", "Bathroom Walls", "Wet-area stone")],
    "stone-mosaic": [("/marble-mosaic/", "Marble Mosaic", "Honed and polished"),
                     ("/mosaic-floor/", "Mosaic Floors", "Inlays and borders"),
                     ("/villa-mosaic-wall/", "Villa Walls", "Exterior commissions"),
                     ("/spa-mosaic/", "Spa Mosaic", "Wet and hot areas")],
    "ceramic-mosaic": [("/mosaic-backsplash/", "Kitchen Backsplash", "Wall application"),
                       ("/pool-mosaic-tiles/", "Pool Mosaics", "Porcelain in pools"),
                       ("/hexagon-mosaic/", "Hexagon Mosaic", "Popular format"),
                       ("/kitkat-mosaic/", "Kit Kat Mosaic", "Finger strips")],
    "smalti-mosaic": [("/mosaic-murals/byzantine-icon/", "Byzantine Icon", "Gold-ground example"),
                      ("/mosaic-art/", "Mosaic Art", "Commissioned work"),
                      ("/mosaic-panel/", "Mosaic Panels", "Panel formats"),
                      ("/handcut-mosaic-murals/", "Handcut Murals", "How cutting works")],
    "recycled-glass-mosaic": [("/glass-mosaic/", "Glass Mosaic", "Full colour range"),
                              ("/pool-mosaic-tiles/", "Pool Mosaics", "Pool-rated material"),
                              ("/mosaic-tile/", "Mosaic Tile", "Factory overview"),
                              ("/mosaic-mural-manufacturer/", "Factory Direct", "Volume supply")],
    "shell-mosaic": [("/spa-mosaic/", "Spa Mosaic", "Wellness interiors"),
                     ("/mosaic-bathroom-wall/", "Bathroom Walls", "Feature detail"),
                     ("/metal-mosaic/", "Metal Mosaic", "Bar and reception"),
                     ("/mosaic-panel/", "Mosaic Panels", "Panel formats")],
    "metal-mosaic": [("/kitkat-mosaic/", "Kit Kat Mosaic", "Strip format in metal"),
                     ("/hexagon-mosaic/", "Hexagon Mosaic", "Metal hexagons"),
                     ("/hotel-mosaic-art/", "Hotel &amp; Hospitality", "Contract work"),
                     ("/spa-mosaic/", "Spa Mosaic", "316 stainless only")],
    "mosaic-medallion": [("/mosaic-floor/", "Mosaic Floors", "Inlays and borders"),
                         ("/marble-mosaic/", "Marble Mosaic", "Medallion material"),
                         ("/mosaic-murals/classical-medallion/", "Classical Medallion", "From the collection"),
                         ("/mosaic-mural-cost/", "Cost Guide", "Price drivers")],
    "mosaic-panel": [("/mosaic-art/", "Mosaic Art", "Commissioned pieces"),
                     ("/custom-mosaic-wall-art/", "Custom Wall Art", "Bespoke to your size"),
                     ("/mosaic-feature-wall/", "Feature Walls", "Full-wall work"),
                     ("/mosaic-from-photo/", "From Your Photo", "Photo to mosaic")],
    "3d-mosaic-tile": [("/mosaic-feature-wall/", "Feature Walls", "Wall application"),
                       ("/mosaic-panel/", "Mosaic Panels", "Panel formats"),
                       ("/stone-mosaic/", "Natural Stone", "Carved relief"),
                       ("/metal-mosaic/", "Metal Mosaic", "Bar fronts")],
    "hexagon-mosaic": [("/penny-round-mosaic/", "Penny Round Mosaic", "Small-format floors"),
                       ("/mosaic-floor/", "Mosaic Floors", "Floor applications"),
                       ("/ceramic-mosaic/", "Porcelain Mosaic", "Hexagon material"),
                       ("/mosaic-bathroom-wall/", "Bathroom Walls", "Wet areas")],
    "kitkat-mosaic": [("/hexagon-mosaic/", "Hexagon Mosaic", "Another format"),
                      ("/metal-mosaic/", "Metal Mosaic", "Metal strips"),
                      ("/mosaic-backsplash/", "Kitchen Backsplash", "Typical use"),
                      ("/glass-mosaic/", "Glass Mosaic", "Glass kit kat")],
    "penny-round-mosaic": [("/hexagon-mosaic/", "Hexagon Mosaic", "Floor alternative"),
                           ("/mosaic-bathroom-wall/", "Bathroom Walls", "Shower floors"),
                           ("/pool-mosaic-tiles/", "Pool Mosaics", "Glass pennies"),
                           ("/spa-mosaic/", "Spa Mosaic", "Non-slip detail")],
    "mosaic-floor": [("/mosaic-medallion/", "Mosaic Medallions", "Centrepieces"),
                     ("/marble-mosaic/", "Marble Mosaic", "Floor material"),
                     ("/stone-mosaic/", "Natural Stone", "Exterior floors"),
                     ("/mosaic-installation-guide/", "Installation Guide", "Adhesive and grout")],
    "spa-mosaic": [("/pool-mosaic-tiles/", "Pool Mosaics", "Water-rated work"),
                   ("/shell-mosaic/", "Shell Mosaic", "Spa accents"),
                   ("/mosaic-bathroom-wall/", "Bathroom Walls", "Steam rooms"),
                   ("/hotel-mosaic-art/", "Hotel &amp; Hospitality", "Contract spas")],
    "villa-mosaic-wall": [("/mosaic-feature-wall/", "Feature Walls", "Interior walls"),
                          ("/custom-mosaic-wall-art/", "Custom Wall Art", "Bespoke artwork"),
                          ("/handcut-mosaic-murals/", "Handcut Murals", "The technique"),
                          ("/mosaic-mural-cost/", "Cost Guide", "Budget factors")],
}


def with_sections(pg):
    slug = pg["slug"]
    body = pg["body"]
    # page modules build their body as a tuple of section strings (comma-separated)
    if isinstance(body, (tuple, list)):
        body = "\n".join(body)
    if slug in GALLERIES:
        title, kicker, imgs = GALLERIES[slug]
        body += "\n" + gal_section(title, kicker,
                                   [img(src, alt, cap) for src, alt, cap in imgs],
                                   "Every piece shown is hand-cut and set in our Foshan workshop &mdash; sizes and palettes are made to order.")
    if slug in RELATED:
        body += "\n" + rel_section("Keep reading", RELATED[slug])
    pg = dict(pg)
    pg["body"] = body
    return pg


# ---------------------------------------------------------------- 1. pages
dry = "--dry" in sys.argv
total = 0
for pg in PAGES:
    pg = with_sections(pg)
    if dry:
        total += len(render(pg))
    else:
        total += write_page(pg)
print("%s %d pages, %d bytes" % ("would write" if dry else "wrote", len(PAGES), total))

# ---------------------------------------------------------------- 2. sitemap
if not dry:
    sm_path = os.path.join(SITE, "sitemap.xml")
    sm = io.open(sm_path, encoding="utf-8").read()
    added = 0
    blocks = []
    for pg in PAGES:
        loc = DOMAIN + "/" + pg["slug"].strip("/") + "/"
        if loc in sm:
            continue
        prio = "0.9" if pg["slug"] in ("mosaic-tile", "mosaic-art") else "0.8"
        blocks.append("  <url>\n    <loc>%s</loc>\n    <lastmod>%s</lastmod>\n"
                      "    <changefreq>monthly</changefreq>\n    <priority>%s</priority>\n  </url>"
                      % (loc, TODAY, prio))
        added += 1
    if blocks:
        sm = sm.replace("</urlset>", "\n".join(blocks) + "\n</urlset>")
        io.open(sm_path, "w", encoding="utf-8", newline="\n").write(sm)
    print("sitemap: +%d urls (total %d)" % (added, sm.count("<url>")))

# ---------------------------------------------------------------- 3+4. sitewide
NAV_OLD = '<li><a href="/mosaic-murals/">Art Murals</a></li>'
NAV_NEW = NAV_OLD + '\n        <li><a href="/mosaic-tile/">Mosaic Tile</a></li>'

BAND = """  <div class="container" id="mosaic-by-material" style="border-top:1px solid rgba(255,255,255,.1);padding:26px 24px 4px;margin-bottom:26px">
    <div style="display:flex;flex-wrap:wrap;gap:10px 20px;font-size:12.5px;align-items:baseline">
      <span style="color:rgba(255,255,255,.45);text-transform:uppercase;letter-spacing:1.2px;font-size:11px">Mosaic by material</span>
      <a href="/glass-mosaic/">Glass mosaic</a><a href="/marble-mosaic/">Marble mosaic</a><a href="/stone-mosaic/">Stone mosaic</a><a href="/ceramic-mosaic/">Ceramic &amp; porcelain</a><a href="/smalti-mosaic/">Smalti</a><a href="/recycled-glass-mosaic/">Recycled glass</a><a href="/shell-mosaic/">Shell</a><a href="/metal-mosaic/">Metal</a>
    </div>
    <div style="display:flex;flex-wrap:wrap;gap:10px 20px;font-size:12.5px;align-items:baseline;margin-top:9px">
      <span style="color:rgba(255,255,255,.45);text-transform:uppercase;letter-spacing:1.2px;font-size:11px">Mosaic by shape</span>
      <a href="/mosaic-medallion/">Medallions</a><a href="/mosaic-panel/">Panels</a><a href="/hexagon-mosaic/">Hexagon</a><a href="/kitkat-mosaic/">Kit kat</a><a href="/penny-round-mosaic/">Penny round</a><a href="/3d-mosaic-tile/">3D mosaic</a><a href="/mosaic-floor/">Floors</a><a href="/spa-mosaic/">Spa</a><a href="/villa-mosaic-wall/">Villa walls</a><a href="/mosaic-art/">Mosaic art</a>
    </div>
  </div>
"""

if not dry:
    nav_hits = band_hits = 0
    files = glob.glob(os.path.join(SITE, "**", "index.html"), recursive=True)
    for p in files:
        s = io.open(p, encoding="utf-8").read()
        orig = s
        if NAV_OLD in s and '>Mosaic Tile</a>' not in s:
            s = s.replace(NAV_OLD, NAV_NEW, 1)
            nav_hits += 1
        if "mosaic-by-material" not in s and '<div class="footer-bottom">' in s:
            s = s.replace('    <div class="footer-bottom">', BAND + '    <div class="footer-bottom">', 1)
            band_hits += 1
        if s != orig:
            io.open(p, "w", encoding="utf-8", newline="\n").write(s)
    print("sitewide: nav +%d pages, footer band +%d pages" % (nav_hits, band_hits))

# ---------------------------------------------------------------- 5. validate
problems = []
slugs = {pg["slug"] for pg in PAGES}
for pg in PAGES:
    p = os.path.join(SITE, pg["slug"], "index.html")
    if not os.path.exists(p):
        problems.append("missing file: " + p)
        continue
    s = io.open(p, encoding="utf-8").read()
    t = re.search(r"<title>(.*?)</title>", s, re.S)
    d = re.search(r'<meta name="description" content="(.*?)">', s, re.S)
    h = re.search(r"<h1>(.*?)</h1>", s, re.S)
    if not t or not d or not h:
        problems.append("%s: missing title/desc/h1" % pg["slug"])
    else:
        if len(t.group(1)) > 70:
            problems.append("%s: title %d chars" % (pg["slug"], len(t.group(1))))
        if not 120 <= len(d.group(1)) <= 175:
            problems.append("%s: desc %d chars" % (pg["slug"], len(d.group(1))))
    if 'rel="canonical" href="%s/%s/"' % (DOMAIN, pg["slug"]) not in s:
        problems.append("%s: bad canonical" % pg["slug"])
    # every internal href must resolve to a directory with index.html
    for href in set(re.findall(r'href="(/[^"#?]*/)"', s)):
        if "#" in href:
            continue
        target = os.path.join(SITE, href.strip("/").replace("/", os.sep), "index.html")
        if not os.path.exists(target):
            problems.append("%s: dead internal link %s" % (pg["slug"], href))

print("validation:", "OK" if not problems else "\n  " + "\n  ".join(problems))
