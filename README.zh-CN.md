# Customer Profile Skill / 客户档案生成 Skill

语言版本：[English](README.md) | [简体中文](README.zh-CN.md)

`customer-profile` 是一个 Hermes / Agent Skill，用于根据公开信息调研目标公司，并生成适合销售顾问、解决方案顾问、AI 咨询顾问、数字化转型顾问在线访谈前使用的自包含 HTML 客户档案。

作者：主人 + Hermes

## 这是什么

这个 Skill 指导 Agent 完成：

- 更全面的公开信息背调，包括但不限于：公司官网、国家企业信用信息公示系统、天眼查 / 企查查 / 爱企查、微信公众号、新闻报道、招聘平台、招投标平台、行业媒体、社交媒体、投诉平台、法律诉讼 / 执行信息公开渠道、知识产权 / 备案记录、电商 / 本地生活 / 应用平台；
- 通过多源交叉验证排查母公司、子公司、分支机构、参股 / 控股公司、关联公司、旗下品牌、商标主体、App / ICP / 域名备案主体，并对关系类型、来源、置信度、时间线和风险传导边界进行标注；
- 区分已确认事实、公开线索、推测、待访谈确认；
- 分析主营业务、商业模式、组织能力、数字化基础、AI 机会和合作风险；
- 用 13 个稳定视觉模块输出单文件 HTML 客户档案。

## 这不是什么

它不是法律、财务、投资、审计、征信或合规尽调工具。不得用于编造工商、财务、客户案例、高管背景、联系人、系统使用情况、AI 能力或负面信息。

## 适合谁使用

- 销售顾问：客户拜访前快速建立背景认知。
- 解决方案顾问：准备更专业的访谈问题。
- AI / 数字化顾问：判断潜在切入场景。
- 客户成功 / 商务团队：做客户跟进与账户规划。
- Agent 构建者：复用一套客户画像调研工作流。

## 仓库文件说明

- `SKILL.md`：核心 Skill 规范。
- `README.md`：英文说明。
- `README.zh-CN.md`：中文说明。
- `references/source-map.md`：来源地图与证据规则。
- `references/distillation-notes.md`：模板如何蒸馏进 Skill。
- `references/safety-and-privacy.md`：安全与隐私边界。
- `examples/usage-prompts.md`：中英文示例提示词。
- `examples/sample-customer-profile.md`：虚构样例结构。
- `scripts/validate_skill.py`：校验 Skill frontmatter 和必要章节。
- `scripts/validate_markdown_links.py`：校验本地 Markdown 链接。
- `scripts/release_check.sh`：发布前校验脚本。

## 安装方式

把 `SKILL.md` 复制到你的 Agent 技能 / 指令 / 系统提示词流程中。Hermes Agent 可放到类似路径：

```text
~/.hermes/skills/productivity/customer-profile/SKILL.md
```

然后开启新的 Hermes 会话，让 Skill loader 重新发现该 Skill。

## 使用方式

示例提示词：

```text
请使用 customer-profile skill。
目标公司：某某科技有限公司
官网：https://example.com
行业：企业软件 / SaaS
目的：我需要在正式线上访谈前，了解该公司的业务、组织、数字化基础、AI 机会与合作风险，并生成自包含 HTML 客户档案。
重点关注：AI 客服、CRM、知识库、流程自动化、数据看板。
```

## 输出格式

默认输出一个内联 CSS 的单文件 HTML，包含 13 个模块：

1. Hero / 客户总览
2. KPI 概览卡片
3. 基本信息
4. 业务板块 / 产品服务矩阵
5. 组织架构
6. 决策链路矩阵
7. 信息化与 AI 现状
8. 痛点分析
9. 协同办公平台
10. 财务与运营关键指标
11. 自研数字化 / AI 产品
12. 跟进建议
13. 档案来源说明

## 来源与证据规则

关键信息必须标注为：

- 已确认事实；
- 公开线索；
- 基于公开信息的推测；
- 待访谈确认；
- 未公开 / 待调研。

缺失信息不留空、不编造，统一标注未知状态。

对于关联企业集群、股权控制、实际控制人、品牌 / 商标 / ICP / App 主体、平台账号等高影响信息，应尽量结合工商登记、官方资料、知识产权 / 备案记录、平台账号、公告年报等多个来源交叉验证。无法确认的关系不得写成事实，应降级为公开线索、推测或待访谈确认。

## 本地校验

```bash
python3 scripts/validate_skill.py
python3 scripts/validate_markdown_links.py
bash scripts/release_check.sh
```

## License

MIT，见 [LICENSE](LICENSE)。
