# -*- coding: utf-8 -*-
"""Build /zh/<slug>/index.html from an English page + tools/zh_tr/<slug>.json.

usage: python tools/zh_build_generic.py ceramic-mosaic-catalog glass-mosaic-catalog ...

The JSON supplies title / desc / text{en:zh}. Chrome (nav + footer) comes from
tools/zh_common.py, head/hreflang/canonical are rewritten, JSON-LD URLs get the
/zh/ prefix for slugs that already have a Chinese page.
"""
import io, json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zh_common as C  # noqa: E402

SITE = C.SITE
DOMAIN = "https://www.artmosaicfactory.com"
TR_DIR = os.path.join(SITE, "tools", "zh_tr")

# --- generic attribute translations (alt / placeholder / aria-label) --------
ATTR_RULES = [
    (r'alt="Ceramic mosaic sheet ([^"]+?) — Art Mosaic Factory"',
     r'alt="陶瓷马赛克色卡 \1 — Art Mosaic Factory"'),
    (r'alt="Ceramic mosaic ([^"]+?) — Art Mosaic Factory"',
     r'alt="陶瓷马赛克 \1 — Art Mosaic Factory"'),
    (r'alt="Pool mosaic ([^"]+?) — Art Mosaic Factory"',
     r'alt="泳池马赛克 \1 — Art Mosaic Factory"'),
    (r'alt="Glass mosaic ([^"]+?) — Art Mosaic Factory"',
     r'alt="玻璃马赛克 \1 — Art Mosaic Factory"'),
    (r' &mdash; handcut pool mosaic by Art Mosaic Factory"',
     r' &mdash; 手工镶嵌泳池马赛克 · Art Mosaic Factory"'),
]
ATTR_MAP = {
    "Menu": "菜单", "Breadcrumb": "面包屑导航", "Close": "关闭",
    "Enlarged view": "放大查看",
    "Your Name *": "姓名 *", "Email *": "邮箱 *", "Country / Region": "国家 / 地区",
    "Pool Size (e.g. 8m x 4m)": "泳池尺寸（例如 8m x 4m）",
    "Describe your pool &mdash; shape, style, colours, waterline, freeform or geometric...":
        "描述您的泳池 &mdash; 形状、风格、颜色、水位线、自由曲线或几何...",
    "Wall Size (e.g. 3m x 2.4m)": "墙面尺寸（例如 3m x 2.4m）",
    "Describe your artwork &mdash; subject, style, materials, colour preference...":
        "描述您的图案 &mdash; 题材、风格、材料、颜色偏好...",
    "22-second film: pool mosaic tesserae sorted and set sheet by sheet in the workshop, then the finished 295 m² pool":
        "22 秒短片：车间里把泳池马赛克颗粒逐片排版，最后是 295 m² 泳池完工实景",
    # hero alts
    "Terracotta ceramic mosaic picket tiles with subtle tonal variation forming the backsplash behind a range in a warm dark-wood kitchen — Art Mosaic Factory":
        "陶土色陶瓷马赛克条形砖，色调有细微变化，铺于暖色深木厨房灶台后的防溅墙 — Art Mosaic Factory",
    "Hexagonal silver-white glass mosaic feature wall with brushed pearlescent tesserae and white grout, styled with a white hydrangea in a dark green vase — Art Mosaic Factory":
        "六角形银白色玻璃马赛克主题墙，拉丝珠光颗粒配白色填缝，配深绿花瓶中的白色绣球 — Art Mosaic Factory",
    "Classical floor medallion in marble and stone with a concentric border":
        "大理石与石材的古典圆形拼花地面，带同心边框",
    "Geometric stone mosaic floor in a hall": "门厅中的几何石材马赛克地面",
    "Indoor floor medallion with a lotus motif": "莲花图案的室内地面圆形拼花",
    "White arched marble-look mosaic panel": "白色拱形仿大理石马赛克拼板",
}
# pool-design carousel alts lead-in phrases
POOL_ALT = {
    "Wave pool floor": "波浪泳池池底", "Ripple current motif": "涟漪水流图案",
    "Water pool design": "水感泳池设计", "Blue pool floor": "蓝色泳池池底",
    "Current pool mosaic": "水流泳池马赛克", "Pool water design": "泳池水感设计",
    "Deep water pool floor": "深水泳池池底", "Wave pool mosaic": "波浪泳池马赛克",
    "Water feature design": "水景设计", "Lotus pool floor": "莲花泳池池底",
    "Botanical pool design": "植物泳池设计", "Floral pool mosaic": "花卉泳池马赛克",
    "Coral pool floor": "珊瑚泳池池底", "Reef pool design": "礁石泳池设计",
    "Marine pool mosaic": "海洋泳池马赛克", "Warm coral design": "暖色珊瑚设计",
    "Coral reef floor": "珊瑚礁池底", "Sunset pool mosaic": "日落泳池马赛克",
    "Warm pool design": "暖色泳池设计", "Coral mosaic pool": "珊瑚马赛克泳池",
    "Pool medallion design": "泳池圆形拼花设计", "Geometric pool mosaic": "几何泳池马赛克",
    "Medallion pool floor": "圆形拼花池底", "Medallion mosaic": "圆形拼花马赛克",
}


