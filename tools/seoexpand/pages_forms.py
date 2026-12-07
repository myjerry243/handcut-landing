# -*- coding: utf-8 -*-
"""SEO expansion — shape / format pages (6) + application pages (3)."""
from common import sec, table, gal_section, faq_section, rel_section, img, SERVICE_SCHEMA, DOMAIN

PAGES = []

# ------------------------------------------------------------ mosaic medallion
PAGES.append(dict(
    slug="mosaic-medallion",
    crumbs="Mosaic Medallions",
    title="Mosaic Medallions &mdash; Marble, Stone and Glass Floor Inlays",
    desc="Custom mosaic medallions in marble, stone and glass for floors, ceilings and wall plaques. Waterjet or handcut, 0.6-3 m diameter, made to your drawing in Foshan.",
    h1="Mosaic Medallions",
    lede="A medallion is the oldest trick in architectural mosaic: put a circle on the floor and the whole room organises itself around it. We make them in marble, stone and glass, from 600&nbsp;mm across to three metres.",
    body=(
        sec("What a medallion has to solve before it is beautiful",
            "<p>A floor medallion is a piece of engineering disguised as decoration. Four things have to be right before the design matters at all:</p>",
            "<ul>"
            "<li><b>Finished floor height.</b> The medallion has to sit flush with the surrounding stone or timber. We cut to the build-up you give us &mdash; typically 8&ndash;12&nbsp;mm total, including adhesive.</li>"
            "<li><b>Substrate and movement.</b> Mosaic is rigid; the floor around it is not. The medallion sits on a decoupling membrane with a movement joint at its perimeter, or it will crack along the bond line.</li>"
            "<li><b>Orientation.</b> The design has an entrance side. Tell us which door the viewer comes through and we orient the composition to it.</li>"
            "<li><b>Geometry.</b> A circle has to be a circle. Tesserae are laid to concentric setting-out rings, not to a grid, or the edge shows a visible scallop.</li>"
            "</ul>",
            '<div class="callout"><p><b>Send a plan, not just a photo.</b> A dimensioned floor plan with the medallion position marked saves a round of questions and lets us pre-plan the border where mosaic meets stone.</p></div>'),
        sec("Waterjet or handcut &mdash; and why we use both",
            table(["", "Waterjet medallion", "Handcut medallion"], [
                ("Geometry", "CAD-exact curves and radii", "Curves follow the arc with hand-cut tesserae"),
                ("Best for", "Concentric rings, guilloche, precise geometry", "Figurative centres, classical borders, organic forms"),
                ("Tessera size", "Typically 10&ndash;20&nbsp;mm or shaped pieces", "10&ndash;15&nbsp;mm, individually cut"),
                ("Lead time", "3&ndash;5 weeks", "5&ndash;9 weeks"),
                ("Reproduction", "Repeatable exactly", "Each one is individual"),
                ("Cost driver", "Cutting time and material waste", "Hand-time per tessera"),
            ]),
            "<p>Most of our medallions mix the two: a waterjet outer ring for a true circle and a crisp border, a handcut figurative centre where a machine edge would look dead. If you have a CAD file, send it; if you have a photograph of a floor you like, send that instead and we will draw it.</p>"),
        sec("Sizes, materials and situations",
            "<p><b>Entry hall, 1.2&ndash;2&nbsp;m.</b> The classic. Marble field, contrasting border, a figurative or geometric centre. Seen from standing height, so detail density matters.</p>",
            "<p><b>Bathroom or spa floor, 0.6&ndash;1.2&nbsp;m.</b> Glass or marble, with a matte or honed finish for slip resistance. In a wet area specify an epoxy grout and a waterproof substrate.</p>",
            "<p><b>Ceiling rose, 0.6&ndash;1.5&nbsp;m.</b> Glass, lighter in weight, mounted on a substrate with mechanical fixing as well as adhesive. Gold smalti reads spectacularly from below.</p>",
            "<p><b>Wall plaque, 0.4&ndash;1&nbsp;m.</b> A medallion does not have to be walked on. Mounted on a panel with a hanging cleat, it becomes wall art with a classical frame built in.</p>",
            "<p><b>Hotel lobby, 2&ndash;3&nbsp;m.</b> Sectioned into quarter or half circles for transport, with a setting-out drawing and numbered sections.</p>"),
        sec("Installation sequence",
            "<ol>"
            "<li>Set out the centre point and check the surrounding floor is level to 2&nbsp;mm over 2&nbsp;m.</li>"
            "<li>Prime and, on suspended floors, lay a decoupling membrane.</li>"
            "<li>Dry-lay the sections to confirm orientation and that the circle is true.</li>"
            "<li>Fix with a flexible, white cement-based adhesive, working from the centre outward.</li>"
            "<li>Grout with a fine grout matched to the stone; seal stone medallions before and after grouting.</li>"
            "<li>Leave a 3&nbsp;mm movement joint at the perimeter and fill it with a flexible sealant, not grout.</li>"
            "</ol>"),
    ),
    faqs=[
        ("How large can a mosaic medallion be?",
         "Up to about 3&nbsp;m in diameter as a single composition, supplied in numbered sections. Larger floors are usually better handled as a medallion plus a field and border, because access and weight become the constraint rather than design."),
        ("Can you copy a medallion from a photograph?",
         "Yes. Send the photograph plus the finished diameter, and we will redraw it to your size and send a proof for approval before cutting. Historic patterns, hotel floors and tile-catalogue designs are all reproducible."),
        ("What material is best for a floor medallion?",
         "Marble and stone for interior floors, honed rather than polished so it is not slippery. Porcelain where budget or traffic is the priority. Glass works on walls and ceilings; on floors it is possible but the grout joint and slip resistance need attention."),
        ("How much does a mosaic medallion cost?",
         "It is priced by diameter, tessera size, material and how much of it is handcut rather than waterjet. A 1.2&nbsp;m marble medallion with a simple border is a very different number from a 2&nbsp;m figurative piece in smalti. Send the drawing and diameter for a fixed quote."),
    ],
    schema_extra=[SERVICE_SCHEMA("Mosaic Medallions",
                                 "Custom mosaic medallions in marble, stone and glass for floors, ceilings and wall plaques, waterjet or handcut.",
                                 DOMAIN + "/mosaic-medallion/", DOMAIN + "/images/artmurals/am_17.jpg")],
))

