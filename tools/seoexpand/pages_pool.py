# -*- coding: utf-8 -*-
"""SEO expansion — pool / water cluster (5 pages) + 2 exact-match intent pages.

Every page here targets a *different buyer intent* inside the same keyword set,
so the cluster does not cannibalise itself:

  /pool-tiles/       specification intent  — "pool tiles", "swimming pool tiles"
  /pool-patterns/    pattern-library intent — "pool pattern", "pool mosaic pattern"
  /pool-renovation/  project intent         — "pool renovation", "pool resurfacing"
  /pool-ideas/       inspiration intent     — "pool idea", "pool ideas"
  /handcut-mosaic-backsplash/  craft intent — "handcut mosaic backsplash"
  /art-mosaic-mural/ art intent             — "art mosaic mural"
"""
from common import sec, table, gal_section, faq_section, rel_section, img, SERVICE_SCHEMA, DOMAIN

PAGES = []

# ============================================================ 1. pool tiles
PAGES.append(dict(
    slug="pool-tiles",
    crumbs="Pool Tiles",
    title="Pool Tiles &mdash; Glass, Porcelain &amp; Stone Swimming Pool Tiles",
    desc="Swimming pool tiles made to order: glass mosaic for waterline and floor, porcelain for lanes, natural stone for coping and surrounds. Frost and chlorine proof, mesh-mounted, shipped worldwide from our Foshan factory.",
    h1="Pool Tiles",
    lede="A pool is the harshest tiling job in a building. It is permanently wet, permanently loaded with chlorine or salt, frozen in some climates, and viewed through water that magnifies every joint. This page is about choosing the tile that survives it &mdash; and the ones we make.",
    body=(
        sec("The four zones of a pool, and why one tile cannot do all four",
            "<p>Almost every failed pool tiling we are asked to replace failed because one tile was used everywhere. A swimming pool has four zones with different jobs, and the correct specification differs in each:</p>",
            table(["Zone", "What the tile must do", "What we recommend"], [
                ("Waterline (the top 150&ndash;300&nbsp;mm)", "Take sun, splash, chemical scum, freeze-thaw, and stay colour-fast", "Glass mosaic, 20&nbsp;&times;&nbsp;20&nbsp;mm or smaller, epoxy grout"),
                ("Pool floor", "Grip underfoot, hide small substrate movement, read as one colour through 2&nbsp;m of water", "Glass or porcelain mosaic, R10&ndash;R11, matte"),
                ("Steps, benches and the shallow end", "Extra grip where feet land, plus a visible edge", "Textured glass mosaic with a contrasting nosing band"),
                ("Coping, deck and surround", "Take abrasion, heat, and the transition from wet to dry", "Porcelain bullnose, travertine, or split-face stone &mdash; not glass"),
            ]),
            "<p>The mistake is not aesthetic. A polished porcelain laid on a waterline looks superb for one season; after two it shows waterline scum in a way glass never does, because porcelain's surface is slightly porous at the micro-scale and holds the deposit. Conversely, glass mosaics under a diving board take impact badly. Match the material to the zone and a pool lasts twenty years.</p>"),
        sec("Glass mosaic &mdash; the waterline and floor standard",
            "<p>Glass is the default pool tile for three reasons that are all physical, not decorative:</p>",
            "<ul>"
            "<li><b>Zero water absorption.</b> True glass mosaic absorbs effectively nothing, so it cannot be pushed apart by freeze-thaw or by water expanding in the body of the tile.</li>"
            "<li><b>Colour is in the body, not on the face.</b> A good vitreous glass is colour-through. Glaze on porcelain is a thin layer that chips; a chipped glass tessera is the same colour all the way down.</li>"
            "<li><b>Small units handle movement.</b> A 4&nbsp;m pool shell moves. A 20&nbsp;mm tessera on mesh accommodates millimetres of movement through its joints; a 600&nbsp;mm tile does not and cracks or debonds.</li>"
            "</ul>",
            "<p>We supply pool glass mosaic in 10&nbsp;&times;&nbsp;10, 20&nbsp;&times;&nbsp;20 and 25&nbsp;&times;&nbsp;25&nbsp;mm, on fibreglass mesh in 300&nbsp;&times;&nbsp;300&nbsp;mm sheets, in flat matte, iridescent and handcut irregular faces. Iridescent is the one to be careful with: it is beautiful underwater and it is a coating, so it belongs on interior pools and spas rather than an exposed outdoor pool in a freeze zone.</p>",
            '<div class="callout"><p><b>Salt-water pools:</b> glass mosaic is the correct choice, not because salt attacks tile (it does not, at pool concentrations) but because salt chlorinators run at a higher total dissolved solids and the grout is what fails. Specify an epoxy grout and the salt question mostly disappears.</p></div>'),
        sec("Porcelain and ceramic &mdash; the honest case for them",
            "<p>Porcelain mosaic costs less than glass and is genuinely better in two places: lane lines in a long lap pool, and any pool where the owner wants a flat, non-sparkling surface. Frost-proof porcelain (water absorption under 0.5%) with an R11 texture is a legitimate pool floor.</p>",
            "<p>What porcelain is not good at is the waterline, for the deposit reason above, and repairs. A chipped porcelain tessera shows a pale body under a coloured glaze; a chipped glass one does not. If the pool is commercial and will be scrubbed with a machine, porcelain wins on abrasion. If it is private and looked at every day, glass wins on colour.</p>"),
        sec("Natural stone &mdash; surrounds, coping, and one warning",
            "<p>Stone belongs around a pool more than in it. Travertine, limestone, basalt and granite are all fine for coping and decking provided they are specified correctly: honed or bush-hammered, never polished (polished stone plus water is a slip hazard that no rating fixes), sealed, and laid with a slip-resistant joint.</p>",
            "<p>Inside the water, stone works but has two real costs. It is porous, so it needs sealing and re-sealing in a pool environment. And it moves with temperature differently from the shell, which is exactly the condition that debonds large stone pieces. We lay stone in pools as tesserae on mesh, 10&ndash;20&nbsp;mm, which behaves far better than slabs.</p>"),
        sec("The specification sheet we need from you",
            "".join([
                "<p>Send these seven numbers and we can quote a fixed price, not a range:</p>",
                "<ol>",
                "<li>Pool type: private, hotel, lap, plunge, spa/hammam &mdash; and indoor or outdoor.</li>",
                "<li>Water dimension: length &times; width &times; average depth, plus the waterline height (perimeter &times; 0.3&nbsp;m).</li>",
                "<li>Shell: concrete, shotcrete, panel or liner conversion.</li>",
                "<li>Zones to be tiled: waterline only, floor only, or full interior.</li>",
                "<li>Water chemistry: chlorine, salt chlorinator, bromine, ozone or mineral.</li>",
                "<li>Climate: does the pool freeze? For how many weeks?</li>",
                "<li>Design: solid colour, waterline band, floor pattern, or a full mural.</li>",
                "</ol>",
                "<p>With those we return a per-square-metre figure, a sheet count with 10% wastage already included, an installation drawing, and a lead time. Typical production is 3&ndash;5 weeks for standard glass, 5&ndash;9 weeks if the design is a handcut mural.</p>",
            ])),
    ),
    faqs=[
        ("What are the best tiles for a swimming pool?",
         "Glass mosaic for the waterline and the pool floor, porcelain mosaic where abrasion or budget is the driver, and natural stone or bullnose porcelain for the coping and deck. The single most common specification error is using one material in all four zones."),
        ("Can I use normal bathroom tiles in a pool?",
         "Rarely. A wall tile for a bathroom is usually not frost-proof, not rated for permanent immersion, and its glaze will not survive chlorine plus sun. A pool tile needs water absorption under 0.5%, an R10 or better slip rating on the floor, and a body colour that does not show when it chips."),
        ("How many square metres of pool tile do I need?",
         "Take the floor area, add the wall area down to the depth you are tiling, and add the waterline band at 0.3 m height around the perimeter. Then add 10% for cuts and breakage. We do this calculation from your dimensions and quote in whole sheets so you are not short at the end of the job."),
        ("What size pool tile is best?",
         "Small. 20 x 20 mm to 25 x 25 mm glass mosaic is the industry standard because small units tolerate shell movement and read as a single colour underwater. Large format tile in a pool looks flat and is prone to debonding and cracking at the shell's stress points."),
        ("Is glass mosaic slippery in a pool?",
         "Polished glass is slippery when wet, which is why a pool floor should be matte or lightly textured glass rather than polished, and the steps should have a textured nosing. With a 2-3 mm epoxy joint, matte glass mosaic reaches roughly R11, which is the normal requirement for a pool floor and wet deck."),
        ("Do pool tiles need epoxy grout?",
         "For salt-water pools, spas and any commercial pool, yes. Epoxy grout does not absorb water, does not support biofilm, and survives the higher TDS of a salt chlorinator. For a private chlorine pool a polymer-modified cement grout is acceptable but will need attention sooner."),
    ],
    schema_extra=[SERVICE_SCHEMA("Pool Tiles",
                                 "Glass, porcelain and natural stone pool tiles for swimming pool waterline, floor, steps, coping and deck, made to order and mesh-mounted.",
                                 DOMAIN + "/pool-tiles/", DOMAIN + "/images/pool/insitu-10-illuminated-infinity.jpg")],
))

