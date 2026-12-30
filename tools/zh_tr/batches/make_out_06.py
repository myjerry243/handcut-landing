# -*- coding: utf-8 -*-
import json, io, os

BASE = os.path.dirname(os.path.abspath(__file__))
src = os.path.join(BASE, "in_06.json")
dst = os.path.join(BASE, "out_06.json")

with io.open(src, "r", encoding="utf-8") as f:
    inp = json.load(f)

TR = {
"Mosaic Bathroom Walls": "马赛克浴室墙面",
"A bathroom is the one room where you are alone with a surface for twenty minutes at a time. Mosaic belongs here more than anywhere: it is waterproof by nature, it handles steam, and it gives a small room a focal point that costs almost no floor area.": "浴室是唯一一个你会独自与一个表面相处二十分钟的房间。马赛克在这里比在任何地方都更合适：它天生防水，耐得住蒸汽，而且几乎不占地面面积，就能给狭小空间一个视觉焦点。",
"Built for wet rooms from the start": "从一开始就为湿区打造",
"Vitreous glass mosaic is non-porous and dimensionally stable. Steam does not lift it, condensation does not stain it, and it tolerates the repeated wet-dry cycling of a shower far better than most decorative finishes. This is the same material family used in swimming pools, and it has been used in baths and hammams for two thousand years for exactly these reasons.": "玻化玻璃马赛克不吸水、尺寸稳定。蒸汽不会让它鼓起来，冷凝水不会留下水渍，而且它比大多数装饰性饰面都更能承受淋浴区反复干湿交替的循环。这与泳池用的是同一类材料，两千年来浴室和土耳其浴场用它，正是出于这些原因。",
"Where it works in a bathroom": "浴室里适合用马赛克的位置",
"Behind the basin": "台盆后方",
"&mdash; a modest panel at eye level, the most-seen wall in the room.": "&mdash; 视线高度的一块简洁墙板，是房间里被注视最多的墙面。",
"Shower wall or shower niche": "淋浴墙或淋浴壁龛",
"&mdash; full-height panels, designed so the composition survives the fittings. We set out around the shower valve and rail positions.": "&mdash; 通高墙板，构图会避让五金件。我们会围绕淋浴混水阀和升降杆的位置来定位排版。",
"Feature wall beside the bath": "浴缸旁的背景墙",
"&mdash; a tall composition that gives a narrow bathroom a vertical lift.": "&mdash; 竖向构图，让狭窄的浴室在视觉上被拉高。",
"Bath panel and surround": "浴缸侧板与围边",
"&mdash; a mosaic skirt around a freestanding tub, often a repeating motif rather than a picture.": "&mdash; 独立浴缸周围的一圈马赛克裙边，通常用重复纹样而不是一幅画面。",
"Complete room": "整间浴室",
"&mdash; a single colour story carried across every wall, with the artwork concentrated on one.": "&mdash; 一套色彩贯穿每一面墙，而画面集中在一面墙上。",
"Plan the fittings first.": "先规划五金件。",
"Give us the positions of the shower valve, handset rail, mirror, light fittings and towel rail before we compose the artwork. Reworking a mural around a fitting after it is cut is expensive; setting out around it at design stage costs nothing.": "在我们构图之前，请把淋浴混水阀、手持花洒升降杆、镜子、灯具和毛巾架的位置告诉我们。裁切之后再为五金件改动壁画代价很高；设计阶段绕开它们的定位则不需要任何成本。",
"Bathroom mosaics": "浴室马赛克",
"Oversized daisy wall": "巨型雏菊墙",
"Blossom with gold core": "金色花芯花朵",
"Ocean wave mosaic": "海浪马赛克",
"Bathroom mosaic questions": "浴室马赛克常见问题",
"Is mosaic safe in a steam shower?": "马赛克用在蒸汽淋浴间安全吗？",
"Yes, provided the whole assembly is specified as a wet-room system: a suitable waterproof substrate or tanking membrane, a polymer-modified or epoxy adhesive, and an epoxy or sealed cementitious grout. The glass itself is unaffected by steam.": "安全，前提是整套系统按湿区方案指定：合适的防水基层或防水膜、聚合物改性胶粘剂或环氧胶粘剂，以及环氧填缝剂或经防护处理的水泥基填缝剂。玻璃本身不受蒸汽影响。",
"Will the grout go mouldy?": "填缝剂会发霉吗？",
"Not if the correct grout is used and the room is ventilated. Epoxy grout is effectively non-porous and is our recommendation for shower zones. Cementitious grout should be sealed on installation and the seal maintained.": "只要用对填缝剂并且房间通风，就不会。环氧填缝剂基本不吸水，我们推荐用于淋浴区。水泥基填缝剂应在施工时做防护，并长期维持防护效果。",
"How do you handle a shower niche or an uneven wall?": "淋浴壁龛或不平整的墙面怎么处理？",
"Send dimensions and photographs of the wall including the reveal depth around any niche. We cut sections to suit and mark the setting-out drawing so your installer knows exactly where each section lands.": "请提供墙面尺寸和照片，包括任何壁龛的侧口深度。我们会按尺寸分段裁切，并在铺贴定位图上标注清楚，让铺贴师傅知道每一段落在什么位置。",
"A single mosaic wall does the work of a whole scheme: it gives a room its focal point, its colour story and its sense of craftsmanship. We make them to measure, for designers and for homeowners.": "一面马赛克墙就能撑起整个方案：它给房间带来视觉焦点、色彩体系和工艺感。我们按尺寸定制，服务于设计师和业主。",
"The room&rsquo;s one wall that matters": "房间&rsquo;最重要的那一面墙",
"Interior designers use mosaic where a room needs a signature surface but not a whole-surface treatment. One wall, done properly in cut tesserae, settles the palette for everything else in the space &mdash; and unlike a wallpaper or a paint finish, it is still there in thirty years.": "室内设计师会在房间需要一个标志性表面、但不需要满墙铺贴时选用马赛克。一面墙，用裁切好的马赛克颗粒做扎实，就能定下整个空间的色彩基调 &mdash; 而且与壁纸或涂料不同，三十年后它仍然在那里。",
"Where a mosaic feature wall works hardest": "马赛克主题背景墙最能发挥作用的位置",
"Behind a sofa or bed": "沙发或床的背后",
"&mdash; a wide landscape-format panel, often 3&ndash;5&nbsp;m long and 1.2&ndash;1.8&nbsp;m high, sitting above furniture height.": "&mdash; 宽幅横幅墙板，常见长度 3&ndash;5&nbsp;m、高度 1.2&ndash;1.8&nbsp;m，位于家具高度之上。",
"Stairwells and double-height voids": "楼梯间与挑空空间",
"&mdash; the one place a tall portrait-format mural belongs. Mosaic holds up at distance, and gold tesserae catch light as you move.": "&mdash; 竖向大幅壁画最该出现的地方。马赛克在远处依然站得住，金色颗粒会随人移动而反光。",
"Dining and bar walls": "餐厅与酒吧墙面",
"&mdash; darker, richer palettes with gold or mother-of-pearl, deliberately low-lit.": "&mdash; 更深、更浓郁的配色，配金色或珠母贝，刻意压低照度。",
"Entrance halls and reception walls": "玄关与接待区墙面",
"&mdash; the first thing a visitor sees, and the piece that says how the rest of the building will feel.": "&mdash; 访客看到的第一样东西，也是定下整栋建筑气质的作品。",
"Alcoves, niche walls and chimney breasts": "壁龛、凹位墙与烟道凸墙",
"&mdash; irregular openings are where a made-to-measure mosaic beats any standard product.": "&mdash; 不规则开口正是定制马赛克胜过任何标准产品的地方。",
"Get the proportion right and everything else follows. As a rule, a feature panel should occupy between one third and two thirds of the wall it sits on, with its dominant horizontal or vertical line aligning to a real architectural line in the room.": "比例对了，其他一切都顺理成章。一般来说，一块主题墙板应占所在墙面宽度的三分之一到三分之二，其主要的水平线或垂直线要与房间中真实的建筑线条对齐。",
"Design decisions that change the result": "影响成品效果的设计决策",
"Four choices worth thinking about early": "值得提前考虑的四项选择",
"Decision": "决策",
"Small tesserae (5&ndash;10&nbsp;mm) give fine colour blending and read as painterly. Large tesserae (20&nbsp;mm+) give a bolder, more architectural pattern and suit very large walls viewed from distance.": "小颗粒（5&ndash;10&nbsp;mm）色彩过渡细腻，观感更接近绘画。大颗粒（20&nbsp;mm+）图案更强烈、更具建筑感，适合远距离观看的大面积墙面。",
"Grout colour": "填缝颜色",
"A grout close to the surrounding tesserae makes the wall read as one continuous surface. A contrasting grout emphasises the grid and makes it read as a tiled pattern.": "填缝颜色接近周围颗粒时，墙面看起来是一整块连续表面。对比色的填缝会强调网格，让它看起来像瓷砖拼贴图案。",
"Matt vs. gloss glass": "哑光还是亮光玻璃",
"Gloss vitreous glass throws light around and brightens a dark room; matt finishes give a flatter, more stone-like result and photograph better.": "亮光玻化玻璃会把光线四处反射，让暗房间变亮；哑光饰面效果更平整、更接近石材，也更上镜。",
"Backlit or front-lit": "背光还是正面打光",
"Some murals are designed to be backlit through a translucent backing panel &mdash; dramatic, but the mosaic must be designed for it from the start. Tell us early.": "有些壁画设计为透过半透背板做背光 &mdash; 效果很戏剧化，但马赛克必须从一开始就按背光来设计。请尽早告诉我们。",
"Interiors": "室内空间",
"Feature walls in situ": "现场实景主题背景墙",
"Floral bird feature wall": "花鸟主题背景墙",
"Wide-format panel": "宽幅墙板",
"Living room mural": "客厅壁画",
"Detail of cut tesserae": "裁切颗粒细节",
"Large format installation": "大规格安装",
"The full service": "全流程服务",
"Wet-area feature walls": "湿区主题背景墙",
"Sizing and budget": "尺寸与预算",
"Feature wall questions": "主题背景墙常见问题",
"Can a mosaic be fitted over existing tiles or paint?": "马赛克能贴在原有瓷砖或漆面上吗？",
"In most cases yes, provided the substrate is sound, flat and clean. Painted plaster usually needs scoring or a bonding primer; glossy tiles need a degreasing and a suitable modified adhesive. Full guidance goes in the setting-out drawing we ship with the mosaic.": "多数情况下可以，前提是基层牢固、平整、干净。涂漆灰泥通常需要拉毛或刷界面剂；亮光瓷砖需要除油并使用合适的改性胶粘剂。完整施工说明会写在我们随马赛克一起交付的铺贴定位图中。",
"How thick is a finished mosaic wall?": "做完的马赛克墙有多厚？",
"Between roughly 10&nbsp;mm and 25&nbsp;mm including the adhesive bed, depending on tesserae size and material. If you are working within a tight reveal or a door jamb, tell us the available depth and we will design to it.": "含胶层大约 10&nbsp;mm 到 25&nbsp;mm，取决于颗粒尺寸和材质。如果施工空间受限于较窄的洞口或门框，请告诉我们可用深度，我们按此设计。",
"Does mosaic work with underfloor heating or in a wet room?": "马赛克能配合地暖或在湿区使用吗？",
"Yes. Mosaic handles thermal movement well because the tesserae are individually bedded &mdash; it is more tolerant than large-format tile in that respect. For wet rooms, use the pool-grade specification.": "可以。马赛克对热胀冷缩的适应性好，因为每颗颗粒都是单独粘贴的 &mdash; 在这方面它比大规格瓷砖更宽容。湿区请采用泳池级配置。",
"A mosaic floor is a different discipline from a mosaic wall: it has to be flat, level with whatever it meets, grip underfoot and survive being walked on for decades. Everything about the design follows from those four requirements.": "马赛克地面与马赛克墙面是两回事：它必须平整、与相邻地面齐平、脚下防滑，并且经得起几十年踩踏。设计上的一切都由这四项要求决定。",
"Decide the height first, the design second": "先定高度，再定图案",
"The single most common failure in a mosaic floor is a step or a lip where the mosaic meets the surrounding stone, timber or carpet. Mosaic is thin &mdash; 8&ndash;12&nbsp;mm including adhesive &mdash; so the substrate under it has to be built up to match the adjacent finished floor level.": "马赛克地面最常见的失败，是马赛克与周围石材、木地板或地毯交接处出现台阶或凸边。马赛克很薄 &mdash; 含胶层 8&ndash;12&nbsp;mm &mdash; 因此下面的基层必须做厚，才能与相邻的完成面标高对齐。",
"Give us the section through the floor: structural slab, screed or ply, underlay, adhesive, mosaic, and the finished level of the adjoining surface. We will cut the mosaic thickness to suit, and tell you what the builder needs to build up before we ship.": "请把地面剖面给我们：结构板、找平层或胶合板、垫层、胶粘剂、马赛克，以及相邻地面的完成面标高。我们会按此调整马赛克厚度，并在发货前告知施工方需要预先做到什么高度。",
"Slip resistance and finish": "防滑性能与饰面",
"Where": "适用位置",
"Polished marble": "抛光大理石",
"Low &mdash; avoid when wet": "低 &mdash; 遇水避免使用",
"Dry formal interiors only": "仅用于干燥的正式室内空间",
"Honed marble / stone": "哑光磨面大理石 / 石材",
"R10&ndash;R11 typical": "通常 R10&ndash;R11",
"Interior floors, bathrooms": "室内地面、浴室",
"Split-face or tumbled stone": "自然劈裂面或滚筒石材",
"High": "高",
"Exterior, pool surrounds, spa": "室外、泳池周边、水疗",
"Matte porcelain": "哑光瓷砖",
"R10&ndash;R11": "R10&ndash;R11",
"Wet areas, commercial": "湿区、商业空间",
"Matte or textured glass": "哑光或纹理玻璃",
"R11 with a 2&ndash;3&nbsp;mm joint": "R11，配 2&ndash;3&nbsp;mm 缝宽",
"Showers, pool interiors": "淋浴区、泳池内部",
"Gloss and polished finishes are for walls and ceilings. On a floor, the finish and the joint width together decide the grip &mdash; a small tessera with a 3&nbsp;mm joint is safer than a large polished one even in the same material.": "亮光和抛光饰面用于墙面和天花。在地面上，饰面与缝宽共同决定防滑性能 &mdash; 同样材质下，带 3&nbsp;mm 缝的小颗粒比大块抛光颗粒更安全。",
"The forms a mosaic floor takes": "马赛克地面的几种形式",
"Full mosaic floor": "满铺马赛克地面",
"&mdash; the whole room in one tessera size and pattern. Rare outside bathrooms and pools, because of cost.": "&mdash; 整个房间用同一种颗粒尺寸和图案。受成本限制，浴室和泳池之外很少见。",
"Field with mosaic border": "大面加马赛克边框",
"&mdash; stone or timber as the field, a mosaic band at the perimeter. The most economical way to get mosaic into a large room.": "&mdash; 以石材或木地板做大面，四周做一圈马赛克边带。这是把马赛克引入大房间最经济的方式。",
"Floor medallion": "地面圆形拼花",
"&mdash; a circular or oval centrepiece, usually marble. See": "&mdash; 圆形或椭圆形的中心图案，通常用大理石。参见",
"Inlay panel": "镶嵌拼板",
"&mdash; a rectangular mosaic composition set into a stone floor, often at a threshold or in front of a fireplace.": "&mdash; 嵌入石材地面的矩形马赛克构图，常设在门口或壁炉前。",
"Threshold and transition strips": "门槛与过渡条",
"&mdash; narrow mosaic bands where two floor materials meet.": "&mdash; 两种地面材料交接处的窄马赛克带。",
"Build-up and installation": "基层做法与施工",
"Confirm the finished floor levels and build the substrate to suit &mdash; 2&nbsp;mm tolerance over 2&nbsp;m.": "确认地面完成面标高并按此做基层 &mdash; 2&nbsp;m 范围内误差 2&nbsp;mm。",
"Prime; on timber or suspended floors, fix a decoupling or uncoupling membrane.": "刷界面剂；木地板或架空地板上需加铺隔离膜或去耦膜。",
"Dry-lay borders and medallions to check setting-out and orientation before any adhesive is mixed.": "在调配任何胶粘剂之前，先干铺边框和圆形拼花，核对定位与朝向。",
"Fix with a flexible cement-based adhesive, back-buttering stone tesserae for full coverage.": "用柔性水泥基胶粘剂粘贴，石材颗粒背面抹胶以确保满粘。",
"Seal stone before grouting; grout with a fine grout; seal again after curing.": "填缝前先给石材做防护；用细填缝剂填缝；养护后再做一次防护。",
"Leave a perimeter movement joint and fill it with flexible sealant.": "四周留伸缩缝，并用柔性密封胶填充。",
"Keep the floor dry and unloaded for the adhesive's full cure period &mdash; usually 7 days for foot traffic in a domestic setting.": "在胶粘剂完全固化期内保持地面干燥、不上荷载 &mdash; 家用环境下通常需 7 天才能上人行走。",
"Mosaic floors": "马赛克地面",
"Geometric hall floor": "几何图案门厅地面",
"Centrepieces": "中心拼花",
"Floor material": "地面材质",
"Exterior floors": "室外地面",
"Adhesive and grout": "胶粘剂与填缝",
"Mosaic From Your Photograph": "用你的照片做马赛克",
"Send a photograph &mdash; a family portrait, a wedding picture, a house, a pet, a painting you own. We rebuild it in cut glass and stone so it survives on a wall for generations instead of fading in a frame.": "发一张照片过来 &mdash; 全家福、婚礼照片、房子、宠物，或者你收藏的一幅画。我们用裁切玻璃和石材把它重新做出来，让它能挂在墙上保存几代人，而不是在相框里慢慢褪色。",
"What survives the translation, and what does not": "转换过程中能保留什么、不能保留什么",
"Turning a photograph into mosaic is a translation, not a copy. The mosaicist decides where to keep detail and where to simplify, and that decision is what separates a good mosaic portrait from a pixelated one.": "把照片做成马赛克是转换，不是复制。马赛克工匠要决定哪里保留细节、哪里做简化，这个决定正是好的马赛克肖像与像素化肖像的分界。",
"The rule of thumb is": "经验法则是",
"one tessera per meaningful feature": "每个有意义的特征一颗颗粒",
". For a face to read properly, the eye and the mouth need a handful of tesserae each &mdash; which means a portrait generally wants to be at least 60&ndash;80&nbsp;cm tall, and comfortable at 1&nbsp;m or more. Below that, we will suggest a tighter crop or a stronger silhouette.": "。要让一张脸看得清楚，眼睛和嘴各需要几颗颗粒 &mdash; 这意味着肖像通常至少要 60&ndash;80&nbsp;cm 高，1&nbsp;m 以上更从容。低于这个尺寸，我们会建议裁得更紧或改用更强的剪影。",
"Images that work beautifully: figures against a plain ground, animals, boats and buildings with clear edges, silhouettes at sunset, line art, and any photograph where the subject is unambiguous. Images that need work: busy crowds, heavy foliage texture, and anything where the emotional content sits in fine facial detail.": "效果很好的图像：素净背景前的人物、动物、轮廓清晰的船与建筑、日落剪影、线稿，以及主体明确的任何照片。需要斟酌的图像：拥挤的人群、繁密的植被纹理，以及情绪主要靠面部细微表情传达的任何照片。",
"Sending us an image": "给我们发送图片",
"What to send": "需要提供什么",
"An email with the photograph attached and three facts is enough for us to quote properly:": "一封附上照片、写明三件事的邮件，就足够我们准确报价：",
"you have available, ideally in millimetres (width &times; height).": "可用的墙面尺寸，最好用毫米（宽 &times; 高）。",
"How far away": "通常的观看距离",
"people will usually stand &mdash; this determines how much detail is worth cutting.": "人一般会站在多远 &mdash; 这决定细节值得切到多细。",
"Indoors or outside": "室内还是室外",
", and whether it is a wet area. This drives the material choice.": "，以及是否为湿区。这决定材质选择。",
"We reply with a proof rendering and a fixed price. There is no charge for the proof and no obligation.": "我们会回复打样图和固定价格。打样图不收费，也没有任何约束。",
"Where photo mosaics usually go": "照片马赛克常见的使用位置",
"Memorial walls and family portraits in homes; founder portraits and heritage walls in company receptions; wedding and anniversary gifts that are meant to last; pet portraits; and house or venue portraits commissioned as gifts.": "家中的纪念墙和家庭肖像；公司接待区的创始人肖像和传承墙；作为长久纪念的婚礼与周年礼物；宠物肖像；以及定制的住宅或场地肖像礼品。",
"Selected pieces": "精选作品",
"Portrait and figure work": "肖像与人物作品",
"Cutting glass by hand": "手工裁切玻璃",
"Any size, any subject": "任何尺寸，任何题材",
"How they are built": "制作工艺",
"What a portrait costs": "肖像价格",
"Full FAQ": "完整常见问题",
"Every common question": "所有常见问题",
"Photo mosaic questions": "照片马赛克常见问题",
"How much detail can you keep from a photograph?": "从照片能保留多少细节？",
"Roughly one tessera per feature. As a guide, a well-lit head-and-shoulders portrait reads clearly from about 80&nbsp;cm tall; a full-length figure or group needs 1.5&nbsp;m or more. We will tell you the minimum size for your specific image before you order.": "大致每个特征一颗颗粒。作为参考，光线充足的胸像从约 80&nbsp;cm 高起就能看清；全身人物或多人合影需要 1.5&nbsp;m 以上。下单前我们会告知你这张图的最小尺寸。",
"Will it look like the photograph?": "看起来会像照片吗？",
"It will read as the photograph &mdash; the likeness, the pose, the mood, the dominant colours. It will not be photographically sharp, and it is not meant to be. Expect a mosaic: visible tesserae, real surface relief, colour that shifts with the light.": "它读起来会像那张照片 &mdash; 相貌、姿态、氛围、主色调都在。但它不会像照片那样锐利，本来也不该如此。请期待一件马赛克作品：看得见的颗粒、真实的表面起伏、随光线变化的色彩。",
"Can you work from an old or damaged photograph?": "旧照片或破损照片也能做吗？",
"Often yes. Send a scan at the highest resolution available. We can propose restoration and simplification as part of the proof so you can see exactly what will be lost.": "多数可以。请发送最高分辨率的扫描件。我们可以在打样图阶段提出修复与简化的建议，让你看清究竟会损失哪些内容。",
}