def rewrite_head(h, slug, zh):
    T, D = zh["title"], zh["desc"]
    zh_url = "%s/zh/%s/" % (DOMAIN, slug)
    en_url = "%s/%s/" % (DOMAIN, slug)
    h = re.sub(r"<title>.*?</title>", "<title>%s</title>" % T, h, count=1)
    h = re.sub(r'<meta name="description" content="[^"]*">',
               '<meta name="description" content="%s">' % D, h, count=1)
    h = re.sub(r'<meta property="og:title" content="[^"]*">',
               '<meta property="og:title" content="%s">' % T, h, count=1)
    h = re.sub(r'<meta property="og:description" content="[^"]*">',
               '<meta property="og:description" content="%s">' % D, h, count=1)
    h = re.sub(r'<meta property="og:url" content="[^"]*">',
               '<meta property="og:url" content="%s">' % zh_url, h, count=1)
    h = re.sub(r'<meta name="twitter:title" content="[^"]*">',
               '<meta name="twitter:title" content="%s">' % T, h, count=1)
    h = re.sub(r'<meta name="twitter:description" content="[^"]*">',
               '<meta name="twitter:description" content="%s">' % D, h, count=1)
    h = re.sub(r'<meta property="og:locale" content="[^"]*">',
               '<meta property="og:locale" content="zh_CN">\n'
               '<meta property="og:locale:alternate" content="en_US">', h, count=1)
    block = ('<link rel="canonical" href="%s">\n'
             '<link rel="alternate" hreflang="en" href="%s">\n'
             '<link rel="alternate" hreflang="zh-CN" href="%s">\n'
             '<link rel="alternate" hreflang="x-default" href="%s">' % (zh_url, en_url, zh_url, en_url))
    h = re.sub(r'<link rel="canonical" href="[^"]*">', block, h, count=1)
    h = h.replace('<html lang="en">', '<html lang="zh-CN">', 1)
    return h


def swap_chrome(h, slug):
    i = h.find('<header class="nav">')
    j = h.find('</header>', i) + len('</header>')
    assert i > 0 and j > i, "header not found"
    h = h[:i] + C.nav_html(slug) + h[j:]
    i = h.find('<footer class="footer">')
    j = h.find('</footer>', i) + len('</footer>')
    assert i > 0 and j > i, "footer not found"
    return h[:i] + C.footer_html() + h[j:]


def _load_ui():
    try:
        return json.load(io.open(os.path.join(TR_DIR, "_ui.json"), encoding="utf-8"))
    except FileNotFoundError:
        return {}


UI_MAP = _load_ui()


def apply_text(h, text):
    applied, missed = 0, []
    for en, zh in text.items():
        if not en.strip() or en == zh:
            continue
        n = 0
        pat = re.compile(r"(>\s*)" + re.escape(en) + r"(\s*<)")
        h, k = pat.subn(lambda m: m.group(1) + zh + m.group(2), h)
        n += k
        q = '"%s"' % en          # JSON-LD strings / attribute values
        if q in h:
            c = h.count(q)
            h = h.replace(q, '"%s"' % zh)
            n += c
        if n:
            applied += 1
        else:
            missed.append(en[:70])
    return h, applied, missed


def apply_attrs(h):
    for pat, rep in ATTR_RULES:
        h = re.sub(pat, rep, h)
    for en, zh in ATTR_MAP.items():
        h = h.replace('"%s"' % en, '"%s"' % zh)
    for en, zh in POOL_ALT.items():
        h = h.replace('alt="%s &mdash;' % en, 'alt="%s &mdash;' % zh)
    return h


