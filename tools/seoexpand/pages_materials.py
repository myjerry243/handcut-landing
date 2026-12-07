# -*- coding: utf-8 -*-
"""SEO expansion — material landing pages (8)."""
from common import sec, table, gal_section, faq_section, rel_section, img, SERVICE_SCHEMA, DOMAIN

PAGES = []


def _spec(title, headers, rows):
    return sec(title, table(headers, rows))


# --------------------------------------------------------------- glass mosaic
PAGES.append(dict(
    slug="glass-mosaic",
    crumbs="Glass Mosaic Tiles",
    title="Glass Mosaic Tiles &amp; Glass Mosaic Art Panels | Factory",
    desc="Vitreous glass mosaic tiles from our Foshan factory: 10-20 mm tesserae, gloss, matte, iridescent and gold leaf. Pool-rated, colour-fast, cut and mounted to order.",
    h1="Glass Mosaic Tiles",
    lede="Vitreous glass is the workhorse of the mosaic world, and for good reason: it is non-porous, frost-proof, colour-fast and priced within reach of ordinary projects. We cut it, grade it and mount it on our own benches in Foshan.",
    body=(
        sec("Why glass, and which glass",
            "<p>Glass mosaic tesserae are made from melted sand, soda ash and metal oxides, rolled into sheets and cooled, then cut. Because the colour is in the body of the material rather than on its face, it cannot peel, chip or fade &mdash; which is why glass mosaic is still intact on swimming pools and shopfronts after thirty years of sun.</p>",
            "<p>There are four finishes, and they behave differently in a room:</p>",
            "<ul>"
            "<li><b>Gloss vitreous</b> &mdash; the standard. Deep colour, easy to clean, the right choice for pools and wet areas.</li>"
            "<li><b>Matte / honed</b> &mdash; a softer, chalkier surface with better slip resistance underfoot. Preferred for shower floors and spa areas.</li>"
            "<li><b>Iridescent</b> &mdash; a metallic oxide film fired onto the surface, giving a pearl or oil-slick shift as you walk past. Use it as an accent, not a whole field.</li>"
            "<li><b>Gold and silver leaf</b> &mdash; real metal leaf sealed between two layers of glass. The most expensive finish, and the one that makes a Byzantine-style panel read as gold rather than yellow.</li>"
            "</ul>"),
        _spec("Typical specification",
              ["Property", "Standard range", "Notes"],
              [("Tessera size", "10&times;10, 15&times;15, 20&times;20, 25&times;25&nbsp;mm", "Mixed sizes available for art work"),
               ("Thickness", "4&nbsp;mm; 8&nbsp;mm for heavy traffic", "8&nbsp;mm tiles sit level with most porcelain"),
               ("Sheet format", "300&times;300&nbsp;mm mesh or paper-faced", "Paper-faced preferred for fine art work"),
               ("Water absorption", "Below 0.5%", "Non-porous: suitable for pools and steam rooms"),
               ("Frost resistance", "Passes freeze-thaw cycling", "Suitable for exterior walls in cold climates"),
               ("Colour range", "Over 120 stocked colours", "Custom colours from 50&nbsp;m&sup2; per shade"),
               ("Chemical resistance", "Unaffected by pool chemicals at normal dosage", "Avoid hydrofluoric acid cleaners"),
               ("Fire rating", "Non-combustible, A1", "Used around fireplaces and behind hobs")]),
        sec("Where glass mosaic belongs",
            "<p><b>Pools and spas.</b> This is the material's home ground: it takes chlorine and salt water, it is non-slip in a matte finish, and it can be shaped to a freeform pool edge where tile cannot.</p>",
            "<p><b>Wet rooms and steam showers.</b> The glass is unaffected by steam; the specification that matters is behind it &mdash; tanking, a polymer-modified adhesive and an epoxy grout.</p>",
            "<p><b>Kitchen and bar fronts.</b> Non-porous means grease wipes off rather than soaking in, and the surface takes the radiant heat behind a hob far better than paint or laminate.</p>",
            "<p><b>Feature walls and art panels.</b> A handcut glass mural gives real surface relief and light play. See <a href=\"/glass-mosaic/\">glass mosaic art</a> work in the <a href=\"/gallery/\">gallery</a>, or read how a <a href=\"/handcut-mosaic-murals/\">handcut mural</a> is built.</p>",
            "<p><b>Exterior facades.</b> Frost-proof and UV-stable, but the fixing system has to allow for movement. We supply exterior work on mesh with a specification note for the installer.</p>"),
        sec("Installation and maintenance",
            "<p>Glass mosaic is installed like any mesh-backed mosaic, with three rules that decide whether it lasts:</p>",
            "<ol>"
            "<li><b>Use a white adhesive</b> under light and iridescent colours. Grey adhesive shows through translucent glass and dulls the palette.</li>"
            "<li><b>Never use acid-cure silicone</b> near metal-leaf glass; the acid attacks the leaf. Use a neutral-cure or epoxy system.</li>"
            "<li><b>Grout with epoxy in wet areas.</b> Cementitious grout has to be sealed and re-sealed; epoxy does not.</li>"
            "</ol>",
            "<p>Cleaning is warm water and a soft cloth. Avoid abrasive pads on iridescent and gold finishes &mdash; they are a fired film and a metal leaf respectively, and both can be dulled by scratching.</p>"),
    ),
    faqs=[
        ("Is glass mosaic suitable for a swimming pool?",
         "Yes &mdash; it is the standard material for pools. Vitreous glass is non-porous, unaffected by chlorine at normal pool dosage and frost-proof. For pool floors specify a matte finish and an epoxy grout for slip resistance and easier maintenance."),
        ("What is the difference between iridescent and gold-leaf glass mosaic?",
         "Iridescent tile has a thin metallic oxide film fired onto the surface, giving a colour shift as light changes. Gold-leaf tile has real metal leaf sealed between two layers of glass, so the gold sits inside the material. Iridescent costs a little more than plain gloss; gold leaf costs several times more and is normally used as an accent."),
        ("Can glass mosaic be used outdoors in freezing weather?",
         "Yes, provided the whole assembly is frost-resistant: a suitable substrate, a cement-based or epoxy adhesive rated for exterior use, and a movement joint at the perimeter. We supply exterior-rated mosaic on fibreglass mesh with an installation note."),
        ("What tessera size should I choose?",
         "For walls, 20&nbsp;mm reads well from two to three metres and is the most economical. For art work and detail, 10&ndash;15&nbsp;mm. For large exterior surfaces seen from a distance, 25&nbsp;mm keeps the labour cost down without losing the effect."),
    ],
    schema_extra=[SERVICE_SCHEMA("Glass Mosaic Tiles",
                                 "Vitreous glass mosaic tiles and glass mosaic art panels in gloss, matte, iridescent and gold-leaf finishes.",
                                 DOMAIN + "/glass-mosaic/", DOMAIN + "/images/backsplash/bs_09_scaleblue.jpg")],
))

