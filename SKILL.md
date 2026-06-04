---
name: customer-profile
description: Use when researching a named company from public information and producing a self-contained HTML customer profile for sales, AI/digital consulting, account planning, or pre-interview preparation.
version: 1.0.1
author: 主人 + Hermes
license: MIT
metadata:
  hermes:
    tags: [customer-research, account-planning, sales, digital-transformation, ai-consulting, html-report]
    related_skills: []
---

# Customer Profile Skill

## Overview

Use this skill to turn public company research into a structured, source-grounded, self-contained HTML customer profile. The output is designed for sales consultants, solution consultants, digital transformation advisors, AI consultants, and account owners preparing for a customer interview or follow-up.

The skill has two layers:

1. **Research and analysis layer:** collect public information, classify facts, identify unknowns, infer likely business / AI / digital opportunities, and prepare interview questions.
2. **HTML presentation layer:** express the findings through 13 stable visual modules using the v1 customer profile style system.

The research template is an input checklist, not the final page structure. The final HTML should preserve the 13 core modules. If public information is missing, mark it as `待调研`, `未公开`, or `待访谈确认`; never invent facts to fill a module.

## When to Use

Use this skill when the user wants to:

- Research a named company or customer before an online/offline interview.
- Generate a customer profile, account brief, sales prep memo, or AI consulting background file.
- Understand a company's basic information, business model, products, customers, organization, digital maturity, AI potential, risks, and likely cooperation entry points.
- Convert public research into a polished single-file HTML page for local sharing or offline use.
- Merge a detailed public-research template into the visual customer profile format.

## When Not to Use

Do not use this skill for:

- Legal, financial, investment, credit, or compliance due diligence that requires professional audit standards.
- Private CRM records, confidential customer data, internal employee data, leaked documents, cookies, or unauthorized sources.
- Tasks where the user only needs a short company summary rather than a structured profile.
- Requests to fabricate contacts, revenue, management background, system usage, AI capability, customer cases, or negative information.
- Direct trading, investment, lending, or legal decisions.

## Inputs

Required:

- `company_name`: target company name.

Optional but useful:

- `official_website`: official website URL, if known.
- `industry`: known industry or suspected industry.
- `region`: country / province / city, useful for disambiguating same-name companies.
- `research_purpose`: default is pre-interview sales / AI consulting preparation.
- `focus`: AI opportunity, digital maturity, risk, decision chain, products, customer cases, or other emphasis.
- `provided_materials`: user-supplied notes, links, PDFs, screenshots, old reports, or internal observations.
- `output_path`: desired HTML filename.
- `audience`: internal sales team, consulting team, founder, management, or customer-facing version.

If multiple companies share the same name, first disambiguate using website, region, legal entity, industry, and business description. If still uncertain, present candidate entities and mark the chosen assumption.

## Output

Primary output:

- A single self-contained HTML file.
- Inline CSS; avoid external CDN, web fonts, remote scripts, or images unless the user explicitly allows them.
- Simplified Chinese by default.
- Suitable for local browser opening, offline sharing, and copying into internal documents.

Final response to the user should include:

- HTML file path or GitHub URL if published.
- One-paragraph summary of the customer.
- Key AI / digital opportunity hypotheses.
- Major unknowns or risks.
- Verification performed.

## Research Scope

Use public information and user-provided materials. Prefer high-confidence sources first.

### Source Priority

Use a broad public-source matrix. Do not over-focus on Tianyancha / Qichacha. For each target company, check the relevant source categories below and mark unavailable categories explicitly when they matter.

