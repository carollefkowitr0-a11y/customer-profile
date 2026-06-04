# Source Map

## Purpose

This file documents source categories used by the `customer-profile` skill. It does not claim that every source is available for every company. The skill should use the best public sources available for the target company and mark unavailable information clearly.

## Minimum Public-source Matrix

When relevant to the target company, check and record these source categories:

1. Company website and official brand / product pages.
2. National Enterprise Credit Information Publicity System and other official registry / regulator records.
3. Tianyancha / Qichacha / Aiqicha and similar business-information aggregators.
4. WeChat official account, WeChat Channels, mini programs, and account certification subjects.
5. News reports, press coverage, founder interviews, financing reports, and public incident reports.
6. Recruiting platforms and company recruiting pages.
7. Tendering / bidding platforms, procurement announcements, and winning-bid records.
8. Industry media, associations, policy documents, exhibitions, conference pages, and rankings.
9. Social media and content platforms: Douyin/TikTok, Kuaishou, Xiaohongshu, Weibo, Bilibili, LinkedIn, X/Twitter, YouTube, Zhihu, podcasts, and video accounts.
10. Complaint, reputation, review, app-review, e-commerce-review, local-life-review, and employee-review platforms.
11. Litigation, enforcement, court announcement, bankruptcy / liquidation, administrative penalty, and regulator disclosure channels.
12. Intellectual property and filing records: trademarks, patents, software copyrights, ICP/domain, app filings, and relevant algorithm / data-product filings.
13. E-commerce, local-life, app-store, mini-program-store, and SaaS marketplace pages.
14. Group / related-entity structure records: shareholders, invested companies, branches, subsidiaries, controlled entities, actual controllers, brand owners, and historical changes.

The absence of a source is also useful: mark important categories as `not found`, `not applicable`, or `pending interview` rather than silently skipping them.

## Source Categories

### Official company sources

- Official website
- Product pages
- Case studies
- Press releases
- Official social accounts
- Official app / mini-program / store pages

Supports: positioning, products, customers, official claims, digital channels.

Limitations: marketing material may omit risks and may overstate capabilities.

### Public registry and business information

- National enterprise credit systems
- Tianyancha / Qichacha / Aiqicha-like platforms
- Stock exchange filings and annual reports when applicable
- Shareholder, investment, branch, subsidiary, affiliate, actual-controller, trademark, patent, software copyright, ICP, domain, and app registration records

Supports: legal entity, registration, capital, status, representatives, shareholders, branches, parent / subsidiary / affiliate structure, brand ownership, IP ownership, app / website ownership, and risks.

Limitations: third-party business platforms may lag official records.

### Social, short-video, e-commerce, and local-life platforms

- WeChat official account and WeChat Channels
- Douyin / TikTok
- Kuaishou
- Xiaohongshu
- Weibo
- Bilibili
- LinkedIn, X/Twitter, YouTube where relevant
- Tmall, JD, Pinduoduo, Douyin shop, Meituan, Dianping, app stores, mini-program stores

Supports: brand activity, content operation, live-commerce / e-commerce presence, customer engagement, product categories, store operation, local-life presence, public complaints, and digital operation maturity.

Limitations: verify account ownership and distinguish official accounts from distributors, fans, employees, or impersonators.

### Hiring and organization signals

- Job posts
- Company recruiting pages
- Public professional profiles

Supports: team growth, technical stack, digital capability, delivery / sales / customer service expansion.

Limitations: job posts are signals, not proof of deployed systems.

### News, industry media, and public reports

- Media reports
- Industry analysis
- Association / policy documents
- Public speeches and interviews

Supports: market context, industry pressure, partnerships, public events.

Limitations: secondary sources require cross-checking.

### Tendering and procurement sources

- Government procurement platforms
- Public tendering / bidding platforms
- Winning-bid announcements
- Supplier registration or project-participation records

Supports: public-sector or enterprise project experience, customer types, delivery capability, and revenue / project clues.

Limitations: bid participation does not prove actual revenue unless the winning result and contract amount are confirmed.

### Complaint and reputation sources

- Complaint platforms
- Consumer review sites
- App-store reviews
- E-commerce and local-life reviews
- Hiring-platform employee reviews

Supports: customer satisfaction signals, product / service issues, employee sentiment, and risk hypotheses.

Limitations: complaints and reviews are signals, not adjudicated facts; quote carefully and avoid defamatory conclusions.

### Litigation, enforcement, and regulator disclosure sources

- Public court records
- Enforcement records
- Court announcements
- Bankruptcy / liquidation announcements
- Administrative penalty notices
- Regulator disclosures
- Public negative media reports

Supports: cooperation risk, litigation / enforcement / compliance issues.

Limitations: negative information must be carefully worded, source-grounded, dated, and tied to the correct legal entity.

## Cross-validation Policy

High-impact claims should be cross-validated when possible. This is especially important for related-entity clusters because third-party business-information platforms may contain lagged, inferred, or incomplete relationships.

### Claims requiring stronger validation

- Legal entity identity.
- Shareholder and actual-controller relationships.
- Parent / subsidiary / branch / invested / controlled entity relationships.
- Brand, trademark, patent, software copyright, ICP, domain, app, and platform-account ownership.
- Litigation, enforcement, administrative penalty, complaint, and abnormal-operation records.
- Customer cases, partnerships, financing, and revenue-related claims.

### Recommended validation pattern

- Use official registry / filings as the strongest baseline where available.
- Compare with at least one other independent source category when possible.
- Use official company or brand sources to confirm operational links.
- Use trademark / ICP / app / domain records to confirm asset ownership.
- Use platform verification, account descriptions, and linked websites to confirm official social, short-video, e-commerce, or local-life accounts.
- Use dates to resolve conflicts.
- Downgrade unsupported or single-source weak claims.

### Related-entity cluster confidence

- High confidence: official registry / filing / annual report / prospectus / authoritative ownership record.
- Medium confidence: multiple consistent public clues from independent categories.
- Low confidence: one weak clue only, such as similar name, same address, same phone number, or platform-suggested relation.
- Pending interview: plausible relationship not publicly confirmable.

Related-entity clusters are source-backed relationship graphs, not flat confirmed lists. Each relationship should include relationship type, evidence, confidence, time window, and risk-transfer boundary.

## Claims Not Made

The skill must not claim to verify private revenue, private systems, internal decision makers, exact budgets, undocumented AI usage, or confidential customer data unless the user provides authorized evidence.

## Maintenance Notes

For each generated customer profile, include a source list with source title, platform, URL when available, access date when available, and what the source supports.