# -------------------------------------------------------------- marble mosaic
PAGES.append(dict(
    slug="marble-mosaic",
    crumbs="Marble Mosaic",
    title="Marble Mosaic Tiles, Medallions and Wall Art | Factory Direct",
    desc="Marble mosaic tiles and handcut marble medallions in honed or polished stone. Custom palettes, waterjet or hand-set, made to your drawing in our Foshan factory.",
    h1="Marble Mosaic Tiles",
    lede="Marble mosaic is stone in its smallest usable form: veined, cool underfoot, and unmatched for classic floors, medallions and bathroom walls. We cut and set it by hand, and we will tell you where marble is the wrong choice as readily as where it is the right one.",
    body=(
        sec("What marble mosaic does that glass cannot",
            "<p>Glass gives you colour and light. Marble gives you <em>material</em>. Each tessera carries a fragment of the vein that ran through the block, so a marble field has a directional grain, a subtle tonal drift and a weight that no manufactured tile reproduces. On a floor it feels cool and dense; on a wall it holds shadows in a way polished glass does not.</p>",
            "<p>The trade-off is chemistry. Marble is calcium carbonate, so acid attacks it: vinegar, lemon juice, acidic bathroom cleaners and even some grout additives will etch a polished surface. Honed marble hides etching far better than polished, which is why we specify honed for floors and polished only for walls and low-traffic decorative work.</p>"),
        _spec("Specification and formats",
              ["Property", "Range", "Notes"],
              [("Tessera size", "10&times;10 to 20&times;20&nbsp;mm", "Larger pieces for geometric fields, smaller for medallions"),
               ("Thickness", "7&ndash;10&nbsp;mm", "Matched to adjacent stone or timber where required"),
               ("Finish", "Honed, polished, antiqued, brushed", "Honed for floors; polished for walls"),
               ("Mounting", "Fibreglass mesh or paper-faced", "Paper-faced avoids adhesive staining on pale marbles"),
               ("Slip resistance", "Honed: R10&ndash;R11 typical", "Specify for wet floors; polish reduces slip resistance"),
               ("Sealing", "Penetrating sealer at installation", "Re-seal every 2&ndash;3 years in wet areas"),
               ("Water absorption", "0.1&ndash;0.5% (marble varies)", "Not recommended for steam rooms without tanking"),
               ("Cutting", "Hand-set or waterjet", "Waterjet for precise medallion geometry")]),
        sec("Medallions, inlays and handcut work",
            "<p>The classic use of marble mosaic is the floor medallion: a circular or oval composition set into a stone or timber floor at the centre of a hall. There are two production routes and they produce visibly different results.</p>",
            "<ul>"
            "<li><b>Waterjet-cut medallion</b> &mdash; curved shapes cut by machine to a CAD file, then assembled. Precise, repeatable, best for tight geometry and for reproducing a drawing exactly.</li>"
            "<li><b>Handcut medallion</b> &mdash; tesserae cut with a hammer and hardie and set by eye. The line has life in it, the tesserae vary slightly, and a curved border follows the arc instead of stepping around it.</li>"
            "</ul>",
            "<p>We produce both, and often mix them: waterjet for the outer rings where precision is structural, handcut for the figurative centre where a machine edge would look mechanical. See <a href=\"/mosaic-medallion/\">mosaic medallions</a> for sizes and installation detail.</p>"),
        sec("Marble versus glass, stone and porcelain",
            table(["Material", "Best at", "Watch out for"], [
                ("Marble", "Classic floors, medallions, bathroom walls, veined fields", "Acid etching; needs sealing; can stain"),
                ("<a href=\"/glass-mosaic/\">Glass</a>", "Colour, pools, wet areas, art panels", "Grey adhesive shows through light colours"),
                ("<a href=\"/stone-mosaic/\">Slate / basalt</a>", "Exterior, non-slip floors, rustic schemes", "Darker palette, heavier weight"),
                ("<a href=\"/ceramic-mosaic/\">Porcelain</a>", "Volume work, budget floors, exteriors", "No vein, no material depth"),
            ]),
            "<p>If a client wants the look of marble but the durability of porcelain, the honest answer is usually porcelain with a marble print &mdash; cheaper and more practical, though it will never have the depth. If the surface is going to be touched, walked on barefoot or looked at closely, real marble earns its cost.</p>"),
        sec("Installation notes",
            "<ul>"
            "<li><b>Dry-lay first.</b> Stone shade varies from block to block. We supply a dry-lay photograph of your actual order so the installer can blend before fixing.</li>"
            "<li><b>Use a white, flexible adhesive.</b> Standard grey adhesive can stain pale marble through the joints.</li>"
            "<li><b>Seal before grouting</b> and again after the grout has cured, especially on honed floors.</li>"
            "<li><b>Match heights.</b> Where marble mosaic meets 20&nbsp;mm stone, we build up the substrate or cut a thicker tessera &mdash; tell us the adjacent floor build-up.</li>"
            "</ul>"),
    ),
    faqs=[
        ("Can marble mosaic be used in a bathroom or shower?",
         "Yes, on walls and floors, provided the assembly is properly tanked. Marble is not porous in the way limestone is, but the grout lines are, so specify an epoxy or sealed cementitious grout and re-seal every two to three years. For steam showers we recommend a full tanking membrane."),
        ("How do I stop marble mosaic from etching?",
         "Use a pH-neutral cleaner, wipe up wine, citrus and vinegar immediately, and avoid acidic descalers. A penetrating sealer slows staining but does not stop acid etching. If a polished floor does etch, the affected area can be re-honed on site by a stone restorer."),
        ("What is the difference between honed and polished marble?",
         "Polished is reflective and shows the vein most vividly, but shows scratches and etching. Honed is matte, hides wear, and has better slip resistance &mdash; which is why it is the correct finish for floors and the one we specify most often."),
        ("Can you match an existing marble floor?",
         "Usually. Send a photograph in daylight plus the name of the stone if you know it. We will send slab photographs from current stock for approval before cutting, since marble shades move from block to block."),
    ],
    schema_extra=[SERVICE_SCHEMA("Marble Mosaic",
                                 "Marble mosaic tiles, medallions and inlays in honed and polished stone, cut and set to order.",
                                 DOMAIN + "/marble-mosaic/", DOMAIN + "/images/artmurals/am_17.jpg")],
))