PAGES = {
 "mosaic-bathroom-wall": {
  "title": "马赛克浴室墙面艺术 — 防水主题背景墙 | Art Mosaic Factory",
  "desc": "手工镶嵌马赛克浴室墙面艺术与湿区主题背景墙。玻璃颗粒不吸水、耐潮湿。按你的墙面尺寸和淋浴区尺寸定制。"
 },
 "mosaic-feature-wall": {
  "title": "室内马赛克主题背景墙 | Art Mosaic Factory，佛山",
  "desc": "适用于客厅、楼梯间、大堂和餐厅的手工镶嵌马赛克主题背景墙。按你的墙面尺寸定制，材质可选玻璃、smalti 熔块玻璃和石材。"
 },
 "mosaic-floor": {
  "title": "马赛克地面 — 镶嵌、边框与地面圆形拼花",
  "desc": "大理石、石材、瓷砖和玻璃的马赛克地面、边框与圆形拼花。与相邻石材或木地板齐平铺装，在佛山工厂按你的图纸定制。"
 },
 "mosaic-from-photo": {
  "title": "照片定做马赛克 — 把你的照片变成马赛克艺术 | Art Mosaic Factory",
  "desc": "把照片、肖像或画作做成手工镶嵌马赛克。我们先出打样图，就细节能保留到何种程度给出建议，然后裁切颗粒，用玻璃或石材镶嵌成画。"
 },
}

