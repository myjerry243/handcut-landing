# 关键词排名回测报告 — artmosaicfactory.com

**日期**：2026-12-07 16:14（SERP）／16:40（竞品基准）
**样本**：客户提供 6 组共 **51 个关键词**
**原始数据**：`reports/serp_backtest.json`（51 词 × Bing top20）、`tools/seoexpand/serp_backtest.py`（可复现）
**站点状态**：19 个新落地页上线约 1 小时，IndexNow 已提交（Bing 200 / 21 URL）

---

## 摘要

| 指标 | 结果 |
|---|---|
| Bing top20 出现次数 | **0 / 51** |
| Bing top3 / top10 / top11-20 | 0 / 0 / 0 |
| Google 排名数据 | **无法获取**（429 + ToS），需 GSC |
| 站内关键词覆盖（新页上线后） | 51 词中 46 词有专属页承接 |
| 与头部竞品页面体量比 | 60 页 vs SICIS **22,654 页** / Bisazza 2,781 页 |

**结论一句话**：现在测出的 51/51 为零，测的是"Bing 尚未收录"，不是"打不过竞品"；本次唯一硬结论是 **这批短词歧义严重**，且**我们与意大利头部品牌的页面体量差 40–380 倍**。

---

## 1. 数据可信度声明（决定本报告能用多少）

| 引擎 | 状态 | 可用性 |
|---|---|---|
| Bing（HTTP 抓取） | 200 可解析 | ⚠️ 可用但**语义被降级** |
| Google | 429 / 无头浏览器解码崩溃 | ❌ |
| DuckDuckGo（html / lite / POST） | 202 空页 | ❌ |
| Brave | 429 | ❌ |
| Mojeek | 200 但返回 Captcha 页 | ❌ |
| Ecosia | 403 | ❌ |
| Startpage | 200 但 0 条结果 | ❌ |
| SearX | "Verifying your browser…" | ❌ |
| New Ravenna / Mozaico（竞品站） | 403 Cloudflare | ❌ 体量未知 |

### Bing 降级证据（关键）

请求 `glass mosaic tile` 的 RSS 端点，返回前 8 条：

```
Glass - Wikipedia
Glass | Definition, Composition, Material, Types, & Facts | Britannica
Glass and Mirror Fabrication Services | Tucson, AZ
Glass (2019 film) - Wikipedia
What is Glass? A Brief History of Glass | Glass.com
Mirror, Shower Doors and Glass Company in Tucson - Hartman
GLASS Definition & Meaning - Merriam-Webster
THE BEST 10 GLASS & MIRRORS IN TUCSON, AZ (2026)
```

→ 引擎把 **"mosaic tile" 整段丢弃**，只按 "glass" 返回，并做了地理定位（Tucson）。更换 UA（桌面/iPhone）、`mkt=en-US`、`setmkt`、`format=rss` 均复现。
另一个信号：`penny round mosaic` 只返回 **1 条**结果。

**因此：本报告不包含竞品排名格局。宁可缺这一节，也不编。**

---

## 2. T0 基线（复测对比用）

```
排名分布（Bing 前 20）：>20 名 = 51/51 (100%)
```

逐词明细见 `serp_backtest.json`。**这是基线，不是结论**。IndexNow 只是"已通知"，Bing 抓取+建索引通常 24–72 小时，进入排名还需重新评估站点权重。

---

## 3. 硬结论：这批词是"歧义陷阱"

统计 51 个词的 top-10 域名出现频率：

| 次数 | 域名 | 性质 |
|---|---|---|
| 39 | en.wikipedia.org | 百科 |
| 31 | merriam-webster.com | **词典** |
| 13 | dictionary.cambridge.org | **词典** |
| 13 | mosaicco.com | **Mosaic 化肥公司**（NYSE 上市） |
| 13 | login.mosaicapp.com / mosaicapp.com | 同名 SaaS |
| 13 | mosaicinfo.org / mosaic.org | 同名机构/宗教组织 |
| 13 | mosaic.com / mosaic.mcmaster.ca | 同名公司 / 大学系统 |
| 13 | mosaicer.art | **同业（真竞品）** |
| 12 | britannica.com | 百科 |

**"mosaic" 在引擎语义里首先是通用词 + 化肥公司 + SaaS + 教会，然后才是建材品类。**

`mosaic art` / `mosaic tile` / `mosaic factory` / `mosaic pattern` / `mosaic picture` 这类**两词短词，本身无法表达"我要买马赛克"的商业意图**。这不是竞争强度问题，是意图指向问题——做到行业第一也拿不回被词典和化肥公司占据的位置。

**动作**：两词短词降级为品牌/导航词（保留页面，不投预算）；预算与内容全部转向 **3 词以上、带材质/场景/工艺限定**的长尾。

---

## 4. 可打性分级（基于成功解析部分，方向性）

### A 类 · 专业站占 9/10，几乎无平台站 → 主攻

