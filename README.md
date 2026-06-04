# Customer Profile Skill

Languages: [English](README.md) | [简体中文](README.zh-CN.md)

`customer-profile` is a Hermes / Agent skill for researching a named company from public information and producing a self-contained HTML customer profile for sales, AI consulting, digital transformation consulting, and account planning.

Author: 主人 + Hermes

## What this is

This repository contains a reusable skill that guides an agent to:

- collect broad public company information, including but not limited to company websites, national enterprise-credit registries, Tianyancha / Qichacha / Aiqicha, WeChat official accounts, news reports, recruiting platforms, tendering platforms, industry media, social media, complaint platforms, litigation / enforcement disclosure channels, IP / filing records, e-commerce or local-life accounts, and other risk sources;
- map parent companies, subsidiaries, branches, invested / controlled companies, affiliates, brands, trademark owners, and app / ICP / domain registration entities;
- cross-check related-entity clusters across multiple source categories when possible, and label each relationship with relationship type, source, confidence, timeline, and risk-transfer boundary;
- distinguish confirmed facts, public clues, hypotheses, and interview questions;
- analyze business model, organization, digital maturity, AI opportunity, and cooperation risks;
- generate a polished single-file HTML profile using 13 stable visual modules.

## What this is not

This is not legal, financial, investment, audit, credit, or compliance due diligence. It must not be used to fabricate private facts, revenue numbers, contacts, management details, system usage, AI capability, customer cases, or negative claims.

## Who should use it

- Sales consultants preparing for a customer meeting.
- Solution consultants preparing discovery questions.
- AI / digital transformation consultants looking for likely entry points.
- Account owners building customer context from public sources.
- Agent builders who need a reusable customer-profile workflow.

## Repository contents

- `SKILL.md` — the core skill instructions.
- `README.md` — English documentation.
- `README.zh-CN.md` — Chinese documentation.
- `references/source-map.md` — source categories and evidence policy.
- `references/distillation-notes.md` — how the provided template was distilled into the skill.
- `references/safety-and-privacy.md` — boundaries for public research and profile generation.
- `examples/usage-prompts.md` — example prompts in English and Chinese.
- `examples/sample-customer-profile.md` — fictional sample structure.
- `scripts/validate_skill.py` — validates skill frontmatter and required sections.
- `scripts/validate_markdown_links.py` — validates local Markdown links.
- `scripts/release_check.sh` — runs release checks.

## Installation

Copy `SKILL.md` into your agent's skill, instruction, or system-prompt workflow. For Hermes Agent, place it in a skill directory such as:

```text
~/.hermes/skills/productivity/customer-profile/SKILL.md
```

Then start a new Hermes session so the skill loader can discover it.

## Usage

Example prompt:

```text
Use the customer-profile skill. Research the following company from public information and generate a self-contained HTML customer profile for a pre-sales AI consulting interview.

Company: Example Technology Co., Ltd.
Website: https://example.com
Industry: SaaS / enterprise software
Focus: AI customer service, CRM, knowledge base, and workflow automation opportunities.
```

## Output format

The expected output is a single HTML file with inline CSS and 13 modules:

1. Hero / customer overview
2. KPI overview cards
3. Basic information
4. Business lines / product-service matrix
5. Organization structure
6. Decision chain matrix
7. Digital and AI current state
8. Pain point analysis
9. Collaboration platform / office stack
10. Finance and operations indicators
11. Self-developed digital / AI products
12. Follow-up recommendations
13. Source notes and disclaimer

## Source grounding

Important claims must be labeled as:

- confirmed fact;
- public clue;
- hypothesis based on public information;
- pending interview confirmation;
- not public / to be researched.

Missing information should be marked as unknown, not invented.

For related-entity clusters, ownership / control relationships, actual controllers, brand ownership, trademark holders, ICP / domain / app registrants, platform accounts, and other high-impact facts, the skill should cross-check multiple source categories when possible. Unconfirmed relationships must be downgraded to public clues, hypotheses, or pending interview confirmation.

## Privacy and safety

The skill uses public information and user-provided materials only. It should not collect private data, use leaked materials, infer sensitive attributes, or make defamatory claims. See [Safety and Privacy Notes](references/safety-and-privacy.md).

## Validation

Run:

```bash
python3 scripts/validate_skill.py
python3 scripts/validate_markdown_links.py
bash scripts/release_check.sh
```

## License

MIT. See [LICENSE](LICENSE).
