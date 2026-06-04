# Usage Prompts

## Chinese: full pre-interview profile

```text
请使用 customer-profile skill。
目标公司：【公司名称】
官网：【官网，如有】
行业：【行业，如已知】
目的：我需要在正式线上访谈前，快速了解这家公司的基本情况、主营业务、组织能力、数字化基础、潜在 AI / 数字化需求以及合作风险。
输出：自包含 HTML 客户档案。
要求：所有关键信息尽量标注来源；不确定内容标注“未公开”或“待访谈确认”；重点给出访谈问题和首次沟通策略。
```

## English: AI consulting account brief

```text
Use the customer-profile skill.
Company: [company name]
Website: [website if known]
Industry: [industry if known]
Purpose: prepare for a first AI / digital transformation consulting interview.
Output: a self-contained HTML customer profile.
Focus: digital maturity, AI opportunities, business process pain points, cooperation risks, interview questions, and first-call strategy.
```

## Chinese: related-entity cluster analysis

```text
请使用 customer-profile skill 调研目标公司，并重点做关联企业集群分析。
要求：
- 对母公司、子公司、分支机构、参股 / 控股公司、关联公司、品牌、商标主体、ICP / 域名 / App 主体进行排查；
- 关键关系尽量结合工商登记、官网、商标 / 备案 / App 记录、平台账号、公告年报等多个来源交叉验证；
- 对每个关系标注关系类型、来源、置信度、时间线和风险传导边界；
- 无法确认的关系不要写成事实，标注为公开线索、推测或待访谈确认；
- 最终生成自包含 HTML 客户档案。
```

## Chinese: update with provided materials

```text
请使用 customer-profile skill，并优先结合我提供的材料更新客户档案。
公开来源和我提供的材料要分开标注。
无法确认的信息不要补写，统一标注“待访谈确认”。
```