# --------------------------------------------------------------- mosaic panel
PAGES.append(dict(
    slug="mosaic-panel",
    crumbs="Mosaic Panels",
    title="Mosaic Panels &mdash; Handmade Art Panels for Walls and Niches",
    desc="Handmade mosaic panels in glass, stone and smalti, supplied mesh-mounted or pre-assembled on a lightweight backing. Custom sizes for walls, niches and joinery.",
    h1="Mosaic Panels",
    lede="A mosaic panel is mosaic that arrives ready to hang or ready to fix &mdash; pre-assembled, squared, and sized to a wall, a niche or a piece of joinery rather than to a tiling module.",
    body=(
        sec("Three ways a panel is delivered",
            "<table><thead><tr><th>Format</th><th>What arrives</th><th>Best for</th></tr></thead><tbody>"
            "<tr><td>Mesh-mounted</td><td>Flexible sheets, tesserae face-up, laid like large-format mosaic</td><td>Direct fixing to a prepared wall by a tiler</td></tr>"
            "<tr><td>Pre-assembled panel</td><td>Whole composition mounted on a rigid backing, squared and edge-finished</td><td>Niches, joinery, curved walls, fast site programmes</td></tr>"
            "<tr><td>Hanging panel</td><td>Mosaic on honeycomb or marine ply with a cleat</td><td>Rented spaces, movable art, walls that cannot be tiled</td></tr>"
            "</tbody></table>",
            "<p>The choice is usually about who is installing and how much time the site has. A tiler can fix mesh-mounted work anywhere. A pre-assembled panel needs only a flat wall and a fixing kit, which matters in a hotel refurbishment where the tiling crew has gone home.</p>"),
        sec("Sizing a panel to a space",
            "<p>Panels work hardest where a wall has an awkward proportion. Some formats that come up again and again:</p>",
            "<ul>"
            "<li><b>Above a sideboard or console</b> &mdash; a horizontal panel, typically 1.2&ndash;1.8&nbsp;m wide, set 100&nbsp;mm above the furniture.</li>"
            "<li><b>Behind a bed</b> &mdash; a wide panel or a triptych of three, sized to the bed width plus 200&nbsp;mm each side.</li>"
            "<li><b>In a niche or alcove</b> &mdash; the panel is cut to the opening, including reveals, so no cut edges are visible.</li>"
            "<li><b>Shower niche and vanity splash</b> &mdash; small panels, waterproof, with the mosaic returning into the reveal.</li>"
            "<li><b>Stair riser or lift door surround</b> &mdash; narrow, tall panels where a mural would not fit.</li>"
            "</ul>"),
        sec("Edges, corners and reveals",
            "<p>The difference between an amateur mosaic panel and a professional one is nearly always the edge. Options we finish to:</p>",
            "<ul>"
            "<li><b>Square-cut and polished stone border</b> &mdash; the classical solution, and the most forgiving.</li>"
            "<li><b>Returned mosaic</b> &mdash; tesserae wrapped around the edge of the panel, so the material reads as solid.</li>"
            "<li><b>Metal or brass trim</b> &mdash; a thin profile that frames the piece and hides the substrate.</li>"
            "<li><b>Grouted flush</b> &mdash; for panels set into a wall where the surrounding finish continues to the edge.</li>"
            "</ul>",
            "<p>Tell us what the panel meets &mdash; plaster, stone, joinery, glass &mdash; and we will detail the edge to suit it rather than leaving it to the installer.</p>"),
        sec("Materials",
            "<p>Panels are made in the same materials as our murals: <a href=\"/glass-mosaic/\">vitreous glass</a>, <a href=\"/smalti-mosaic/\">smalti and gold smalti</a>, <a href=\"/marble-mosaic/\">marble</a> and <a href=\"/stone-mosaic/\">natural stone</a>, with <a href=\"/shell-mosaic/\">shell</a> and <a href=\"/metal-mosaic/\">metal</a> for accents. For a bathroom or a spa, glass and stone are the durable pair; for a dry interior wall, shell and gold smalti give the most reflection.</p>"),
    ),
    faqs=[
        ("Can a mosaic panel be hung like a painting?",
         "Yes. Mounted on an aluminium honeycomb or marine-ply backing with a French cleat, a 1&nbsp;m panel weighs roughly 15&ndash;20&nbsp;kg and hangs on a standard wall fixing. We supply the cleat and the weight with the panel."),
        ("What is the largest single mosaic panel you can make?",
         "Roughly 1.5&times;2.5&nbsp;m as a rigid pre-assembled panel, limited by transport and handling. Anything larger is supplied as mesh-mounted sections with a setting-out drawing."),
        ("Are panels suitable for a bathroom?",
         "Yes, in glass or stone with a waterproof backing and an epoxy grout. The panel itself is non-porous; the risk is always behind it, so the wall needs tanking like any wet area."),
        ("Can you match a panel to existing tiles or a fabric?",
         "Yes. Send a photograph of the tile or a fabric swatch in daylight. We build a tessera palette against it and send photographs of the proposed mix before cutting."),
    ],
    schema_extra=[SERVICE_SCHEMA("Mosaic Panels",
                                 "Handmade mosaic panels supplied mesh-mounted, pre-assembled or hanging, in glass, stone, smalti, shell and metal.",
                                 DOMAIN + "/mosaic-panel/", DOMAIN + "/images/artmurals/am_19.jpg")],
))