# --------------------------------------------------------------- stone mosaic
PAGES.append(dict(
    slug="stone-mosaic",
    crumbs="Natural Stone Mosaic",
    title="Natural Stone Mosaic Tiles &mdash; Slate, Travertine, Basalt",
    desc="Natural stone mosaic in slate, travertine, limestone and basalt. Exterior-rated, non-slip, cut and mesh-mounted to order in our Foshan factory.",
    h1="Natural Stone Mosaic",
    lede="Natural stone mosaic is the material you choose when the surface has to survive weather, salt air, bare feet or thirty years of sun &mdash; and look better for it. We cut slate, travertine, limestone and basalt to order.",
    body=(
        sec("Stone is specified by exposure, not by taste",
            "<p>Every stone behaves differently outdoors, and the difference is measurable: water absorption, density, and how the surface reacts to frost. The palette is secondary. This is how we specify it:</p>",
            table(["Stone", "Absorption", "Where it works", "Where it fails"], [
                ("Slate", "0.1&ndash;0.5%", "Exterior walls, patios, pool surrounds, frost climates", "Soft, flaky grades delaminate; specify a tested slate"),
                ("Basalt", "0.5&ndash;1%", "Non-slip floors, pool decks, heavy traffic", "Dark surface shows efflorescence and salt"),
                ("Travertine", "2&ndash;6%", "Interior floors, spa walls, rustic bathrooms", "Freeze-thaw and salt; acid attacks the surface"),
                ("Limestone", "2&ndash;8%", "Interior walls and floors, warm neutral schemes", "Exterior in wet or freezing climates unless sealed"),
                ("Sandstone", "3&ndash;8%", "Dry interior and sheltered exterior", "Not for wet areas or heavy frost"),
            ]),
            "<p>Anything above roughly 1% absorption needs sealing, and anything above 3% should not be used where it will freeze while wet. We will say this plainly before you order rather than after a floor has spalled.</p>"),
        sec("Formats we produce",
            "<ul>"
            "<li><b>Tesserae</b> &mdash; 10&times;10, 15&times;15, 20&times;20&nbsp;mm, 8&ndash;12&nbsp;mm thick, cut square or split-faced.</li>"
            "<li><b>Strip and brick</b> &mdash; 25&times;100&nbsp;mm and 50&times;100&nbsp;mm, for stacked or herringbone fields.</li>"
            "<li><b>Irregular and tumbled</b> &mdash; broken-edge pieces for a rustic or Roman look.</li>"
            "<li><b>Mesh-mounted sheets</b> &mdash; 300&times;300&nbsp;mm, fibreglass mesh, exterior-rated adhesive.</li>"
            "<li><b>Paper-faced</b> &mdash; for pale limestones where mesh glue can stain the face.</li>"
            "</ul>",
            "<p>Thickness is set to match what the mosaic meets: 8&nbsp;mm sits level with most porcelain, 10&nbsp;mm with standard stone, 12&nbsp;mm with paving. Tell us the adjacent surface and we cut to it.</p>"),
        sec("Where natural stone mosaic earns its cost",
            "<p><b>Exterior facades and garden walls.</b> Stone does not fade, chalk or craze. It weathers, which is a different thing, and on a wall in a coastal or cold climate that is a virtue.</p>",
            "<p><b>Pool surrounds and spa floors.</b> A split-face or honed basalt gives grip when wet without the maintenance of an applied anti-slip coating.</p>",
            "<p><b>Rustic and heritage interiors.</b> Tumbled travertine or slate in an irregular pattern is the fastest route to a room that looks like it has a history.</p>",
            "<p><b>Fireplace surrounds and hearths.</b> Stone is non-combustible and takes heat; glass can craze under a direct flame, so specify stone within the firebox zone.</p>"),
        sec("Sealing and maintenance",
            "<p>Stone is porous at the grout line even when the face is dense. A penetrating sealer applied before grouting, and again after the grout cures, is the difference between a floor that cleans easily and one that stains permanently. Re-seal every two to three years on floors, annually on wet-area walls.</p>",
            "<p>Never seal with a film-forming coating on a floor &mdash; it traps moisture and it scuffs. Penetrating impregnators only. Efflorescence on new stone is normal and brushes off; if it keeps returning, water is getting in behind the mosaic and the fixing needs attention, not more sealer.</p>"),
    ),
    faqs=[
        ("Which natural stone is best for an outdoor mosaic?",
         "Tested slate and basalt are the two reliable choices for exterior work in freezing or coastal climates because their absorption is low. Travertine, limestone and sandstone should be kept inside or under cover unless they are sealed and the climate is mild and dry."),
        ("Can natural stone mosaic go in a swimming pool?",
         "Basalt and slate are suitable for pool surrounds and spa floors; travertine and limestone are not, because pool chemistry and salt attack them. Inside a pool shell we usually recommend glass, which is more resistant and easier to keep clean."),
        ("How often does stone mosaic need sealing?",
         "Every two to three years on floors and annually in wet areas, using a penetrating impregnator rather than a surface coating. Interior wall work in dry rooms can go much longer."),
        ("Does stone mosaic need a different adhesive?",
         "Use a cement-based adhesive suitable for the stone's absorption and, for exteriors or wet areas, a polymer-modified or epoxy system. Dark stones can be stained by some adhesives; we supply a fixing note with every exterior order."),
    ],
    schema_extra=[SERVICE_SCHEMA("Natural Stone Mosaic",
                                 "Natural stone mosaic in slate, travertine, limestone and basalt, cut and mounted to order for interior and exterior use.",
                                 DOMAIN + "/stone-mosaic/", DOMAIN + "/images/artmurals/am_16.jpg")],
))

