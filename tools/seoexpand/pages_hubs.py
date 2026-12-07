# -*- coding: utf-8 -*-
"""SEO expansion — hub pages: /mosaic-tile/ and /mosaic-art/."""
from common import sec, table, gal_section, faq_section, rel_section, img, SERVICE_SCHEMA, DOMAIN

MATERIAL_LINKS = [
    ("/glass-mosaic/", "Glass Mosaic Tiles", "Vitreous, iridescent, gold-leaf glass"),
    ("/marble-mosaic/", "Marble Mosaic", "Honed and polished stone tesserae"),
    ("/stone-mosaic/", "Natural Stone Mosaic", "Slate, travertine, limestone, basalt"),
    ("/ceramic-mosaic/", "Ceramic &amp; Porcelain", "Glazed and full-body porcelain"),
    ("/smalti-mosaic/", "Smalti Mosaic", "Hand-poured glass, gold leaf"),
    ("/recycled-glass-mosaic/", "Recycled Glass", "High recycled content, LEED"),
    ("/shell-mosaic/", "Shell Mosaic", "Mother-of-pearl, capiz"),
    ("/metal-mosaic/", "Metal Mosaic", "Stainless, brass, copper, PVD"),
]


def _materials_section(kicker="Materials", title="Materials we cut and mount"):
    rows = [
        ("<a href=\"/glass-mosaic/\">Glass (vitreous)</a>", "10&ndash;20&nbsp;mm", "Non-porous, colour-fast, pool-rated", "Pools, wet rooms, backsplashes, wall art"),
        ("<a href=\"/marble-mosaic/\">Marble</a>", "10&ndash;20&nbsp;mm", "Honed or polished, veined, cool underfoot", "Floors, medallions, bathroom walls"),
        ("<a href=\"/stone-mosaic/\">Natural stone</a>", "10&ndash;15&nbsp;mm", "Slate, travertine, limestone, basalt", "Exterior walls, patios, rustic interiors"),
        ("<a href=\"/ceramic-mosaic/\">Ceramic / porcelain</a>", "25&ndash;50&nbsp;mm", "Glazed colour, porcelain water absorption &lt;0.5%", "Volume wall and floor work"),
        ("<a href=\"/smalti-mosaic/\">Smalti</a>", "8&ndash;12&nbsp;mm", "Hand-poured glass cake, cut with hammer and chisel", "Art panels, icons, gold-ground work"),
        ("<a href=\"/recycled-glass-mosaic/\">Recycled glass</a>", "15&ndash;20&nbsp;mm", "70&ndash;98% post-industrial content", "Green-building and LEED projects"),
        ("<a href=\"/shell-mosaic/\">Shell / mother-of-pearl</a>", "15&ndash;20&nbsp;mm", "Iridescent, warm, light-reflecting", "Spas, bathrooms, hospitality bars"),
        ("<a href=\"/metal-mosaic/\">Metal</a>", "10&ndash;20&nbsp;mm", "Stainless, brass, copper, PVD-coated aluminium", "Feature bars, columns, cladding"),
    ]
    return ("<section class=\"section\" style=\"background:var(--bg)\"><div class=\"container\">"
            "<div class=\"section-head\"><div class=\"kicker\">%s</div><h2>%s</h2></div>"
            "<div class=\"prose\" style=\"max-width:1000px;margin:0 auto\">%s</div></div></section>"
            % (kicker, title, table(["Material", "Tessera", "Why specify it", "Where it goes"], rows)))


PAGES = []

