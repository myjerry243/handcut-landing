# 泳池关键词簇上线报告 — artmosaicfactory.com

**日期**：2026-12-14
**动作**：补 7 个无承接词的落地页 → 全站内链 → 部署 → 提交收录
**站点规模**：60 → **66** 个 sitemap URL（40 → 46 个内容页）
**代码**：`tools/seoexpand/pages_pool.py`（内容）、`tools/seoexpand/build_pool.py`（渲染+接线+校验，可重复运行）
**提交**：`ee3ab39`（6 页+页脚带+sitemap）、`250ab81`（首页泳池区块）

---

## 1. 关键词 → 页面映射（本次交付后）

| 你给的词 | 承接页面 | 状态 |
|---|---|---|
| handcut mosaic mural | `/handcut-mosaic-murals/` | 原有 |
| handcut mosaic backsplash | `/handcut-mosaic-backsplash/` | **新建** |
| art mosaic mural | `/art-mosaic-mural/` | **新建** |
| glass mosaics | `/glass-mosaic/` | 改标题为复数形式 |
| mosaic tiles | `/mosaic-tile/` | 改标题为复数形式 |
| pool tiles | `/pool-tiles/` | **新建** |
| pool mosaic | `/pool-mosaic-tiles/` | 原有 |
| pool pattern | `/pool-patterns/` | **新建** |
| pool design | `/pool-design/` | 原有 |
| pool renovation | `/pool-renovation/` | **新建** |
| pool idea | `/pool-ideas/` | **新建** |
| swimming pool | `/pool-tiles/` + `/pool-mosaic-tiles/` | **新建/原有** |

**12 个词现在 12 个都有专属页承接，无空缺。**

### 为什么是 6 页而不是 12 页
`pool mosaic` 与 `pool mosaic tiles`、`glass mosaic` 与 `glass mosaics`、`mosaic tile` 与 `mosaic tiles` 是同一意图的单复数变体，搜索引擎做词干匹配，各建一页会**自我竞争（关键词蚕食）**，把两个弱页互相压住。所以单复数用改标题解决，只有**意图不同**的词才建新页。

---

## 2. 新建页面（每页是一个不同意图，不是同模板换词）

| 页面 | 目标词 | 意图 | 正文 |
|---|---|---|---|
| `/pool-tiles/` | pool tiles / swimming pool tiles | 规格选型：水线/池底/台阶/压顶四个泳区分别用什么砖 | 32,238 字符 |
| `/pool-patterns/` | pool pattern / pool mosaic pattern | 图案库 + 排版数学：三类图案的成本量级、镜像轴线、水线带高度、坡面断图 | 32,087 |
| `/pool-renovation/` | pool renovation / resurfacing | 项目改造：四种失败症状对应四种修法、能否在旧面上做面层、水位陷阱、施工顺序 | 31,471 |
| `/pool-ideas/` | pool idea / pool ideas | 灵感：12 个真实施工过的点子，每个附"决定它成不成立"的技术约束 | 29,716 |
| `/handcut-mosaic-backsplash/` | handcut mosaic backsplash | 工艺：andamento 规则、灶台热区、手工 vs 网片、2–4 倍成本从哪来 | 31,086 |
| `/art-mosaic-mural/` | art mosaic mural | 艺术：三类产品分界（瓷砖造型/装饰壁画/艺术壁画）10 倍价差、smalti 与金箔、委托六步、观看距离决定细节密度 | 31,794 |

内容策略要点：**每页都写了竞品不会写的技术边界**（例如玻璃马赛克不该做压顶、盐氯池真正失效的是填缝不是砖、黑池必须环氧同色填缝+绝对平整基层）。这类内容决定买家是否信任你并留下询盘，也是 AI 搜索（GPTBot/PerplexityBot/ClaudeBot 已在 robots.txt 显式放行）唯一会引用的那类段落。

---

## 3. 站内结构

| 项目 | 结果 |
|---|---|
| 全站页脚「Pool & water」链接带 | 45 个页面，泳池簇不再有孤岛页 |
| 首页泳池区块 | 新增 `#pool-and-water-home`，9 张卡片指向泳池簇（首页是全站权重最高的页，这是最便宜的内链加权） |
| 页内互链 | 每页 4–5 条 rel_section（tiles ↔ patterns ↔ renovation ↔ ideas ↔ mosaic-tiles ↔ glass） |
| 图库 | 每页 6 张实拍（pool 实景 / 图案库 / 翻新前后 / 背景墙），带描述性 alt + 真实 width/height（CLS=0） |
| 结构化数据 | 每页 BreadcrumbList + Service + FAQPage（4–6 问） |
| sitemap.xml | 60 → 66 URL，新页带 `image:image` 条目 |
| llms.txt | 新增 7 行（AI 答案引擎目录） |

---