1. **公司官网 / 官方阵地:** official company website, brand website, product pages, help center, case studies, press releases, official blogs, official app / mini-program / store pages.
2. **国家企业信用信息公示系统 / 官方登记:** national enterprise credit information publicity system, local market-regulator records, business registration, annual reports, business status, registered capital, legal representative, shareholders, branches, administrative penalties, abnormal operation.
3. **企业信息平台:** Tianyancha, Qichacha, Aiqicha, Qixinbao, business registry mirrors, Crunchbase / PitchBook-like sources when applicable. Use them as aggregation and clue sources, not as the only truth.
4. **微信公众号 / 微信生态:** WeChat official account, WeChat Channels, mini programs, article history, account certification subject, service account / subscription account, public contact information.
5. **新闻报道:** company press coverage, local news, national media, business media, founder interviews, financing reports, public incident reports.
6. **招聘平台:** Boss Zhipin, Liepin, 51job, Zhaopin, Lagou, LinkedIn jobs, company recruiting pages, campus recruiting, job descriptions and technology / operation stack clues.
7. **招投标平台:** China Government Procurement, public tendering platforms, local bidding systems, procurement announcements, winning bids, supplier records, government / enterprise project participation.
8. **行业媒体 / 行业组织:** industry media, association websites, policy documents, white papers, rankings, exhibition pages, conference speeches, trade-show exhibitor directories.
9. **社交媒体 / 内容平台:** Douyin/TikTok, Kuaishou, Xiaohongshu, Weibo, Bilibili, LinkedIn, X/Twitter, YouTube, Zhihu, video accounts, podcasts, creator / brand accounts. Verify account ownership and distinguish official, distributor, employee, fan, and impersonation accounts.
10. **电商 / 本地生活 / 应用平台:** Douyin shop, Tmall, JD, Pinduoduo, Meituan, Dianping, Xiaohongshu stores, app stores, mini-program stores, SaaS marketplaces, review pages.
11. **投诉平台 / 口碑平台:** Black Cat Complaint, 12315-related public information, consumer review sites, app reviews, local-life reviews, e-commerce reviews, hiring-platform employee reviews. Treat complaints as signals requiring cautious wording and source notes.
12. **法律诉讼 / 执行信息公开渠道:** China Judgments Online where accessible, China Enforcement Information Disclosure, court announcements, bankruptcy / liquidation announcements, administrative enforcement, penalty databases, local regulator notices.
13. **知识产权 / 备案 / 资产主体:** trademark, patent, software copyright, ICP/domain, app filing, website filing, data product / algorithm filing where applicable.
14. **集团 / 关联结构来源:** shareholder records, invested companies, subsidiaries, branches, controlled entities, actual-controller links, historical changes, brand ownership, trademark holders, app / ICP / domain registrants.

### Research Checklist

Collect only what can be found or reasonably inferred from sources:

- Company basic information and business registration from official registry and business information platforms.
- Public-source coverage status: record whether official website, national registry, Tianyancha / Qichacha / Aiqicha, WeChat official account, news reports, recruiting platforms, tendering platforms, industry media, social media, complaint platforms, and litigation / enforcement channels were checked, found, not found, or pending.
- Group structure and related entities: parent company, subsidiaries, branches, invested companies, controlled companies, affiliates, brands, trademark owners, app / website / ICP holders, and actual-controller links.
- Main business, products / services, commercial model, target customers, revenue logic.
- Product / service matrix and whether any product is digital, software, data, automation, or AI-related.
- Online presence: official website, WeChat official account, WeChat Channels, Douyin/TikTok, Kuaishou, Xiaohongshu, Weibo, Bilibili, LinkedIn, X/Twitter, YouTube, app stores, mini programs, e-commerce stores, and local-life accounts.
- Customer types, cases, partners, and credibility of each case.
- Industry background, market pressure, competitors, substitutes, and likely market position.
- Founder / management / organization / hiring signals / delivery and self-development capability.
- Digital foundation: website, app, mini program, CRM, ERP, OA, BI, customer service system, knowledge base, automation, AI usage.
- AI / digital opportunity scenarios: customer service, sales assistant, knowledge base, document assistant, meeting/project management, BI, process automation, system integration, social-media operation automation, content / live-commerce operation, and multi-platform data consolidation.
- Risks: lawsuits, enforcement, abnormal operation, administrative penalties, equity freeze, tax risk, complaints, negative public opinion, hiring-platform complaints, account impersonation / unofficial account confusion.
- Interview questions and first-call strategy.

## Evidence and Uncertainty Rules

Every important claim must be classified as one of:

- **已确认事实:** directly supported by a cited public or user-provided source.
- **公开线索:** supported by partial public evidence but not fully confirmed.
- **基于公开信息的推测:** a reasonable hypothesis derived from sources.
- **待访谈确认:** cannot be verified publicly and should be asked during the customer interview.
- **未公开 / 待调研:** no reliable public source found.

Rules:

- Do not turn a hypothesis into a fact.
- Do not fabricate missing fields.
- For time-sensitive data, include the year or access date when possible.
- If sources conflict, show the conflict and prefer official / newer / primary sources.
- For negative information, avoid defamatory phrasing; state only verified public facts and source names.
- If a data point is unavailable, use `未公开`, `待访谈确认`, or `待调研` rather than leaving it blank.

## 关联企业集群规则

从企业画像 / 尽调角度输出“关联企业集群”时，目标不是把企查类平台的一屏关系图照抄到页面，而是基于多个准确来源交叉验证，构建可解释、可追溯、可更新的关联实体网络。所有关联关系必须区分“事实字段”和“推断标签”，并标注关联强度、置信度、时间线、风险传导范围与待确认项。