# ---------------------------------------------------------------- /mosaic-tile/
PAGES.append(dict(
    slug="mosaic-tile",
    crumbs="Mosaic Tile",
    title="Art Mosaic Tile Manufacturer &amp; Mosaic Tile Supplier",
    desc="Factory-direct art mosaic tile: glass, marble, stone, smalti, shell and metal, hand-cut to order. Sheets, panels, medallions and murals with a free quote in 24 hours.",
    h1="Art Mosaic Tile, Cut in Our Own Factory",
    lede="We are a mosaic factory in Foshan, not a trading office. Tesserae are cut, sorted and mounted on our own benches &mdash; which is why a bespoke art mosaic tile panel can be quoted in 24 hours and every cut stays under our control.",
    body=(
        sec("Art mosaic tile is a different product from commodity mosaic",
            "<p>Most mosaic tile on the market is a commodity sheet: uniform 25&nbsp;mm squares, one glaze, one repeat, sold by the square metre. It is a fine building material and we supply it too. But an <b>art mosaic tile</b> is composed, not repeated. The tesserae change size where the drawing needs it, follow the line of a leaf or an eyelid, and are graded by hand into a palette before a single piece is glued down.</p>",
            "<p>The consequence is visible at three metres and at thirty centimetres. At three metres the artwork reads as an image rather than a grid. At thirty centimetres you can see the individual cuts, the slight variation in each tessera, and the way light breaks across the surface. No printed &ldquo;mosaic effect&rdquo; tile reproduces that, because a print has no relief.</p>",
            "<p>This page is the entry point to everything we produce. If you are a distributor, contractor or designer sourcing mosaic in volume, start with the material you need; if you have an artwork in mind, start with <a href=\"/custom-mosaic-wall-art/\">custom mosaic wall art</a>.</p>"),
        _materials_section(),
        sec("Formats and how they ship",
            "<p>The same tesserae can leave the factory in five different forms. Choosing the right one is usually what decides whether installation goes smoothly:</p>",
            "<ul>"
            "<li><b>Mesh-backed sheets</b> &mdash; 300&times;300&nbsp;mm standard, paper or fibreglass mesh, for ordinary wall and floor installation by any tiler.</li>"
            "<li><b>Paper-faced transfer</b> &mdash; used for smalti and for very fine work; the paper is floated off after the adhesive sets.</li>"
            "<li><b>Pre-assembled panels</b> &mdash; larger compositions mounted on mesh or in trays, so a whole panel is one unit on site.</li>"
            "<li><b>Sectioned murals</b> &mdash; big artwork split into numbered sections sized to your lift, stairwell or doorway, with a setting-out drawing for the installer.</li>"
            "<li><b>Loose tesserae</b> &mdash; for mosaic artists who set their own work and want our palette rather than our composition.</li>"
            "</ul>",
            '<div class="callout"><p><b>Tell us the access route.</b> A 4&nbsp;m mural that has to go up a service lift in a hotel becomes four 1&nbsp;m sections with an overlap plan. Deciding this before cutting costs nothing; deciding it after cutting costs a remake.</p></div>'),
        sec("Factory direct: minimums, lead time, samples",
            "<p>Because the cutting benches are ours, minimums are lower than a trading company can offer and lead times are shorter than a project schedule usually assumes.</p>",
            table(["Item", "Standard range", "Art / bespoke range"], [
                ("Minimum order", "20&ndash;50&nbsp;m&sup2; per colourway", "From 1&nbsp;m&sup2; for a panel or medallion"),
                ("Sample", "100&times;100&nbsp;mm swatch, free (freight collect)", "Free digital proof plus physical tessera sample"),
                ("Lead time", "15&ndash;20 days ex-works", "4&ndash;7 weeks from proof approval"),
                ("Packing", "Cartons on pallets, 20&ndash;22&nbsp;kg per carton", "Crated sections, numbered, with layout drawing"),
                ("Terms", "FOB Foshan, CIF or DDP", "30% deposit, balance before shipment"),
                ("Documentation", "Invoice, packing list, CO, fumigation cert.", "Plus setting-out drawing and installation notes"),
            ]),
            "<p>We quote in USD, EUR or RMB and the currency is fixed at quotation, so a later exchange-rate move does not change your landed cost.</p>"),
        sec("Who buys mosaic tile from us",
            "<ul>"
            "<li><b>Importers and distributors</b> &mdash; container volumes of glass and stone mosaic, private-labelled cartons, mixed pallets by colourway.</li>"
            "<li><b>Contractors and developers</b> &mdash; pool mosaics, lobby medallions, feature walls, with the sectioning and documentation a site needs.</li>"
            "<li><b>Interior designers and architects</b> &mdash; palette development against a fabric, paint or stone reference, plus samples for the client presentation.</li>"
            "<li><b>Hotel and FF&amp;E buyers</b> &mdash; repeatable production across multiple properties with a locked palette.</li>"
            "<li><b>Mosaic artists</b> &mdash; loose smalti and vitreous tesserae, cut to a specified size.</li>"
            "</ul>",
            "<p>If you are not sure which material suits a project, send the drawing and the exposure &mdash; interior, wet area, exterior, pool &mdash; and we will tell you what we would specify, including where a cheaper material would do the same job.</p>"),
    ),
    faqs=[
        ("What is your minimum order for art mosaic tile?",
         "For standard glass or stone mosaic it is 20&ndash;50&nbsp;m&sup2; per colourway. For bespoke art work &mdash; a panel, medallion or mural &mdash; we produce from 1&nbsp;m&sup2;, because the cost there is hand-time rather than production volume."),
        ("Can you match a Pantone, paint or stone reference?",
         "Yes. Send the reference and we will build a tessera palette against it. Glass colour runs through the body of the material, so a matched palette does not fade or drift the way a surface coating can. Marble and stone are matched by slab selection, and we send photographs of the actual slabs before cutting."),
        ("Do you supply samples before an order?",
         "Yes &mdash; standard swatches are free with freight collected on your account. For bespoke work we produce a free digital proof of your design in mosaic, plus a physical tessera sample of the proposed palette."),
        ("Can you private-label or OEM the packing?",
         "Yes. We print cartons and labels to your artwork, mix pallets by colourway, and can ship under your brand with your item codes on the packing list. Minimum for custom printed cartons is one pallet."),
        ("How do you handle shipping and export documents?",
         "We ship FOB Foshan, CIF to your port, or DDP to your warehouse. Every shipment includes invoice, packing list, certificate of origin and, where required, fumigation and insurance certificates. We have shipped to North America, Europe, the Gulf, Australia and Southeast Asia."),
    ],
    schema_extra=[SERVICE_SCHEMA("Art Mosaic Tile Supply",
                                 "Factory-direct art mosaic tile in glass, marble, stone, ceramic, smalti, shell and metal, cut and mounted in Foshan, China.",
                                 DOMAIN + "/mosaic-tile/", DOMAIN + "/images/artmurals/am_01.jpg")],
))