## 4. 验证证据（全部实测，可复现）

| 检查 | 命令 | 结果 |
|---|---|---|
| 6 个新页线上状态 | `curl -o /dev/null -w "%{http_code}"` | **全部 200**，39–42 KB |
| 线上 title 正确 | grep `<title>` | 6/6 与本地一致 |
| 页脚带已上线 | grep `pool-and-water` | 1（每页） |
| 首页新区块已上线 | grep `id="pool-and-water-home"` | 1 |
| 图片可达 | curl 3 张抽样 | 200 / 200 / 200 |
| sitemap URL 数 | grep -c `<loc>` | **66** |
| IndexNow key 文件 | curl `/{key}.txt` | 200，内容逐字节一致 |
| IndexNow 提交 | POST api.indexnow.org + bing.com/indexnow | **200 / 200**（10 URL，两批共 16 次提交） |
| 页面自检 | `build_pool.py` validation | 6/6 H1 唯一、canonical 自指、schema 存在、无占位符残留、内链全解析，**errors: 0** |
| 首页未被改坏 | section 数 / h1 数 / 重复 id | 12 / 1 / 无 |

---

## 5. 排名数据：这次仍然测不到（诚实标注）

今天重试了三条通道，全部失败，与 12-07 报告一致：

| 通道 | 命令 | 结果 |
|---|---|---|
| Google 直连 | `curl google.com/search?q=site:...` | `000`（连不上） |
| Google 经 7890 代理 | `curl -x 127.0.0.1:7890` | **200 但 94KB 全是 JS 外壳**，含 `enablejs`，无任何结果链接 |
| Google 走无头浏览器 | `browser_navigate` | 工具解码报错（响应非 UTF-8），两次均失败 |
| Bing `site:` RSS | `format=rss` | 空 |
| DDG `site:` | html 端点 | 空 |

**结论：本机现有条件下拿不到 Google 收录/排名数据。能拿到 Google 真实数据的唯一通路是 GSC，需要你本人登录。**

这也是为什么本轮交付只做"能被验证的事"：页面存在、可抓、可索引、有内链、已通知收录。

---

## 6. 诚实的预期管理

上一轮报告的硬结论仍然成立：竞品 SICIS 有 22,654 个可索引页、Bisazza 2,781 个，我们 66。**"mosaic tile""glass mosaics""swimming pool"这类短词短期排不进第一页，这是页面体量与域名权重差距，不是文案问题。**

这轮真正能赢的是三类结构（也正是本轮布的）：

1. **工艺独特点** — handcut、hammer & hardie、gold smalti：意大利品牌走量不做
2. **工厂/采购词** — pool tiles manufacturer、China factory：我们是工厂，他们是品牌
3. **3 词以上长尾** — pool renovation、pool mosaic pattern、handcut mosaic backsplash、art mosaic mural：竞品页面上没有这些具体问题

### 时间预期（不吹）
- **24–72 小时**：Bing/Yandex 抓到新页（IndexNow 已 200 接受）
- **3–14 天**：Google 自行抓取（sitemap 已提交但 GSC 未验证，发现速度较慢）
- **4–12 周**：长尾词进前 20；其中 `pool renovation`、`handcut mosaic backsplash` 最容易先动
- **第一页**：需要外链层，单靠站内做不到

---

## 7. 下一步（按性价比，需要你做 / 我能做的分开列）

### 必须你本人做（我做不了）
1. **GSC 验证站点并提交 sitemap** —— 这是唯一能拿到真实排名数据的入口。站点根目录已有 `google95d49c6c12137cd4.html` 验证文件，说明之前验证过；进去重新提交 `sitemap.xml` 即可。
2. 顺手在 GSC「站点地图」看 66 个 URL 的收录状态 —— 那个表格是收录问题的根因仪，比任何第三方工具都准。

### 我能接着做的
1. **外链层（最高价值）**：马赛克品类的最优免费落点不是 B2B 平台，是**建筑产品目录**——Archello / Archiproducts / BIMobject / Houzz Pro / Architizer。设计师在这些地方找材料。一条 Archello 厂商档案 ≈ 100 条论坛帖。入口 URL 我已实测过（Archiproducts 真入口是 `/en/brands`，猜注册页全是 404）。
2. **行业垂直**：SAMA 美国马赛克协会供应商名录（americanmosaics.org，$75–150/年，这个品类唯一"花钱买信任"的正当路径）、BAMM 英国。
3. **Pinterest 承接**：站点已有 `p:domain_verify`，泳池图是 Pinterest 高传播素材，可批量出 2:3 图并链回新页 —— 免费流量 + 品牌搜索量。
4. **7 天后复测**：`python tools/seoexpand/serp_backtest.py`，出现首次非零排名即算进步。

---
*所有状态码、URL 数、正文体量均为本次实测输出，无估算。*