# ========================================================= 2. pool patterns
PAGES.append(dict(
    slug="pool-patterns",
    crumbs="Pool Patterns",
    title="Pool Mosaic Patterns &mdash; Repeats, Borders and Floor Layouts",
    desc="Pool mosaic patterns from our own library: wave repeats, scroll borders, shell inserts, medallions and geometric fields. Shown as real cut designs, scalable to your pool, with the layout maths explained.",
    h1="Pool Mosaic Patterns",
    lede="A pool pattern is a piece of geometry that has to survive being cut into thousands of 20&nbsp;mm pieces, mirrored across a centre line and seen through moving water. These are the pattern families we cut most, and the rules that make them work.",
    body=(
        sec("Three pattern types, three completely different budgets",
            "<p>Before choosing a look, understand which of the three structural types you are buying, because they differ by an order of magnitude in cost per square metre.</p>",
            table(["Type", "How it is made", "Relative cost", "Best for"], [
                ("Repeating field", "One motif tile drawn once, repeated on mesh in both directions", "1&times; (base)", "Whole floor, large areas, lap pools"),
                ("Border / waterline band", "A horizontal repeat cut to a fixed band height, typically 150&ndash;300&nbsp;mm", "1.5&ndash;2&times;", "Waterline, step nosings, defining the pool edge"),
                ("Single composition", "One design cut once &mdash; medallion, mural, freeform motif", "4&ndash;10&times;", "Floor centre, spa, feature wall, deep-end focal point"),
            ]),
            "<p>Most successful pools combine all three: a cheap repeating field, a band that gives the water a horizon line, and one single composition where the eye lands. Pools that look expensive usually spent their money on layout, not on tessera count.</p>"),
        sec("The pattern families we cut",
            "<p><b>Currents.</b> Flowing wave bands that read as movement through water. The motif has to be cut so the repeat is not visible &mdash; we join at a wave crest, never mid-slope, otherwise the eye finds the seam from the poolside. Best in two or three blues with a single light accent.</p>",
            "<p><b>Spirals and swirls.</b> A single spiral in the deep end acts as a focal point without needing a figurative subject. Spirals must be laid to concentric setting-out rings; laid to a grid they scallop visibly.</p>",
            "<p><b>Scrolls and vines.</b> The classical option: fleur-de-lis, acanthus scroll, lotus vine. Greek and Roman pools used these for a reason &mdash; a scroll reads correctly from any angle, so it does not matter which side of the pool you swim from.</p>",
            "<p><b>Marine motifs.</b> Dolphins, shells, nautilus, coral, fish schools. Highest recognisability, highest risk: a badly drawn dolphin is worse than no dolphin. Ask for the proof drawing before cutting &mdash; we send it as standard.</p>",
            "<p><b>Shell and fan inserts.</b> Individual 200&ndash;400&nbsp;mm motifs set into a plain field at intervals, usually along the floor edge or on the steps. The cheapest way to make a plain pool look designed.</p>",
            "<p><b>Geometric fields.</b> Pinwheel, basketweave, hexagon, herringbone. In a pool the value is orientation: a geometric field with a strong axis makes a long pool look longer, which is why lap pools usually want a linear field, not an organic one.</p>"),
        sec("Layout maths &mdash; the part that decides whether it looks right",
            "<p>Pattern problems in pools are almost never the motif. They are the layout:</p>",
            "<ul>"
            "<li><b>Mirror, don't repeat blindly.</b> A single focal composition should be mirrored across the pool's long centre axis, so both sides of the pool see it the same way. Cut the drawing mirrored and label the sheets L and R.</li>"
            "<li><b>Band height is fixed by the waterline.</b> The waterline band must be deep enough to stay out of the water-scum range as the level moves. 300&nbsp;mm above and below the design water level is the safe band.</li>"
            "<li><b>Whole motifs, never cut motifs.</b> Set out from the centre outward so the pattern terminates with whole units at the edges, and take up the remainder in the perimeter joint or the surround.</li>"
            "<li><b>Slope breaks the pattern.</b> On the transition from wall to floor, and at the hopper (the deep-end slope), the pattern must be given a deliberate break line &mdash; a band or a joint. Patterns that try to continue across a slope always look wrong.</li>"
            "<li><b>Lane markers are pattern too.</b> On a lap pool with racing lanes, put the pattern between the lanes and keep the lane lines a solid dark colour, or the swimmer cannot read the line.</li>"
            "</ul>",
            '<div class="callout"><p><b>Send us the pool drawing with the water level marked.</b> Two numbers above all: the waterline height and the depth at the hopper. Without them a pattern is a design; with them it is a fabrication drawing.</p></div>'),
        sec("Colour in water &mdash; what actually happens",
            "<p>Water absorbs red first. A warm terracotta floor at 5&nbsp;cm will look grey-teal at 2&nbsp;m. This is not a reason to avoid warm colours; it is a reason to test them:</p>",
            "<ul>"
            "<li><b>Blues and greens</b> survive depth and gain luminous quality &mdash; the standard pool palette exists because it works.</li>"
            "<li><b>White and off-white</b> is the safest choice for making a pool look larger and cleaner, and it hides waterline deposits better than any saturated colour.</li>"
            "<li><b>Red, orange, gold</b> turn dull at depth. Use them in the shallow end, on the steps and on the surround, where they are seen through centimetres of water.</li>"
            "<li><b>Black</b> is spectacular in an infinity pool and unforgiving about every joint and every bit of debris. It requires an epoxy grout in the same colour and a genuinely flat substrate.</li>"
            "</ul>",
            "<p>Anything you are unsure about, we can cut as a 300&nbsp;&times;&nbsp;300&nbsp;mm sample and you can drop it in a bucket of water. That test has saved more pools than any render.</p>"),
        sec("How a pattern becomes a shipped order",
            "<ol>"
            "<li>You send the pool drawing, the water level, and either a reference image or a description.</li>"
            "<li>We return a scaled proof drawing at 1:20 with the repeat marked and the sheet layout numbered.</li>"
            "<li>You mark it up. This round usually takes two iterations and is free.</li>"
            "<li>We cut a 300&nbsp;&times;&nbsp;300&nbsp;mm strike-off in the final colours for approval.</li>"
            "<li>Production, 3&ndash;9 weeks depending on handcut content.</li>"
            "<li>Sheets are boxed in installation sequence with a setting-out drawing, so your tiler lays the pool in the order we cut it.</li>"
            "</ol>"),
    ),
    faqs=[
        ("Can you match a pool pattern I saw in a photo?",
         "Usually, yes. Send the photograph plus the size of the area it has to cover. We redraw it to your dimensions and send a scaled proof for approval before any cutting. Photographs taken from a bad angle need the proportions corrected, which we do as part of the redraw."),
        ("What is the most popular pool mosaic pattern?",
         "A white or pale blue repeating field with a contrasting waterline band, plus one focal motif in the deep end. It is popular because it is affordable, it makes the pool look larger, and it does not date. Wave repeats and lotus or shell inserts are the two motifs we cut most."),
        ("How do you hide the seam in a repeating pool pattern?",
         "By joining the motif at a natural break rather than an arbitrary point - the crest of a wave, the centre of a scroll, the axis of a flower - and by making the repeat a whole number of sheets. If the pool's length is not a whole multiple, the remainder goes into the perimeter and is covered by the band."),
        ("Do pool patterns work on the vertical wall as well as the floor?",
         "Yes, and they must be considered together. The wall-to-floor transition is where most pattern failures happen, because the motif is drawn flat and then has to turn a corner. We supply the transition sheets pre-cut with the break line built in."),
        ("How much does a patterned pool floor cost compared with plain?",
         "A repeating field costs about the same as a plain field of the same material. A waterline band adds roughly 50 to 100 percent to the band area only. A single composition - medallion or mural - is four to ten times the per-square-metre cost of the field and is priced as a one-off, not by area."),
    ],
    schema_extra=[SERVICE_SCHEMA("Pool Mosaic Patterns",
                                 "Repeating pool mosaic patterns, waterline bands, borders, medallions and single compositions cut to your pool dimensions.",
                                 DOMAIN + "/pool-patterns/", DOMAIN + "/images/pool/pp-02-flowing-current-spiral.jpg")],
))