### 1. 多源交叉验证

- **强制多源核验：** 关联企业集群中的关键节点和关键边，至少使用 2 个独立来源交叉验证；若只能找到 1 个来源，必须降级为 `公开线索` 或 `待访谈确认`，不得写成确定集团关系。
- **优先来源顺序：**
  1. 国家企业信用信息公示系统、证券交易所公告、上市公司年报 / 招股书、法院 / 执行 / 行政处罚官方数据库、政府采购 / 招投标公告。
  2. 企业工商信息平台：天眼查、企查查、爱企查等，用于补充股权、任职、分支机构、对外投资、历史变更。
  3. 官方网站、品牌官网、新闻稿、公众号认证主体、ICP备案、App / 小程序备案、商标 / 专利 / 软著权利人。
  4. 新闻、行业媒体、招聘、电商、本地生活、社交平台认证账号等辅助来源。
- **同一来源不同页面不算独立验证：** 例如企查查的“股东”“对外投资”“任职”页面属于同一平台线索，不能替代官方公示或其他平台。
- **冲突处理：** 当来源冲突时，优先官方、原始、最新、可追溯来源；保留冲突说明，如 `来源A显示已注销，来源B仍显示存续；以国家企业信用信息公示系统访问日状态为准`。
- **访问日期：** 工商状态、股权比例、任职、风险记录、ICP备案等时效字段必须记录访问日期或数据日期。

### 2. 节点事实字段与推断标签分离

- **节点事实字段只能写可核验事实：** 企业名称、统一社会信用代码、法定代表人、成立日期、注册资本、注册地址 / 地区、经营状态、股东 / 持股比例、任职角色、对外投资、分支机构、行政处罚、经营异常、注销 / 吊销 / 迁出等。
- **推断标签必须显式标注为推断：** 例如 `疑似同一控制人`、`可能品牌运营主体`、`疑似承接新业务的新设主体`、`风险隔离主体`、`历史关联主体`、`同址关联线索`。不得把推断标签写成事实关系。
- **卡片字段建议：**
  - 企业名称：事实字段。
  - 角色标签：拆成 `事实角色` + `推断标签`，如 `事实角色：法定代表人任职企业；推断标签：疑似关联运营主体`。
  - 成立时间、注册资本、地区、经营状态：事实字段，附来源。
  - 风险标签：只展示已核验风险事实；风险影响范围另行推断并标置信心。
- **禁止用词：** 在证据不足时避免 `集团公司`、`母公司`、`实控公司`、`核心主体`、`资金池`、`壳公司` 等强结论词；改用 `疑似`、`公开线索显示`、`需访谈确认`。

### 3. 关联关系类型与关联强度

为每条边定义 `关系类型 / 证据 / 强度 / 置信度 / 起止时间`：

- **强关联：**
  - 直接控股或被控股，持股比例明确。
  - 同一实际控制人或控股股东，有官方或多源证据。
  - 分公司、子公司、分支机构、上市公司公告披露的并表主体。
  - 官方网站、ICP备案、App、小程序、商标权利人与目标企业存在明确主体对应。
- **中关联：**
  - 法定代表人、董事、监事、高管、财务负责人等关键人员重合。
  - 主要股东、历史股东、历史高管重合，但无直接控制证据。
  - 同地址、同电话、同邮箱、同官网、同品牌、同招聘主体等多项线索叠加。
  - 对外投资比例较低但业务高度相关。
- **弱关联：**
  - 仅同地址、同电话、同邮箱、同名品牌、同一联系人、同一平台账号等单一线索。
  - 仅媒体报道、招聘描述、商品店铺、社交账号昵称相似，缺少主体认证。
  - 仅存在历史短期任职或历史小比例持股。
- **不纳入或仅列入待确认：** 仅名称相似、行业相同、地区相同、无主体证据的企业；平台算法推荐但没有可核验证据的“关联企业”。

### 4. 置信度评分

- **高置信度：** 官方 / 原始来源支持，且至少一个独立来源一致；字段完整，时间点清楚。
- **中置信度：** 两个以上非官方来源一致，或一个官方来源 + 若干辅助线索；仍存在字段缺口或时间不确定。
- **低置信度：** 单一非官方来源、间接线索、历史关系、平台算法关系、账号 / 品牌疑似匹配；只能作为公开线索或访谈问题。
- **置信度不得只看来源数量：** 同一平台复制数据、转载新闻、无来源摘要不构成多源验证；来源独立性、原始性、时效性优先。
- **输出格式建议：** `关联强度：强 / 中 / 弱；置信度：高 / 中 / 低；证据等级：已确认事实 / 公开线索 / 推测 / 待确认`。