`pool mosaic`（平台站 0/10）、`hotel mosaic decoration`（0/10）、`feature wall mosaic`（0/10）、`mosaic factory`、`mosaic tile`、`mosaic mural`、`mosaic artwork`、`mosaic wall art`、`mosaic medallion`、`mosaic panel`、`spa mosaic`、`mosaic tile manufacturer`、`mosaic supplier`、`mosaic pattern`、`mosaic picture`

→ 对应页已上线：`/pool-mosaic-tiles/` `/hotel-mosaic-art/` `/mosaic-feature-wall/` `/mosaic-mural-manufacturer/` `/spa-mosaic/` `/mosaic-medallion/` `/mosaic-panel/` `/mosaic-murals/` `/mosaic-tile/`

### B 类 · 平台站主导 → 不硬打，只做长尾承接

`bathroom mosaic`（平台站 **6/10**：家得宝/Lowe's/Wayfair/Houzz）、`ceramic mosaic`、`porcelain mosaic`、`kitkat mosaic`、`kitchen backsplash mosaic`、`wall mosaic`、`floor mosaic`（均 3/10）

---

## 5. 竞品页面体量基准（直接抓 sitemap，可验证）

| 站点 | sitemap 索引 | 实际 URL 数 | 抓取时间 |
|---|---|---|---|
| **sicis.com**（意大利，艺术马赛克标杆） | 28 个子图 | **22,654** | 成功 |
| bisazza.com（意大利，玻璃马赛克） | 1 | **2,781** | 成功 |
| trend-group.com（意大利） | 15 | **201** | 成功 |
| **artmosaicfactory.com（我们）** | — | **60**（今日 41→60） | 成功 |
| newravenna.com / mozaico.com | — | 403 Cloudflare，**未知** | 失败 |

### 关键词页覆盖对比（sitemap URL 中含该词的页面数）

| 词根 | SICIS | 我们 |
|---|---|---|
| glass | **476** | 2 |
| stone | **251** | 1 |
| metal | **163** | 1 |
| tile | **312** | 3 |
| spa | **128** | 1 |
| floor | 34 | 2 |
| marble | 15 | 1 |
| shell | 6 | 1 |

**这才是排名上不去的第二个结构性原因：页面体量差 40–380 倍。** SICIS 在 "glass" 一个词根上有 476 个可被索引的页面在互相加权；我们有 2 个。

**诚实推论**：以 60 页的站去和 22,654 页的站抢 `mosaic tile` 这类头部词，短期内不可能。**能赢的只有 3 类**：
1. 竞品没有的**具体工艺**（handcut 手工剪裁、`martellina` 锤切、gold smalti 金箔）
2. 竞品不做的**小批量定制 + 免费打样**（欧洲品牌 MOQ 高、周期长）
3. **"factory / manufacturer / supplier / China"** 类采购意图词 —— 意大利品牌是"品牌"，我们是"工厂"，这是结构性差异

---

## 6. 28 天复测计划

| 时间 | 动作 | 验收标准 |
|---|---|---|
| **T+0（现在）** | GSC 提交 `sitemap.xml`；Bing Webmaster 用 IndexNow key 验站 | 两个后台都显示 60 URL |
| **T+3 天** | 重跑 `python tools/seoexpand/serp_backtest.py` | 出现首次非零排名即算进步 |
| **T+7 天** | 同上 + 导出 GSC「效果」CSV（展示次数/点击/平均排名） | Google 真实数据的唯一来源 |
| **T+14 / T+28** | 同上，与 T0 基线逐词对比 | 判断 19 页是否有效，无效则改内容不改站 |

复测命令（可复现）：
```bash
cd /g/handcut-landing && python tools/seoexpand/serp_backtest.py
```

---

## 7. 本报告**没有**做的部分（明确边界）

| 未做 | 原因 | 补救 |
|---|---|---|
| Google 排名 | 429 + 爬取违反 ToS | 你给 GSC CSV |
| 搜索量（月搜索次数） | 需 Keywords Everywhere / Ahrefs 授权 | 开通后我补这一列 |
| 竞品排名格局 | 引擎降级不可信 | 接 SerpApi / DataForSEO（约 $50/月起） |
| New Ravenna / Mozaico 体量 | Cloudflare 403 | 需其 sitemap 或第三方工具 |

---

## 8. 建议的下一笔投入（按性价比排序）

1. **0 元**：GSC 提交 + 每天看我方 GSC 展示词（真实需求词会自己浮出来，这是最便宜的关键词研究）
2. **0 元**：把 19 页的 title/H1 再收窄一轮，短词换长尾（已有页面，改文案即可）
3. **低**：给 hexagon / kitkat / penny / 3D / ceramic 五页补产品实拍（现无图，转化打折）
4. **$50/月**：SerpApi 或 DataForSEO → 干净的 Google top100 + 竞品排名，才能在 T+28 做真正的归因
5. **禁止**：在没有排名数据前继续批量扩页（60 页 → 200 页不会自动带来流量，SICIS 的 22,654 页是 30 年积累，不是一次性铺出来的）

---
*数据来源：Bing HTML SERP（51 词 × 2 页）、各站 sitemap.xml 直抓。所有数字可复现，脚本在 `tools/seoexpand/serp_backtest.py`。*