# ======================================================== 3. pool renovation
PAGES.append(dict(
    slug="pool-renovation",
    crumbs="Pool Renovation",
    title="Pool Renovation &mdash; Retiling and Resurfacing an Existing Pool",
    desc="How to retile a pool that has failed: what plaster does wrong, how to prepare old shell, when you can tile over existing plaster, downtime, sequence and real costs. Mosaic supply cut to an existing pool's dimensions.",
    h1="Pool Renovation with Mosaic",
    lede="Most pool renovation money is spent underground, on preparation, not on tile. This page is the sequence we recommend to contractors and owners replacing a failed plaster or delaminated tile finish &mdash; and the four points where a renovation usually goes wrong.",
    body=(
        sec("First, diagnose what actually failed",
            "<p>Retiling a pool without knowing why the old finish failed means buying the same failure again. There are four common causes and they need four different fixes:</p>",
            table(["What you see", "Real cause", "What the renovation must include"], [
                ("Chalky, staining plaster that goes rough", "Plaster eroding; calcium leaching", "Full removal to shell, or a bonded render coat, then waterproofing"),
                ("Tiles lifting in sheets, hollow sound", "Bond failure &mdash; usually no waterproofing, or adhesive used on a wet shell", "Remove all loose tile, re-waterproof, use a cement-based adhesive rated for immersion"),
                ("Cracks following the shell's stress lines", "Structural movement, or no movement joints", "Decoupling membrane plus perimeter movement joints, not just new tile"),
                ("Rust stains around fittings", "Corroding embedment or rebar at cover depth", "Structural repair before any tiling &mdash; tiling over it hides nothing"),
            ]),
            "<p>Two cheap diagnostics before you commit: tap every square metre with a hammer and mark hollow areas with chalk, and take a moisture reading on the shell after draining. A shell that is still reading damp will debond any tile laid on it, regardless of the adhesive.</p>"),
        sec("Can you tile over the existing finish?",
            "<p>Sometimes. The honest rule we give contractors:</p>",
            "<ul>"
            "<li><b>Tile over tile:</b> only if the existing tile is fully bonded (no hollow notes at all), the surface is sound and flat to 3&nbsp;mm over 2&nbsp;m, and there is room for the new build-up without changing the waterline or the skimmer throat height. That last point kills more tile-over jobs than bond strength.</li>"
            "<li><b>Tile over plaster:</b> only after the plaster is stripped back to a sound, roughened surface and a waterproof membrane is applied. Plaster is not a substrate; it is a coating.</li>"
            "<li><b>Never tile over paint, fibreglass or a liner.</b> Every one of these has a different modulus of movement and a different bond mechanism. Strip and start again.</li>"
            "</ul>",
            '<div class="callout"><p><b>The waterline trap.</b> A renovation that adds 8&ndash;10&nbsp;mm of build-up raises the finished floor. If the skimmer mouth, the overflow weir and the step nosings are not adjusted for that, the pool will not skim properly and the top step will become a trip hazard. Measure the whole system before choosing the build-up, not after.</p></div>'),
        sec("The sequence that works",
            "<ol>"
            "<li><b>Drain and inspect.</b> Photograph everything before demolition &mdash; you will want the evidence when a fitting has to be repositioned.</li>"
            "<li><b>Strip.</b> Remove failed tile or plaster to a sound substrate. Hydro-demolition is faster and less damaging to the shell than a breaker.</li>"
            "<li><b>Repair.</b> Rebar, cracks, spalled render, and any fitting that has failed. Not later &mdash; now.</li>"
            "<li><b>Render / level.</b> Bring the shell to a true plane. Mosaic telegraphs every lump; a 3&nbsp;mm ridge is visible across a pool floor.</li>"
            "<li><b>Waterproof.</b> Two-coat cementitious membrane, or an epoxy system, with reinforcing tape at every internal corner and at the wall-floor junction.</li>"
            "<li><b>Set out.</b> Establish the centre lines and the waterline band from the *new* finished levels.</li>"
            "<li><b>Tile.</b> Waterline first, then walls downward, then the floor from the centre outward. Epoxy grout for salt and commercial pools.</li>"
            "<li><b>Cure and refill.</b> Follow the adhesive and grout cure times exactly. Refilling too early is the single most common cause of a renovation failing in its first season.</li>"
            "</ol>"),
        sec("Downtime and the season to do it",
            "<p>For a typical 8&nbsp;&times;&nbsp;4&nbsp;m private pool, a full retile is 3&ndash;5 weeks on site, of which tiling itself is 7&ndash;10 working days. The rest is demolition, waterproofing cure and refilling.</p>",
            "<p>Where you have a choice, renovate at the start of the dry season, not the end. The shell needs to dry, the waterproofing needs to cure without rain, and you want a full season of use afterwards to catch any defect while the contractor is still responsible. A pool retiled in the last week of summer is a pool whose first winter is also its test.</p>"),
        sec("Scope options &mdash; what each one actually buys you",
            table(["Scope", "What is replaced", "Cost index", "Lifespan gained"], [
                ("Waterline only", "Top 300 mm band, new band design", "1&times;", "5&ndash;10 years, cosmetic"),
                ("Waterline + steps", "Band plus visible nosings", "1.5&times;", "5&ndash;10 years"),
                ("Full interior retile", "All tile, new waterproofing", "8&ndash;12&times;", "20&ndash;30 years"),
                ("Full interior + new coping", "Tile plus deck edge", "12&ndash;18&times;", "20&ndash;30 years, whole pool renewed"),
            ]),
            "<p>We supply the mosaic for any of these scopes, cut to your measured dimensions with 10% wastage, in installation sequence with a setting-out drawing. We do not install; we will review your contractor's tiling method statement before the work starts, which is where most of the value is.</p>"),
    ),
    faqs=[
        ("How long does a pool renovation take?",
         "A full interior retile of a private pool is typically 3 to 5 weeks on site: about a week of demolition and repair, a week of render and waterproofing with cure time, 7 to 10 working days of tiling, then grouting, cure and refill. Waterline-only work is 3 to 5 days."),
        ("Can you retile a pool without draining it?",
         "Not properly. Underwater repair is possible for small areas with diving equipment, but a renovation - new waterproofing and new tile - needs a dry, drained shell so the membrane can cure and the adhesive can bond. A drained pool is also the only way to inspect the shell."),
        ("Is it cheaper to replaster or to retile?",
         "Replaster is cheaper on day one and needs repeating in 7 to 12 years. A mosaic retile costs more but lasts 20 to 30 years, and because the mosaic is the waterproof layer as well as the finish, it removes the recurring plaster cycle. Over a 25-year horizon, retiling is usually the lower total cost."),
        ("Why did my pool tiles fall off?",
         "In order of frequency: no waterproof membrane behind the tile, adhesive that was not rated for permanent immersion, tiling onto a shell that was still damp, and no movement joints at the wall-floor junction so thermal movement sheared the bond. All four are specification errors, not tile defects, which is why the renovation has to change the method and not just the tile."),
        ("Do I need a new waterline if I retile the floor?",
         "If the old waterline is sound and you are keeping the same finished level, no. If the new build-up raises the floor, yes - the band has to move with the water level. In practice most full retiles do the waterline anyway because it is the visible part and it is a small share of the cost."),
    ],
    schema_extra=[SERVICE_SCHEMA("Pool Renovation Mosaic Supply",
                                 "Mosaic cut to measured dimensions for pool renovation and resurfacing projects, with setting-out drawings and installation sequence.",
                                 DOMAIN + "/pool-renovation/", DOMAIN + "/images/pool/insitu-04-curved-wave-feature.jpg")],
))

