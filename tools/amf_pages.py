# -*- coding: utf-8 -*-
"""Page definitions for the Art Mosaic Factory topic landing pages."""
from amf_content import (AM, AM_BY_SLUG, BS, GAL, POOL_IN, POOL_PP, pick,
                         PROCESS_STEPS, CAPABILITY)

PROCESS_HTML = "\n".join(
    f'<div class="step"><span class="step-n">{s[0]}</span><p>{s[1]}</p></div>' for s in PROCESS_STEPS)
CAP_HTML = "\n".join(
    f'<div class="craft-card"><h3>{c[0]}</h3><p>{c[1]}</p></div>' for c in CAPABILITY)

_CTA = ('<section class="section cta-band" id="quote"><div class="container">'
        '<h2>Send us an image. Get a layout and quotation.</h2>'
        '<p>Tell us the wall size, the artwork and where it is going. We reply with a layout, '
        'a colour plan and a price — normally within one working day.</p>'
        '<div class="hero-ctas"><a class="btn btn-gold" href="https://wa.me/8613827780690'
        '?text=Hello%20Art%20Mosaic%20Factory%2C%20I%27d%20like%20to%20commission%20a%20handcut%20mosaic%20mural."'
        ' target="_blank" rel="noopener">WhatsApp us your image</a>'
        '<a class="btn btn-ghost" href="mailto:tinafs618@gmail.com">Email tinafs618@gmail.com</a></div>'
        '</div></section>')

COMMON_FAQ = [
    ("What does a handcut mosaic mural cost?",
     "Price depends on the finished area, the tessera size (smaller tesserae mean far more cutting hours) "
     "and the mix of materials — glass is the base, with stone, shell and gold accents priced individually. "
     "Send the wall size and artwork and we return a written quotation with the layout, usually within one "
     "working day. There is no charge for the quotation or the digital proof."),
    ("How long does production take?",
     "Handcutting is the long pole: a typical feature wall runs into weeks of workshop time because every "
     "piece is nipped and placed by hand. We give you a firm production window together with the quotation "
     "once the size and tessera gauge are fixed, and we send workshop photos as the mural progresses."),
    ("Can you work from a photograph or a painting?",
     "Yes — that is most of what we do. Send a photograph, painting, logo, pattern or even a phone photo of "
     "a sketch. We map it to your wall proportions and return a proof for approval before any cutting starts."),
    ("How is the mural shipped and installed?",
     "The finished artwork travels as numbered, mesh-backed sheets in flat crates with anti-vibration "
     "protection, plus a numbered installation map. Your tiler presses the sheets onto the prepared "
     "substrate in order, then grouts. Sections are sized to suit your doorways and lifts."),
    ("Do you deliver outside China?",
     "Yes. Mosaics leave our Foshan workshop for projects worldwide, crated for sea or air freight. "
     "We handle the export documentation and packing list for you."),
]