# ------------------------------------------------------------- ceramic/porcelain
PAGES.append(dict(
    slug="ceramic-mosaic",
    crumbs="Ceramic &amp; Porcelain Mosaic",
    title="Ceramic Mosaic Tiles &amp; Porcelain Mosaic | Factory Supply",
    desc="Ceramic and porcelain mosaic tiles for volume wall and floor work: 25-50 mm tesserae, glazed and full-body, frost-resistant porcelain, factory-direct pricing.",
    h1="Ceramic &amp; Porcelain Mosaic Tiles",
    lede="Ceramic and porcelain mosaic is the practical, price-efficient end of the mosaic market: hard-wearing, easy to install and available in a very wide colour range. We supply it alongside our art work, usually for the fields and secondary surfaces around a feature piece.",
    body=(
        sec("Ceramic or porcelain: the difference is water absorption",
            "<p>Both are clay tiles; the difference is firing temperature and density. Ceramic is fired at a lower temperature and its body absorbs 3&ndash;10% water; porcelain is fired hotter, vitrifies, and absorbs less than 0.5%. That single number decides where each one can go.</p>",
            table(["", "Ceramic mosaic", "Porcelain mosaic"], [
                ("Water absorption", "3&ndash;10%", "Below 0.5%"),
                ("Frost resistance", "Not guaranteed", "Yes &mdash; frost-proof when vitrified"),
                ("Where it goes", "Interior walls, backsplashes, dry rooms", "Floors, wet areas, exteriors, pools"),
                ("Abrasion", "PEI II&ndash;III", "PEI IV&ndash;V (full-body)"),
                ("Colour", "Glaze on a red or white body; chips show body colour", "Through-body colour available"),
                ("Price", "Lower", "10&ndash;40% higher than ceramic"),
            ]),
            "<p>If a project is interior and dry, ceramic is the sensible buy. If it is a floor, a wet area, an exterior or a pool, specify porcelain &mdash; not because ceramic fails immediately, but because porcelain does not need to be worried about.</p>"),
        sec("Formats and colours",
            "<ul>"
            "<li><b>25&times;25&nbsp;mm</b> &mdash; the classic small square, mesh-mounted on 300&times;300&nbsp;mm sheets. Best for shower floors and tight curves.</li>"
            "<li><b>48&times;48&nbsp;mm and 50&times;50&nbsp;mm</b> &mdash; the volume standard for wall and floor work. Fewer joints, faster installation.</li>"
            "<li><b>100&times;100&nbsp;mm</b> &mdash; for a more architectural grid, often used with a contrasting grout.</li>"
            "<li><b>Rectangular finger tiles</b> &mdash; 25&times;100&nbsp;mm and 50&times;100&nbsp;mm, stacked or offset.</li>"
            "<li><b>Glazed finishes</b> &mdash; gloss, satin, matte, crackle and structured. Crackle glazes must be sealed before grouting.</li>"
            "<li><b>Full-body porcelain</b> &mdash; colour runs through the tile, so chips and cuts do not show a different face colour.</li>"
            "</ul>"),
        sec("Where ceramic and porcelain make the most sense",
            "<p><b>Around an art feature.</b> The single most common use in our own projects: a handcut glass or stone centrepiece, with porcelain or ceramic carrying the rest of the room in a matching tone. The contrast in material is what makes the feature read as a feature.</p>",
            "<p><b>High-volume floors.</b> Commercial bathrooms, kitchens, back-of-house. Porcelain mosaic handles traffic that would wear a glazed decorative tile within a few years.</p>",
            "<p><b>Exterior and pool decks.</b> Vitrified porcelain with a matte or structured finish gives frost resistance and slip resistance at a fraction of natural stone cost.</p>",
            "<p><b>Budget-sensitive projects.</b> Where the budget will not stretch to art work across a whole wall, porcelain fields plus a smaller handcut panel is the usual compromise &mdash; and it usually looks better than a large mediocre mural.</p>"),
        sec("Ordering and quality control",
            "<p>We supply by the square metre on 300&times;300&nbsp;mm mesh sheets, 20&ndash;22&nbsp;kg per carton, 11&ndash;12 sheets per carton depending on thickness. Calibre (size tolerance) is controlled per firing batch, and we ship one batch per area so the grout joints stay consistent across the wall.</p>",
            "<p>Shade variation is normal in glazed mosaic and should be expected; we supply a batch photograph before shipping so the client sees the actual colour, not a catalogue rendering. If a project needs a very tight shade, we hold stock from a single firing.</p>"),
    ),
    faqs=[
        ("Is porcelain mosaic better than ceramic for a bathroom?",
         "For the floor and shower, yes: porcelain's absorption is below 0.5%, so it is frost-proof and dimensionally stable when wet. For a dry bathroom wall, glazed ceramic is perfectly adequate and costs less."),
        ("Can ceramic mosaic be used outdoors?",
         "Only if it is rated frost-resistant, and most glazed ceramic wall mosaic is not. For exteriors specify vitrified porcelain or natural stone. We will confirm the frost rating of any item we quote."),
        ("What is PEI rating and does it matter?",
         "PEI is an abrasion-resistance class from I to V. Floors in commercial or heavily used areas should be PEI IV or V; domestic bathroom walls can be II or III. It matters most on floors, which is where glaze wear becomes visible."),
        ("Do you sell small quantities for a sample board?",
         "Yes &mdash; single sheets or small sample boards can be shipped by courier, with freight collected on your account. Production orders start at 20&ndash;50&nbsp;m&sup2; per colourway."),
    ],
    schema_extra=[SERVICE_SCHEMA("Ceramic and Porcelain Mosaic",
                                 "Ceramic and porcelain mosaic tiles in 25-100 mm formats for volume wall and floor work, factory-direct from Foshan.",
                                 DOMAIN + "/ceramic-mosaic/", DOMAIN + "/images/backsplash/bs_10_whitearc.jpg")],
))