# ============================================================ 4. pool ideas
PAGES.append(dict(
    slug="pool-ideas",
    crumbs="Pool Ideas",
    title="Pool Ideas &mdash; 12 Mosaic Swimming Pool Design Ideas",
    desc="Twelve pool ideas from real projects: illuminated infinity pools, waterline bands, floor medallions, lap-pool lanes, spa and hammam, courtyard plunge pools. Each idea comes with the technical constraint that decides whether it works.",
    h1="Pool Ideas",
    lede="Twelve ideas, each one taken from a pool we have actually supplied, and each one with the constraint that decides whether it works in your pool. An idea without its constraint is a render.",
    body=(
        sec("1. The illuminated pool",
            "<p>Mosaic is the only finish that takes pool lighting well. Light refracts off the irregular tessera faces at slightly different angles, so an illuminated pool glows instead of showing a flat disc of light. The constraint: keep the palette light and the tessera faceted or iridescent, because a dark matte floor absorbs the light and the pool reads as a hole.</p>",
            table(["Idea", "The constraint that decides it"], [
                ("2. Waterline band in a contrasting colour", "The band must sit 300 mm clear of the moving water level, or it becomes a scum line"),
                ("3. Floor medallion at the entry point", "Mirror the composition across the pool's centre axis so both sides read it the same way"),
                ("4. Lap pool with a single dark lane line", "Lane markings must be solid colour, not pattern, or the swimmer loses the line"),
                ("5. Infinity edge in dark mosaic", "Black or deep blue needs epoxy grout in the same colour and a flat substrate - it hides nothing"),
                ("6. Spa and hammam in warm tones", "Warm colours must be used where the water is shallow; at depth, red shifts to grey"),
                ("7. Courtyard plunge pool with a full-height mural", "Wall murals need the waterline break built into the drawing, not cut on site"),
                ("8. Freeform pool following a garden path", "Freeform edges need handcut tesserae at the perimeter; mesh sheets cannot follow a curve"),
                ("9. Children's pool with a graduated depth", "Contrast the depth change with a band, so the shallow edge is unmistakable from above"),
                ("10. Rooftop pool with a wave repeat", "Wind exposure means a fully bonded, sealed system - no voids behind the mesh"),
                ("11. Hotel pool with a repeated brand motif", "A repeat must be a whole number of sheets or the seam shows at the pool's end wall"),
                ("12. Indoor lap pool in flowing currents", "Indoor pools need the currents to run lengthwise or the room reads as too short"),
            ]),
            "<p>Two of these are cheap. A waterline band and a set of shell inserts on the steps cost very little and change how designed a pool looks more than anything else per dollar spent. One of them &mdash; the full-height mural &mdash; is the expensive end, and is worth it only when the wall is visible from the house.</p>"),
        sec("The four ideas that fail most often, and why",
            "<ul>"
            "<li><b>A dark pool in a cold climate.</b> Dark mosaic absorbs heat and looks superb in the Mediterranean. In a cool climate it makes the pool read as a black hole and the water colder than it is.</li>"
            "<li><b>A mural on a wall nobody sees.</b> Check the sightlines from the house, the terrace and the dining table before commissioning a mural wall. If the answer is 'from the pool while swimming', a floor motif is the better buy.</li>"
            "<li><b>Very large tesserae on a freeform edge.</b> Anything over 25&nbsp;mm cannot turn a tight radius without lipping. Freeform plus small tessera, always.</li>"
            "<li><b>Pattern without a break at the slope.</b> The hopper slope is where the pattern must stop. Drawings that continue a motif down a slope look broken in reality.</li>"
            "</ul>"),
        sec("How to brief us on an idea",
            "<p>A good brief is four items: the pool drawing with dimensions, the water level marked, the direction of view (where people sit and look at the pool), and one reference image. From that we return a proof drawing, a material proposal per zone, and a price per square metre. Ideas still in a photograph on your phone are fine &mdash; we work from those every week.</p>",
            '<div class="callout"><p><b>Free proof, no obligation.</b> We draw the pool before quoting. If the drawing is wrong, the price is meaningless, so we do the drawing first.</p></div>'),
    ),
    faqs=[
        ("What is the most affordable way to make a plain pool look designed?",
         "A contrasting waterline band plus a set of shell or fan inserts on the steps. Both are small areas, both are visible from everywhere around the pool, and together they cost a fraction of a full floor pattern."),
        ("What colour pool mosaic makes the water look bluest?",
         "White and very pale blue. The blue of pool water is largely the water itself plus the sky; a white floor reflects the maximum light and gives the classic bright turquoise. A deep blue floor gives a darker, more dramatic water and is less forgiving of debris."),
        ("Are dark pool tiles a bad idea?",
         "They are a strong idea with three conditions: a warm climate, a genuinely flat substrate, and an epoxy grout matched to the tile. Fail any of the three and a dark pool shows every defect. In a cool climate they also make the water look colder than it is."),
        ("Can a pool have a mural on the wall instead of the floor?",
         "Yes, and it is often the better choice when the wall is seen from the house or a terrace. A wall mural is easier to install and to view than a floor mural, which is only properly seen from directly above. Budget roughly the same per square metre for the same material."),
        ("Do you provide design drawings before I order?",
         "Yes. We redraw your idea to your pool's dimensions and send a scaled proof for marking up, free, before any quote is fixed. Two rounds of revision is normal and included."),
    ],
    schema_extra=[SERVICE_SCHEMA("Pool Ideas and Design Proofs",
                                 "Swimming pool mosaic design ideas with free scaled proof drawings before ordering.",
                                 DOMAIN + "/pool-ideas/", DOMAIN + "/images/pool/insitu-14-freeform-backyard.jpg")],
))