def rewrite_urls(h, slug):
    for s in sorted(C.zh_slugs(), key=len, reverse=True):
        h = h.replace("%s/%s/" % (DOMAIN, s), "%s/zh/%s/" % (DOMAIN, s))
    h = h.replace('"%s/"' % DOMAIN, '"%s/zh/"' % DOMAIN)
    h = h.replace("%s/#organization" % DOMAIN, "%s/zh/#organization" % DOMAIN)
    return h


NAME_RULES = [
    (r"^Ceramic mosaic sheet (.+)$", "陶瓷马赛克色卡 \\1"),
    (r"^Ceramic mosaic (.+)$", "陶瓷马赛克 \\1"),
    (r"^Pool mosaic (.+)$", "泳池马赛克 \\1"),
    (r"^Glass mosaic (.+)$", "玻璃马赛克 \\1"),
    (r"^Marble mosaic design (.+)$", "大理石马赛克图案 \\1"),
]
ENGLISHY = re.compile(r"[A-Za-z]{3,}\s+[A-Za-z]{2,}")

# strings that live only inside JSON-LD (no visible body twin) -> explicit translation
LD_MAP = {
    "Ceramic Mosaic": "陶瓷马赛克",
    "Glass Mosaic": "玻璃马赛克",
    "Marble Mosaic": "大理石马赛克",
    "Pool Design": "泳池设计",
    "Catalogue": "目录",
    "Worldwide": "全球",
    "Custom swimming pool mosaic design — wave, floral, coral, geometric and freeform pool floor "
    "and waterline mosaics, handcut to your pool's dimensions.":
        "定制泳池马赛克设计 — 波浪、花卉、珊瑚、几何与自由曲线造型的池底与水位线马赛克，"
        "按您泳池的尺寸手工镶嵌。",
    "Custom pool mosaic design": "定制泳池马赛克设计",
    "Marble mosaic tiles, medallions and inlays in honed and polished stone, cut and set to order.":
        "大理石马赛克砖、圆形拼花与嵌拼图案，哑光磨面或抛光面石材，按订单加工铺贴。",
    "Handcut mosaic tile and mural production": "手工镶嵌马赛克砖与壁画生产",
    "Can marble mosaic be used in a bathroom or shower?": "大理石马赛克可以用在浴室或淋浴间吗？",
    "Yes, on walls and floors, provided the assembly is properly tanked. Marble is not porous in "
    "the way limestone is, but the grout lines are, so specify an epoxy or sealed cementitious "
    "grout and re-seal every two to three years. For steam showers we recommend a full tanking "
    "membrane.":
        "可以，墙面和地面都行，前提是防水层做到位。大理石不像石灰石那样多孔，但填缝线会渗水，"
        "所以要选用环氧填缝剂或密封性好的水泥基填缝剂，并每两到三年重新做一次防护。"
        "蒸汽淋浴建议做完整的防水膜。",
    "How do I stop marble mosaic from etching?": "怎么防止大理石马赛克被酸蚀？",
    "Use a pH-neutral cleaner, wipe up wine, citrus and vinegar immediately, and avoid acidic "
    "descalers. A penetrating sealer slows staining but does not stop acid etching. If a polished "
    "floor does etch, the affected area can be re-honed on site by a stone restorer.":
        "使用 pH 中性的清洁剂，红酒、柑橘汁和醋要立刻擦掉，避免使用酸性除垢剂。"
        "渗透型防护剂能减缓渗色，但无法阻止酸蚀。如果抛光面已被酸蚀，可由石材修复师在现场重新磨面。",
    "What is the difference between honed and polished marble?": "哑光磨面与抛光面大理石有什么区别？",
    "Polished is reflective and shows the vein most vividly, but shows scratches and etching. "
    "Honed is matte, hides wear, and has better slip resistance — which is why it is the correct "
    "finish for floors and the one we specify most often.":
        "抛光面反光、纹路最鲜明，但容易显划痕和酸蚀；哑光磨面不反光、耐磨损、防滑性更好——"
        "所以地面我们都指定用哑光磨面，这也是我们最常用的表面处理。",
    "Can you match an existing marble floor?": "能匹配已有的石材地面吗？",
    "Usually. Send a photograph in daylight plus the name of the stone if you know it. We will "
    "send slab photographs from current stock for approval before cutting, since marble shades "
    "move from block to block.":
        "通常可以。请在自然光下拍一张照片，如果知道石材名称也一并告知。由于大理石不同荒料之间会有色差，"
        "我们会在开料前把现有库存板材的照片发给您确认。",
}


