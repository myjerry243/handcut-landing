# -*- coding: utf-8 -*-
"""Render the pool / water keyword cluster, wire it into the live site.

Steps
 1. render 6 new pages (galleries + related-link blocks injected here)
 2. append their URLs (with image entries) to sitemap.xml — existing entries untouched
 3. add a sitewide footer "Pool & water" link band (idempotent)
 4. validate: title/meta/H1/canonical/schema present, no placeholder residue,
    every internal link resolves to a real file
Run:  python tools/seoexpand/build_pool.py [--dry]
"""
import io, os, re, sys, glob, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from common import (SITE, DOMAIN, img, gal_section, rel_section, render, write_page)
import pages_pool

DRY = "--dry" in sys.argv

# ------------------------------------------------------------------ galleries
GALLERIES = {
    "pool-tiles": ("Pool tiles in place", "Projects", [
        ("/images/pool/insitu-10-illuminated-infinity.jpg", "Illuminated infinity pool with a glass mosaic floor and dark waterline band", "Illuminated infinity pool"),
        ("/images/pool/insitu-07-water-lily-lap-pool.jpg", "Lap pool floor in glass mosaic with a water lily motif", "Lap pool with lily motif"),
        ("/images/pool/insitu-03-lotus-pool-floor.jpg", "Lotus pool floor mosaic in glass, seen through shallow water", "Lotus pool floor"),
        ("/images/pool/insitu-05-coral-reef-floor.jpg", "Coral reef pool floor mosaic in blue and turquoise glass", "Coral reef floor"),
        ("/images/pool/insitu-14-freeform-backyard.jpg", "Freeform backyard pool and terrace with stone mosaic surround", "Freeform pool and terrace"),
        ("/images/pool/insitu-13-luxury-spa-medallion.jpg", "Spa pool medallion in marble and glass mosaic", "Spa pool medallion"),
    ]),
    "pool-patterns": ("Patterns we cut", "Pool pattern library", [
        ("/images/pool/pp-01-dolphin-wave-strip.jpg", "Dolphin and wave pool mosaic repeat pattern strip", "Dolphin wave repeat"),
        ("/images/pool/pp-02-flowing-current-spiral.jpg", "Flowing current spiral pool mosaic pattern in blues", "Current spiral"),
        ("/images/pool/pp-09-baroque-lotus-medallion.jpg", "Baroque lotus medallion pool mosaic pattern", "Baroque lotus medallion"),
        ("/images/pool/pp-11-lotus-vine-border.jpg", "Lotus vine mosaic border pattern for a pool waterline", "Lotus vine border"),
        ("/images/pool/pp-17-nautilus-shell-insert.jpg", "Nautilus shell mosaic insert for a pool floor", "Nautilus shell insert"),
        ("/images/pool/pp-05-scalloped-organic.jpg", "Scalloped organic pool mosaic pattern panel", "Scalloped organic"),
    ]),
    "pool-renovation": ("Renovated pools", "Resurfacing", [
        ("/images/pool/insitu-04-curved-wave-feature.jpg", "Curved wave mosaic feature on a newly retiled pool wall", "Curved wave wall"),
        ("/images/pool/insitu-11-indoor-wave-currents.jpg", "Indoor pool wall retiled in flowing glass mosaic currents", "Indoor wave currents"),
        ("/images/pool/insitu-06-indoor-lotus-medallion.jpg", "Indoor pool floor medallion with a lotus motif after renovation", "Indoor lotus medallion"),
        ("/images/pool/insitu-02-water-lily-floor.jpg", "Retiled pool floor with a water lily mosaic composition", "Water lily floor"),
        ("/images/pool/insitu-12-blue-white-floral.jpg", "Blue and white floral pool mosaic wall", "Blue and white floral"),
        ("/images/pool/insitu-08-lily-pool-floor.jpg", "Pool floor with a lily mosaic centred on the entry steps", "Lily floor at the steps"),
    ]),
    "pool-ideas": ("Ideas built", "From our projects", [
        ("/images/pool/insitu-01-spa-wave-mural.jpg", "Spa pool wall with a wave mosaic mural idea", "Spa wave mural"),
        ("/images/pool/insitu-09-garden-leaf-scroll.jpg", "Garden pool wall with a leaf scroll mosaic idea", "Garden leaf scroll"),
        ("/images/pool/insitu-13-luxury-spa-medallion.jpg", "Luxury spa pool with an iridescent mosaic medallion", "Spa medallion"),
        ("/images/pool/insitu-10-illuminated-infinity.jpg", "Infinity pool idea with illuminated glass mosaic", "Illuminated infinity"),
        ("/images/pool-design/pool-design-05.jpg", "Pool design idea with a patterned waterline and floor", "Patterned waterline"),
        ("/images/pool-design/pool-design-08.jpg", "Swimming pool mosaic design idea in blue and white", "Blue and white pool"),
    ]),
    "handcut-mosaic-backsplash": ("Handcut backsplash panels", "Studio work", [
        ("/images/backsplash/bs_02_peacock.jpg", "Handcut peacock mosaic kitchen backsplash panel in glass", "Peacock backsplash"),
        ("/images/backsplash/bs_03_lotus.jpg", "Tall handcut lotus mosaic backsplash panel", "Lotus panel"),
        ("/images/backsplash/bs_06_phoenix.jpg", "Handcut phoenix mosaic backsplash in warm glass tones", "Phoenix backsplash"),
        ("/images/backsplash/bs_07_artnouveau.jpg", "Art nouveau handcut mosaic backsplash panel", "Art nouveau panel"),
        ("/images/backsplash/bs_09_scaleblue.jpg", "Blue scale pattern glass mosaic backsplash wall", "Scale pattern wall"),
        ("/images/gallery/handcut_06.jpg", "Craftsman cutting gold glass tesserae with hammer and hardie", "Cutting tesserae by hand"),
    ]),
    "art-mosaic-mural": ("Art mosaic murals", "Commissioned works", [
        ("/images/artmurals/am_01.jpg", "Byzantine icon art mosaic mural in smalti with a gold ground", "Byzantine icon in smalti"),
        ("/images/artmurals/am_02.jpg", "Koi fish art mosaic mural in a dining room", "Koi dining mural"),
        ("/images/artmurals/am_08.jpg", "Phoenix art mosaic mural in a grand salon", "Phoenix salon mural"),
        ("/images/artmurals/am_33.jpg", "Equestrian procession art mosaic mural", "Equestrian procession"),
        ("/images/artmurals/am_34.jpg", "Abstract art mosaic mural in pink tones", "Abstract forms"),
        ("/images/gallery/handcut_05.jpg", "Ocean wave handcut glass art mosaic mural", "Ocean wave mural"),
    ]),
}

