---
name: customer-profile
description: Use when researching a named company from public information and producing a self-contained HTML customer profile for sales, AI/digital consulting, account planning, or pre-interview preparation.
version: 1.0.0
author: Hermes Agent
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

1. Official company website, product pages, help center, case studies, press releases.
2. Official public records: national enterprise credit system, stock exchange filings, annual reports, prospectuses, government procurement records.
3. Business information platforms: Tianyancha, Qichacha, Aiqicha, Crunchbase, PitchBook-like sources when applicable.
4. Official and semi-official social channels: WeChat official account, video accounts, Douyin/TikTok, Kuaishou, Xiaohongshu, Weibo, Bilibili, LinkedIn, X/Twitter, YouTube, official blogs, and verified store / brand accounts.
5. E-commerce and local-life platforms when relevant: Douyin shop, Tmall, JD, Pinduoduo, Meituan, Dianping, Xiaohongshu store notes, app stores, mini-program stores.
6. Recruiting platforms: job posts, team growth signals, technical stack, role demand.
7. News reports, industry media, association reports, policy documents.
8. Tendering / bidding platforms, patent / trademark / software copyright databases.
9. Group / affiliate structure sources: shareholder records, invested companies, branches, subsidiaries, controlled entities, actual controller relationships, brand ownership, trademark holders, app / ICP / domain registrants.
10. Complaint platforms, litigation / enforcement records, public court information.

### Research Checklist

Collect only what can be found or reasonably inferred from sources:

- Company basic information and business registration.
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
- Subsidiaries, branches, invested companies, controlled companies, and other affiliated entities.
- Brands, trademark-owning entities, domain / ICP / app registration entities.
- Business units / regional branches.
- Technology / digital team signals.

Node style:

- Name in dark blue bold.
- Role in gray.
- Key data in orange highlight.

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
- Check AI opportunities tie back to evidence, pain points, and interview questions.

## Quality Gates

### Information Quality

- [ ] The target company is disambiguated or uncertainty is disclosed.
- [ ] Key facts have sources.
- [ ] Public online presence has been checked across official website, WeChat, Douyin/TikTok, Kuaishou, Xiaohongshu, Weibo, Bilibili, LinkedIn/X/YouTube, app stores, mini programs, e-commerce, and local-life platforms when relevant.
- [ ] Parent company, subsidiaries, branches, invested / controlled companies, affiliates, brands, trademark owners, and ICP / app registration entities have been checked or marked unavailable.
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
5. **Ignoring social / short-video accounts.** For consumer, local-life, education, retail, media, and brand-driven companies, check Douyin/TikTok, Kuaishou, Xiaohongshu, Weibo, Bilibili, WeChat Channels, e-commerce stores, and local-life platforms.
6. **Treating unofficial accounts as official.** Mark account credibility and verification status; do not assume a platform account belongs to the company without evidence.
7. **Using weak sources for strong claims.** Prefer official and primary sources for critical facts.
8. **Overstating AI opportunities.** AI opportunities must connect to business process, pain point, organization, or digital maturity evidence.
9. **Inventing decision makers.** If names are not public, use role-level hypotheses and mark them as pending interview.
10. **Forcing financial numbers.** For private companies, use public proxy indicators and label them as proxies.
11. **Ignoring risk.** Even a sales-prep profile should surface cooperation risks and verification questions.
12. **External dependencies in HTML.** The export should work offline.
13. **Beautiful but not actionable.** The profile must produce interview questions and first-call strategy.

## Verification Checklist

Before handing off to the user, confirm:

- [ ] Target company identity is clear.
- [ ] Research sources are listed.
- [ ] 13 HTML modules are present or intentionally marked unavailable.
- [ ] Unknown information is not fabricated.
- [ ] Digital maturity level is justified or marked as uncertain.
- [ ] AI / digital opportunities are prioritized.
- [ ] Risks and negative information are source-grounded.
- [ ] Interview focus questions are included.
- [ ] First communication strategy is included.
- [ ] HTML is self-contained and can be opened locally.