# --------------------------------------------------------------- smalti mosaic
PAGES.append(dict(
    slug="smalti-mosaic",
    crumbs="Smalti Mosaic",
    title="Smalti Mosaic &mdash; Hand-Poured Glass Tesserae and Gold Leaf",
    desc="Smalti mosaic in hand-poured glass and 24k gold leaf, cut with hammer and hardie. Byzantine icons, art panels and bespoke murals from our Foshan studio.",
    h1="Smalti Mosaic",
    lede="Smalti is the material of Byzantine icons and of every serious mosaic artist working today: hand-poured glass, cut with a hammer rather than a wheel, with a surface that holds light instead of reflecting it flatly.",
    body=(
        sec("What smalti actually is",
            "<p>Smalti is made by melting glass with metal oxides, pouring it into a shallow cake, cooling it slowly and then breaking it. The result is a dense, slightly irregular slab, 8&ndash;12&nbsp;mm thick, with colour running all the way through it and a surface that is closer to stone than to tile.</p>",
            "<p>It is then cut with a <em>martellina</em> &mdash; a hammer &mdash; against a hardie, an anvil with a chisel edge. Every cut leaves a slightly different angle and a slightly different face, and that irregularity is the whole point: it is what makes smalti catch light from any direction and gives a wall its shimmer at a distance.</p>",
            "<p>Gold smalti is made the same way with gold leaf sealed between two layers of glass. It is the most expensive material we handle, and it is normally used as an accent &mdash; a halo, a border, a background behind a figure &mdash; rather than across a whole design.</p>"),
        _spec("Materials and formats",
              ["Item", "Specification", "Use"],
              [("Smalti tesserae", "8&ndash;12&nbsp;mm, hand-cut, irregular face", "Art panels, icons, wall murals"),
               ("Gold smalti", "24k gold leaf between glass layers", "Halos, borders, gold grounds"),
               ("Silver smalti", "Fine silver leaf, sealed", "Cool highlights, jewellery-like detail"),
               ("Vitreous accent", "10&nbsp;mm machine-cut for fields", "Economical backgrounds behind smalti detail"),
               ("Mounting", "Paper-faced or direct-set", "Paper-faced for fine work; direct-set on site"),
               ("Grout", "1&ndash;2&nbsp;mm joint, lime or epoxy", "Tight joints to maximise the glass face"),
               ("Finish", "Unglazed, non-reflective body", "Interior walls; not for floors")]),
        sec("Why artists and architects specify it",
            "<ul>"
            "<li><b>Colour that cannot fade.</b> The pigment is in the glass, not on it. Smalti panels from the 5th century still read true.</li>"
            "<li><b>Light behaviour.</b> The irregular face scatters light in every direction, so the image stays legible from an oblique angle &mdash; which is exactly where a printed panel goes dark.</li>"
            "<li><b>Repairability.</b> A damaged area can be cut out and re-set decades later. Nothing printed can be repaired, only replaced.</li>"
            "<li><b>Depth of palette.</b> Over 80 stocked smalti colours, and custom pours for larger projects.</li>"
            "</ul>",
            "<p>The trade-off is time and cost. Hand-cutting and setting smalti is slower than machine-cut glass mosaic, and gold leaf is priced by the leaf. On a typical icon panel the difference is measured in weeks, not days &mdash; and it is visible in the result.</p>"),
        sec("Where smalti belongs, and where it does not",
            "<p><b>Belongs:</b> icon panels, chapel and devotional work, hotel lobby art, portrait and figurative murals, curved apses, niche work, and any wall where the piece is expected to outlive the building's interior fit-out.</p>",
            "<p><b>Does not belong:</b> floors and other high-abrasion surfaces. Smalti is a glass and it wears; a floor needs stone, porcelain or vitreous mosaic with a matte finish. It is also the wrong material for a pool interior, where price and slip resistance both point elsewhere.</p>",
            "<p>If you are a mosaic artist looking for material rather than finished work, we supply loose smalti and gold smalti by weight, cut or uncut.</p>"),
    ),
    faqs=[
        ("What is the difference between smalti and ordinary glass mosaic?",
         "Ordinary glass mosaic is machine-cast, machine-cut and uniform. Smalti is hand-poured in a cake and cut with a hammer, so every tessera is slightly different in shape and face angle. That irregularity is what gives smalti its light behaviour and its price."),
        ("Is gold smalti real gold?",
         "Yes. Gold smalti is made with genuine gold leaf sealed between two layers of glass. Silver smalti uses fine silver, which is sealed to slow tarnish. Both are supplied with a material statement on request."),
        ("Can you produce a Byzantine-style icon panel?",
         "Yes &mdash; this is one of our specialities. Send the reference image and the panel size. We set gold ground, figure and border in smalti, with the palette matched to the original where a reproduction is wanted. See <a href=\"/mosaic-murals/byzantine-icon/\">the Byzantine icon</a> in our collection."),
        ("How long does a smalti panel take?",
         "A 1&nbsp;m&sup2; icon panel typically takes three to five weeks of cutting and setting after proof approval. Larger figurative murals run six to ten weeks. We give a dated production programme with the quotation."),
    ],
    schema_extra=[SERVICE_SCHEMA("Smalti Mosaic",
                                 "Hand-poured smalti and gold-leaf smalti mosaic, cut with hammer and hardie for icons, art panels and bespoke murals.",
                                 DOMAIN + "/smalti-mosaic/", DOMAIN + "/images/artmurals/am_01.jpg")],
))