# ============================================== 5. handcut mosaic backsplash
PAGES.append(dict(
    slug="handcut-mosaic-backsplash",
    crumbs="Handcut Mosaic Backsplash",
    title="Handcut Mosaic Backsplash &mdash; Hammer-Cut Glass &amp; Stone Panels",
    desc="A handcut mosaic backsplash is cut tessera by tessera with hammer and hardie, not assembled from mesh sheets. What that changes in the look, the joint, the heat zone behind a hob, and the cost.",
    h1="Handcut Mosaic Backsplash",
    lede="A handcut backsplash is not a style of tile. It is a production method: every tessera is cut individually with a hammer and a hardie, so the pieces are slightly irregular, the andamento (the flow of the rows) can turn a corner, and the finished surface has a life that factory mesh sheets cannot imitate.",
    body=(
        sec("What 'handcut' actually changes",
            table(["", "Factory mesh sheet", "Handcut mosaic"], [
                ("Tessera shape", "Identical, square, machine-cut", "Slightly irregular, each one individual"),
                ("Row flow (andamento)", "Fixed grid, rows run parallel", "Rows can follow a contour, a leaf, a horizon"),
                ("Colour transition", "Banded, because sheets are pre-mixed", "Graduated tessera by tessera"),
                ("Joint width", "Uniform 2&nbsp;mm", "1&ndash;3&nbsp;mm, varying with the cut"),
                ("Mounting", "Glued to fibreglass mesh", "Face-taped or paper-faced, or hand-set on site"),
                ("Cut-to-fit at edges", "Tiler cuts sheets on site", "Pre-cut to your opening and outlet positions"),
                ("Cost per m&sup2;", "Base", "2&ndash;4&times; for labour"),
            ]),
            "<p>The visible difference is not 'rustic'. A good handcut backsplash is more precise than a mesh sheet in the places that matter &mdash; edges, corners, around outlets &mdash; and less precise in a way the eye reads as handmade. That is the whole point, and it is also why we ask for the elevation drawing: we cut to your sockets, not to a notional rectangle.</p>"),
        sec("The andamento rule &mdash; why some handcut panels look dead",
            "<p>Andamento is the direction the rows travel. It is the single skill that separates a mosaic panel from a picture made of small squares:</p>",
            "<ul>"
            "<li><b>Rows follow form.</b> Around a circle, the rows circle. Along a horizon, they run horizontally. Around a bird's wing, they follow the feather direction.</li>"
            "<li><b>Rows do not stop dead.</b> They turn, converge or terminate in a deliberate edge, never in a straight cut across the design.</li>"
            "<li><b>Outlines are single tessera wide.</b> Two tessera of outline read as a border; one reads as drawing.</li>"
            "<li><b>Contrast is placed, not distributed.</b> Bright accents go where the light falls, not evenly around the panel.</li>"
            "</ul>",
            "<p>If you already have a design you like, check its andamento before anything else. If the rows are a uniform grid, it will look like pixel art enlarged, no matter what it costs.</p>"),
        sec("The heat zone &mdash; the one technical decision nobody mentions",
            "<p>A backsplash behind a gas hob or a range gets hot, and the heat is uneven. Three consequences:</p>",
            "<ul>"
            "<li><b>Glass behind a hob</b> is fine if it is a vitreous glass with colour in the body. Iridescent and coated glasses can craze. Keep coated glass at least 300&nbsp;mm outside the burner footprint.</li>"
            "<li><b>Stone behind a hob</b> is the safer choice for heat but needs sealing, because cooking grease plus a porous stone is a stain that never comes out.</li>"
            "<li><b>The adhesive matters more than the tile.</b> Use a cement-based adhesive rated for the temperature, not a dispersion (ready-mixed) adhesive, which softens with heat.</li>"
            "</ul>",
            "<p>The same logic applies to a backsplash behind a sink or a coffee station: it is a wet zone, so the grout should be epoxy or a sealed cement grout, and the substrate should be waterproofed behind the splash area. Handcut is not an excuse for skipping waterproofing.</p>"),
        sec("Sizes, heights and the practical details",
            "<p>Standard backsplash heights are 450&nbsp;mm to the underside of upper cabinets, 600&nbsp;mm behind a range, and full height to the hood or ceiling on a feature wall. We work to your elevation drawing and give you a panel-by-panel layout, because a full-height handcut wall should arrive in sections that a tiler can handle without a scaffold.</p>",
            "<p>Tessera size: 10&nbsp;&times;&nbsp;10&nbsp;mm for detail and figurative work, 20&nbsp;&times;&nbsp;20&nbsp;mm for a classic field, 25&nbsp;&times;&nbsp;25&nbsp;mm and above where the wall is large and viewed from across a room. Behind a hob, smaller tessera means more joints, which means more places for grease to sit &mdash; 20&nbsp;mm is the sensible compromise.</p>",
            "<p>Mounting: for a kitchen we normally face-tape the panels in numbered sections, so the tiler removes the tape after fixing. Paper-faced is better where the design has fine detail and the wall is uneven.</p>"),
        sec("Installation in an occupied kitchen",
            "<p>A backsplash is a two-day job for a competent tiler, and it can be done over an existing sound tiled surface with a suitable primer and a build-up you can live with. What it cannot be is done without isolating the power to the outlets &mdash; we cut the panels to your socket positions, so the sockets come off and go back on, which means an electrician is part of the schedule.</p>",
            "<p>Sequence: protect the counter, isolate power, remove outlets, prime the substrate, dry-lay the numbered panels, fix in order, cure, grout, refit outlets, seal if stone. Lead time from approved proof to shipping is typically 5&ndash;8 weeks for handcut work.</p>"),
    ),
    faqs=[
        ("What is a handcut mosaic backsplash?",
         "A backsplash made from mosaic tesserae that are cut individually by hand with a hammer and hardie, rather than assembled from factory-made mesh sheets. The pieces are slightly irregular and the rows can follow the design's contours, which is what gives it a hand-made surface."),
        ("Is a handcut mosaic backsplash worth the extra cost?",
         "It is when the panel is a designed picture, when it has to run full height, or when it has to fit precisely around outlets and a hood. It is not worth it for a plain field of one colour, where a good factory mesh sheet does the same job for a quarter of the price."),
        ("How do you clean a handcut mosaic backsplash?",
         "Warm water with a pH-neutral cleaner and a soft brush. Never an acidic descaler on stone or on cement grout, and never a scouring pad on glass tessera - it dulls the surface permanently. Epoxy grout behind a hob makes cleaning much easier."),
        ("Can handcut mosaic go behind a gas hob?",
         "Yes, with limits. Vitreous glass with colour in the body is fine; coated and iridescent glass should stay 300 mm outside the burner footprint. Use a cement-based adhesive rated for heat rather than a ready-mixed one, and seal natural stone."),
        ("How long does a handcut backsplash take to make?",
         "Five to eight weeks from approved proof, depending on size and detail. The cutting itself is a few days for a domestic kitchen; most of the lead time is drawing, proofing and finishing the edges and the mounting."),
    ],
    schema_extra=[SERVICE_SCHEMA("Handcut Mosaic Backsplash",
                                 "Handcut glass and stone mosaic backsplash panels, cut tessera by tessera with hammer and hardie and face-mounted to your elevation drawing.",
                                 DOMAIN + "/handcut-mosaic-backsplash/", DOMAIN + "/images/backsplash/bs_02_peacock.jpg")],
))