# --------------------------------------------------------------- 3D mosaic tile
PAGES.append(dict(
    slug="3d-mosaic-tile",
    crumbs="3D Mosaic Tile",
    title="3D Mosaic Tile &mdash; Relief and Sculpted Mosaic Surfaces",
    desc="3D mosaic tile with carved, undulating and relief surfaces in stone, glass and porcelain. Bespoke sculpted mosaic feature walls and bar fronts, made to order.",
    h1="3D Mosaic Tile",
    lede="Three-dimensional mosaic is what happens when the surface stops being flat: tesserae set at different depths, carved stone ribs, undulating fields that throw shadows across themselves. It is the most direct way to give a wall texture without pattern.",
    body=(
        sec("The four ways to build relief into mosaic",
            table(["Technique", "How it is made", "Effect"], [
                ("Depth-set tesserae", "Individual pieces set proud or recessed by 1&ndash;4&nbsp;mm", "Subtle shimmer; shadows move with the light"),
                ("Carved stone mosaic", "Stone pieces cut to a profile, or a carved panel inlaid with mosaic", "Strong directional shadow; architectural"),
                ("Undulating field", "Substrate built up in waves before setting", "Large-scale movement across a wall"),
                ("Sculpted relief", "Mosaic over a carved former, figures or foliage in relief", "Sculptural; reads from across a room"),
            ]),
            "<p>Depth-set tesserae is the technique most clients actually want when they ask for 3D mosaic: the wall stays essentially flat, but the surface has enough variation to catch raking light and change through the day. It is also the cheapest of the four, because it needs no former or carving.</p>"),
        sec("Where 3D mosaic earns its place",
            "<p><b>Bar fronts and reception desks.</b> Raking light from a back bar or a pendant washes across depth-set mosaic and makes it read as moving water. It is the single most effective place for the technique.</p>",
            "<p><b>Feature walls in dark rooms.</b> A relief surface holds shadow where a flat wall would disappear. In a restaurant or a corridor with low lighting, texture does more than colour.</p>",
            "<p><b>Exterior facades.</b> Undulating mosaic on an exterior wall catches sun all day and is self-cleaning in rain. Stone and vitreous glass are both suitable; porcelain is the budget option.</p>",
            "<p><b>Fireplace surrounds.</b> Carved stone mosaic around a firebox is non-combustible and gains depth from the firelight. Keep glass out of the direct flame zone.</p>"),
        sec("What decides the price",
            "<ul>"
            "<li><b>Depth variation</b> &mdash; a 1&nbsp;mm variation is fast; a 10&nbsp;mm sculpted relief is slow.</li>"
            "<li><b>Former or substrate work</b> &mdash; any undulating or sculpted surface needs a built substrate, which is priced as a separate item.</li>"
            "<li><b>Material</b> &mdash; stone and porcelain are easier to build up; glass and smalti need more care at the joints.</li>"
            "<li><b>Grout</b> &mdash; deep relief consumes far more grout and takes longer to clean back. Epoxy grout in a deep relief is a specialist job.</li>"
            "</ul>",
            '<div class="callout"><p><b>Practical note:</b> anything deeper than about 6&nbsp;mm collects dust on the top edges of the relief. That is fine on a bar front at hand height where it gets wiped; on a 6&nbsp;m wall it becomes a maintenance item. We will say so before you commit.</p></div>'),
        sec("How to brief it",
            "<p>Send a photograph of the wall with the light source marked, the viewing distance, and a reference image for the texture you have in mind. Rough is fine &mdash; a sketch of the relief direction is more useful than a rendered image. We return a section drawing showing the depth profile and a sample board of the actual tesserae at the proposed depth.</p>"),
    ),
    faqs=[
        ("What is 3D mosaic tile?",
         "Mosaic where the surface is deliberately not flat: tesserae set at different depths, a carved stone face, or an undulating substrate under the mosaic. The relief catches light and shadow, so the wall reads as texture rather than pattern."),
        ("Can 3D mosaic be used in a bathroom or wet area?",
         "Yes, but the relief must be designed so water does not sit in it. We keep wet-area relief shallow, slope the setting beds, and specify epoxy grout. Deep sculpted relief belongs on dry walls."),
        ("Will it be hard to clean?",
         "Shallow depth-set mosaic cleans like ordinary mosaic. Anything over 6&nbsp;mm deep collects dust on upward-facing edges and needs a brush nozzle on a vacuum or a soft brush. We will advise based on the depth you choose."),
        ("Do you make a sample before the full panel?",
         "Yes. For 3D work we always produce a physical sample board &mdash; typically 300&times;300&nbsp;mm at the specified depth &mdash; for sign-off before production. It is charged at cost and credited against the order."),
    ],
    schema_extra=[SERVICE_SCHEMA("3D Mosaic Tile",
                                 "3D mosaic tile with depth-set tesserae, carved stone and undulating relief surfaces for feature walls and bar fronts.",
                                 DOMAIN + "/3d-mosaic-tile/", DOMAIN + "/images/artmurals/am_15.jpg")],
))