# ------------------------------------------------------- recycled glass mosaic
PAGES.append(dict(
    slug="recycled-glass-mosaic",
    crumbs="Recycled Glass Mosaic",
    title="Recycled Glass Mosaic Tiles &mdash; High Recycled Content",
    desc="Recycled glass mosaic tiles with 70-98% post-industrial content for LEED and green-building projects. Colour-fast, pool-rated, cut and mounted to order.",
    h1="Recycled Glass Mosaic",
    lede="Recycled glass mosaic is not a compromise material. It is vitreous glass made from post-industrial and post-consumer glass, and it performs the same as virgin glass on the wall &mdash; while carrying the recycled-content documentation that green-building credits require.",
    body=(
        sec("What &ldquo;recycled&rdquo; means in a mosaic tile",
            "<p>There is a wide range of claims in this category, and they are not equivalent. The figure that matters is the percentage of <em>post-consumer</em> or <em>post-industrial</em> glass in the finished tile, declared in writing, not the word &ldquo;eco&rdquo; on a box.</p>",
            table(["Type", "Recycled content", "Documentation"], [
                ("Post-industrial recycled glass", "70&ndash;98%", "Mill declaration stating % and source"),
                ("Post-consumer recycled glass", "30&ndash;85%", "Mill declaration; varies by colourway"),
                ("Virgin vitreous glass", "0% (baseline)", "Not applicable"),
                ("Recycled content in the body only", "Often low", "Ask for the figure in the fired body, not the packaging"),
            ]),
            "<p>For LEED v4/v4.1, the relevant credit is Building Product Disclosure and Optimization &mdash; Sourcing of Raw Materials, and the number has to be documented. We supply a manufacturer's declaration with the percentage and the source stream on request.</p>"),
        sec("Performance: the same as virgin glass",
            "<p>Recycling changes where the silica comes from, not what the glass does. Recycled glass mosaic is:</p>",
            "<ul>"
            "<li>Non-porous (below 0.5% absorption) and therefore suitable for pools and wet areas;</li>"
            "<li>Frost-resistant and UV-stable, so it can go on exterior walls;</li>"
            "<li>Colour-fast, because the colour is in the body of the glass;</li>"
            "<li>Available in gloss, matte and iridescent finishes.</li>"
            "</ul>",
            "<p>The one honest caveat is colour consistency. Recycled streams vary, so a colourway can shift slightly between production batches. On a project where several rooms must match, we hold one batch for the whole job and say so in the quotation.</p>"),
        sec("Where it is specified",
            "<p><b>Green-building projects</b> that need documented recycled content without giving up a glass-mosaic finish: hotel bathrooms, corporate washrooms, retail back-of-house.</p>",
            "<p><b>Pools and spas</b> where the client wants an environmental story alongside a material that survives chlorine.</p>",
            "<p><b>Public and education buildings</b> with published sustainability targets and a design review that asks for the paperwork.</p>",
            "<p><b>Anywhere a glass finish is wanted at a lower material cost</b> &mdash; recycled feedstock is often cheaper than virgin, though the difference is smaller than marketing suggests.</p>"),
        sec("Ordering",
            "<p>Sheets are 300&times;300&nbsp;mm, mesh-mounted, 4&nbsp;mm or 8&nbsp;mm thick, in 10&ndash;25&nbsp;mm tesserae. Minimum order 20&ndash;50&nbsp;m&sup2; per colourway; samples free with freight collected. We can supply mixed-colour blends from recycled streams, which is where the material looks its best &mdash; a percentage blend reads as intentional variation rather than a batch error.</p>"),
    ),
    faqs=[
        ("Does recycled glass mosaic qualify for LEED credits?",
         "It can contribute to the Sourcing of Raw Materials credit under LEED v4/v4.1, provided the recycled content is documented. We supply a manufacturer's declaration stating the percentage and the source of the recycled glass with each order."),
        ("Is recycled glass mosaic as strong as new glass?",
         "Yes. The recycling affects the raw material source, not the fired glass. Absorption, frost resistance and colour stability are the same as virgin vitreous mosaic, and it is suitable for pools, wet areas and exteriors."),
        ("Will the colour match between batches?",
         "Recycled streams vary, so slight batch variation is normal. For projects that need a consistent colour across rooms or phases, we hold a single batch for the whole job and specify it in the quotation."),
        ("Can it be used in a swimming pool?",
         "Yes, with the same specification as any glass pool mosaic: waterproof substrate, polymer-modified or epoxy adhesive, epoxy grout, and a matte finish on pool floors for slip resistance."),
    ],
    schema_extra=[SERVICE_SCHEMA("Recycled Glass Mosaic",
                                 "Recycled glass mosaic tiles with 70-98% post-industrial content for green-building, pool and wet-area projects.",
                                 DOMAIN + "/recycled-glass-mosaic/", DOMAIN + "/images/backsplash/bs_09_scaleblue.jpg")],
))