# ---------------------------------------------------------------- /mosaic-art/
PAGES.append(dict(
    slug="mosaic-art",
    crumbs="Mosaic Art",
    title="Mosaic Art &mdash; Handmade Mosaic Artwork and Murals",
    desc="Handmade mosaic art from our Foshan studio: handcut murals, wall art, medallions and panels in glass, stone and smalti. Commission a piece or buy from the collection.",
    h1="Mosaic Art, Made One Tessera at a Time",
    lede="Mosaic art is the oldest picture-making technique that still works exactly as it did two thousand years ago: small pieces of stone or glass, set by hand, read as an image because the eye does the blending. We still make it that way.",
    body=(
        sec("A material, not a print",
            "<p>The word &ldquo;mosaic&rdquo; gets used for anything made of small repeating units, including printed films and digital wallpapers. Real mosaic art is different in three ways that a photograph cannot show you.</p>",
            "<ul>"
            "<li><b>Relief.</b> Every tessera sits at a slightly different height and angle. Raking light across a mosaic makes it shimmer; a printed panel stays flat and dead.</li>"
            "<li><b>Grout as drawing line.</b> The gap between tesserae is part of the composition &mdash; it separates a petal from a leaf, and it lets the wall breathe.</li>"
            "<li><b>Material colour.</b> Glass and stone are coloured through their body, not painted on the surface. They do not fade in sunlight and they can be scrubbed, soaked and frozen without changing.</li>"
            "</ul>",
            "<p>That is why mosaic art survives outdoors, in pools, in bathrooms and in hotel lobbies where paint, print and vinyl all fail within a decade.</p>"),
        sec("The forms mosaic art takes here",
            table(["Form", "What it suits", "Typical size", "Examples"], [
                ("<a href=\"/mosaic-murals/\">Mural</a>", "A whole wall as one picture or landscape", "2&ndash;12&nbsp;m wide", "Lobbies, dining rooms, stairwells"),
                ("<a href=\"/mosaic-panel/\">Art panel</a>", "A framed composition hung or set into a wall", "0.5&ndash;2&nbsp;m", "Above a sideboard, in a niche, behind a bed"),
                ("<a href=\"/mosaic-medallion/\">Medallion</a>", "A round or oval centrepiece", "0.6&ndash;3&nbsp;m diameter", "Floor centres, ceilings, entry halls"),
                ("<a href=\"/custom-mosaic-wall-art/\">Wall art</a>", "Bespoke artwork to your own image", "Any", "Portraits, logos, maps, abstracts"),
                ("<a href=\"/mosaic-from-photo/\">Mosaic picture</a>", "A photograph translated into tessera", "0.4&ndash;2&nbsp;m", "Portraits, houses, weddings, pets"),
                ("<a href=\"/3d-mosaic-tile/\">Relief work</a>", "Sculpted or undulating mosaic surfaces", "Site-specific", "Feature walls, bar fronts, columns"),
                ("<a href=\"/mosaic-floor/\">Floor inlay</a>", "Mosaic as part of a stone or timber floor", "Site-specific", "Thresholds, borders, hall centres"),
            ]),
            "<p>Beyond the catalogue, most of what leaves the workshop is commissioned: a customer sends a painting, a photograph, a fabric swatch or simply a description of the room, and we compose to it.</p>"),
        sec("Handmade and handcut &mdash; the difference you can see",
            "<p>There are three ways to make a mosaic-looking surface, and they are not equivalent:</p>",
            "<ul>"
            "<li><b>Printed tile or wallpaper</b> &mdash; cheapest, flat, fades, cannot be repaired, obvious at two metres.</li>"
            "<li><b>Machine-cut mosaic</b> &mdash; uniform squares in a rigid grid. Reads well as a geometric field; breaks into a staircase on every curve, eyelid and letterform.</li>"
            "<li><b>Handcut mosaic</b> &mdash; each tessera cut individually to follow the drawing. Costs more in labour, and it is the only one of the three that holds a face or a line.</li>"
            "</ul>",
            "<p>Our murals are handcut. A 3&nbsp;m &times; 2.4&nbsp;m piece typically contains 12,000&ndash;18,000 tesserae, each cut and placed by a craftsman who has done it for years. If a piece is damaged in ten years, that same workshop can re-cut the affected area &mdash; which is not true of anything printed.</p>"),
        sec("How a commission works",
            "<ol>"
            "<li><b>Send the source.</b> An image, a painting, a photograph of the wall, or a description. Wall dimensions and viewing distance are the two facts we need first.</li>"
            "<li><b>Free proof.</b> We render your design in mosaic at the proposed tessera size, so you can judge detail before anything is cut. No charge, no obligation.</li>"
            "<li><b>Fixed quote.</b> Price, material specification, sectioning plan and a dated production programme.</li>"
            "<li><b>Production.</b> Four to seven weeks from proof approval, depending on size and tessera size.</li>"
            "<li><b>Crating and shipping.</b> Numbered sections, laying drawing, installation notes, FOB, CIF or DDP.</li>"
            "</ol>",
            '<div class="callout"><p><b>Where to start if you are unsure:</b> send a photograph of the room and the wall measurement. We will suggest a subject, a format and a tessera size that suits the viewing distance &mdash; and tell you honestly if a smaller piece would look better.</p></div>'),
        sec("Buying from the collection, or commissioning",
            "<p>Everything in the <a href=\"/gallery/\">gallery</a> is available to order, re-scaled to your wall and re-coloured to your palette. These are not one-off pieces: the design is ours, the cutting is by hand, so a reproduction is faithful in composition and individual in surface.</p>",
            "<p>If you want a piece that exists nowhere else, that is a commission &mdash; and it usually costs less than people expect, because the price is driven by tessera size and detail density rather than by exclusivity. Read <a href=\"/mosaic-mural-cost/\">what a handcut mosaic costs</a> for the factors that move the number.</p>"),
    ),
    faqs=[
        ("Is mosaic art different from mosaic tile?",
         "Mosaic tile is a building material sold by the square metre in repeating patterns. Mosaic art is composed: the tesserae change size and direction to follow a drawing, and the piece is made for one wall. We produce both, and an art panel can be supplied as tile on mesh if your installer prefers it."),
        ("Can I hang a mosaic like a picture?",
         "Yes, on a panel. We can mount the mosaic on a lightweight honeycomb or marine-ply backing with a hanging cleat, so a 90&nbsp;cm piece weighs little more than a framed painting. For larger work on a wall, direct adhesion or mechanical fixing is better and we will specify it."),
        ("How much does a handmade mosaic cost?",
         "It is priced by hand-time, not by area: tessera size, detail density and material matter more than square metres. Send the wall size and the design and we will give a fixed figure with a free proof. There is no charge for the quote and no obligation."),
        ("Can mosaic art go outdoors?",
         "Yes. Vitreous glass, smalti and natural stone are frost-resistant and UV-stable. For exterior work we specify a freeze-thaw-rated adhesive, an epoxy or sealed grout, and a movement joint at the perimeter. Avoid gold-leaf glass in permanently wet exterior positions."),
        ("How is a large piece shipped without breaking?",
         "Murals are cut into sections sized for transport and access, face-mounted or mesh-mounted, then crated vertically with foam interleaves. Each crate carries a setting-out drawing so the installer knows exactly where section 3 sits on the wall."),
    ],
    schema_extra=[SERVICE_SCHEMA("Mosaic Art Commission",
                                 "Handmade mosaic art: handcut murals, wall art, medallions and panels in glass, stone and smalti, commissioned from a Foshan studio.",
                                 DOMAIN + "/mosaic-art/", DOMAIN + "/images/artmurals/am_04.jpg")],
))