# --------------------------------------------------------------- hexagon mosaic
PAGES.append(dict(
    slug="hexagon-mosaic",
    crumbs="Hexagon Mosaic",
    title="Hexagon Mosaic Tiles &mdash; 2, 3 and 4 Inch Hex Tiles",
    desc="Hexagon mosaic tiles in porcelain, marble, glass and metal. 25-100 mm hexagons on mesh sheets for bathroom floors, kitchen walls and pool surrounds.",
    h1="Hexagon Mosaic Tiles",
    lede="The hexagon has one practical advantage over every other mosaic shape: it tiles a plane with no straight-line grid, so a floor reads as a field of cells rather than a set of joints. It is also, at the moment, the most requested shape we cut.",
    body=(
        sec("Sizes and what each one does",
            table(["Hexagon size", "Look", "Best use"], [
                ("25&nbsp;mm (1&Prime;)", "Fine, jewel-like, high joint density", "Shower floors, small bathrooms, feature niches"),
                ("50&nbsp;mm (2&Prime;)", "The all-rounder", "Bathroom floors, kitchen walls, pool surrounds"),
                ("75&nbsp;mm (3&Prime;)", "Calmer, fewer joints", "Larger floors, hallways, retail"),
                ("100&nbsp;mm (4&Prime;)", "Architectural, almost a field tile", "Open floors, exterior paving"),
            ]),
            "<p>Joint width is the other variable and it changes the design more than people expect. A 1&nbsp;mm joint in a 25&nbsp;mm hexagon makes the shape read as a solid mosaic sheet; a 3&nbsp;mm joint in a 100&nbsp;mm hexagon makes the pattern read as individual tiles. Contrasting grout amplifies the geometry; matched grout dissolves it.</p>"),
        sec("Materials",
            "<ul>"
            "<li><b>Porcelain</b> &mdash; the volume choice: frost-proof, PEI IV&ndash;V, works inside, outside and in pools.</li>"
            "<li><b>Marble</b> &mdash; honed hexagons in Carrara, Nero, Calacatta-style veined stone. The classic bathroom floor.</li>"
            "<li><b>Glass</b> &mdash; for pool interiors and wet walls, where the colour has to hold against chlorine.</li>"
            "<li><b>Metal</b> &mdash; stainless and brass hexagons for bar fronts and splashbacks.</li>"
            "</ul>",
            "<p>Hexagons are supplied on mesh sheets, normally 300&times;300&nbsp;mm. Because the sheet edge cuts through the pattern, installation needs a border, a cut course or an accept-that-the-edge-is-cut decision &mdash; we can supply a matching half-tile border or a stone pencil to close the field cleanly.</p>"),
        sec("Where hexagon mosaic works best",
            "<p><b>Bathroom and shower floors.</b> The small hexagon with a 3&nbsp;mm joint is the most forgiving floor on a slightly out-of-level substrate, and it grips underfoot when wet. This is the format's home ground.</p>",
            "<p><b>Kitchen walls and splashbacks.</b> A hexagon field behind a hob or up a full wall gives a kitchen a surface with no obvious grid, which suits both period and modern schemes.</p>",
            "<p><b>Pool interiors and surrounds.</b> Porcelain or glass hexagons on the pool floor read beautifully underwater and can follow a freeform edge where large tiles cannot.</p>",
            "<p><b>Exterior and garden.</b> Frost-proof porcelain hexagons in a matte finish make a sheltered patio or entrance floor that does not look like paving.</p>"),
        sec("Installation notes",
            "<ul>"
            "<li>Use a 6&nbsp;mm or 8&nbsp;mm notched trowel and check coverage &mdash; hexagons are notorious for voids behind the sheet centre.</li>"
            "<li>Work in small areas and clean the joints as you go; grout that skins in a hexagon field is slow to remove.</li>"
            "<li>On floors, use a matte finish and a fine grout; polished hexagons in a wet area are a slip risk regardless of the shape.</li>"
            "<li>Plan the perimeter before starting. A cut hexagon at the wall looks intentional; a sliver does not.</li>"
            "</ul>"),
    ),
    faqs=[
        ("What size hexagon mosaic is most popular?",
         "50&nbsp;mm (2 inch) for bathroom floors and kitchen walls, and 25&nbsp;mm for shower floors where extra grip matters. 75&ndash;100&nbsp;mm is used where the pattern should read calmer at a distance."),
        ("Can hexagon mosaic go in a shower floor?",
         "Yes &mdash; it is one of the best formats for it. Use a matte porcelain or honed stone, a 2&ndash;3&nbsp;mm joint, epoxy grout and a correctly sloped substrate. The small format follows the fall to the drain better than large tiles."),
        ("How do you finish the edge of a hexagon field?",
         "Three options: a cut course with a matching grout, a stone or metal border profile, or a border of square or pencil tiles that closes the geometry deliberately. We supply matching borders with the order if you tell us the perimeter dimensions."),
        ("Do you make hexagon mosaic in marble?",
         "Yes, in honed marble from 25&nbsp;mm to 75&nbsp;mm, mesh-mounted. Honed rather than polished for floors, and sealed before and after grouting."),
    ],
    schema_extra=[SERVICE_SCHEMA("Hexagon Mosaic Tiles",
                                 "Hexagon mosaic tiles in porcelain, marble, glass and metal, 25-100 mm, mesh-mounted for floors, walls and pools.",
                                 DOMAIN + "/hexagon-mosaic/", DOMAIN + "/images/artmurals/am_16.jpg")],
))