# -------------------------------------------------------------- related links
REL = {
    "pool-tiles": ("Plan the rest of the pool", [
        ("/pool-patterns/", "Pool Patterns", "Repeats, waterline bands and floor layouts"),
        ("/pool-renovation/", "Pool Renovation", "Retiling and resurfacing an existing pool"),
        ("/pool-ideas/", "Pool Ideas", "Twelve design ideas with their constraints"),
        ("/pool-mosaic-tiles/", "Pool Mosaic Tiles", "Handcut pool floor art and murals"),
        ("/glass-mosaic/", "Glass Mosaic", "The material behind most pool waterlines"),
    ]),
    "pool-patterns": ("Next", [
        ("/pool-tiles/", "Pool Tiles", "Which tile goes in which zone of the pool"),
        ("/pool-design/", "Pool Design", "Swimming pool mosaic patterns and ideas"),
        ("/pool-ideas/", "Pool Ideas", "Twelve ideas from real projects"),
        ("/mosaic-medallion/", "Mosaic Medallions", "Floor medallions for pool surrounds"),
    ]),
    "pool-renovation": ("Next", [
        ("/pool-tiles/", "Pool Tiles", "Specification by pool zone"),
        ("/pool-patterns/", "Pool Patterns", "Choosing a pattern for a new finish"),
        ("/mosaic-installation-guide/", "Installation Guide", "Adhesives, grout and sequence"),
        ("/pool-mosaic-tiles/", "Pool Mosaic Tiles", "Handcut pool art and murals"),
    ]),
    "pool-ideas": ("Next", [
        ("/pool-design/", "Pool Design", "The design collection"),
        ("/pool-patterns/", "Pool Patterns", "Pattern families and layout maths"),
        ("/pool-tiles/", "Pool Tiles", "Materials for each zone"),
        ("/gallery/", "Full Gallery", "36 handcut murals, panels and pool art"),
    ]),
    "handcut-mosaic-backsplash": ("Related", [
        ("/mosaic-backsplash/", "Mosaic Backsplash", "Kitchen backsplash panels and pricing"),
        ("/handcut-mosaic-murals/", "Handcut Mosaic Murals", "The same method at mural scale"),
        ("/how-handcut-mosaic-murals-are-made/", "How It Is Made", "Six stages of handcut production"),
        ("/glass-mosaic/", "Glass Mosaic", "Glass types and their limits"),
    ]),
    "art-mosaic-mural": ("Related", [
        ("/mosaic-murals/", "Mosaic Murals Collection", "21 handcut designs"),
        ("/mosaic-art/", "Mosaic Art", "Handmade artwork and murals"),
        ("/handcut-mosaic-murals/", "Handcut Mosaic Murals", "Hammer-cut production method"),
        ("/mosaic-mural-cost/", "What It Costs", "The price drivers explained"),
        ("/custom-mosaic-wall-art/", "Custom Wall Art", "Made to your size"),
    ]),
}