# extra JSON-LD-only translations collected in tools/zh_tr/_ld.json
try:
    LD_MAP.update(json.load(io.open(os.path.join(TR_DIR, "_ld.json"), encoding="utf-8")))
except FileNotFoundError:
    pass


def fix_jsonld(h, zh, slug):
    """Translate every string in the JSON-LD blocks and report leftovers."""
    T, D, txt = zh["title"], zh["desc"], zh["text"]
    leftovers = []

    def tr(s):
        if s in txt:
            return txt[s]
        if s in LD_MAP:
            return LD_MAP[s]
        for pat, rep in NAME_RULES:
            # only short catalogue-style labels ("Glass mosaic A06S"), never sentences
            if len(s) <= 42 and "." not in s and "," not in s:
                m = re.match(pat, s)
                if m:
                    return re.sub(pat, rep, s)
        if s.startswith(DOMAIN):
            return s
        return s

    def walk(o):
        if isinstance(o, dict):
            return {k: walk(v) for k, v in o.items()}
        if isinstance(o, list):
            return [walk(v) for v in o]
        if isinstance(o, str):
            if o in ("name",) or o in ("description",):
                pass
            new = tr(o)
            if ENGLISHY.search(new) and not any(
                    x in new for x in ("Art Mosaic Factory", "Foshan", "WhatsApp", "tinafs618",
                                       "Foshan E-Tile")):
                leftovers.append(new[:90])
            return new
        return o

    def repl(m):
        d = json.loads(m.group(1))
        if d.get("@type") in ("CollectionPage", "WebPage"):
            d["name"] = T
            d["description"] = D
        elif d.get("@type") == "Service":
            if "name" in d:
                d["name"] = txt.get(d["name"], d["name"])
            if "description" in d:
                d["description"] = txt.get(d["description"], d["description"])
        d = walk(d)
        return ('<script type="application/ld+json">\n' +
                json.dumps(d, ensure_ascii=False, indent=2) + '\n</script>')

    h = re.sub(r'<script type="application/ld\+json">(.*?)</script>', repl, h, flags=re.S)
    return h, leftovers


# inline <script> strings: lightbox captions + form payload labels
JS_STR = [
    ("' — ceramic mosaic sheet'", "' — 陶瓷马赛克色卡'"),
    ("'pool mosaic'", "'泳池马赛克'"),
    ("'glass mosaic'", "'玻璃马赛克'"),
    ("Handcut Mural Inquiry - ", "手工镶嵌壁画询价 - "),
    ("'New Lead'", "'新询盘'"),
    ("Wall Size: ", "墙面尺寸："),
    ("Artwork Idea:\\n", "图案需求：\\n"),
    ("Pool Design Inquiry - ", "泳池设计询价 - "),
    ("Pool Size: ", "泳池尺寸："),
    ("Pool Design Idea:\\n", "泳池设计需求：\\n"),
]


def apply_js(h):
    """Strings that live inside inline <script> (lightbox captions, form payload labels)."""
    for a, b in JS_STR:
        h = h.replace(a, b)
    return h


def build(slug):
    src = os.path.join(SITE, slug, "index.html")
    h = io.open(src, encoding="utf-8").read().replace("\r\n", "\n")
    zh = json.load(io.open(os.path.join(TR_DIR, "%s.json" % slug.replace("/", "__")), encoding="utf-8"))
    # drop any pre-existing alternate hreflang block so we never duplicate
    h = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">\n', "", h)
    h = rewrite_head(h, slug, zh)
    h = swap_chrome(h, slug)
    h = apply_attrs(h)
    h = apply_js(h)
    h, applied, missed = apply_text(h, dict(UI_MAP, **zh["text"]))
    h = rewrite_urls(h, slug)
    h, ld_left = fix_jsonld(h, zh, slug)

    out_dir = os.path.join(SITE, "zh", slug)
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "index.html")
    io.open(out, "w", encoding="utf-8", newline="\n").write(h)

    cjk = len(re.findall(r"[\u4e00-\u9fff]", h))
    print("%-24s %7d B  cjk %5d  text keys %3d applied %3d  missed %d" %
          (slug, len(h), cjk, len(zh["text"]), applied, len(missed)))
    for m in missed:
        print("    MISS:", m)
    if ld_left:
        uniq = list(dict.fromkeys(ld_left))
        print("    JSON-LD EN leftovers (%d):" % len(uniq))
        for s in uniq[:15]:
            print("      LD:", s)


if __name__ == "__main__":
    for s in sys.argv[1:]:
        build(s)