# --------------------------------------------------------------- kitkat mosaic
PAGES.append(dict(
    slug="kitkat-mosaic",
    crumbs="Kit Kat Mosaic",
    title="Kit Kat Mosaic Tiles &mdash; Finger and Stack Bond Mosaic",
    desc="Kit kat mosaic tiles (finger mosaic) in porcelain, glass, marble and metal. 25x100 mm and 20x80 mm strips, stack bonded for kitchens, bars and feature walls.",
    h1="Kit Kat Mosaic Tiles",
    lede="Kit kat mosaic &mdash; also sold as finger tile, stack bond or battens &mdash; is the small rectangular strip format that has quietly replaced the subway tile in kitchens and bars. Long, narrow and set in a stack, it reads as texture rather than pattern.",
    body=(
        sec("What &ldquo;kit kat&rdquo; refers to",
            "<p>The name comes from the shape: a long thin rectangle, roughly 25&times;100&nbsp;mm, stacked in horizontal courses with the joints aligned rather than staggered. It is a format, not a brand, and it is sold under several names &mdash; kit kat, finger, stick, stack bond, batten. If a specification calls for 25&times;100&nbsp;mm stacked mosaic, this is that product.</p>",
            table(["Format", "Proportion", "Look"], [
                ("20&times;80&nbsp;mm", "1:4", "Fine, close-set, almost a ribbed surface"),
                ("25&times;100&nbsp;mm", "1:4", "The standard kit kat proportion"),
                ("30&times;150&nbsp;mm", "1:5", "Longer line, fewer vertical joints"),
                ("50&times;150&nbsp;mm", "1:3", "Chunkier, closer to a small field tile"),
            ]),
            "<p>Thickness is usually 8&nbsp;mm, with a 2&nbsp;mm joint. The joint is deliberately tight: kit kat is about the rhythm of the strip, and a wide joint breaks it.</p>"),
        sec("Stack bond or staggered",
            "<p>Stack bond (joints aligned) gives a calm, architectural grid of vertical lines. Staggered or running bond gives a more traditional, brick-like wall. In a small room, stack bond makes the wall look taller; in a long room, it makes it look longer.</p>",
            "<p>Vertical setting is the third option and the most dramatic &mdash; strips running floor to ceiling, which exaggerates height and works particularly well behind a bar or in a narrow powder room.</p>"),
        sec("Materials and where each belongs",
            "<table><thead><tr><th>Material</th><th>Where it works</th><th>Watch out for</th></tr></thead><tbody>"
            "<tr><td>Porcelain</td><td>Kitchen walls, bathrooms, exteriors in frost-proof grades</td><td>Limited through-body colours</td></tr>"
            "<tr><td>Glass</td><td>Pool interiors, wet walls, colour-led schemes</td><td>White adhesive only; grey dulls the colour</td></tr>"
            "<tr><td>Marble</td><td>Bathroom walls, vanity splashbacks, fireplace surrounds</td><td>Acid etching; seal before and after grouting</td></tr>"
            "<tr><td>Metal</td><td>Bar fronts, kitchen splashbacks, columns</td><td>Acid-cure silicone attacks brass and copper</td></tr>"
            "</tbody></table>",
            "<p>Kit kat in a kitchen is usually specified behind a hob or across a full wall run. In a bathroom it works on the vanity wall and inside a shower, provided the material is glass, porcelain or sealed stone.</p>"),
        sec("Installation: where kit kat goes wrong",
            "<ul>"
            "<li><b>Wandering courses.</b> Stack bond shows every millimetre of drift over a 3&nbsp;m run. Set out from the centre, use spacers, and check level every course rather than every metre.</li>"
            "<li><b>Lippage.</b> Long thin tiles telegraph substrate unevenness. Skim the wall flat first; do not rely on adhesive to level it.</li>"
            "<li><b>Grout haze.</b> With a 2&nbsp;mm joint, haze in the strip face is hard to remove once cured. Clean as you go, in small areas.</li>"
            "<li><b>Cut edges at corners.</b> Use an external corner profile or mitre the strips &mdash; a butt joint with a grout line at an outside corner chips.</li>"
            "</ul>"),
        sec("Ordering",
            "<p>Sheets are 300&times;300&nbsp;mm on mesh, roughly 30 strips per sheet at 25&times;100&nbsp;mm. Minimum order 20&ndash;50&nbsp;m&sup2; per colourway for standard production; smaller quantities for samples. We cut kit kat in custom lengths and thicknesses for projects where the standard proportion is not right.</p>"),
    ),
    faqs=[
        ("Is kit kat mosaic the same as finger tile?",
         "Yes. Kit kat, finger tile, stick mosaic, stack bond and batten tile all describe the same small rectangular strip format, typically 25&times;100&nbsp;mm, set with aligned joints."),
        ("Can kit kat mosaic be used in a shower?",
         "Yes, in glass, porcelain or sealed marble, with epoxy grout and a properly tanked substrate. The tight 2&nbsp;mm joint means the grout has to be applied carefully and cleaned as you go."),
        ("Should kit kat be stacked or staggered?",
         "Stack bond for a modern, architectural look with continuous vertical lines; staggered for a softer, more traditional wall. Stack bond is less forgiving to install because any drift is visible over a long run."),
        ("Do you make kit kat in custom colours?",
         "Yes, in glass and porcelain from 50&nbsp;m&sup2; per colour, and in marble by slab selection. Send a reference and we will produce a sample board before production."),
    ],
    schema_extra=[SERVICE_SCHEMA("Kit Kat Mosaic Tiles",
                                 "Kit kat (finger) mosaic tiles in porcelain, glass, marble and metal, 20x80 to 50x150 mm, stack bonded.",
                                 DOMAIN + "/kitkat-mosaic/", DOMAIN + "/images/backsplash/bs_09_scaleblue.jpg")],
))

