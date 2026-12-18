# 银橙AI Agent Skills · GitHub Edition

A collection of 38 professional Agent Skills (SKILL.md) for Claude Code, Codex CLI, Cursor, GitHub Copilot and other agents that read the open Agent Skills format.

These skills were converted from 银橙AI WorkBuddy editions: payment gates, pricing fields and per-call billing clauses were removed, the repository layout follows `skills/<name>/SKILL.md`, and every skill carries an English trigger description. Detailed instructions inside each SKILL.md have been rewritten to English and aligned with the eight-section Universal Capability Spec across all 38 skills. All bundled validators and helper scripts include a `--selftest` mode; the two optional PPT generation scripts in art-direction were verified against python-pptx 1.0.2 (14/14 and 10/10 self-test cases, 10-page deck with 2 native charts).

## Install

```bash
# install all skills from this repository
npx skills add yinchengai/yincheng-agent-skills

# or copy a single skill directory into your agent's skills folder
#   Claude Code: ~/.claude/skills/<name>/
#   Copilot CLI: ~/.copilot/skills/<name>/ or ~/.agents/skills/<name>/
```

## Skills

| # | Skill | 中文名 | What it does |
|---|---|---|---|
| 1 | `audit-sampling` | 审计抽样计算 | Audit sampling calculator: computes attribute, monetary-unit (MUS/PPS) and variable sample sizes by exact distribution instead of lookup tables, records the random seed, and reports misstatement projection and the upper misstatement limit. Use when planning audit samples, selecting items reproducibly, or projecting misstatements. |
| 2 | `three-statement-tieout` | 三表编制与勾稽 | Builds the three primary financial statements and runs 15 tie-out checks line by line, returning a tie-out table and variance notes. Use when preparing or reviewing income statement, balance sheet and cash flow statement reconciliation. |
| 3 | `month-end-close-checklist` | 月结清单与差异定位 | Runs a 40-item month-end close checklist and, when the trial balance does not tie, returns a variance-locating tree with suggested note wording. Use when closing the books or diagnosing an unbalanced trial balance. |
| 4 | `equity-valuation-engine` | 股权估值引擎 | Equity valuation engine: builds a per-share valuation range from a three-year forecast, comparable multiples and a sensitivity range. Use when valuing a company or testing valuation assumptions. |
| 5 | `equity-valuation-report` | 股权估值报告成文 | Assembles valuation outputs into a structured equity valuation report with charts, assumptions and conclusions. Use when turning valuation numbers into a client-ready report. |
| 6 | `backend-engineering` | 后端工程 | Backend engineering workflow covering API contracts, schema migrations, idempotency, transactions and error handling. Use when designing or reviewing backend services and changes. |
| 7 | `frontend-engineering` | 前端工程 | Frontend engineering workflow covering component state, rendering performance, loading/empty/error/success states and accessibility. Use when building or reviewing frontend components and pages. |
| 8 | `system-architecture` | 系统架构 | System architecture workflow: compares architecture styles, runs capacity estimates and defines service contracts. Use when designing a system or writing an architecture decision record. |
| 9 | `quality-engineering` | 质量工程 | Quality engineering workflow: layered test strategy, five-axis code review and release gates. Use when planning testing or reviewing release readiness. |
| 10 | `engineering-guardrails` | 工程护栏 | Engineering guardrails for batch or irreversible changes: baseline, rollback, checkpoints and verification credibility. Use when preparing large refactors, bulk migrations or agent-driven code changes. |
| 11 | `eval-regression` | 评测集与行为回归 | Evaluation dataset and regression workflow: four-dimension scorecard with a veto dimension, positive/negative/boundary cases, recomputable checkpoints and pass-rate regression reports. Use when evaluating LLM or agent behaviour changes. |
| 12 | `seo-audit` | SEO审计与搜索获客 | SEO audit across technical, content and backlink layers with scoring, prioritized fixes and re-check methods. Use when organic traffic drops or a site needs an SEO review. |
| 13 | `site-audit` | 网页与站点体检 | Six-dimension website audit over HTML/CSS: SEO, accessibility, responsiveness, performance, visual consistency and document structure, with a scorecard and P0-P2 fix list. Use when auditing a web page or site. |
| 14 | `cro-experiment-design` | 转化率优化实验 | Conversion-rate optimization workflow: falsifiable hypotheses, experiment cards, sample-size estimates, stopping rules and result logs. Use when designing or reviewing a conversion experiment. |
| 15 | `product-analytics-funnel` | 数据度量与漏斗分析 | Define events and metrics, compute funnel conversion with a zero-dependency calculator and locate the weakest stage. Use when analysing a product funnel or building a tracking plan. |
| 16 | `pricing-strategy` | 定价与包装 | Pricing strategy: choose a pricing model, design tier structure, test price points and audit the pricing page. Use when setting or revising prices for a SaaS or digital product. |
| 17 | `page-build` | 网页前端骨架与实现规范 | Frontend skeleton and implementation contract: semantic HTML, layered CSS, responsive fluid typography, motion and performance limits, delivered as a previewable skeleton. Use when building a landing page or web page skeleton. |
| 18 | `page-layout-design` | 网页页面版式设计 | Web page layout design: block sequences, hierarchy, grid placement and CTA position for nine page archetypes, delivered as a structured page spec. Use when designing a page layout. |
| 19 | `web-visual-system` | 网页视觉设计系统 | Web visual design system: derives colour scales, semantic roles, type scale, spacing, grid and breakpoints from one brand colour, with contrast checks and CSS variables. Use when building a design system or design tokens. |
| 20 | `site-blueprint` | 建站定位与信息架构 | Site blueprint: positioning statement, audience, single conversion action, sitemap, page inventory and wireframe skeletons. Use when planning a new website build or redesigning information architecture. |
| 21 | `art-direction` | 美术方向与评审 | Art direction and review: review standards, style anchors and palette, asset inventory, outsourcing brief and PPT module. Use when setting the visual direction for a game or reviewing outsourced art. |
| 22 | `art-3d-production-spec` | 3D资产规格 | 3D asset production spec: poly budgets and topology, UV and texel density, units and axes, LOD and collision, PBR channels and baking. Use when specifying or reviewing 3D game assets. |
| 23 | `art-animation-vfx-spec` | 动画与特效规格 | Animation and VFX spec: frame counts and timing, loops and frame events, sprite sheets and skeletal rigs, blend modes, particle budgets and a validation script. Use when specifying or reviewing 2D or 3D game animation. |
| 24 | `art-engine-handoff` | 跨引擎交付与预算 | Cross-engine art handoff: import settings per engine, units and axes, texture budgets, compression and acceptance checklist. Use when delivering art assets across Unity, Godot or Unreal. |
| 25 | `visual-consistency-governance` | 一致性治理与终审 | Turns visual consistency into decidable rules: six weighted check dimensions, asset lock timing, rework thresholds, recheck rules and final sign-off. Use when governing visual consistency across a series or team. |
| 26 | `final-cut-continuity-qc` | 成片一致性质检 | Final-cut continuity QC: six-point scoring per shot, defect codes, rework tickets and independent recheck. Use when delivering a finished cut or reviewing shot continuity. |
| 27 | `game-greenlight` | 游戏立项 | Game greenlight review: four core questions, production-capacity check and platform choice. Use when deciding whether to approve a game project or writing a greenlight memo. |
| 28 | `bevy-game-economy` | Bevy游戏经济与变现设计 | Bevy game economy and monetization: premium and demo strategy, resource tables, wishlist targets and metric definitions. Use when designing the economy or monetization of a Bevy game. |
| 29 | `bevy-version-upgrade` | Bevy版本升级与迁移 | Bevy version upgrade and migration: branch differences, Rust migration steps and rollback plan. Use when upgrading a Bevy project to a newer version. |
| 30 | `ai-flavor-audit-rewrite` | 内容去AI化 | Content de-AI-ification: detects AI-writing signals on a graded scale, applies tiered rewriting and re-checks while preserving meaning. Use when text reads like AI and must sound human. |
| 31 | `deai-rewrite-executor` | 通用改写执行器 | Three-pass rewriting executor: concretize, inject burstiness and restructure, with per-pass acceptance checks and a signal-scan script. Use when executing a de-AI rewrite on a draft. |
| 32 | `rewrite-fidelity-guard` | 保真核对与效果披露 | Post-rewrite fidelity check: verifies numbers, terms and citations against the source and reports the diff set. Use when checking rewritten text that contains facts, figures or quotes. |
| 33 | `suno-prompt-forge` | 提示词铸造 | SUNO style prompt forge: fills five weighted slots in order, maps song structure and performance tags, and builds an exclude list, with a zero-dependency lint script. Use when writing or improving SUNO prompts. |
| 34 | `suno-track-repair` | 续接修歌 | Diagnose and repair SUNO takes: separate prompt problems from extension problems, re-paste style on every extend, stitch clips without seams and score versions on fixed criteria. Use when a generated track drifts or breaks. |
| 35 | `suno-release-compliance` | 授权与发布核对 | SUNO release compliance: export format and loudness targets per platform, subscription-tier licence scope and a pre-publish checklist. Use when preparing to release a SUNO-generated track. |
| 36 | `growth-funnel-diagnosis` | 增长计划与漏斗诊断 | Diagnose the binding constraint in an AARRR funnel, rank actions by impact and cost, and deliver a plan with owners and metrics. Use when growth has stalled or a funnel needs diagnosis. |
| 37 | `monetization-design` | 变现与开源商业化设计 | Monetization design: free-to-paid triggers, tier structure and value metrics. Use when designing how a product converts free users into paying customers. |
| 38 | `growth-experiment-card` | 实验闭环与复盘 | Growth experiment card: falsifiable hypothesis, single variable, control group and pre-commitment thresholds. Use when planning or recording a growth experiment. |

## Repository layout

```text
README.md
LICENSE
.claude-plugin/marketplace.json
skills/<skill-name>/
  SKILL.md
  references/
  scripts/
  examples/
```

## Licence and attribution

Licensed under CC-BY-NC-4.0. You may use, copy and adapt the skills for non-commercial purposes with attribution to 银橙AI (广州银橙科技有限责任公司, https://yinchengai.cn/). Commercial resale or paid redistribution is not permitted. See `LICENSE`.

Each skill keeps its source batch watermark in the attribution footer of its SKILL.md.

## Scope and disclaimer

Skills produce working papers, calculations and drafts for professional use. They do not replace licensed audit, legal, tax or investment opinions, and outputs must be reviewed by a qualified professional before use.