# ------------------------------------------------------------------ the pages
# slug, nav label, title, meta description, h1, kicker, lead, sections, images, faqs, related
PAGES = [

 dict(
  slug="handcut-mosaic-murals", nav="Handcut Murals",
  title="Handcut Mosaic Murals — Custom Mosaic Art | Art Mosaic Factory",
  desc="Custom handcut mosaic murals made to order in Foshan, China. Every tessera cut and placed by hand from your photo, painting or logo. Free layout and quote.",
  h1="Handcut Mosaic Murals",
  kicker="The Collection",
  lead="Handcut mosaic art in every style — classical blue-and-white, impressionist landscape, botanical, "
       "devotional and bold graphic work. Each mural is a one-off, scaled to your wall and cut by hand.",
  sections=[
    ("What makes a mosaic 'handcut'",
     ["A handcut mosaic is built tessera by tessera. Rather than printing an image onto a mesh or running "
      "tiles through a waterjet, a craftsman selects a piece of glass, stone or shell and nips it to the "
      "shape that particular spot in the artwork demands. The result is a surface with genuine variation: "
      "slight changes in size, angle and tone make the wall catch light differently across the day.",
      "Machine and printed mosaics can reproduce a picture with great accuracy, but they look flat from an "
      "angle. Handcut work looks different from across a room and different again from a metre away, which "
      "is exactly why interior designers keep specifying it for feature walls."]),
    ("Any image becomes a mural",
     ["Because the artwork is built from colour fields rather than pixels, almost any source image can be "
      "translated: a family portrait, a brand logo, a botanical engraving, a client's own painting, or a "
      "photograph of a landscape they love. We map the image onto your wall's exact proportions, produce a "
      "digital proof, and only begin cutting once you have approved it."]),
    ("Where these murals go",
     ["Most of our handcut murals are specified for one of four places: a living-room or dining feature "
      "wall; a bathroom or powder room; a hotel lobby or atrium; or a swimming-pool surround where the "
      "mosaic has to survive permanently wet conditions. The panel sizes below are simply examples — every "
      "one is produced to order at your dimensions and in your palette."]),
  ],
  images=AM, img_h2="The handcut collection",
  faqs=COMMON_FAQ,
  related=["mosaic-wall-art", "glass-mosaic-murals", "chinoiserie-mosaic", "botanical-mosaic-murals",
           "mosaic-portrait-from-photo", "hotel-mosaic-feature-wall", "how-to-commission-a-mosaic-mural"],
 ),

 dict(
  slug="mosaic-wall-art", nav="Wall Art",
  title="Custom Mosaic Wall Art — Made to Order from Your Image",
  desc="Custom mosaic wall art built by hand from your photograph, painting or logo. Any size, any palette. Foshan studio, worldwide shipping, free proof and quote.",
  h1="Custom Mosaic Wall Art",
  kicker="Commission",
  lead="Send an image, tell us the wall size, and we hand-build it as a mosaic artwork — a framed panel, "
       "or tessera set directly into the plaster.",
  sections=[
    ("A wall that is the artwork",
     ["Most walls in a well-designed room stay quiet so that furniture and art can speak. A mosaic wall "
      "inverts that: the wall itself becomes the piece. That is a bigger commitment than hanging a canvas, "
      "which is why the layout matters more than the image. We map your artwork to the actual wall "
      "proportions — including where the door, the light switch and the furniture line fall — so the "
      "composition still works once the room is furnished."]),
    ("Panel or in-situ",
     ["There are two ways to install a mosaic artwork. We can build it as a transportable panel, on a "
      "lightweight backing, which can be fixed to the wall like a very heavy painting and moved later. Or "
      "we supply mesh-backed sheets for the tiler to press directly onto the prepared wall, so the mosaic "
      "becomes structurally part of the room. In-situ setting lets you run the artwork floor to ceiling and "
      "around corners with no visible frame; panels are the practical choice for rented or changing spaces."]),
    ("Choosing a subject",
     ["The subjects that work best are the ones with strong shapes and confident colour: botanical studies, "
      "birds, koi, landscapes, heraldic and classical motifs, and stylised portraits. Very subtle, "
      "low-contrast photographs — pale interiors, soft skin tones, misty skies — are the hardest to carry "
      "in mosaic, and we will tell you honestly if your image will translate poorly before you commit."]),
  ],
  images=pick("phoenix-grand-salon", "arched-blossom", "white-lily-panel", "magnolia-blue",
              "tropical-landscape", "koi-dining", "floral-bird-roundel", "portrait-feature-wall",
              "butterfly-field", "tropical-foliage"),
  img_h2="Mosaic wall art in situ",
  faqs=COMMON_FAQ,
  related=["handcut-mosaic-murals", "mosaic-portrait-from-photo", "botanical-mosaic-murals",
           "glass-mosaic-murals", "how-to-commission-a-mosaic-mural", "mosaic-faq"],
 ),

 dict(
  slug="mosaic-backsplash", nav="Backsplash",
  title="Mosaic Backsplash — Custom Kitchen & Bath Panels",
  desc="Handmade mosaic backsplashes for kitchens, bathrooms and powder rooms. Botanical, peacock, floral and Art Nouveau designs, cut to your dimensions.",
  h1="Mosaic Backsplashes",
  kicker="Small Walls, Big Impact",
  lead="Kitchen and vanity walls are the highest-value small surfaces in a home. A handcut mosaic "
       "backsplash turns a metre of wall into the thing guests photograph.",
  sections=[
    ("Why a backsplash is the best first commission",
     ["A backsplash is the easiest way to begin with mosaic. The area is small, so the cost and the "
      "production time are modest, but the wall is at eye level and seen every single day. It is also the "
      "surface most likely to be photographed — and the one that most obviously separates a custom "
      "interior from a catalogue kitchen."],
     ["We size the mosaic to your exact run: between worktop and wall units, around a window reveal, "
      "behind a range, or along a vanity. Tesserae are sealed for kitchen use and the surface is grouted "
      "and easy to wipe down."]),
    ("Kitchen, bathroom and powder room",
     ["Kitchen backsplashes typically run in botanical, coastal and abstract patterns where the mosaic has "
      "to hold its own against cabinetry and stone. Bathroom and powder-room walls carry the bolder work — "
      "peacocks, leopard among flowers, Art Nouveau vine — because those rooms are entered for a moment "
      "and the wall can afford to be dramatic. In a powder room, the mosaic is often the only decoration "
      "in the room, which is exactly the point."]),
    ("Practical notes",
     ["Behind a hob we keep the design clear of the hottest zone or set it behind toughened glass. In a "
      "shower or splash-prone area we seal the grout and specify a fully vitreous glass body so the mosaic "
      "is impervious. If your wall is being built new, just send us the dimensions once the units are "
      "ordered and we will produce the mosaic to fit the finished gap."]),
  ],
  images=BS,
  img_h2="Backsplash designs",
  faqs=COMMON_FAQ + [
    ("Can a mosaic backsplash go behind a hob?",
     "Yes, provided the design respects the heat zone. We usually keep the fine detail away from the "
     "hob centre, or specify a glass panel over the mosaic immediately behind the burners. Tell us your "
     "hob position when you send the wall dimensions and we will lay the composition out around it."),
    ("How do I clean it?",
     "Grouted glass mosaic is wiped with a soft cloth and a pH-neutral household cleaner. We seal the "
     "grout as standard so cooking oil and bathroom soap scum do not stain it. Avoid acidic descalers on "
     "any shell or marble accent — send us a note if you plan to use them and we will recommend a "
     "different material for the accent."),
  ],
  related=["mosaic-wall-art", "handcut-mosaic-murals", "botanical-mosaic-murals",
           "chinoiserie-mosaic", "glass-mosaic-murals", "mosaic-faq"],
 ),

 dict(
  slug="glass-mosaic-murals", nav="Glass Mosaic",
  title="Glass Mosaic Murals — Iridescent & Gold Tessera Art",
  desc="Glass mosaic murals built from vitreous and iridescent tesserae with gold accents. Colour that shifts with the light, for pools, bathrooms and feature walls.",
  h1="Glass Mosaic Murals",
  kicker="Material",
  lead="Glass is the material that made mosaic worth doing. Set a glass tessera near a window and it "
       "does not just hold colour — it takes light in and throws it back.",
  sections=[
    ("What glass does that tile cannot",
     ["A ceramic tile has a matt or satin surface that absorbs light. Glass tesserae are vitreous: light "
      "enters the body, refracts off the far face and comes back, which is why a glass mosaic wall looks "
      "alive at the edge of your vision. Iridescent glass adds a thin metallic film that shifts hue as you "
      "walk past, and gold-smalt tesserae carry real metallic sparkle that photographs nowhere near as "
      "well as it reads in the room."],
     ["For anything that will be wet — pools, spas, showers — glass is also simply the right engineering "
      "choice. A fully vitrified body absorbs no water, so it cannot frost, spall or grow mould the way a "
      "porous body eventually will."]),
    ("Mixing materials in one artwork",
     ["The most interesting murals are not pure glass. We regularly blend vitreous glass with natural "
      "stone, mother-of-pearl, shell and metallic accents so that a single wall contains several different "
      "reflectances: a matt stone background that pushes the subject forward, a shell area that glows "
      "pearly in the evening, gold details that catch only the side light. The colour plan we send with "
      "the quotation names the material for each field, so you know exactly what you are buying."]),
    ("Colour, and how it changes",
     ["Glass mosaic colour is not flat. The same tessera will read as deep navy against a dark surround "
      "and as mid-blue against white, and grout colour changes the wall's overall value more than most "
      "clients expect. This is why we ask for photographs of the finished room, or at least the paint and "
      "stone references, before finalising the palette."]),
  ],
  images=[GAL[4], GAL[7], GAL[11], AM_BY_SLUG["zellige-fountain"], AM_BY_SLUG["curved-tropical-panels"],
          AM_BY_SLUG["geometric-floor-hall"], AM_BY_SLUG["sepia-botanical-bath"], GAL[6], GAL[13]],
  img_h2="Glass and mixed-material work",
  faqs=COMMON_FAQ + [
    ("Is glass mosaic suitable for a swimming pool?",
     "Yes — it is the standard choice. We specify fully vitreous glass and a pool-grade adhesive and "
     "grout system, and we supply the mosaic on mesh-backed sheets that the pool contractor presses onto "
     "the prepared shell. Sealing and waterline detailing follow the same sequence as any pool mosaic "
     "installation."),
    ("Will the gold tarnish?",
     "Gold-smalt tesserae sandwich a metallic layer inside the glass body, so the metal never sees air or "
     "water. That is different from a surface-applied gold paint or foil, which will degrade. In a wet "
     "environment we still recommend an epoxy grout to protect the joint between tesserae rather than the "
     "gold itself."),
  ],
  related=["pool-mosaic-tiles", "mosaic-wall-art", "handcut-mosaic-murals",
           "mosaic-backsplash", "hotel-mosaic-feature-wall", "how-to-commission-a-mosaic-mural"],
 ),

 dict(
  slug="chinoiserie-mosaic", nav="Chinoiserie",
  title="Chinoiserie Mosaic — Cockatoos, Blossom & Peacocks",
  desc="Chinoiserie mosaic murals: cockatoos, flowering branches, bamboo and peacocks in handcut glass. Panels made to order for bedrooms, salons and hotels.",
  h1="Chinoiserie Mosaic",
  kicker="Style",
  lead="Cockatoos on blossoming branches, bamboo in gold and cream, peacocks against deep blue — the "
       "chinoiserie repertoire is one of the few decorative traditions that mosaic carries better than paint.",
  sections=[
    ("Why chinoiserie suits mosaic so well",
     ["Chinoiserie is built from repeated small marks: petals, feathers, leaf edges, the speckle of a "
      "bird's breast. In wallpaper those marks are printed and identical. In mosaic, every one of them is "
      "a separately nipped piece of glass, which is precisely the logic the style was imitating in the "
      "first place. The mosaic does not merely reproduce the wallpaper — it makes literal the hand-made "
      "repetition the original design was celebrating."],
     ["It also solves the chinoiserie problem of scale. A hand-painted panel composition is fixed at one "
      "size; a mosaic can be laid out to any wall, so a blossoming branch can run the full height of a "
      "stairwell or be cropped elegantly to a powder-room wall."]),
    ("Palettes that work",
     ["The classic register is white and cobalt on a pale ground, or gold and cream on a deep navy or "
      "black. Both depend on the background staying quiet enough for the subject to read across a room. "
      "We usually specify a slightly irregular background field so the wall has texture when seen close "
      "up, then use the brightest glass and the gold accents only in the bird and the flower detail, so "
      "the eye goes straight to the subject."]),
  ],
  images=[GAL[0], GAL[6], GAL[8], GAL[10], GAL[2], GAL[17], GAL[1], AM_BY_SLUG["blue-floral-bath"],
          AM_BY_SLUG["roosters-blossoms"], AM_BY_SLUG["pomegranate-birds"], AM_BY_SLUG["magnolia-blue"]],
  img_h2="Chinoiserie and blue-and-white murals",
  faqs=COMMON_FAQ,
  related=["handcut-mosaic-murals", "botanical-mosaic-murals", "mosaic-wall-art",
           "mosaic-backsplash", "glass-mosaic-murals", "hotel-mosaic-feature-wall"],
 ),

 dict(
  slug="botanical-mosaic-murals", nav="Botanical",
  title="Botanical Mosaic Murals — Floral & Tropical Wall Art",
  desc="Botanical mosaic murals: magnolia, lily, lotus, rose, peony and tropical leaf studies in handcut glass and stone. Made to your wall size.",
  h1="Botanical Mosaic Murals",
  kicker="Style",
  lead="Leaves and flowers are the most forgiving subject in mosaic, and the most rewarding — a botanical "
       "wall works in a bathroom, a stairwell, a restaurant and a hotel lobby without changing.",
  sections=[
    ("The natural home of the tessera",
     ["Mosaic has always been used for foliage. Roman floors, Byzantine apses and Islamic courtyards all "
      "lean on the same trick: a leaf is a shape with a vein, and a vein is a line of small pieces. "
      "Because the tesserae already break the surface into fragments, a botanical subject reads as "
      "texture and pattern from a distance and resolves into identifiable species as you approach."],
     ["That dual reading is why botanical work is the safest large commission. A figurative mural has to "
      "be right — the composition either works or it does not — whereas a botanical wall reads "
      "beautifully even when it is only partially seen behind furniture."]),
    ("Choosing the register",
     ["There are broadly two directions. The first is the classical study: a single oversized bloom — a "
      "white lily, a magnolia, a peony — against a plain or near-plain ground, which suits a formal or "
      "minimal interior and is essentially sculptural. The second is the tropical or jungle field: layered "
      "monstera, palm, banana leaf and bird-of-paradise, which fills a whole wall with movement and suits "
      "hospitality spaces, pool surrounds and sunrooms."]),
    ("Materials for leaves",
     ["Foliage is where mixed materials pay off most. We commonly set the leaf bodies in vitreous glass, "
      "run the veins in a contrasting matt stone so the line reads crisply, and use mother-of-pearl for "
      "pale petals where we want a soft lustre rather than a sparkle. Send photographs of the room and we "
      "will propose a palette against your actual floor and joinery."]),
  ],
  images=[GAL[3], GAL[9], GAL[16], GAL[17], GAL[13], AM_BY_SLUG["tropical-foliage"],
          AM_BY_SLUG["tropical-landscape"], AM_BY_SLUG["white-lily-panel"], GAL[10],
          BS[2], BS[3], BS[7]],
  img_h2="Botanical and tropical work",
  faqs=COMMON_FAQ,
  related=["handcut-mosaic-murals", "chinoiserie-mosaic", "mosaic-backsplash",
           "mosaic-wall-art", "hotel-mosaic-feature-wall", "glass-mosaic-murals"],
 ),

 dict(
  slug="mosaic-portrait-from-photo", nav="From a Photo",
  title="Mosaic Portrait From a Photo — Custom Likeness in Tessera",
  desc="Turn a photograph, portrait, pet or company logo into a handcut mosaic. We map the image, send a proof, then cut and place the tesserae by hand.",
  h1="Mosaic Portraits From a Photograph",
  kicker="Commission",
  lead="A photograph translated into tessera stops being a copy of a moment and becomes a made object "
       "about it. This is the most personal commission we take, and the one that needs the most care.",
  sections=[
    ("What translates, and what does not",
     ["Mosaic works by boundaries. A face with strong features, clear planes and high contrast will "
      "translate powerfully — the tesserae become the modelling. A face photographed in soft, flat, "
      "low-contrast light on a busy background will lose its likeness, because there is nothing for a "
      "cut edge to describe. We will look at your photograph before quoting and tell you plainly whether "
      "it will work, and what we would change if it will not."],
     ["The rule of thumb: choose the image you would recognise in silhouette. If the person or animal "
      "reads as a shape, the mosaic will read as a likeness. Pets are actually easier than people — fur "
      "has visible structure, where skin has to be described almost entirely by light."]),
    ("Scale changes the drawing",
     ["Tessera gauge — the size of the individual pieces — sets the level of detail, and it has to be "
      "matched to viewing distance. A portrait seen from two metres can carry small tesserae and fine "
      "shading. The same portrait on a stairwell wall seen from six metres needs larger pieces and simpler "
      "values, or it turns to mud. This is the single most common mistake in DIY mosaic portraits, and it "
      "is why we quote from the wall dimension rather than from the image."]),
    ("Logos and graphics",
     ["The same process works for brand marks, monograms, heraldry and typography. Graphic work is easier "
      "than photographic work because the shapes are already reduced. For logos we need the vector file or "
      "a large clean bitmap, plus any brand colour references, so the tesserae are matched to the actual "
      "corporate palette rather than to a screen rendering."]),
  ],
  images=pick("portrait-feature-wall", "sacred-heart", "byzantine-icon", "koi-dining",
              "butterfly-field", "leopard-peonies"),
  img_h2="Portrait, devotional and figurative panels",
  faqs=COMMON_FAQ + [
    ("What resolution does my photograph need?",
     "Far less than people expect. Because the mosaic abstracts the image into colour fields, a good "
     "phone photograph with clear lighting is usually enough. What matters far more is contrast and a "
     "clean background. Do not upscale or filter the image before sending — the original file is more "
     "useful to us."),
    ("Can you match a memorial or devotional image exactly?",
     "We work from the image you supply and follow it faithfully, and we will show you the digital proof "
     "for approval before cutting. For devotional subjects we keep the treatment traditional — gold "
     "grounds, frontal composition, restrained palette — because that is the visual language those images "
     "belong to."),
  ],
  related=["handcut-mosaic-murals", "religious-mosaic-panels", "mosaic-wall-art",
           "how-to-commission-a-mosaic-mural", "mosaic-faq"],
 ),

 dict(
  slug="hotel-mosaic-feature-wall", nav="Hotels",
  title="Hotel Mosaic Feature Walls — Lobby & Atrium Mosaics",
  desc="Handcut mosaic feature walls for hotel lobbies, atriums, restaurants and spas. Trade pricing, CAD layouts, project scheduling and worldwide crating.",
  h1="Hotel Mosaic Feature Walls",
  kicker="Trade & Project",
  lead="Hospitality is where mosaic has always belonged. A lobby mural is the first thing a guest "
       "photographs and the last thing they remember, and it is expected to look identical in ten years.",
  sections=[
    ("Why hotels specify mosaic",
     ["A hotel feature wall has a different brief from a domestic one. It has to survive a decade of "
      "traffic and cleaning without a maintenance cycle, it has to hold up under architectural lighting "
      "and in photographs, and it must not date. Glass mosaic satisfies all three: vitreous glass does "
      "not fade, the surface is impervious and scrubbable, and because each mural is made to order from a "
      "client-approved artwork rather than picked from a catalogue, it cannot be seen in the hotel down "
      "the road."]),
    ("How we work with design teams",
     ["For trade projects we work from your interior drawings. Send the wall elevations, the floor and "
      "joinery finishes and any brand palette, and we return a rendered layout of the mosaic in position, "
      "a colour plan naming every material, a quantity sheet and a firm price. If the artwork is not yet "
      "fixed we can develop options against the design intent."],
     ["Programme matters more than price on most hotel jobs, so we quote a production window against the "
      "layout and then hold to it. Panels ship in sections sized to suit your service lift and doorways, "
      "with a numbered installation map so the site team is not interpreting a drawing on a scaffold."]),
    ("Public areas where mosaic earns its place",
     ["Reception and lobby feature walls, atrium columns and lift lobbies; restaurant and bar backdrops; "
      "spa and wellness walls, hammams and steam rooms; pool surround and waterline; and suite bathrooms. "
      "For wet wellness areas we specify a fully vitreous body with epoxy grout, which is the only "
      "combination that holds up in permanent humidity."]),
  ],
  images=pick("phoenix-grand-salon", "tropical-foliage", "sepia-botanical-bath", "arched-blossom",
              "geometric-floor-hall", "classical-medallion", "zellige-fountain",
              "curved-tropical-panels", "blue-floral-bath"),
  img_h2="Hospitality and public-space work",
  faqs=COMMON_FAQ + [
    ("Do you offer trade pricing for design practices and contractors?",
     "Yes. Send the project drawings and the quantity of wall area and we will quote on a project basis, "
     "including a specification sheet naming materials and the fixing system so your contractor can price "
     "the install alongside. We are happy to quote against a schedule of several areas at once."),
    ("Can you hold a production slot ahead of the programme?",
     "Once a layout and a purchase order are in place we book workshop time against your delivery date. "
     "Handcutting cannot be compressed at the end, so it is worth fixing the layout early — that is "
     "usually the critical path in the schedule."),
  ],
  related=["handcut-mosaic-murals", "glass-mosaic-murals", "mosaic-floor-medallion",
           "pool-mosaic-tiles", "botanical-mosaic-murals", "how-to-commission-a-mosaic-mural"],
 ),

 dict(
  slug="pool-mosaic-tiles", nav="Pool Mosaic",
  title="Pool Mosaic Tiles — Waterline, Floor & Feature Walls",
  desc="Vitreous glass pool mosaic: waterline bands, water-lily and coral floors, medallions and feature walls. Mesh-backed sheets, pool-grade fixing, export crating.",
  h1="Pool Mosaic Tiles and Pool Artwork",
  kicker="Wet Areas",
  lead="Pools are the one place where mosaic is not a design choice but an engineering one — and the one "
       "place where the artwork can be seen through a metre of moving water.",
  sections=[
    ("Glass, not ceramic, for anything permanently wet",
     ["A pool shell moves with temperature and load, and the water never stops. Ceramic and porcelain "
      "tiles rely on a glazed surface over a porous body; if the glaze is compromised, water reaches the "
      "body and the tile can spall or stain. Fully vitreous glass has no porous body, so there is nothing "
      "inside for water to reach. That is why glass mosaic has been the standard pool finish for as long "
      "as there have been tiled pools."],
     ["Mesh-backed sheets also do a second job in a pool: they make the laying pattern controllable. The "
      "contractor presses whole sheets onto the prepared shell, so the irregular hand-cut character of the "
      "tesserae is preserved while the coverage stays even."]),
    ("Waterline, floor and medallion",
     ["There are three distinct places mosaic is specified in a pool, and they call for different designs. "
      "The waterline band usually carries a repeating pattern — wave, scrolled leaf, fleur-de-lis, ribbed "
      "shell — where a repeat can run for twenty metres without looking stale. The pool floor carries "
      "large, calm subjects read from above through moving water: water lilies, coral forms, lotus. The "
      "medallion is the focal point, usually set on the floor at the entry point or against the feature "
      "wall, and is where a client-specific motif belongs."]),
    ("Indoor, outdoor and spa",
     ["Indoor pools and spas let us use finer tesserae and darker palettes, because there is no UV "
      "exposure and the lighting is under our control. Outdoor pools need a palette that still reads in "
      "full sun, when intense light washes out pale blues and greens. Steam rooms and hammams are the "
      "hardest environment of all: permanent humidity and heat, which we specify for with epoxy grout and "
      "a fully vitreous body throughout."]),
  ],
  images=POOL_IN + POOL_PP[:8],
  img_h2="Pool and wet-area installations",
  faqs=COMMON_FAQ + [
    ("Can I put a mosaic mural inside a swimming pool?",
     "Yes. We supply the mosaic as mesh-backed sheets with a pool-grade adhesive and grout specification, "
     "and the mural is set into the shell exactly like the surrounding waterline mosaic. Because the "
     "artwork is under water, we design it with larger tesserae and stronger values than a dry feature "
     "wall — fine detail is lost through moving water."),
    ("What about saltwater pools and chlorine?",
     "Fully vitreous glass is unaffected by both, and by bromine. The vulnerable component in a salt pool "
     "is the grout and the shell fixings, not the mosaic, so we specify an epoxy grout and recommend the "
     "same to your pool contractor."),
  ],
  related=["glass-mosaic-murals", "mosaic-floor-medallion", "handcut-mosaic-murals",
           "hotel-mosaic-feature-wall", "mosaic-faq", "mosaic-wall-art"],
 ),

 dict(
  slug="mosaic-floor-medallion", nav="Floor Medallions",
  title="Mosaic Floor Medallions — Marble & Glass Inlays",
  desc="Handcut mosaic floor medallions and geometric floor inlays in glass, marble and stone. Drawn to your floor grid, supplied with a laying plan.",
  h1="Mosaic Floor Medallions",
  kicker="Floors",
  lead="A floor medallion is the oldest trick in architecture and still the most effective: it tells you "
       "where the centre of the room is, and it makes a stone floor feel commissioned rather than bought.",
  sections=[
    ("Drawn to the room, not chosen from a book",
     ["A medallion that is the wrong size for its room looks worse than no medallion at all. The rule is "
      "to set the medallion in relation to the floor grid and the furniture layout: centred on the room's "
      "datum, its diameter a function of the clear floor area, its border aligning with the stone coursing "
      "around it. We draw the medallion on your actual floor plan, including the join lines to the "
      "surrounding stone, so the mason has a setting-out drawing rather than a nice picture."]),
     ["The same applies to a running border. A scrolled or laurel border has to have a module that "
      "resolves at the corners. We send the corner detail drawn out, because that is where floor borders "
      "usually go wrong on site."]),
    ("Marble, glass and mixed inlay",
     ["Floor inlay is the one application where stone — marble, travertine, granite — still competes with "
      "glass, because a floor is walked on rather than looked at, and a honed marble tessera has a "
      "solidity in the foot that glass does not. Most of the medallions we build are mixed: a stone field "
      "for durability with the figure or motif set in glass and coloured stone so it reads clearly. "
      "Medallions are supplied as mesh-backed sections with a numbered laying plan and a key to the "
      "stone references."]),
    ("Where medallions are used",
     ["Entrance halls and stair landings in villas and boutique hotels; the centre of a reception floor; "
      "under a dome or chandelier where the geometry of the ceiling wants an answer on the floor; and "
      "pool-side terraces, where a glass medallion carries the wet-area specification but sits outside. "
      "The medallion is also the simplest way to carry a family or brand motif into a building without "
      "putting it on a wall."]),
  ],
  images=pick("classical-medallion", "geometric-floor-hall") + [
      ("images/pool/insitu-06-indoor-lotus-medallion.jpg", "Indoor lotus mosaic medallion"),
      ("images/pool/insitu-13-luxury-spa-medallion.jpg", "Luxury spa mosaic medallion"),
      ("images/pool/insitu-03-lotus-pool-floor.jpg", "Lotus mosaic pool floor"),
      ("images/pool/pp-09-baroque-lotus-medallion.jpg", "Baroque lotus mosaic medallion"),
      ("images/pool/pp-10-fleur-de-lis-scroll.jpg", "Fleur-de-lis scroll mosaic"),
      ("images/pool/pp-11-lotus-vine-border.jpg", "Lotus vine mosaic border"),
  ],
  img_h2="Medallions, floors and borders",
  faqs=COMMON_FAQ + [
    ("Is a mosaic medallion suitable for a floor with underfloor heating?",
     "Yes, but the fixing system has to allow for movement. We specify a flexible adhesive and a "
     "decoupling membrane between the heated screed and the mosaic, and we build the medallion on a "
     "mesh backing so there is a defined slip plane. Tell us at quotation stage that the floor is heated "
     "and we will specify accordingly."),
    ("Do you supply the laying plan?",
     "Yes. Every floor medallion and border ships with a numbered laying plan, a corner detail drawing "
     "and a material key so the setting-out is unambiguous on site. Sections are sized to the transport "
     "you are using."),
  ],
  related=["handcut-mosaic-murals", "glass-mosaic-murals", "hotel-mosaic-feature-wall",
           "pool-mosaic-tiles", "mosaic-wall-art", "how-to-commission-a-mosaic-mural"],
 ),

 dict(
  slug="religious-mosaic-panels", nav="Devotional",
  title="Religious & Devotional Mosaic Panels — Handcut Tessera",
  desc="Devotional mosaic panels in the traditional register: Byzantine gold-ground icons, sacred heart and votive imagery, handcut in glass and gold smalt.",
  h1="Religious and Devotional Mosaic Panels",
  kicker="Commissions",
  lead="Devotional mosaic has its own visual grammar — frontal composition, gold ground, restrained "
       "palette — and it is the tradition in which the craft was perfected.",
  sections=[
    ("Working in the traditional register",
     ["Mosaic is a devotional medium before it is a decorative one. The Byzantine icon established a "
      "visual language that has barely changed in fifteen hundred years: a frontal figure against a gold "
      "ground, no perspectival depth, the gold reading as uncreated light rather than as a material. That "
      "grammar still governs how a devotional panel should look, and we follow it deliberately rather "
      "than importing modern picture-making into it."],
     ["In practice that means a flat gold or deep-blue ground, a symmetrical and still composition, "
      "limited colour, and the finest tesserae reserved for the face and hands where the modelling has "
      "to be most delicate. The background is set in larger pieces so the figure separates cleanly."]),
    ("Gold grounds and gold smalt",
     ["A gold ground is built from gold-smalt tesserae: a metallic layer encased inside the glass body, "
      "so the metal is never exposed and cannot tarnish. Slight variation between pieces is what produces "
      "the flicker of a real gold ground — an even, uniform gold looks like paint, and a real one shifts "
      "as the viewer moves. We keep that variation deliberately."]),
    ("Panels, niches and reredos",
     ["Devotional work is usually supplied as a panel — a self-contained artwork that can be framed or "
      "fixed into a niche — or as a reredos behind an altar, built to the opening's exact dimensions and "
      "supplied in mesh-backed sections. For church and chapel projects we work from the dimensions of "
      "the opening and any liturgical requirements you give us. We will show you the proof before cutting "
      "and can adjust the treatment of a subject to match your tradition."]),
  ],
  images=pick("byzantine-icon", "sacred-heart", "pomegranate-birds", "roosters-blossoms",
              "floral-bird-roundel", "portrait-feature-wall"),
  img_h2="Devotional and figurative panels",
  faqs=COMMON_FAQ + [
    ("Can you reproduce a specific icon faithfully?",
     "We work from the image you supply and follow it closely, keeping the traditional treatment of the "
     "subject. You approve a digital proof before any cutting begins, so the composition, the ground and "
     "the palette are settled with you first."),
    ("Is the gold real gold leaf?",
     "The grounds are built from gold-smalt tesserae, which carry a metallic layer sealed inside glass. "
     "That is the material historical mosaics used and the reason the gold does not tarnish. If your "
     "project requires gold leaf specifically, tell us and we will quote it as a separate specification."),
  ],
  related=["mosaic-portrait-from-photo", "handcut-mosaic-murals", "glass-mosaic-murals",
           "how-to-commission-a-mosaic-mural", "mosaic-wall-art", "mosaic-faq"],
 ),

 dict(
  slug="how-to-commission-a-mosaic-mural", nav="How to Commission",
  title="How to Commission a Mosaic Mural — Step by Step",
  desc="How a commission works: send your image and wall size, receive a free layout and quote, approve the proof, then we handcut and ship the mosaic worldwide.",
  h1="How to Commission a Mosaic Mural",
  kicker="Process",
  lead="Six steps from an image on your phone to a mosaic on your wall. Nothing is cut until you have "
       "approved the layout, and the quotation is free.",
  h1_extra=PROCESS_HTML,
  sections=[
    ("What to send us",
     ["Four things are enough to start: the image you want in mosaic; the finished wall dimensions "
      "(width and height, in millimetres or inches); where the wall is and what it is made of; and a "
      "photograph of the room so we can judge the light and the surrounding materials. If the wall does "
      "not exist yet, a dimensioned drawing is just as good."],
     ["Send it by email to tinafs618@gmail.com or on WhatsApp to +86 138 2778 0690. Photographs from a "
      "phone are fine — do not pre-process or upscale them, the original file is more useful."]),
    ("What you get back, and when",
     ["Normally within one working day you receive a layout of the artwork drawn onto your actual wall "
      "proportions, a colour plan naming every material in the design, a quantity sheet with the sheet "
      "sizes we will ship, and a firm price with a production window. The layout and the proof are free "
      "and there is no obligation."],
     ["If the image needs adjusting — a crop, a background simplification, a shift in palette to suit "
      "your stone — we do that in the layout stage rather than in the workshop, because changing a mosaic "
      "after cutting has started is expensive."]),
    ("From approval to installation",
     ["Once you approve, we book workshop time and begin cutting. You get photographs as the mural "
      "progresses. The finished work ships as numbered mesh-backed sheets in flat, anti-vibration crates "
      "with a numbered installation map, sized to suit your doorways and lift. Your tiler presses the "
      "sheets onto the prepared substrate in order and grouts, and we stay reachable by WhatsApp through "
      "the installation for layout questions."]),
  ],
  images=[GAL[5], GAL[0], AM_BY_SLUG["tropical-foliage"], AM_BY_SLUG["curved-tropical-panels"]],
  img_h2="From the workshop",
  faqs=COMMON_FAQ + [
    ("Is the quotation really free?",
     "Yes. The layout, the colour plan and the digital proof are produced at no charge and with no "
     "obligation to order. Cutting only begins after you have approved the layout and placed the order."),
    ("What payment terms do you offer?",
     "Standard terms are a deposit to book workshop time with the balance before shipment; exact terms "
     "are confirmed on the quotation. For trade and project work we quote against your purchase order and "
     "programme."),
  ],
  related=["handcut-mosaic-murals", "mosaic-wall-art", "mosaic-faq",
           "mosaic-backsplash", "hotel-mosaic-feature-wall", "contact"],
 ),

 dict(
  slug="mosaic-faq", nav="FAQ",
  title="Mosaic Mural FAQ — Cost, Lead Time, Shipping & Care",
  desc="Answers to the questions we are asked most: what handcut mosaic costs, how long production takes, how murals ship, and how to care for a mosaic wall.",
  h1="Mosaic Mural FAQ",
  kicker="Answers",
  lead="The questions clients ask before commissioning, answered directly. If yours is not here, ask us "
       "on WhatsApp — we answer in English and Chinese.",
  sections=[
    ("Working with us",
     ["We are Foshan E-Tile Building Material Co., Ltd., trading as Art Mosaic Factory, with 14+ years "
      "of mosaic R&D and production behind us and mosaics delivered to projects in 30+ countries. Our "
      "workshop is in Foshan, Guangdong. We work direct with homeowners, interior designers, architects "
      "and hotel contractors, and we quote the same whether you are commissioning one backsplash or a "
      "hotel lobby."]),
  ],
  images=[GAL[5], AM_BY_SLUG["phoenix-grand-salon"], AM_BY_SLUG["arched-blossom"]],
  img_h2="",
  faqs=COMMON_FAQ + [
    ("Will I see the mosaic before it ships?",
     "Yes. We send workshop photographs as the mural is cut and placed, and you approve the digital proof "
     "before cutting begins. If anything is not to the approved layout, it does not ship."),
    ("How do I maintain a mosaic wall?",
     "Grouted glass mosaic is wiped with a soft cloth and a pH-neutral cleaner. We seal the grout as "
     "standard. Avoid acidic descalers on shell or marble accents, and avoid abrasive pads on iridescent "
     "glass, which can dull the surface film."),
    ("Can you match an existing mosaic or a colour scheme?",
     "Yes. Send a photograph of the existing tesserae or the material references for the room — paint "
     "chips, stone samples, fabric — and we match against those rather than against a screen. Glass "
     "colour reads differently in every light, so physical references are worth sending."),
    ("What are your payment and shipping terms?",
     "A deposit books workshop time, with the balance due before shipment. We ship worldwide by sea or "
     "air freight with export documentation and a packing list, and we will quote both options so you can "
     "compare transit time against cost."),
    ("Do you have a minimum order?",
     "There is no minimum. A single backsplash and a twenty-metre lobby run go through the same process."),
  ],
  related=["how-to-commission-a-mosaic-mural", "handcut-mosaic-murals", "mosaic-wall-art",
           "mosaic-backsplash", "contact", "about-foshan-mosaic-factory"],
 ),

 dict(
  slug="about-foshan-mosaic-factory", nav="About Us",
  title="About Art Mosaic Factory — Handcut Mosaic Studio, Foshan",
  desc="Foshan E-Tile Building Material Co., Ltd. — 14+ years of mosaic R&D and production, handcut glass tesserae and mosaics delivered to 30+ countries.",
  h1="About Art Mosaic Factory",
  kicker="The Studio",
  lead="Foshan E-Tile Building Material Co., Ltd. is a mosaic manufacturer in Foshan, Guangdong, with "
       "14+ years of mosaic R&D and production and mosaics delivered to 30+ countries.",
  sections=[
    ("A factory that still cuts by hand",
     ["Foshan is the centre of China's building-materials industry, and almost everything that can be "
      "automated has been. We kept the handcut line because it is the only way to make the work we "
      "actually want to make. Machine mosaic is faster and cheaper and looks like machine mosaic; cutting "
      "by hand is slow, and it is the reason a mural from this workshop has depth, variation and a "
      "surface that changes as you move past it."],
     ["That decision determines everything downstream: the sizes we can take on, the lead times we quote, "
      "the fact that we will not start cutting until a layout is approved, and the fact that we can say "
      "yes to almost any image — because the picture is being built from pieces, not printed on a mesh."]),
    ("What we actually make",
     ["Handcut mosaic art murals and custom mosaic wall art from customer images; feature walls and "
      "backsplashes for homes; hospitality work — lobby and atrium murals, restaurant and bar backdrops, "
      "spa and wellness walls; floor medallions, borders and geometric inlays; pool mosaics, waterline "
      "bands and wet-area installations; and engineering murals for larger projects, where the artwork is "
      "developed against architectural drawings."]),
    ("How we work with clients abroad",
     ["Most of our clients never visit the workshop, so the process is built to be legible from a "
      "distance: a written layout and colour plan before production, a digital proof you approve, "
      "workshop photographs as the mural progresses, and a numbered installation map in the crate so the "
      "site team can work from it without us. We answer in English on WhatsApp and email, and we work in "
      "the client's units — metric or imperial."]),
  ],
  images=[GAL[5], GAL[0], GAL[9], AM_BY_SLUG["tropical-foliage"]],
  img_h2="",
  faqs=[
    ("Who are you?",
     "Foshan E-Tile Building Material Co., Ltd., trading as Art Mosaic Factory. A mosaic manufacturer "
     "based in Foshan, Guangdong, China, with 14+ years in mosaic R&D and production."),
    ("What is your production capacity?",
     "We are a workshop-scale handcut operation rather than a high-volume tile line, which is the point — "
     "output is limited by how many tesserae our craftsmen can cut. For project work we schedule "
     "workshop time against your programme, and for larger runs we will tell you honestly what the "
     "workshop can achieve by your date."),
    ("Where do you ship?",
     "Worldwide. Mosaics have gone to projects in 30+ countries, crated for sea or air freight with "
     "export documentation prepared by us."),
  ],
  related=["contact", "how-to-commission-a-mosaic-mural", "handcut-mosaic-murals",
           "hotel-mosaic-feature-wall", "mosaic-faq", "mosaic-wall-art"],
 ),

 dict(
  slug="contact", nav="Contact",
  title="Contact Art Mosaic Factory — Free Mosaic Layout & Quote",
  desc="Email or WhatsApp Art Mosaic Factory in Foshan with your image and wall size for a free mosaic layout, colour plan and quotation, normally within one working day.",
  h1="Contact Art Mosaic Factory",
  kicker="Get a Quote",
  lead="Send us your image and your wall size. You get a layout, a colour plan and a price — normally "
       "within one working day, with no charge and no obligation.",
  sections=[
    ("The fastest way to get a price",
     ["Send four things: the image you want as mosaic; the finished width and height of the wall; where "
      "the wall is and what it is made of; and a photograph of the room. WhatsApp is quickest because you "
      "can attach the image directly from your phone."]),
    ("Talk to us in English or Chinese",
     ["We answer in both. Email tinafs618@gmail.com or message +86 138 2778 0690 on WhatsApp. If you are "
      "an interior designer, architect or hotel contractor, tell us at the outset — we will quote on a "
      "project basis against your drawings and programme instead of per square metre."]),
  ],
  images=[],
  img_h2="",
  faqs=[
    ("How quickly will I hear back?",
     "Usually within one working day. Foshan is on China Standard Time (UTC+8); if you write from Europe "
     "or the Americas your message arrives overnight and the reply is normally waiting in the morning."),
    ("Can I visit the workshop?",
     "Yes — clients and trade buyers visiting Foshan are welcome at the workshop by arrangement. Message "
     "us before you travel and we will set a time."),
  ],
  related=["how-to-commission-a-mosaic-mural", "about-foshan-mosaic-factory", "mosaic-faq",
           "handcut-mosaic-murals", "mosaic-wall-art"],
 ),
]

CONTACT_PAGE_EXTRA = (
 '<section class="section" id="details"><div class="container"><div class="contact-grid">'
 '<div><h3>Email</h3><p><a href="mailto:tinafs618@gmail.com">tinafs618@gmail.com</a></p></div>'
 '<div><h3>WhatsApp</h3><p><a href="https://wa.me/8613827780690" target="_blank" rel="noopener">'
 '+86 138 2778 0690</a></p></div>'
 '<div><h3>Workshop</h3><p>Foshan E-Tile Building Material Co., Ltd.<br>Foshan, Guangdong, China</p></div>'
 '<div><h3>Hours</h3><p>Mon–Sat, 09:00–18:00 (UTC+8)</p></div>'
 '</div></div></section>')