# ------------------------------------------------------------ penny round
PAGES.append(dict(
    slug="penny-round-mosaic",
    crumbs="Penny Round Mosaic",
    title="Penny Round Mosaic Tiles &mdash; 19 to 25 mm Round Mosaic",
    desc="Penny round mosaic tiles in porcelain, glass, marble and metal. 19-25 mm circles on mesh sheets for shower floors, bathroom walls and retro kitchen schemes.",
    h1="Penny Round Mosaic Tiles",
    lede="Penny round is the smallest format we supply and the most forgiving underfoot: a field of 19&ndash;25&nbsp;mm circles with dense joints, which is exactly what a wet floor needs. It is also the fastest way to give a room a period feel.",
    body=(
        sec("Sizes and sheet formats",
            table(["Diameter", "Character", "Typical use"], [
                ("19&nbsp;mm (&frac34;&Prime;)", "Very fine, high joint ratio, maximum grip", "Shower floors, steam rooms, spa floors"),
                ("23&nbsp;mm", "The standard penny", "Bathroom floors, kitchen walls, pool surrounds"),
                ("25&nbsp;mm (1&Prime;)", "Slightly calmer, easier to keep clean", "Larger floors, commercial bathrooms"),
                ("Hexagon-adjacent rounds", "Circles set in a hex packing", "Feature panels, retro schemes"),
            ]),
            "<p>Pennies are supplied on mesh, normally 300&times;300&nbsp;mm, either dot-mounted (each circle glued at its centre, so the sheet flexes) or fully mesh-backed. Dot mounting is what allows penny round to follow a shower floor's slope to the drain without lippage &mdash; ask for it on any curved or sloping surface.</p>"),
        sec("Why penny round is the default shower floor",
            "<ul>"
            "<li><b>Joint density.</b> More grout line per square metre than any other format, which is what provides grip when wet.</li>"
            "<li><b>Flexibility.</b> The small units and dot mounting let the field follow a fall to the drain without cutting tiny wedges.</li>"
            "<li><b>Cut tolerance.</b> A cut penny at the perimeter is far less visible than a cut large tile.</li>"
            "<li><b>Repair.</b> A damaged area can be lifted and re-set without replacing a whole field.</li>"
            "</ul>",
            "<p>For a shower floor specify a matte porcelain or honed stone, a 2&nbsp;mm joint, epoxy grout, and a slip rating appropriate to the specification you are working to &mdash; typically R11 or a barefoot-class rating for commercial wet areas.</p>"),
        sec("Where else it works",
            "<p><b>Kitchen walls and splashbacks.</b> A penny field behind a hob, often in a single saturated colour, is a period reference that still looks current.</p>",
            "<p><b>Bathroom walls and vanity splashbacks.</b> Small format on a wall makes a compact bathroom feel deliberate rather than cramped.</p>",
            "<p><b>Pool interiors.</b> Glass pennies in a pool read beautifully underwater, and the joint density helps with grip on steps and the shallow end.</p>",
            "<p><b>Bar fronts and counter faces.</b> Metal or glass pennies on a bar face catch light from below and read as a textured surface rather than a pattern.</p>",
            "<p>Where it does not belong: a large floor in a public building. The joint density that gives grip also collects dirt, and cleaning a 200&nbsp;m&sup2; penny floor is a real maintenance cost. Use hexagon or a larger format there.</p>"),
        sec("Installation notes",
            "<ul>"
            "<li>Use a 4&nbsp;mm or 6&nbsp;mm trowel and a small notch &mdash; too much adhesive pushes through the joints.</li>"
            "<li>Press the sheet with a grout float, not a trowel, to bed it evenly.</li>"
            "<li>Check for voids at sheet edges; pennies show lippage immediately.</li>"
            "<li>Grout with a fine grout and a soft rubber float, then clean before it skins.</li>"
            "</ul>"),
    ),
    faqs=[
        ("What is the difference between penny round and hexagon mosaic?",
         "Both are small-format floor mosaics. Pennies are circular with a denser joint pattern and a softer, retro look; hexagons tile without a straight grid and read more geometric. Pennies are more forgiving on a sloped shower floor, hexagons cover area faster."),
        ("Can penny round mosaic be used on a shower floor?",
         "Yes &mdash; it is the most common choice. Specify dot-mounted sheets so the mosaic follows the fall to the drain, a matte finish, a 2&nbsp;mm joint and epoxy grout."),
        ("Is penny round hard to clean?",
         "It has more grout line than any other format, so it needs more attention than a large tile. Epoxy grout and a sealed surface make it manageable; in a large commercial floor, the cleaning cost is a real consideration."),
        ("Do you supply penny round in marble?",
         "Yes, in honed marble at 23&ndash;25&nbsp;mm, dot-mounted on mesh. Honed rather than polished for floors, and sealed before and after grouting."),
    ],
    schema_extra=[SERVICE_SCHEMA("Penny Round Mosaic Tiles",
                                 "Penny round mosaic tiles in porcelain, glass, marble and metal, 19-25 mm, dot-mounted for shower floors and walls.",
                                 DOMAIN + "/penny-round-mosaic/", DOMAIN + "/images/pool/pp-04-bubble-tide-repeat.jpg")],
))

# --------------------------------------------------------------- mosaic floor
PAGES.append(dict(
    slug="mosaic-floor",
    crumbs="Mosaic Floors",
    title="Mosaic Floors &mdash; Inlays, Borders and Floor Medallions",
    desc="Mosaic floors, borders and medallions in marble, stone, porcelain and glass. Set flush with adjacent stone or timber, made to your plan in our Foshan factory.",
    h1="Mosaic Floors",
    lede="A mosaic floor is a different discipline from a mosaic wall: it has to be flat, level with whatever it meets, grip underfoot and survive being walked on for decades. Everything about the design follows from those four requirements.",
    body=(
        sec("Decide the height first, the design second",
            "<p>The single most common failure in a mosaic floor is a step or a lip where the mosaic meets the surrounding stone, timber or carpet. Mosaic is thin &mdash; 8&ndash;12&nbsp;mm including adhesive &mdash; so the substrate under it has to be built up to match the adjacent finished floor level.</p>",
            "<p>Give us the section through the floor: structural slab, screed or ply, underlay, adhesive, mosaic, and the finished level of the adjoining surface. We will cut the mosaic thickness to suit, and tell you what the builder needs to build up before we ship.</p>"),
        sec("Slip resistance and finish",
            table(["Finish", "Slip resistance", "Where"], [
                ("Polished marble", "Low &mdash; avoid when wet", "Dry formal interiors only"),
                ("Honed marble / stone", "R10&ndash;R11 typical", "Interior floors, bathrooms"),
                ("Split-face or tumbled stone", "High", "Exterior, pool surrounds, spa"),
                ("Matte porcelain", "R10&ndash;R11", "Wet areas, commercial"),
                ("Matte or textured glass", "R11 with a 2&ndash;3&nbsp;mm joint", "Showers, pool interiors"),
            ]),
            "<p>Gloss and polished finishes are for walls and ceilings. On a floor, the finish and the joint width together decide the grip &mdash; a small tessera with a 3&nbsp;mm joint is safer than a large polished one even in the same material.</p>"),
        sec("The forms a mosaic floor takes",
            "<ul>"
            "<li><b>Full mosaic floor</b> &mdash; the whole room in one tessera size and pattern. Rare outside bathrooms and pools, because of cost.</li>"
            "<li><b>Field with mosaic border</b> &mdash; stone or timber as the field, a mosaic band at the perimeter. The most economical way to get mosaic into a large room.</li>"
            "<li><b>Floor medallion</b> &mdash; a circular or oval centrepiece, usually marble. See <a href=\"/mosaic-medallion/\">mosaic medallions</a>.</li>"
            "<li><b>Inlay panel</b> &mdash; a rectangular mosaic composition set into a stone floor, often at a threshold or in front of a fireplace.</li>"
            "<li><b>Threshold and transition strips</b> &mdash; narrow mosaic bands where two floor materials meet.</li>"
            "</ul>"),
        sec("Build-up and installation",
            "<ol>"
            "<li>Confirm the finished floor levels and build the substrate to suit &mdash; 2&nbsp;mm tolerance over 2&nbsp;m.</li>"
            "<li>Prime; on timber or suspended floors, fix a decoupling or uncoupling membrane.</li>"
            "<li>Dry-lay borders and medallions to check setting-out and orientation before any adhesive is mixed.</li>"
            "<li>Fix with a flexible cement-based adhesive, back-buttering stone tesserae for full coverage.</li>"
            "<li>Seal stone before grouting; grout with a fine grout; seal again after curing.</li>"
            "<li>Leave a perimeter movement joint and fill it with flexible sealant.</li>"
            "<li>Keep the floor dry and unloaded for the adhesive's full cure period &mdash; usually 7 days for foot traffic in a domestic setting.</li>"
            "</ol>"),
    ),
    faqs=[
        ("How do you make a mosaic floor flush with the adjacent stone?",
         "By matching the total build-up. Send us the section through the floor and the finished level of the adjoining surface, and we cut the mosaic to the right thickness or specify a build-up for the substrate. Getting this wrong is the main cause of a lip at the edge."),
        ("Is mosaic suitable for a floor with underfloor heating?",
         "Yes, and it is one of the better finishes for it: the small units and the grout joints allow movement, and stone and porcelain conduct heat well. Use a flexible adhesive, a decoupling membrane over the heating elements, and do not switch the heating on until the adhesive has fully cured."),
        ("What is the most hard-wearing mosaic floor material?",
         "Porcelain for traffic, natural stone for lifespan, and glass only in wet areas where colour and grip matter more than abrasion resistance. For a commercial floor, porcelain in a matte finish with epoxy grout is the practical answer."),
        ("Can you supply a border to match an existing floor?",
         "Usually. Send a photograph of the existing stone or tile in daylight and the dimensions of the border run. We match the palette and cut the border to width, and can supply corners pre-mitred."),
    ],
    schema_extra=[SERVICE_SCHEMA("Mosaic Floors",
                                 "Mosaic floors, borders, inlays and medallions in marble, stone, porcelain and glass, set flush with adjacent floors.",
                                 DOMAIN + "/mosaic-floor/", DOMAIN + "/images/artmurals/am_16.jpg")],
))