# --------------------------------------------------------------- shell mosaic
PAGES.append(dict(
    slug="shell-mosaic",
    crumbs="Shell Mosaic",
    title="Shell Mosaic &amp; Mother-of-Pearl Mosaic Tiles | Factory",
    desc="Shell mosaic and mother-of-pearl mosaic for spas, bathrooms and hospitality interiors. Iridescent capiz and pearl shell, mesh-mounted or panel-mounted to order.",
    h1="Shell &amp; Mother-of-Pearl Mosaic",
    lede="Shell mosaic is the one material that looks lit from within. Mother-of-pearl and capiz shell reflect light in shifting pinks, greens and silvers, so a wall changes character through the day &mdash; which is why spas and hospitality bars specify it.",
    body=(
        sec("The materials",
            "<p>Two shells do most of the work in interior mosaic:</p>",
            "<ul>"
            "<li><b>Mother-of-pearl</b> &mdash; the nacre lining of pearl oyster and freshwater mussel shells. Thicker, denser, with a deep iridescence that runs from cream to pink to green. Cut into 15&ndash;20&nbsp;mm tesserae or larger irregular pieces.</li>"
            "<li><b>Capiz</b> &mdash; the translucent windowpane shell of a Filipino bivalve. Thinner, more transparent, warmer in tone, and much lighter. Usually laminated onto a glass or acrylic backing before cutting.</li>"
            "</ul>",
            "<p>Both are natural materials, so no two tesserae are identical. That variation is the reason to use shell; if a perfectly uniform surface is wanted, glass will do it better and for less.</p>"),
        _spec("Specification",
              ["Property", "Range", "Notes"],
              [("Tessera size", "15&times;15 to 25&times;25&nbsp;mm; irregular pieces", "Smaller sizes for curved surfaces"),
               ("Thickness", "1.5&ndash;3&nbsp;mm laminated; 3&ndash;5&nbsp;mm solid", "Lamination gives stability and a flat back"),
               ("Mounting", "Mesh-backed sheets or rigid panels", "Panels for large flat walls, mesh for curves"),
               ("Finish", "Polished natural, matte, or sealed", "Sealer protects against moisture and cleaning agents"),
               ("Light behaviour", "Iridescent, directional", "Best on walls that receive side light"),
               ("Use", "Interior walls, bar fronts, spa and bathroom features", "Not for floors or exteriors")]),
        sec("Where shell mosaic works",
            "<p><b>Spa and wellness interiors.</b> The classic application: a pearl wall behind a treatment room or a hammam, lit from the side, where the iridescence does the decoration on its own.</p>",
            "<p><b>Hotel bars and reception fronts.</b> Shell catches the light of a bar's low-level lighting and reads as luxury without a metallic finish that would date.</p>",
            "<p><b>Bathroom feature walls.</b> Suitable in a bathroom provided the wall is not in direct spray and the shell is sealed. Steam is fine; prolonged soaking is not.</p>",
            "<p><b>Furniture and joinery panels.</b> Thin laminated shell on a stable backing can be used on cabinet fronts, headboards and vanity surrounds.</p>",
            "<h3>It is not a floor material</h3>",
            "<p>Shell is soft. Underfoot traffic it abrades, and in a wet floor environment the joints take water. If a pearl floor effect is wanted, the honest substitute is iridescent glass mosaic, which has a similar shift and a fraction of the maintenance.</p>"),
        sec("Care",
            "<p>Dust with a soft cloth. Clean with a pH-neutral, non-abrasive product and wipe dry; never use acidic descalers, ammonia or scouring pads, all of which dull the nacre. Sealed installations can be wiped with a damp cloth. In bathrooms, run the extractor fan &mdash; shell tolerates humidity but not standing condensation.</p>"),
    ),
    faqs=[
        ("Is shell mosaic real shell?",
         "Yes. Our mother-of-pearl is the nacre lining of pearl oyster or freshwater mussel shells; capiz is the windowpane shell of a bivalve, laminated for stability. Both are natural materials, so colour and pattern vary from piece to piece."),
        ("Can shell mosaic be used in a bathroom?",
         "Yes, on walls that are not in direct shower spray, with the shell sealed and the room ventilated. We do not recommend it inside a shower enclosure or on a bathroom floor, where abrasion and standing water will dull it."),
        ("How do you clean mother-of-pearl mosaic?",
         "A soft cloth and a pH-neutral cleaner, wiped dry. Avoid acid descalers, ammonia and abrasive pads. Sealing at installation makes routine cleaning easier and slows tarnish at the joints."),
        ("Can shell mosaic be curved or shaped?",
         "Yes &mdash; small tesserae on mesh follow a gentle curve, and for tighter radii we can supply loose pieces for direct setting on site. Send the radius and we will advise which format works."),
    ],
    schema_extra=[SERVICE_SCHEMA("Shell and Mother-of-Pearl Mosaic",
                                 "Shell and mother-of-pearl mosaic for spa, bathroom and hospitality interiors, mesh-mounted or panel-mounted.",
                                 DOMAIN + "/shell-mosaic/", DOMAIN + "/images/backsplash/bs_08_mothereofpearl.jpg")],
))