### 5. 时间线与状态变化

- **必须区分当前关系与历史关系：** 股权退出、任职卸任、企业注销 / 吊销、迁出、名称变更、法定代表人变更、品牌主体变更，都要标明发生时间。
- **不要把历史关系当成当前控制：** 历史股东 / 曾任监事 / 已注销主体只能标注为 `历史关联`，除非有其他当前证据。
- **新设主体要谨慎解释：** 新成立公司可标注 `新设主体`，但 `承接业务`、`风险隔离`、`转移经营` 等必须作为推断，并列出依据与待确认问题。
- **风险时间线：** 行政处罚、经营异常、诉讼、执行、股权冻结等应标注发生日期、当前状态（未履行 / 已履行 / 已移出 / 已结案等）和来源日期。
- **建议输出微时间线：** `成立 → 股权 / 任职变化 → 风险事件 → 注销 / 吊销 / 新设主体 → 当前状态`，帮助判断风险是否仍在传导。

### 6. 风险传导规则

- **风险不得无边界扩散：** 某关联企业有行政处罚、吊销、注销、被执行、经营异常，不等于目标公司本身存在同类风险；必须说明传导路径。
- **传导路径示例：**
  - 控股 / 实控关系：财务、合规、声誉风险可能较强传导。
  - 法定代表人 / 高管重合：治理、合规意识、履约能力风险可能中等传导。
  - 监事 / 历史任职：通常为弱传导，除非叠加股权、地址、业务、处罚等证据。
  - 品牌 / 账号 / 备案主体重合：品牌声誉、线上运营、数据 / 资质风险可能传导。
  - 同址 / 同电话 / 同邮箱：仅为线索，不单独构成风险传导。
- **风险标签分层：**
  - `目标主体风险`：风险记录直接属于目标公司。
  - `强关联主体风险`：控股、实控、并表、官方品牌 / 备案主体等强关联实体风险。
  - `中弱关联线索风险`：人员、地址、历史关系等，需要谨慎表达。
  - `不传导 / 待确认`：关联证据不足或风险已消除。
- **建议表达：** `A 公司存在行政处罚（事实）；其与目标公司关系为法定代表人重合（中关联）；因此仅提示治理/合规访谈关注，不将处罚归因于目标公司。`

### 7. 错误防止与质量闸门

- **先定目标主体再扩展关系：** 必须先确认目标公司统一社会信用代码、地区、官网 / 品牌，避免同名企业混入。
- **每个集群节点必须有纳入理由：** 没有 `为什么与目标公司相关` 的节点不得展示在关联企业集群中。
- **每条边必须有证据：** 没有来源的线、箭头、角色标签、控制关系不得绘制。
- **限制图谱规模：** 优先展示 3-10 个决策相关 / 风险相关 / 业务相关节点；大量弱关系放入 `待确认线索`，避免制造虚假复杂度。
- **避免平台图谱误读：** 第三方平台的“关联企业”“疑似关系”“关系图谱”只能作为线索入口，不能直接作为最终结论。
- **人工复核高风险标签：** `已吊销`、`已注销`、`行政处罚`、`被执行`、`失信`、`股权冻结` 等负面标签必须逐条核对主体、日期、状态、来源，防止贴错企业。
- **页面展示要可审计：** 卡片上显示摘要，来源脚注或来源模块中必须能追溯到字段级证据；不能只写“来源：企查查”。
- **保守降级原则：** 证据不足时，宁可降级为 `待访谈确认`，也不要为了页面完整性生成确定关系。

### 8. 关联企业集群输出模板

每个节点建议按以下结构整理，再映射到 HTML 卡片：

- `企业名称：`
- `统一社会信用代码：`
- `当前状态：存续 / 在业 / 注销 / 吊销 / 迁出 / 经营异常等（来源 + 日期）`
- `事实角色：股东 / 被投资企业 / 分支机构 / 法定代表人任职企业 / 董监高任职企业 / ICP备案主体 / 商标权利人 / App主体 / 官方账号认证主体等`
- `推断标签：疑似同一控制 / 业务承接线索 / 品牌运营主体 / 风险隔离线索 / 历史关联 / 待确认等`
- `关联强度：强 / 中 / 弱`
- `置信度：高 / 中 / 低`
- `关键证据：来源1；来源2；冲突或缺口`
- `时间线：成立 / 关系形成 / 变更 / 风险事件 / 当前状态`
- `风险传导：目标主体风险 / 强关联主体风险 / 中弱关联线索风险 / 不传导 / 待确认`
- `待确认问题：访谈或后续核验要问什么`