# ========================================================== 6. art mosaic mural
PAGES.append(dict(
    slug="art-mosaic-mural",
    crumbs="Art Mosaic Mural",
    title="Art Mosaic Mural &mdash; Commissioned Mosaic Artwork for Walls",
    desc="An art mosaic mural is an artwork first and a wall finish second. How a commissioned art mosaic is designed, drawn, cut and signed, in smalti, glass and gold, from a 1 m panel to a 20 m facade.",
    h1="Art Mosaic Mural",
    lede="An art mosaic mural is judged as art, not as tiling. That single fact changes everything about how it should be made: the drawing comes before the material, the andamento carries the image, and the surface is allowed to be uneven because the light needs somewhere to land.",
    body=(
        sec("Art mural, decorative mural, or tile feature &mdash; three different products",
            "<p>These get sold as if they were the same thing. They are not, and the budget difference is tenfold.</p>",
            table(["", "Tile feature", "Decorative mural", "Art mosaic mural"], [
                ("Designed by", "Pattern catalogue", "Studio designer from references", "Artist, to a brief or an existing work"),
                ("Primary material", "Porcelain / glass mesh sheet", "Glass or stone mosaic", "Smalti, gold smalti, handcut glass and stone"),
                ("Andamento", "Grid", "Follows the design loosely", "Deliberate &mdash; the flow carries form and light"),
                ("Tessera", "Uniform", "Uniform to semi-irregular", "Cut per position, sizes vary with the image"),
                ("Edition", "Repeatable", "Repeatable with variation", "One-off, signed, with a drawing"),
                ("Price per m&sup2; index", "1&times;", "2&ndash;4&times;", "6&ndash;15&times;"),
            ]),
            "<p>Most of the 'mosaic murals' sold online are the middle column. That is a legitimate product and we make them. But if what you want is the third column &mdash; an artwork that would not look out of place in a gallery &mdash; the process is different and it starts with a drawing on paper, not a colour chart.</p>"),
        sec("Why smalti, and when gold is the right answer",
            "<p><b>Smalti</b> is hand-poured opaque glass, cut into irregular tesserae. It has three properties that matter to an artwork and not at all to a bathroom wall: the colour is deep and slightly variable across the surface, the cut face is angled so each tessera catches light differently, and it can be cut to a shape, not just a square. Byzantine mosaic is smalti for exactly these reasons.</p>",
            "<p><b>Gold smalti</b> is a sheet of gold leaf sandwiched between glass. It does not read as yellow; it reads as light, and it changes through the day. The rule we use: gold is a light source inside the composition, not a colour. Put it where light would fall &mdash; a halo, a horizon, a rim &mdash; and a little goes a very long way. Cover a wall in it and it becomes wallpaper.</p>",
            "<p><b>Handcut glass and stone</b> for everything else: glass for saturation and for blues and greens, stone (marble, travertine, slate) for weight, skin tones and for large quiet areas where a glass surface would be too busy.</p>"),
        sec("The commission process",
            "<ol>"
            "<li><b>Brief.</b> Wall dimensions, viewing distance, light direction, the room's palette, and what the artwork is about. A photograph of the space is worth more than a paragraph of description.</li>"
            "<li><b>Sketch.</b> One or two directions at small scale, in colour, to choose between. This is where a commission is won or lost.</li>"
            "<li><b>Cartoon.</b> The chosen sketch is enlarged to full size as a drawing &mdash; the cartoon &mdash; with the tessera layout and the andamento worked out. You approve this, not a colour swatch.</li>"
            "<li><b>Strike-off.</b> A 300&nbsp;&times;&nbsp;300&nbsp;mm sample of the actual materials in the actual light. Smalti photographs badly; you have to see it.</li>"
            "<li><b>Cutting and setting.</b> Tesserae cut to the cartoon, laid face-down or face-up depending on the method, sectioned for transport.</li>"
            "<li><b>Documentation.</b> Photographs at each stage, numbered sections, and a setting-out drawing so the installation matches the cartoon.</li>"
            "</ol>",
            '<div class="callout"><p><b>What we need to start:</b> a wall photograph with a dimension, the light direction, and a sentence about the subject. Everything else is a conversation.</p></div>'),
        sec("Scale, viewing distance and detail density",
            "<p>The most common mistake in a commissioned mural is putting gallery-level detail on a surface seen from 8&nbsp;metres. Three working rules:</p>",
            "<ul>"
            "<li><b>Detail density is set by viewing distance.</b> At 1&nbsp;m you can read a 10&nbsp;mm tessera as a line. At 8&nbsp;m, one tessera is invisible and the smallest readable unit is about 40&nbsp;mm &mdash; so the composition has to work at 40&nbsp;mm and the fine tessera becomes texture.</li>"
            "<li><b>Large walls need fewer, bigger decisions.</b> A 20&nbsp;m facade that tries to tell a story at eye level fails at 20&nbsp;m. Design it as three or four big tonal masses and let the detail be a reward for walking closer.</li>"
            "<li><b>Section for transport, not for design.</b> Sections should follow the andamento's natural breaks, so the joints disappear. A mural cut into a grid of equal panels will show its seams forever.</li>"
            "</ul>"),
        sec("Where art mosaic murals go",
            "<p>Hotel lobbies and lift lobbies, where a signature artwork is cheaper than a signature architect; restaurants and bars, where the wall is the brand; private stair halls, where a mural over three flights gives the house its one unforgettable surface; spa and pool walls, using glass and smalti that survive the humidity; and facades, where the material's frost resistance and colour-fastness are the reason mosaic has outlasted fresco for two thousand years.</p>",
            "<p>We also reproduce existing artworks and photographs as mosaic: a painting, a family photograph, a botanical plate. For that the process is the same &mdash; redraw at scale, proof, strike-off &mdash; and we will tell you honestly when an image will not survive translation into tessera, which some do not.</p>"),
    ),
    faqs=[
        ("What is an art mosaic mural?",
         "An artwork made of mosaic tesserae, designed as a piece of art rather than as a wall covering. It is usually made in smalti, gold smalti and handcut glass and stone, designed to a brief or reproduced from an existing artwork, made once and documented with its full-size drawing."),
        ("How much does a commissioned mosaic mural cost?",
         "Priced by square metre, material and how much of it is handcut per position. The material is not the main cost; the drawing and the hand-cutting time are. A figurative smalti panel with gold is at the top of the range, a handcut glass landscape in the middle, a decorative repeating panel at the bottom. Send the wall dimensions and a reference and we will give a fixed figure."),
        ("Can you reproduce a painting or a photo as a mosaic mural?",
         "Yes, and we will say when it will not work. High-contrast images with clear shapes translate beautifully; soft gradients, fine text and low-contrast photographs do not. The test is whether the image still reads at 40 mm resolution - if it does not, we propose a redraw rather than a literal copy."),
        ("Who owns the design of a commissioned mosaic?",
         "Agreed in writing before the sketch stage. Our standard terms give the client the artwork and the installation drawings, and keep the right to photograph the work for our own portfolio unless the project is under NDA. If you are commissioning on behalf of a designer or architect, tell us at brief stage so the credit line is right."),
        ("How is a large mosaic mural shipped and installed?",
         "In numbered sections following the andamento, face-taped or paper-faced, with a setting-out drawing and a photographic record. Sections are sized to what two people can carry through the access route - which is a question we ask early, because it changes the sectioning and sometimes the design."),
    ],
    schema_extra=[SERVICE_SCHEMA("Art Mosaic Mural",
                                 "Commissioned art mosaic murals in smalti, gold and handcut glass and stone, from full-size cartoon through to sectioned installation.",
                                 DOMAIN + "/art-mosaic-mural/", DOMAIN + "/images/artmurals/am_01.jpg")],
))