# ------------------------------------------------------------------ footer band
BAND = (
    '<div style="display:flex;flex-wrap:wrap;gap:10px 20px;font-size:12.5px;align-items:baseline;margin-top:9px" id="pool-and-water">\n'
    '      <span style="color:rgba(255,255,255,.45);text-transform:uppercase;letter-spacing:1.2px;font-size:11px">Pool &amp; water</span>\n'
    '      <a href="/pool-tiles/">Pool tiles</a><a href="/pool-mosaic-tiles/">Pool mosaic</a>'
    '<a href="/pool-patterns/">Pool patterns</a><a href="/pool-design/">Pool design</a>'
    '<a href="/pool-ideas/">Pool ideas</a><a href="/pool-renovation/">Pool renovation</a>'
    '<a href="/pool-mosaic-tiles/">Swimming pool mosaic</a>'
    '</div>\n    '
)


def add_footer_band(path):
    h = io.open(path, encoding="utf-8").read()
    if 'id="pool-and-water"' in h:
        return False
    if 'id="mosaic-by-material"' not in h:
        return False
    # insert as a new row inside the existing material band container
    marker = '    <div class="footer-bottom">'
    if marker not in h:
        return False
    h2 = h.replace(marker, "    " + BAND + '<div class="footer-bottom">', 1)
    if not DRY:
        io.open(path, "w", encoding="utf-8", newline="").write(h2)
    return True


# --------------------------------------------------------------- sitemap entry
def sm_entry(slug, prio="0.8", gal=None):
    url = DOMAIN + "/" + slug + "/"
    out = ['  <url>\n    <loc>%s</loc>\n    <lastmod>%s</lastmod>' % (url, __import__("datetime").date.today().isoformat()),
           '\n    <changefreq>monthly</changefreq>\n    <priority>%s</priority>' % prio]
    for g in gal or []:
        out.append('\n    <image:image>\n      <image:loc>%s%s</image:loc>\n      <image:caption>%s</image:caption>\n    </image:image>'
                   % (DOMAIN, g[0], g[2]))
    out.append('\n  </url>\n')
    return "".join(out)


def main():
    built = []
    for pg in pages_pool.PAGES:
        slug = pg["slug"]
        body = pg["body"]
        if isinstance(body, (tuple, list)):
            body = "\n".join(body)
        gal = GALLERIES.get(slug)
        if gal:
            title, kicker, imgs = gal
            g = gal_section(title, kicker, [img(*i) for i in imgs])
            # gallery goes right after the first prose section (visual break early)
            cut = body.index("</section>") + len("</section>")
            body = body[:cut] + "\n" + g + "\n" + body[cut:]
        if slug in REL:
            t, links = REL[slug]
            body = body + "\n" + rel_section(t, links)
        pg["body"] = body
        n = write_page(pg) if not DRY else len(render(pg))
        built.append((slug, n))
        print("  built /%s/  %d bytes" % (slug, n))

    # ---- sitemap append
    sm_path = os.path.join(SITE, "sitemap.xml")
    sm = io.open(sm_path, encoding="utf-8").read()
    added = []
    for pg in pages_pool.PAGES:
        url = DOMAIN + "/" + pg["slug"] + "/"
        if "<loc>%s</loc>" % url in sm:
            continue
        gal = GALLERIES.get(pg["slug"])
        add = sm_entry(pg["slug"], "0.8", gal[2] if gal else None)
        sm = sm.replace("</urlset>", add + "</urlset>", 1)
        added.append(url)
    if added and not DRY:
        io.open(sm_path, "w", encoding="utf-8", newline="\n").write(sm)
    print("sitemap: +%d urls" % len(added))

    # ---- sitewide footer band
    n_band = 0
    for p in glob.glob(os.path.join(SITE, "*", "index.html")) + [os.path.join(SITE, "index.html")]:
        if os.sep + "tools" + os.sep in p or os.sep + "letter" + os.sep in p:
            continue
        if add_footer_band(p):
            n_band += 1
    print("footer band added to %d pages" % n_band)

    # ---- validate
    print("\n--- validation ---")
    bad = 0
    slugs = [pg["slug"] for pg in pages_pool.PAGES]
    for s in slugs:
        p = os.path.join(SITE, s, "index.html")
        h = io.open(p, encoding="utf-8").read()
        errs = []
        if h.count("<h1") != 1: errs.append("h1=%d" % h.count("<h1"))
        if 'rel="canonical" href="%s/%s/"' % (DOMAIN, s) not in h: errs.append("canonical")
        if 'application/ld+json' not in h: errs.append("no schema")
        if re.search(r"%s|%d|\{slug\}", h): errs.append("placeholder residue")
        if "<title>" not in h or "&lt;" in re.search(r"<title>(.*?)</title>", h).group(1): errs.append("title")
        # internal links resolve
        for l in set(re.findall(r'href="(/[a-z0-9\-/]*)"', h)):
            t = os.path.join(SITE, l.strip("/").replace("/", os.sep), "index.html")
            if l != "/" and not os.path.exists(t):
                errs.append("dead link %s" % l)
        body_chars = len(re.sub(r"<[^>]+>", " ", h))
        print(("  OK   " if not errs else "  FAIL ") + "/%s/" % s + " chars=%d" % body_chars + ("" if not errs else " :: " + "; ".join(errs)))
        bad += len(errs)
    print("errors:", bad, "| dry run:", DRY)


if __name__ == "__main__":
    main()