## HTML Style System

The page should follow the calibrated v1 export style.

### Global Rules

- Single-file HTML with inline CSS.
- Clean professional consulting-report look.
- Responsive layout; desktop first, readable on mobile.
- Use semantic color, not random decoration.
- Use cards, grids, badges, small tables, and clear hierarchy.
- Avoid oversized walls of text; compress into decision-useful summaries.
- Use simplified Chinese labels by default.

### Color and Visual Language

- Hero background: deep blue `#1E3A66` with a right-side translucent circular gradient decoration.
- Base page background: light gray / blue-gray.
- Section title bar: `#F8FAFC`, dark blue title, document-style icon.
- KPI colors:
  - Blue: history / foundation.
  - Orange: achievement / traction.
  - Red: risk / urgency.
  - Green: growth / opportunity.
- Information technology section: light cyan / teal background `#E0F2F1`.
- Self-developed digital / AI product section: light purple / pink background `#F8F0FA`, highlight `#D81B60`.
- Warnings or value-lift blocks: soft yellow with `⚠️`.

## Core 13 HTML Modules

Keep these 13 modules as the final page structure. The research template feeds these modules; it does not replace them.

### 1. Hero / Customer Overview

Purpose: give the reader a quick sense of who the company is and why it matters.

Include when available:

- Company name.
- One-sentence positioning.
- Semantic tags: industry, priority, status, digital maturity, risk level.
- Version and generation date.
- Key data points: registered capital, founded date, headquarters / registered address, employee scale, business status.

Missing fields: use `待调研` or `未公开`.

### 2. KPI Overview Cards

Use four horizontal rounded cards. Recommended semantic slots:

- Blue: history / establishment / years in operation.
- Orange: traction / customers / projects / products / financing.
- Red: risk / litigation / abnormal operation / uncertainty.
- Green: growth / hiring / market expansion / AI opportunity.

If exact values are unavailable, use qualitative indicators with source notes, e.g. `公开招聘显示扩张线索`.

### 3. Basic Information

Two-column field layout with dotted row separators.

Required fields:

- 企业名称
- 统一社会信用代码
- 法定代表人
- 注册资本
- 实缴资本
- 成立日期
- 企业类型
- 所属行业
- 注册地址
- 经营范围
- 经营状态
- 纳税人资质
- 人员规模
- 参保人数
- 营业期限
- 登记机关
- 联系电话
- 电子邮箱
- 官方网站
- 品牌名 / 简称
- 股东结构
- 实际控制人
- 母公司 / 上级主体
- 分支机构 / 子公司
- 参股 / 控股 / 关联公司
- 旗下品牌 / 商标主体
- ICP / 域名 / App 备案主体
- 公众号 / 小程序 / App
- 抖音 / TikTok / 快手 / 小红书 / 微博 / B站 / 视频号等公开账号
- 电商 / 本地生活 / 应用商店账号

Unavailable fields must be marked `待调研`, `未公开`, or `待访谈确认`.

Add an initial lifecycle judgment if evidence allows:

> 初步判断：该公司目前处于【初创期 / 成长期 / 成熟期 / 转型期 / 风险期】，依据是【来源或公开线索】，仍需确认【问题】。

### 4. Business Lines / Product-Service Matrix

Two-row, three-column grid with rounded cards and semantic icons.

Combine:

- Main business.
- Product / service matrix.
- Target customers.
- Business model: To B / To C / To G / mixed.
- Revenue model: project, product, subscription, service, agency, platform.
- Delivery mode.
- Core value proposition.
- Competitive advantage.
- Typical customer cases, if sourced.

Do not create a separate business-model module; this module carries it.

### 5. Organization Structure

Card-based sections:

- Founder layer.
- Management layer.
- Shareholders / actual controller.
- Parent company / group layer.
- 关联企业集群：subsidiaries, branches, invested companies, controlled companies, affiliates, historical related entities, risk-related entities, brand / trademark / ICP / app / official-account entities.
- Business units / regional branches.
- Technology / digital team signals.

Node style:

- Name in dark blue bold.
- Role in gray.
- Key data in orange highlight.
- Every related-company node must include `事实角色`, `推断标签`, `关联强度`, `置信度`, `时间线`, `风险传导`, and at least one source note; if the evidence is weak, place it under `待确认线索` rather than the main cluster.

If no public organization information exists, show a concise `公开信息未披露，待访谈确认` card.

### 6. Decision Chain Matrix

Table-like layout:

- Role.
- Influence.
- Concern.
- Contact / interview strategy.
- Evidence level.

Color dots:

- Red: decision maker.
- Orange: evaluator / influencer.
- Green: user / follower.

Rules:

- Do not invent names.
- If only role-level hypotheses are possible, write `可能角色：CEO / 业务负责人 / IT负责人 / 财务 / 采购 / 使用部门` and mark as `待访谈确认`.
- Tie interview questions to roles.

### 7. Digital and AI Current State

2x3 grid with light teal technology background.

Six submodules:

1. 基础 IT: website, domain, app, mini program, cloud usage clues.
2. 业务系统: CRM, ERP, inventory, finance, customer service, OA.
3. AI 智能化: AI assistant, chatbot, RPA, algorithm roles, LLM use.
4. 战略合作: digital vendors, cloud providers, ecosystem partners.
5. 品牌数字化: official website, WeChat official account, WeChat Channels, Douyin/TikTok, Kuaishou, Xiaohongshu, Weibo, Bilibili, LinkedIn/X/YouTube, content operation, live commerce, e-commerce, local-life channels, app stores, and online marketing.
6. 数据 BI: dashboards, metrics, data warehouse, analytics jobs.

Status labels:

- `✅ 已公开确认`
- `🟧 待确认`
- `⚪ 未公开`

Digital maturity levels:

- L1 人工 / Excel 阶段
- L2 工具使用阶段
- L3 系统化阶段
- L4 数据化阶段
- L5 智能化阶段

Output a maturity judgment only with clear basis:

> 初步判断：该公司数字化成熟度为【L1-L5】，主要依据是【公开线索】，仍需访谈确认【问题】。

### 8. Pain Point Analysis

Shadowed rounded card list. Use numbered badges 1-4 for urgency.

Pain point categories:

- Business growth / customer acquisition.
- Sales management / CRM.
- Delivery / project management.
- Customer service / knowledge base.
- Document / bidding / contract workload.
- Data management / BI.
- Process automation / approvals.
- System integration / data silos.
- Compliance / risk / finance constraints.

Each pain point should include:

- Evidence or source.
- Confidence level.
- Related AI / digital opportunity.
- Interview question to validate.

### 9. Collaboration Platform / Office Stack

Three-column card layout for DingTalk / WeCom / Feishu by default; adapt for Teams, Slack, Notion, Google Workspace, Lark, or other tools if evidence exists.

Elements:

- Chat bubble icon.
- Status tag.
- Evidence / source note.
- Bottom note explaining uncertainty.

If no platform is visible, write `未发现公开线索，待访谈确认内部协同工具`.

### 10. Finance and Operations Indicators

Card-style table with three columns:

- 指标
- 数据
- 备注 / 来源

Possible indicators:

- Revenue / profit if public.
- Financing / listed status.
- Registered / paid-in capital.
- Employee / social insurance number.
- Branches, stores, projects, customers.
- Hiring intensity.
- Tender / procurement participation.
- Litigation / enforcement / administrative penalties.
- Budget and ROI sensitivity hypotheses.

Never invent financial numbers. For private companies, use public proxy indicators and mark them as proxy.

### 11. Self-developed Digital / AI Products

Light purple / pink modular cards.

Use only when there is evidence of:

- Self-developed software.
- SaaS products.
- Data platform.
- AI / algorithm products.
- App / mini program.
- Software copyrights / patents.
- Automation tools.

If unavailable:

> 暂无公开信息显示该公司存在自研数字化 / AI 产品，建议访谈确认是否有内部系统、数据平台或 AI 试点。

Add a yellow `⚠️` value-lift block when relevant:

- Product intelligence upgrade opportunity.
- Internal efficiency opportunity.
- Data asset opportunity.
- AI-enabled customer experience opportunity.

### 12. Follow-up Recommendations

2x2 card grid with semantic icons:

- 🔥 Priority AI / digital opportunity.
- 👤 Suggested interview stakeholders.
- 🎯 First-call strategy / PoC direction.
- ⚠️ Risks and confirmation points.

Include:

- Cooperation priority: 高 / 中 / 低.
- Cooperation risk: 高 / 中 / 低.
- Whether to enter through AI tools, process consulting, system construction, or data foundation.
- 5-20 interview questions depending on report depth.
- Recommended first communication strategy.

Interview question format:

- Question.
- Why ask it.
- Which assumption it validates.

### 13. Source Notes and Disclaimer

Bottom small gray text.

Must include:

- Source list: title, organization / platform, URL if available, access date if available, what it supports.
- Evidence classification: confirmed fact / public clue / hypothesis / pending interview.
- Disclaimer:
  - Based on public information and user-provided materials.
  - Not legal, financial, investment, audit, or credit advice.
  - Missing information is marked as unknown rather than inferred as fact.

## Mapping: Research Template to HTML Modules

Use this mapping when merging a public research template into the 13 modules:

- 公司基本信息 → Hero, KPI, Basic Information, Source Notes.
- 主营业务与商业模式 → Business Lines, Finance and Operations, Pain Points, Follow-up Recommendations.
- 产品 / 服务矩阵 → Business Lines; only digital / AI products go to Self-developed Digital / AI Products.
- 客户群体与客户案例 → Business Lines, KPI, Decision Chain, Source Notes.
- 行业与市场分析 → Hero, Business Lines, Pain Points, Follow-up Recommendations, Source Notes.
- 组织与团队分析 → Organization Structure, Decision Chain.
- 数字化与 AI 基础判断 → Digital and AI Current State, Collaboration Platform, Self-developed Digital / AI Products.
- 潜在 AI / 数字化机会分析 → Pain Points, Digital and AI Current State, Follow-up Recommendations.
- 风险与负面信息排查 → Pain Points, Finance and Operations, Follow-up Recommendations, Source Notes.
- 访谈问题清单 → Follow-up Recommendations, Decision Chain, Source Notes as `待访谈确认`.
- 初步判断与销售切入建议 → Follow-up Recommendations, Pain Points, Decision Chain.

Do not add separate top-level modules for industry, risk, interview questions, or sales advice unless the user explicitly asks for a long-form Markdown report instead of the HTML customer profile.

## Workflow

### Step 1: Clarify and Disambiguate

- Identify company name and possible aliases.
- Check whether multiple legal entities match.
- Use website, region, industry, legal representative, and business description to select the correct target.
- If unresolved, present candidates and ask for confirmation.

### Step 2: Collect Public Information

- Search official sources first.
- Collect business registration and basic facts.
- Check group structure and related entities: parent company, subsidiaries, branches, invested / controlled companies, affiliates, brands, trademark owners, domain / ICP / app registration entities.
- For related-entity clusters, build a source-backed relationship list before writing the profile. Record entity name, relationship type, supporting sources, conflicting sources, confidence, relationship strength, timeline, and risk-transfer boundary.
- Cross-check critical related-entity relationships across multiple independent source categories when possible; if cross-checking fails, downgrade the relationship to `公开线索`, `基于公开信息的推测`, or `待访谈确认`.
- Check full public online presence: official website, WeChat official account, WeChat Channels, Douyin/TikTok, Kuaishou, Xiaohongshu, Weibo, Bilibili, LinkedIn, X/Twitter, YouTube, app stores, mini programs, e-commerce stores, and local-life accounts.
- Distinguish official / verified accounts from fan accounts, distributor accounts, employee accounts, and impersonation accounts.
- Record platform-level results explicitly: `已确认官方账号`, `疑似账号`, `未发现公开账号`, or `待访谈确认`; do not omit a relevant platform just because no account was found.
- Collect product / service / customer / hiring / risk / digital clues.
- Save source title, URL, platform, access date, and what the source supports.

### Step 3: Classify Information

Classify findings into:

- Basic company facts.
- Business and product facts.
- Customer and market facts.
- Organization and decision-chain facts.
- Digital and AI facts.
- Risks and negative information.
- Interview assumptions and unknowns.

### Step 4: Analyze Opportunities

Turn facts into consulting-useful hypotheses:

- What business process may be inefficient?
- Where are repeated manual tasks likely?
- Which customer-facing or internal workflows could benefit from AI?
- Is the company ready for AI tools, or should the entry point be process consulting / system construction / data foundation?
- Who likely owns the problem and budget?

### Step 5: Generate the HTML

- Build the 13 modules.
- Apply the style system.
- Keep content concise and decision-useful.
- Embed all CSS inline.
- Include sources and disclaimers.
- Mark unknowns clearly.

### Step 6: Verify

Before delivery:

- Open the HTML locally or check basic structure if browser tools are unavailable.
- Confirm the file is self-contained.
- Check no major placeholder remains empty.
- Check all facts are sourced or marked as unknown / hypothesis.
- Check every related-entity relationship has a relationship type, source, confidence level, and risk-transfer boundary.
- Check weak related-entity clues are not written as confirmed ownership, control, group structure, or legal liability.
- Check high-impact claims are cross-validated or explicitly downgraded to clue / hypothesis / pending interview.
- Check AI opportunities tie back to evidence, pain points, and interview questions.

## Quality Gates

### Information Quality