# --------------------------------------------------------------- spa mosaic
PAGES.append(dict(
    slug="spa-mosaic",
    crumbs="Spa &amp; Hammam Mosaic",
    title="Spa and Hammam Mosaic &mdash; Steam-Proof Mosaic Design",
    desc="Spa, hammam and steam-room mosaic in glass, stone and gold smalti. Non-slip, steam-proof specifications with epoxy grout and anti-slip detailing, made to order.",
    h1="Spa &amp; Hammam Mosaic",
    lede="A spa is the harshest environment in a building: saturated air, hot and cold cycles, salt, chlorine and bare feet. Mosaic is the traditional answer and still the best one &mdash; provided the specification behind it is right.",
    body=(
        sec("What the environment does to materials",
            "<p>Steam rooms and hammams fail at the joints, not at the surface. Constant vapour drives into cementitious grout, the substrate moves with the heat cycle, and within a couple of years the grout line is where the problem shows. Three specification decisions prevent almost all of it:</p>",
            "<ul>"
            "<li><b>Tank the whole room</b> &mdash; floor, walls and ceiling, not just the wet zone.</li>"
            "<li><b>Epoxy grout everywhere</b> &mdash; effectively non-porous, and unaffected by the cleaning agents a spa uses.</li>"
            "<li><b>Decouple the substrate</b> &mdash; an uncoupling membrane between the screed and the mosaic absorbs the movement that hot-cold cycling creates.</li>"
            "</ul>",
            '<div class="callout"><p><b>Slope before you decorate.</b> A hammam floor needs a fall to the drain of about 1.5&ndash;2%, and the mosaic has to follow it. Set the falls in the screed, then cut to them &mdash; not the other way round.</p></div>'),
        sec("Design language that suits a spa",
            "<p><b>Water, not pictures.</b> Flowing currents, wave bands, lily pads, coral, bubbles. These read as movement in a still room and do not date the way a figurative mural can.</p>",
            "<p><b>Medallions on the floor.</b> A circular composition at the centre of a wet area, in matte stone, gives the room a focus and helps guests orient themselves in a space that is usually dim and steamy.</p>",
            "<p><b>Gold smalti on the ceiling.</b> The single most effective spa detail: gold glass overhead, lit indirectly, makes a steam room feel like a cistern chapel. It is also the safest place for gold, away from splash and cleaning chemicals.</p>",
            "<p><b>Dark fields, light accents.</b> Deep blue, green and charcoal fields hide water marks; pale accents show the light. The reverse is a maintenance problem.</p>"),
        sec("Materials ranking for wet, hot, barefoot spaces",
            table(["Material", "Verdict", "Reason"], [
                ("Glass, matte", "Best overall", "Non-porous, frost and steam proof, colour-fast, good grip at 2&ndash;3&nbsp;mm joints"),
                ("Gold smalti", "Excellent overhead", "Unaffected by steam; keep away from splash and chemicals"),
                ("Honed stone (basalt, slate)", "Good for floors", "Grip and coolness; needs sealing and a low-acid cleaning regime"),
                ("Marble", "Good, with care", "Acid cleaners and spa chemicals etch it; honed and sealed only"),
                ("Shell / mother-of-pearl", "Accent only", "Steam is fine, direct spray and abrasion are not"),
                ("Metal", "316 stainless only", "304 pits in a chlorinated spa environment"),
            ]),
            "<p>Most of our spa work mixes matte glass for the fields and floors with stone accents and a gold or pearl detail where the light falls.</p>"),
        sec("What we need to quote",
            "<p>A plan of the room with the drain positions, the ceiling height, the steam or water temperature regime, and the slip-rating standard the project is working to. From that we produce a specification note, a mosaic layout, and a fixed price with a production programme. For contract work we also supply a sample board with the exact tesserae and grout for sign-off.</p>"),
    ),
    faqs=[
        ("What mosaic is best for a steam room?",
         "Matte vitreous glass with epoxy grout, on a fully tanked and decoupled substrate. Glass is unaffected by steam and by spa cleaning chemicals, and the matte finish with a 2&ndash;3&nbsp;mm joint gives the grip a wet floor needs."),
        ("Does gold mosaic survive a spa?",
         "Yes, on walls and ceilings away from direct splash. Gold leaf is sealed between glass layers, so steam does not reach it. Avoid it on floors and anywhere it will be scrubbed with chemicals."),
        ("How do you stop grout going mouldy in a hammam?",
         "Epoxy grout, full tanking, and ventilation between uses. Cementitious grout in a constantly wet, warm room will support mould growth no matter how well it is sealed; epoxy will not, because it is not porous."),
        ("Can you match an existing spa design across several treatment rooms?",
         "Yes. We lock a single tessera batch and a single grout batch for the whole project, and supply a specification sheet so each room is produced identically. This is standard practice on hotel spa work."),
    ],
    schema_extra=[SERVICE_SCHEMA("Spa and Hammam Mosaic",
                                 "Spa, hammam and steam-room mosaic in matte glass, stone and gold smalti with epoxy grout and anti-slip detailing.",
                                 DOMAIN + "/spa-mosaic/", DOMAIN + "/images/pool/insitu-01-spa-wave-mural.jpg")],
))