# --------------------------------------------------------------- metal mosaic
PAGES.append(dict(
    slug="metal-mosaic",
    crumbs="Metal Mosaic",
    title="Metal Mosaic Tiles &mdash; Stainless, Brass and Copper",
    desc="Metal mosaic tiles in stainless steel, brass, copper and PVD aluminium. Brushed, mirror and antique finishes for bar fronts, columns and feature walls.",
    h1="Metal Mosaic Tiles",
    lede="Metal mosaic brings a surface no other material has: it reflects the room rather than showing its own colour, and it makes a bar front or a column read as engineered rather than decorated.",
    body=(
        sec("The metals, and what each one does",
            table(["Metal", "Look", "Where it works", "Care"], [
                ("Stainless steel 304", "Cool silver, brushed or mirror", "Kitchens, bar fronts, lift lobbies", "Wipe with a damp cloth; avoid chloride cleaners"),
                ("Stainless steel 316", "As above, marine grade", "Pools, coastal projects, wet areas", "Resists salt; still needs rinsing"),
                ("Brass", "Warm gold, lacquered or unlacquered", "Hospitality bars, reception, bathroom feature walls", "Unlacquered patinas; lacquered needs gentle cleaning"),
                ("Copper", "Red-orange, living finish", "Feature panels, fireplace surrounds", "Patina develops; can be re-polished"),
                ("Antique bronze", "Dark, oxidised", "Classic and Art Deco schemes", "Dust only; avoid abrasives"),
                ("PVD aluminium", "Colour-stable gold, black, champagne", "Large facades and volume work", "Hardest wearing coloured finish"),
            ]),
            "<p>The finish matters as much as the metal. <b>Mirror</b> is dramatic but shows every fingerprint and every wave in the substrate. <b>Brushed</b> hides handling marks and is the practical choice for anything at hand height. <b>Antique and patinated</b> finishes are the most forgiving of all.</p>"),
        sec("Formats",
            "<ul>"
            "<li><b>Square and rectangular tesserae</b> &mdash; 10&times;10, 20&times;20, 25&times;25&nbsp;mm, 8&nbsp;mm thick, on mesh.</li>"
            "<li><b>Finger and strip</b> &mdash; 25&times;100&nbsp;mm and 20&times;80&nbsp;mm for a stacked or running-bond field.</li>"
            "<li><b>Hexagon and penny</b> &mdash; see <a href=\"/hexagon-mosaic/\">hexagon</a> and <a href=\"/penny-round-mosaic/\">penny round</a> formats.</li>"
            "<li><b>Panel-mounted</b> &mdash; for column cladding and curved surfaces, mounted on a flexible backing.</li>"
            "</ul>",
            "<p>Thickness is normally 8&nbsp;mm, with a 2&ndash;3&nbsp;mm grout joint. Metals expand more than ceramic, so the joint is not optional: a butt-jointed metal mosaic will buckle in a sunlit position.</p>"),
        sec("Fixing rules that decide whether it lasts",
            "<ol>"
            "<li><b>Never use acid-cure silicone.</b> The acetic acid attacks copper, brass and the lacquer on coloured aluminium. Use neutral-cure silicone or epoxy.</li>"
            "<li><b>Use a flexible adhesive</b> on any large panel or any surface that moves, and leave a perimeter movement joint.</li>"
            "<li><b>Do not grout with a metallic or iron-rich grout</b> against stainless; use a neutral epoxy or a fine cementitious grout and seal it.</li>"
            "<li><b>Protect the face during installation.</b> Peel-film protection should stay on until the wall is finished, then be removed within the recommended window so the adhesive does not bake on.</li>"
            "</ol>",
            "<p>In pool and coastal positions specify 316 stainless rather than 304. Salt and chlorine will pit 304 within a season, and no coating fixes that after the fact.</p>"),
        sec("Honest limits",
            "<p>Metal mosaic is a surface material, not a structural one. It dents if struck, it telegraphs any unevenness in the substrate, and mirror finishes require a very flat wall behind them &mdash; we ask for a 2&nbsp;mm tolerance over 2&nbsp;m and will say if a wall needs skim coating first. It is also the wrong choice for a floor in any trafficked area, where it will scratch and show every scuff.</p>"),
    ),
    faqs=[
        ("Which stainless steel should I use near a pool?",
         "Grade 316. It contains molybdenum and resists chlorides; grade 304 will pit in a pool or coastal environment within a season. The cost difference is small compared with replacing a wall."),
        ("Can brass mosaic be used in a bathroom?",
         "Yes, provided it is lacquered or waxed and the room is ventilated. Unlacquered brass will patinate in a wet room &mdash; some clients want that, others do not, so decide before ordering."),
        ("Will the metal mosaic discolour?",
         "Stainless and PVD aluminium are stable. Lacquered brass is stable unless the lacquer is scratched. Unlacquered brass and copper are living finishes and will change colour over time by design."),
        ("How do you cut and install a curved metal mosaic panel?",
         "Small tesserae on a flexible mesh follow a gentle curve; tighter radii are supplied loose for direct setting. We provide a fixing note with the panel drawing, specifying a neutral-cure adhesive and the movement joints."),
    ],
    schema_extra=[SERVICE_SCHEMA("Metal Mosaic",
                                 "Metal mosaic tiles in stainless steel, brass, copper and PVD aluminium for feature walls, bars and columns.",
                                 DOMAIN + "/metal-mosaic/", DOMAIN + "/images/artmurals/am_08.jpg")],
))