- [ ] The target company is disambiguated or uncertainty is disclosed.
- [ ] Key facts have sources.
- [ ] Public online presence has been checked across official website, WeChat, Douyin/TikTok, Kuaishou, Xiaohongshu, Weibo, Bilibili, LinkedIn/X/YouTube, app stores, mini programs, e-commerce, and local-life platforms when relevant.
- [ ] Parent company, subsidiaries, branches, invested / controlled companies, affiliates, brands, trademark owners, and ICP / app registration entities have been checked or marked unavailable.
- [ ] 关联企业集群的关键节点 / 边已用多个独立准确来源交叉验证；单一来源或平台算法关系已降级为 `公开线索` / `待访谈确认`。
- [ ] 关联企业卡片已区分事实字段与推断标签，并标注关联强度、置信度、时间线、风险传导、来源日期。
- [ ] 负面风险未被错误传导：关联主体风险、目标主体风险、中弱关联线索风险已分层表达。
- [ ] Missing fields are marked `待调研`, `未公开`, or `待访谈确认`.
- [ ] Facts, public clues, hypotheses, and interview questions are separated.
- [ ] Negative information is source-grounded and carefully worded.

### Analysis Quality

- [ ] The report is not just a data dump.
- [ ] Business model, customers, organization, digital maturity, risks, and AI opportunities are connected.
- [ ] Each AI / digital opportunity has a business rationale.
- [ ] Follow-up recommendations are specific and actionable.
- [ ] Interview questions validate important assumptions.

### HTML Quality

- [ ] Single-file HTML.
- [ ] Inline CSS, no required external dependencies.
- [ ] 13 modules are present or reasonably degraded.
- [ ] Visual hierarchy is clear.
- [ ] Mobile readability is acceptable.
- [ ] Source notes and disclaimer are present.

## Common Pitfalls

1. **Filling every field by invention.** Missing information must be marked unknown.
2. **Confusing the research checklist with the page structure.** The checklist feeds the 13 modules; it does not replace them.
3. **Mixing same-name companies.** Always disambiguate before drafting.
4. **Missing related companies or brand entities.** Check parent company, subsidiaries, branches, invested / controlled companies, affiliates, trademarks, ICP records, app owners, and brand operators.
5. **Copying a third-party relationship graph as fact.** 企业信息平台的“关联企业 / 疑似关系 / 关系图谱”只能作为线索入口；最终关联企业集群必须逐节点、逐关系核验来源、时间、状态、强度与置信度。
6. **Mixing fact roles with inferred labels.** `监事任职企业` 是事实角色，`疑似风险隔离主体` 是推断标签；两者必须分开展示，不能合并成确定结论。
7. **Over-spreading risk from affiliates.** 关联企业被吊销、注销、行政处罚或被执行，不等于目标公司有同类风险；必须说明关联强度和风险传导路径。
8. **Ignoring social / short-video accounts.** For consumer, local-life, education, retail, media, and brand-driven companies, check Douyin/TikTok, Kuaishou, Xiaohongshu, Weibo, Bilibili, WeChat Channels, e-commerce stores, and local-life platforms.
9. **Treating unofficial accounts as official.** Mark account credibility and verification status; do not assume a platform account belongs to the company without evidence.
10. **Using weak sources for strong claims.** Prefer official and primary sources for critical facts.
11. **Overstating AI opportunities.** AI opportunities must connect to business process, pain point, organization, or digital maturity evidence.
12. **Inventing decision makers.** If names are not public, use role-level hypotheses and mark them as pending interview.
13. **Forcing financial numbers.** For private companies, use public proxy indicators and label them as proxies.
14. **Ignoring risk.** Even a sales-prep profile should surface cooperation risks and verification questions.
15. **External dependencies in HTML.** The export should work offline.
16. **Beautiful but not actionable.** The profile must produce interview questions and first-call strategy.

## Verification Checklist

Before handing off to the user, confirm:

- [ ] Target company identity is clear.
- [ ] Research sources are listed.
- [ ] 13 HTML modules are present or intentionally marked unavailable.
- [ ] Unknown information is not fabricated.
- [ ] Digital maturity level is justified or marked as uncertain.
- [ ] AI / digital opportunities are prioritized.
- [ ] Risks and negative information are source-grounded.
- [ ] Related-entity cluster relationships include relationship type, source, confidence level, timeline, and risk-transfer boundary.
- [ ] Weak related-entity clues are not presented as confirmed ownership / control / legal liability.
- [ ] Interview focus questions are included.
- [ ] First communication strategy is included.
- [ ] HTML is self-contained and can be opened locally.