# ---------------------------------------------------------- villa mosaic wall
PAGES.append(dict(
    slug="villa-mosaic-wall",
    crumbs="Villa Mosaic Walls",
    title="Villa Mosaic Walls &mdash; Private Residence Feature Walls",
    desc="Villa mosaic walls and feature walls for private residences: entrance halls, staircases, garden walls and pool terraces. Handcut glass and stone, made to your villa plan.",
    h1="Villa Mosaic Walls",
    lede="A villa commission is different from a hotel commission in one important way: there is no design team and no repeat. There is one wall, one client, and a decision that will be looked at every day for twenty years.",
    body=(
        sec("Where a villa mosaic wall earns its place",
            "<p><b>Entrance hall.</b> The first surface a visitor sees. A tall composition on the wall opposite the door, or a floor medallion in the hall centre, sets the tone for the whole house.</p>",
            "<p><b>Stairwell.</b> A double-height wall beside a staircase is the best canvas in most villas &mdash; seen from below, from the landing and from the gallery. It needs to be composed for three viewing distances at once.</p>",
            "<p><b>Dining room.</b> A wide horizontal panel behind the table, or a full wall in a landscape or botanical composition, gives the room a subject without competing with the furniture.</p>",
            "<p><b>Principal bathroom.</b> A mosaic wall behind a freestanding bath, in glass or stone, is the highest-impact, lowest-risk place in a villa for a piece of art.</p>",
            "<p><b>Garden and pool wall.</b> Exterior mosaic on a boundary or pool wall is visible from the house all year, and vitreous glass and stone both survive sun, frost and pool splash.</p>",
            "<p><b>Indoor-outdoor transition.</b> A mosaic panel on a covered terrace wall reads as art from the garden and as a backdrop from the sofa.</p>"),
        sec("Designing for a house, not a showroom",
            "<ul>"
            "<li><b>Compose to the furniture.</b> A panel behind a sofa or a bed has to relate to its width and height, not float in the middle of the wall.</li>"
            "<li><b>Consider the light.</b> North light flattens colour; a west wall gets a warm raking light in the afternoon that makes mosaic shimmer. Tell us the orientation and we compose for it.</li>"
            "<li><b>Respect the architecture.</b> Arches, niches, beams and mouldings are opportunities &mdash; a mural composed inside an arch is far stronger than one that ignores it.</li>"
            "<li><b>Plan for the next owner.</b> A subject that is too personal narrows a resale. Botanical, landscape and abstract compositions age better than portraits.</li>"
            "</ul>",
            '<div class="callout"><p><b>The most useful thing you can send:</b> a photograph of the wall from the main seating position, on a normal day, in natural light. It tells us more about scale, colour and viewing distance than any rendering.</p></div>'),
        sec("Process and programme for a private commission",
            "<ol>"
            "<li><b>Brief</b> &mdash; wall photograph, dimensions, orientation, and the mood or reference you like.</li>"
            "<li><b>Design proof</b> &mdash; a mosaic rendering at the proposed tessera size, free of charge, with a palette proposal.</li>"
            "<li><b>Fixed quote</b> &mdash; price, materials, sectioning, lead time, shipping terms.</li>"
            "<li><b>Production</b> &mdash; typically 5&ndash;8 weeks for a villa wall, from proof approval.</li>"
            "<li><b>Shipping and installation</b> &mdash; crated sections with a laying drawing; we can recommend an installer in most major cities, or work with your contractor.</li>"
            "</ol>",
            "<p>For villa projects we normally work with the owner's architect or contractor on the substrate and the finished wall build-up, and supply a one-page fixing specification so the site team knows exactly what is expected.</p>"),
        sec("Materials for private houses",
            "<p>Glass and smalti for interior feature walls; glass and natural stone for pool and garden walls; marble for bathrooms and floors; shell for a powder room or a bar. Read the individual material pages for the honest limits of each, or start with <a href=\"/mosaic-tile/\">mosaic tile</a> for the overview.</p>"),
    ),
    faqs=[
        ("How much does a villa mosaic wall cost?",
         "It depends on wall size, tessera size, detail and material &mdash; a bold 15&nbsp;mm glass composition costs a fraction of a fine 6&nbsp;mm portrait in smalti. Send the wall photograph and dimensions for a free proof and a fixed quote."),
        ("Can you work with my architect or interior designer?",
         "Yes, and it usually improves the result. We can supply drawings at the design stage for the substrate and wall build-up, samples for the client presentation, and a fixing specification for the contractor."),
        ("How long does a villa commission take?",
         "Typically five to eight weeks from approved proof to shipping, plus transit. Larger double-height walls or fine tessera work run longer. We give a dated programme with the quotation."),
        ("Do you install?",
         "We manufacture and supply, and we work with installation partners in many markets. For projects where the contractor is installing, we supply a laying drawing, a section plan and a fixing note, and we are available for site questions during installation."),
    ],
    schema_extra=[SERVICE_SCHEMA("Villa Mosaic Walls",
                                 "Villa mosaic feature walls for entrance halls, stairwells, bathrooms, pool and garden walls, in glass, stone and smalti.",
                                 DOMAIN + "/villa-mosaic-wall/", DOMAIN + "/images/artmurals/am_26.jpg")],
))