strings = inp["strings"]
out_strings = {}
missing = []
for s in strings:
    if s in TR:
        out_strings[s] = TR[s]
    else:
        missing.append(s)

if missing:
    print("MISSING:", json.dumps(missing, ensure_ascii=False, indent=1))
    raise SystemExit(1)

unused = [k for k in TR if k not in set(strings)]
if unused:
    print("UNUSED KEYS:", json.dumps(unused, ensure_ascii=False, indent=1))
    raise SystemExit(1)

out = {"strings": out_strings, "pages": PAGES}

with io.open(dst, "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=1)

# ---- self check ----
with io.open(dst, "r", encoding="utf-8") as f:
    back = json.load(f)

in_keys = list(strings)
out_keys = list(back["strings"].keys())
print("input strings:", len(in_keys))
print("output strings:", len(out_keys))
print("len equal:", len(in_keys) == len(out_keys))
print("keys identical order:", in_keys == out_keys)
print("diff in-out:", set(in_keys) - set(out_keys))
print("diff out-in:", set(out_keys) - set(in_keys))
empties = [k for k, v in back["strings"].items() if not v or not v.strip()]
print("empty translations:", empties)
pempties = [(s, d, v) for s, d in back["pages"].items() for v in d.values() if not v.strip()]
print("empty page fields:", pempties)
print("pages keys equal:", set(back["pages"].keys()) == set(inp["pages"].keys()))
print("page slugs:", list(back["pages"].keys()))
