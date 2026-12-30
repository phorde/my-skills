<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="assets/hero-light.svg" />
  <img alt="my-skills — 覆盖 8 个生命周期域的 48 个精准 Agent 技能" src="assets/hero-light.svg" width="100%" />
</picture>

<br />

<p>
  <a href="README.md">🇺🇸 English</a> ·
  <a href="README.pt-BR.md">🇧🇷 Português (Brasil)</a> ·
  <strong>🇨🇳 简体中文</strong>
</p>

<h3>一套立场鲜明、经 CI 验证的技能套件,为想要更少返工、更低 token 账单、软件能真正上线的工程师而造。</h3>

<p>
  <a href="https://github.com/phorde/my-skills/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/phorde/my-skills/ci.yml?branch=main&style=flat-square&label=CI&color=10B981" alt="CI 状态" /></a>
  <a href="https://github.com/phorde/my-skills/stargazers"><img src="https://img.shields.io/github/stars/phorde/my-skills?style=flat-square&color=F59E0B" alt="GitHub Stars" /></a>
  <img src="https://img.shields.io/badge/skills-48-0284C7?style=flat-square" alt="48 个技能" />
  <img src="https://img.shields.io/badge/domains-8_lifecycle_stages-7C3AED?style=flat-square" alt="8 个生命周期域" />
  <img src="https://img.shields.io/badge/fixed_cost-~1%2C337_tok%2Fturn-D97706?style=flat-square" alt="每轮约 1,337 tokens" />
  <img src="https://img.shields.io/badge/size_cap-%E2%89%A4150L_%2F_skill-059669?style=flat-square" alt="每个技能 <=150 行" />
  <a href="https://agentskills.io"><img src="https://img.shields.io/badge/spec-Agent_Skills-0F172A?style=flat-square" alt="Agent Skills 规范" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-334155?style=flat-square" alt="MIT 许可证" /></a>
</p>

</div>

---

## 10 秒完成安装

```bash
bunx skills add phorde/my-skills
```

> 在用 npm?`npx skills add phorde/my-skills` 效果完全相同。Claude Code、Codex、Gemini CLI 和 OpenCode 的完整插件与 profile 配置见[快速上手(30秒)](#快速上手30秒)。

| 更少返工 | 经过验证的 token 瘦身 | 随处即插即用 |
| :--- | :--- | :--- |
| 每个技能都修复一个**真实的失败模式**——隐藏的爆炸半径、过度设计、不稳定的测试、AI 垃圾 UI,或未经证实的结论。 | 全部 48 条描述合计仅 **5,281 B(约 1,337 tokens/轮)**——每次提交都在 CI 中自动强制校验。 | 纯 Markdown,遵循 Agent Skills 规范。零锁定;在 Claude Code、Codex、OpenCode、Cursor 和 Gemini CLI 之间通用。 |

> **觉得有用?**如果这里哪怕只有一个技能帮你避免了一次痛苦的返工重构,或降低了每周的 token 消耗,请 **[给仓库点个 Star](https://github.com/phorde/my-skills)**,让更多工程师也能发现它。

<br />

<div align="center">
  <img src="assets/demo.gif" alt="终端实况:校验 48 个技能、精确 token 预算、泄漏防护与单元测试" width="900" />
</div>

---

## 目录

- [选择你的技能组合](#选择你的技能组合)
- [这些技能为何存在](#这些技能为何存在)
- [精编目录 vs. 大而全技能包](#精编目录-vs-大而全技能包)
- [生命周期架构](#生命周期架构)
- [完整目录与用法示例(48个技能)](#完整目录与用法示例48个技能)
- [快速上手(30秒)](#快速上手30秒)
- [本仓库刻意不包含的内容](#本仓库刻意不包含的内容)
- [将这套技能适配到你的工作流](#将这套技能适配到你的工作流)
- [贡献与署名](#贡献与署名)

---

## 选择你的技能组合

你**不必**在第一天就用上全部技能。按你的角色取用对应的一小块即可:

| 角色画像 | 推荐核心技能集 | 主要收益 |
| :--- | :--- | :--- |
| **独立全栈 / 独立开发者** | `spec-tdd`, `minimal-change`, `interface-craft`, `api-design`, `db-design`, `delivery-gate`, `launch-pricing` | 快速交付,不必把 AI 意大利面式代码重写两遍 |
| **AI 与 Agent 工程师** | `context-budget`, `terse-output`, `model-tiering`, `instruction-craft`, `model-evals`, `semantic-routing`, `workflow-retro` | 削减配额消耗,诚实地度量 prompt 与模型变更 |
| **后端 / 平台 / DevOps** | `blast-radius`, `db-migrate`, `pg-tuning`, `container-hardening`, `ci-pipelines`, `gitops-deploy`, `service-telemetry`, `release-lifecycle` | 零停机变更、不可变部署、快速回滚 |
| **安全 / 强监管 / 医疗健康** | `security-audit`, `pr-audit`, `supply-chain-audit`, `clinical-data-guard`, `source-verification`, `adversarial-review` | 默认失败的边界、零 PHI/PII 泄漏、真实证据 |
| **开源维护者 / 技术写作者** | `issue-triage`, `decision-records`, `repo-storytelling`, `natural-prose`, `technical-clarity`, `obsidian-notes`, `obsidian-bases` | 工程师真正信任并愿意读的文档、ADR 和 README |

---

## 这些技能为何存在

大多数编码 Agent 的事故都源于同样**六种可预见的失败模式**——而不是模型不够强:

| # | 失败模式 | 常见翻车现场 | 本套件的解法 |
| :-: | :--- | :--- | :--- |
| **1** | **快速造出了错的东西** | 模糊的 prompt 漏掉领域术语、爆炸半径和边界情况——直到评审之后你才发现已经坏了。 | [`spec-tdd`](skills/01-planning/spec-tdd/SKILL.md) · [`blast-radius`](skills/01-planning/blast-radius/SKILL.md) · [`decision-records`](skills/01-planning/decision-records/SKILL.md) |
| **2** | **上下文腐烂与配额燃烧** | Agent 反复重读整个仓库、预加载 80 个工具、打断 prompt 缓存,还用啰嗦的废话墙回复你。 | [`context-budget`](skills/02-token-economy/context-budget/SKILL.md) · [`terse-output`](skills/02-token-economy/terse-output/SKILL.md) · [`model-tiering`](skills/02-token-economy/model-tiering/SKILL.md) · [`script-first-ops`](skills/02-token-economy/script-first-ops/SKILL.md) |
| **3** | **返工与过度设计** | 投机式抽象、泄漏的包装层,以及在症状上不断叠补丁的重试循环。 | [`minimal-change`](skills/04-implementation/minimal-change/SKILL.md) · [`root-cause-debug`](skills/04-implementation/root-cause-debug/SKILL.md) · [`safe-refactoring`](skills/04-implementation/safe-refactoring/SKILL.md) |
| **4** | **盲目的"我看没问题"** | 同一个模型会话评审自己的假设、跳过反向测试,然后宣布未经验证的代码"已完成"。 | [`adversarial-review`](skills/03-agent-engineering/adversarial-review/SKILL.md) · [`test-harness`](skills/04-implementation/test-harness/SKILL.md) · [`delivery-gate`](skills/07-security-quality/delivery-gate/SKILL.md) |
| **5** | **千篇一律的 AI 垃圾 UI 与文案** | 一模一样的卡片栅格、布尔 prop 大杂烩、缺失的键盘/无障碍状态,以及满篇 *"无缝、颠覆性"* 的空洞文案。 | [`interface-craft`](skills/05-design-ui/interface-craft/SKILL.md) · [`a11y-audit`](skills/05-design-ui/a11y-audit/SKILL.md) · [`natural-prose`](skills/08-writing-knowledge/natural-prose/SKILL.md) · [`repo-storytelling`](skills/08-writing-knowledge/repo-storytelling/SKILL.md) |
| **6** | **安全与数据盲区** | Prompt 注入直达工具、CI action 未固定版本、MCP 密钥明文存放,或敏感数据泄漏进日志。 | [`security-audit`](skills/07-security-quality/security-audit/SKILL.md) · [`pr-audit`](skills/07-security-quality/pr-audit/SKILL.md) · [`supply-chain-audit`](skills/07-security-quality/supply-chain-audit/SKILL.md) · [`clinical-data-guard`](skills/07-security-quality/clinical-data-guard/SKILL.md) |

---

## 精编目录 vs. 大而全技能包

| 维度 | `phorde/my-skills`(48 个技能) | 典型大而全技能包(1,000–4,000+ 个技能) |
| :--- | :--- | :--- |
| **常驻加载的固定成本** | **~1,337 tok/轮**(描述合计 `5,281 B`) | 若全部加载,常见为 15,000–80,000+ tok/轮 |
| **技能正文预算** | **<= 150 行 / 10 KiB**(平均 **40.9 行**) | 无上限(混入 300–1,000+ 行的长篇大论) |
| **自动化 CI 闸门** | **有**——严格校验 YAML、链接、预算、泄漏防护、单元测试 | 很少被统一执行 |
| **来源与许可证** | **SHA 固定**的 [`UPSTREAM.json`](UPSTREAM.json) · 100% 覆盖 | 复制粘贴来源混杂,漂移情况不明 |
| **多宿主就绪** | `bunx skills`, Claude Code, Codex, Gemini CLI, OpenCode | 常与单一编辑器或 SaaS 包装层绑定 |
| **私有数据卫生** | CI 中自动化的零泄漏正则防护 | 很容易不小心把硬编码路径带出去 |
| **维护哲学** | 精挑细选、由失败驱动、激进裁剪 | 只增不删的垃圾堆 |

*估算基于英文描述约 `~4 bytes/token` 的假设,由 [`scripts/validate-skills.py`](scripts/validate-skills.py) 直接测量。*

---

## 生命周期架构

技能编号与真实软件的推进顺序完全一致:规划、用 token 立项、构建、打磨、部署、加固、再到文档化:

```mermaid
flowchart LR
    D1["01 · 规划<br/>(6 个技能)"] --> D2["02 · Token 经济<br/>(6 个技能)"]
    D2 --> D3["03 · Agent 工程<br/>(6 个技能)"]
    D3 --> D4["04 · 实现<br/>(4 个技能)"]
    D4 --> D5["05 · 设计与 UI<br/>(5 个技能)"]
    D4 --> D6["06 · 后端与基础设施<br/>(10 个技能)"]
    D5 --> D7["07 · 安全与质量<br/>(5 个技能)"]
    D6 --> D7
    D7 --> D8["08 · 写作与知识<br/>(6 个技能)"]
    D8 -. "workflow-retro / decision-records" .-> D1
```

---

## 完整目录与用法示例(48个技能)

> **触发方式说明:** **User** = 想用该模式时显式调用 · **Model** = 任务上下文匹配时自动加载 · **Both** = 两种方式皆可。
---

### <img src="assets/icons/01-planning.svg" width="22" align="absmiddle" alt="" /> `01-planning` — 先对齐，再写代码 *(6 个技能 · ~170 tok)*

| 技能 | 用途 | 触发 | 开销 |
| :--- | :--- | :-: | ---: |
| [`spec-tdd`](skills/01-planning/spec-tdd/SKILL.md) | 契约优先的规格、`GLOSSARY.md` 领域语言、一次性探针、切片测试 | 双方 | ~28 tok |
| [`goal-framing`](skills/01-planning/goal-framing/SKILL.md) | 起草可验证的 `/goal` 提示词，明确通过条件与停止规则 | 用户 | ~28 tok |
| [`blast-radius`](skills/01-planning/blast-radius/SKILL.md) | 编辑前的影响图：调用方、schema、CI、测试与文档 + 编辑后差异扫查 | 双方 | ~28 tok |
| [`issue-triage`](skills/01-planning/issue-triage/SKILL.md) | 把原始缺陷报告或功能想法转化为带复现步骤、范围清晰的工单 | 双方 | ~29 tok |
| [`decision-records`](skills/01-planning/decision-records/SKILL.md) | 简洁的 ADR：记录被否决的备选方案、权衡与可回退性判断 | 双方 | ~28 tok |
| [`launch-pricing`](skills/01-planning/launch-pricing/SKILL.md) | 精准定位、2–3 个定价档位、单位经济效益与发布就绪度 | 用户 | ~29 tok |

<details>
<summary><strong>全部 6 个规划技能的用法示例</strong></summary>

- **`spec-tdd`** — *“用 `spec-tdd` 为 webhook 重试起草简报、`GLOSSARY.md` 术语和纵向切片。”* → Agent 先检查仓库、定义不变量，就会产生分歧的权衡向你提问；如果状态转换不清晰，就先做一个一次性探针，然后按切片逐个红→绿推进。
- **`goal-framing`** — *“帮我把这个耗时数小时的迁移整理成一条干净的 `/goal`。”* → Agent 询问你是否需要追问式细化，敲定通过检查与回滚标准，然后输出一段可直接复制的 `/goal` 代码块，且不会执行它。
- **`blast-radius`** — *“把 `tenantId` 重命名为 `workspaceId` 之前，先用 `blast-radius` 画出影响范围。”* → Agent 用 grep 找出调用方、数据库 schema、缓存、测试夹具、CI 和文档，汇总成影响表；对“单向门”式的破坏提出警告，并在编辑后验证不再残留任何旧名称。
- **`issue-triage`** — *“动手写代码前，用 `issue-triage` 对 issue #142 做分诊。”* → Agent 查重、对照代码库核实复现步骤、划分严重级别（`P0–P3`），并输出一份范围紧凑的工单，明确列出非目标与验收测试。
- **`decision-records`** — *“用 `decision-records` 为这个服务的 SQLite WAL 与 Postgres 选型写一份 ADR。”* → Agent 创建 `docs/adr/0004-storage-engine.md`，记录背景、真实被否决的约束、后果，以及属于单向门还是双向门的判断。
- **`launch-pricing`** — *“用 `launch-pricing` 为我的 CLI 监控 SaaS 设计发布定价档位。”* → Agent 用 4 行文字锁定定位、选定单一价值指标、核算 LLM/基础设施毛利，并交出一份 7 项发布清单。

</details>

---

### <img src="assets/icons/02-token-economy.svg" width="22" align="absmiddle" alt="" /> `02-token-economy` — 让每一分额度产出更多 *(6 个技能 · ~174 tok)*

| 技能 | 用途 | 触发 | 开销 |
| :--- | :--- | :-: | ---: |
| [`context-budget`](skills/02-token-economy/context-budget/SKILL.md) | 有界读取、保持前缀缓存稳定、可选的廉价模型批量卸载 | 模型 | ~28 tok |
| [`terse-output`](skills/02-token-economy/terse-output/SKILL.md) | 可选开启的超精简回复模式：零废话，只给确切的代码/事实/证据 | 用户 | ~28 tok |
| [`session-handoff`](skills/02-token-economy/session-handoff/SKILL.md) | 无损交接快照，让全新会话冷启动续接而不偏离方向 | 用户 | ~29 tok |
| [`repo-atlas`](skills/02-token-economy/repo-atlas/SKILL.md) | 为陌生的大型仓库增量构建分层的 `codemap.md` 地图集 | 双方 | ~31 tok |
| [`model-tiering`](skills/02-token-economy/model-tiering/SKILL.md) | 在确定性脚本、快速、标准与旗舰四档之间分配任务 | 双方 | ~29 tok |
| [`script-first-ops`](skills/02-token-economy/script-first-ops/SKILL.md) | 用零 token 的 Python、SQLite 或 Typst 脚本取代重复的 LLM 工作 | 双方 | ~29 tok |

<details>
<summary><strong>全部 6 个 token 经济技能的用法示例</strong></summary>

- **`context-budget`** — *“这个会话开销越来越大了——启用 `context-budget`。”* → Agent 只读取目标行区间而非整个文件，保持工具/指令顺序稳定以利用前缀缓存；如果配置了廉价读取器 CLI，还会把超过 350 行的重扫描委派给它。
- **`terse-output`** — *“这轮调试切换到 `terse-output`。”* → Agent 砍掉寒暄和废话墙，回复形如 `根因：config.yaml:14。修复：timeout 5s -> 30s。验证：pytest -> exit=0（18 项通过）。`
- **`session-handoff`** — *“在我开新会话之前，先生成一份 `session-handoff`。”* → Agent 运行 `git status`，记录确切的提交、已完成事项、失败过且不要重试的尝试、各项验证状态，以及确切的下一步命令，全程不包含任何密钥。
- **`repo-atlas`** — *“为 `src/` 构建一份 `repo-atlas`，让新来的 Agent 不再逐个目录扫描。”* → Agent 运行 `bun skills/02-token-economy/repo-atlas/scripts/codemap.mjs init`，梳理核心职责与流程，并在 `AGENTS.md` 中链接 `codemap.md`。
- **`model-tiering`** — *“用 `model-tiering` 拆分这份待办清单。”* → Agent 把 lint/差异解析交给 Tier 0 脚本、批量摘要交给 Tier 1 快速模型、功能切片交给 Tier 2、安全/架构评审交给 Tier 3，同时遵守隐私门控。
- **`script-first-ops`** — *“别再手动检查 frontmatter 链接了——用 `script-first-ops`。”* → Agent 会写一个可移植的 PEP 723 Python 脚本（`uv run`），带确定的退出码和单元测试，而不是每次运行都烧 token。

</details>

---

### <img src="assets/icons/03-agent-engineering.svg" width="22" align="absmiddle" alt="" /> `03-agent-engineering` — 构建可靠的 Agent 系统 *(6 个技能 · ~164 tok)*

| 技能 | 用途 | 触发 | 开销 |
| :--- | :--- | :-: | ---: |
| [`instruction-craft`](skills/03-agent-engineering/instruction-craft/SKILL.md) | 编写/审查精炼的 `SKILL.md`、`AGENTS.md` 与条件式 `<important if>` 规则 | 双方 | ~28 tok |
| [`model-evals`](skills/03-agent-engineering/model-evals/SKILL.md) | 用真实指标对比提示词、技能与模型的回归评测框架 | 双方 | ~28 tok |
| [`workflow-retro`](skills/03-agent-engineering/workflow-retro/SKILL.md) | 复盘已结束的会话，在 lint、脚本、术语表或技能之间排出修复优先级 | 用户 | ~27 tok |
| [`semantic-routing`](skills/03-agent-engineering/semantic-routing/SKILL.md) | 封闭选项分类器，带弃权路径、留出集划分与 fail-closed 策略 | 双方 | ~28 tok |
| [`worktrees`](skills/03-agent-engineering/worktrees/SKILL.md) | 在 Git worktree 中安全隔离并行写入者（附带配额池警告） | 双方 | ~26 tok |
| [`adversarial-review`](skills/03-agent-engineering/adversarial-review/SKILL.md) | 全新上下文、跨模型的批评者，把创作与怀疑式审查分开 | 双方 | ~27 tok |

<details>
<summary><strong>全部 6 个 Agent 工程技能的用法示例</strong></summary>

- **`instruction-craft`** — *“用 `instruction-craft` 审查我们的 `AGENTS.md` 并砍掉冗余。”* → Agent 删掉泛泛的空话，把关键不变量包进 `<important if="...">` 条件块，并把散文式提醒转换成指向可运行检查的链接。
- **`model-evals`** — *“用 `model-evals` 测试更便宜的模型能否胜任工单分诊。”* → Agent 固化 20 个真实案例并留出验证集，先做确定性评分，再测量 `pass@1`、token 数与延迟，一旦出现安全回归就阻止晋升。
- **`workflow-retro`** — *“运行 `workflow-retro`，分析这个任务为什么重试了 5 轮。”* → Agent 输出最多 5 条按优先级排序的修复建议，在新增任何指引条款之前，优先考虑自动化 lint 门禁与脚本。
- **`semantic-routing`** — *“为客服紧急程度设计一个 `semantic-routing` 分类器。”* → Agent 定义边界清晰的互斥标签、`escalate` 弃权路径、影子模式上线方案，并与纯规则基线做严格的校准/留出集对比。
- **`worktrees`** — *“用 `worktrees` 把这两个互不相关的 API 修复拆开。”* → Agent 校验路径不相交、检查未提交的改动，在不复制 `.env` 的前提下创建干净的 worktree，并提醒并行工作者共享服务商的限流配额池。
- **`adversarial-review`** — *“对我的认证迁移 diff 运行 `adversarial-review`。”* → Agent 把一份中性材料（diff 加不变量，不含带说服倾向的聊天历史）交给来自不同模型家族的全新上下文评审者，去搜捕 `Blocker` / `Major` 级缺陷。

</details>

---

### <img src="assets/icons/04-implementation.svg" width="22" align="absmiddle" alt="" /> `04-implementation` — 代码整洁，拒绝过度设计 *(4 个技能 · ~113 tok)*

| 技能 | 用途 | 触发 | 开销 |
| :--- | :--- | :-: | ---: |
| [`minimal-change`](skills/04-implementation/minimal-change/SKILL.md) | 复用优先、最小完整改动、纯核心/IO 外壳、`shortcut:` 技术债标记 | 模型 | ~30 tok |
| [`root-cause-debug`](skills/04-implementation/root-cause-debug/SKILL.md) | 最小复现、单假设追踪，以及 2–3 次尝试即熔断 | 双方 | ~26 tok |
| [`safe-refactoring`](skills/04-implementation/safe-refactoring/SKILL.md) | 以特征测试为支撑、保持行为不变的结构重构 | 双方 | ~29 tok |
| [`test-harness`](skills/04-implementation/test-harness/SKILL.md) | 高信噪比的单测/集成/契约测试，零不稳定的 mock 大杂烩 | 双方 | ~28 tok |

<details>
<summary><strong>全部 4 个实现技能的用法示例</strong></summary>

- **`minimal-change`** — *“用 `minimal-change` 修复分页。”* → Agent 复用现有的游标辅助函数、不添加投机性的包装文件、强制类型化的边界校验，给任何有意留下的捷径打上标记（`# shortcut:`），并运行 `scripts/engineering-db-gate.py`。
- **`root-cause-debug`** — *“CI 在 webhook 测试上间歇性失败——用 `root-cause-debug`。”* → Agent 隔离第一个非法状态、每次只验证一个假设，2–3 次修补失败就熔断停止而不是白白重试，最终修的是源头不变量。
- **`safe-refactoring`** — *“用 `safe-refactoring` 拍平这 4 层透传的 service 包装。”* → Agent 先针对未改动的代码补上特征测试，再以微小的“绿到绿”步骤深化模块，并证明行为完全一致。
- **`test-harness`** — *“用 `test-harness` 为计费幂等性补测试。”* → Agent 通过公开入口触发真实的 SQLite/Postgres 约束，覆盖负例/重复/重试场景，并禁止靠 `sleep()` 碰时间运气。

</details>

---

### <img src="assets/icons/05-design-ui.svg" width="22" align="absmiddle" alt="" /> `05-design-ui` — 设计工艺，拒绝 AI 粗制滥造 *(5 个技能 · ~132 tok)*

| 技能 | 用途 | 触发 | 开销 |
| :--- | :--- | :-: | ---: |
| [`interface-craft`](skills/05-design-ui/interface-craft/SKILL.md) | 版本化的 design token、干净的组合方式（不用布尔参数堆砌）、反粗糙的打磨 | 双方 | ~28 tok |
| [`a11y-audit`](skills/05-design-ui/a11y-audit/SKILL.md) | 通过 `axe-core`/`pa11y` 做 WCAG 2.2 AA 审计：键盘、读屏器、对比度 | 双方 | ~24 tok |
| [`perf-audit`](skills/05-design-ui/perf-audit/SKILL.md) | 测量优先的 CWV（`LCP`/`INP`/`CLS`）、React/Next.js 请求瀑布、数据库 N+1 | 双方 | ~26 tok |
| [`interactive-explainers`](skills/05-design-ui/interactive-explainers/SKILL.md) | 无障碍的交互式图表、示意图、模拟与音频，附带降级方案 | 双方 | ~28 tok |
| [`agent-browser`](skills/05-design-ui/agent-browser/SKILL.md) | 快速的无头 CDP 浏览器 CLI，用于 E2E 检查、表单与截图 | 双方 | ~26 tok |

<details>
<summary><strong>全部 5 个设计与 UI 技能的用法示例</strong></summary>

- **`interface-craft`** — *“用 `interface-craft` 重新设计计费设置页面。”* → Agent 写出 4 行设计计划（`Operate` 模式、design token、字体排印、视觉焦点），避免 `<Card isCompact hasBorder />` 式的 prop 堆砌，补上加载/空态/错误态，并检查移动端与深色主题。
- **`a11y-audit`** — *“对 `http://localhost:3000/checkout` 运行 `a11y-audit`。”* → Agent 运行锁定版本的 `bunx @axe-core/cli` 和 `pa11y`，检查键盘焦点恢复、`4.5:1` / `3:1` 对比度、`24x24` px 触控目标，并用原生 HTML 修根因。
- **`perf-audit`** — *“我们的仪表盘卡顿——用 `perf-audit` 做性能分析。”* → Agent 先采集基线 CWV 与调用轨迹，干掉一个经验证的瓶颈（N+1 或客户端瀑布），只保留跑赢方差的真实改进，并把性能预算锁进 CI。
- **`interactive-explainers`** — *“用 `interactive-explainers` 讲解复利与手续费的对比。”* → Agent 把纯计算与渲染分离，构建键盘可操作的 SVG/图表，附带有意义的静态降级、重置按钮，并支持 `prefers-reduced-motion`。
- **`agent-browser`** — *“用 `agent-browser` 冒烟测试注册流程并截图错误现场。”* → Agent 加载 CLI 的实时 `skills get core` 指南，通过紧凑的 `@eN` 无障碍引用驱动 Chromium，干净地留存失败证据。

</details>
---

### <img src="assets/icons/06-backend-infra.svg" width="22" align="absmiddle" alt="" /> `06-backend-infra` — 高韧性 API、数据与生产运维 *(10 个技能 · ~269 tok)*

| 技能 | 用途 | 触发 | 开销 |
| :--- | :--- | :-: | ---: |
| [`api-design`](skills/06-backend-infra/api-design/SKILL.md) | 契约优先的 REST/GraphQL、统一错误、分页、原子幂等 | 两者 | ~27 tok |
| [`db-design`](skills/06-backend-infra/db-design/SKILL.md) | 3NF 建模、ACID、精确类型、Postgres/SQLite WAL+FTS5/Redis、备份 | 两者 | ~25 tok |
| [`db-migrate`](skills/06-backend-infra/db-migrate/SKILL.md) | 零停机 expand-contract DDL、并发建索引、分批回填 | 两者 | ~27 tok |
| [`pg-tuning`](skills/06-backend-infra/pg-tuning/SKILL.md) | PostgreSQL 查询计划、RLS、锁、`pgvector`、连接池(含规则引用) | 两者 | ~26 tok |
| [`mcp-builder`](skills/06-backend-infra/mcp-builder/SKILL.md) | 用 TypeScript v2 或 Python 构建、测试和评估 MCP 服务器 | 两者 | ~26 tok |
| [`container-hardening`](skills/06-backend-infra/container-hardening/SKILL.md) | 多阶段 Dockerfile、摘要固定、非 root 运行、只读文件系统、OOM 上限 | 两者 | ~27 tok |
| [`ci-pipelines`](skills/06-backend-infra/ci-pipelines/SKILL.md) | 快速 GitHub Actions:SHA 固定 action、最小权限、安全缓存 | 两者 | ~28 tok |
| [`gitops-deploy`](skills/06-backend-infra/gitops-deploy/SKILL.md) | 基于 `@sha256` 的不可变部署、代理安全、回滚、交互式安装向导 | 两者 | ~28 tok |
| [`service-telemetry`](skills/06-backend-infra/service-telemetry/SKILL.md) | 结构化脱敏日志、SLO 信号、金丝雀观察、无指责复盘 | 两者 | ~27 tok |
| [`release-lifecycle`](skills/06-backend-infra/release-lifecycle/SKILL.md) | SemVer 发版、变更日志、弃用窗口、干净环境冒烟测试 | 两者 | ~28 tok |

<details>
<summary><strong>全部 10 个后端与基础设施技能的使用示例</strong></summary>

- **`api-design`** — *“用 `api-design` 设计 `POST /api/invoices`。”* → 智能体定义带类型的输入/输出 schema、统一的 `{ error: { code, message } }` 错误结构，在列表路由上采用 keyset 分页，并对唯一约束冲突做基于 `Idempotency-Key` 的原子处理。
- **`db-design`** — *“用 `db-design` 设计账本表。”* → 智能体用 `numeric(18, 4)` 存储金额、用 UTC 的 `timestamptz`、保持短事务、规划复合 B-tree 索引列顺序，并通过 `PRAGMA quick_check` / `pg_restore` 验证备份。
- **`db-migrate`** — *“用 `db-migrate` 安全拆分 `users.full_name`。”* → 智能体按扩展(可空列 + 双写)→ 分批回填 1,000 行 → 收缩发布的顺序推进，并使用 `CREATE INDEX CONCURRENTLY` 和较短的 `lock_timeout`。
- **`pg-tuning`** — *“这份 Postgres 报表为什么跑 4 秒？用 `pg-tuning` 查一下。”* → 智能体分析 `EXPLAIN (ANALYZE, BUFFERS)` 输出，调取对应的参考规则(`query-*`、`security-*`、`conn-*`),并用实测数据修正索引与 RLS 带来的开销。
- **`mcp-builder`** — *“用 `mcp-builder` 搭建一个只读的 GitHub release MCP 服务器。”* → 智能体选用 TypeScript v2(`@modelcontextprotocol/server`),对响应分页以节省上下文，设置 `readOnlyHint: true`,并用 `bunx @modelcontextprotocol/inspector` 验证。
- **`container-hardening`** — *“用 `container-hardening` 加固这个 Dockerfile 和 Compose 编排。”* → 智能体改用多阶段、按摘要固定的镜像，添加 UID `10001`、`read_only: true`、`cap_drop: ["ALL"]`、`mem_limit`,把数据库放入内部网络，并加入真实的 `/health` 健康检查。
- **`ci-pipelines`** — *“用 `ci-pipelines` 审计并提速 `.github/workflows/ci.yml`。”* → 智能体设置 `permissions: contents: read`,把 action 固定到完整的 40 位 SHA,增加并发取消，移除 `pull_request_target` 陷阱，并让快速检查优先执行。
- **`gitops-deploy`** — *“用 `gitops-deploy` 准备不可变部署和接入脚本。”* → 智能体按精确的 `@sha256` 摘要部署并附带验证过的回滚指针，同时生成幂等的交互式 `setup-wizard.sh`,把仅限人工操作的 DNS/OAuth 步骤纳入引导。
- **`service-telemetry`** — *“用 `service-telemetry` 验证我们最近一次部署。”* → 智能体检查 `/health/ready`,实测关键 JSON/SSE 路由，扫描最近 5 分钟的结构化脱敏日志寻找新异常，并在故障后输出无指责复盘模板。
- **`release-lifecycle`** — *“用 `release-lifecycle` 干净利落地发布 `v2.0.0`。”* → 智能体起草面向用户的 `Keep a Changelog` 更新说明，核实被移除开关的弃用窗口期，在干净环境中做冒烟测试，并附上回滚说明。

</details>

---

### <img src="assets/icons/07-security-quality.svg" width="22" align="absmiddle" alt="" /> `07-security-quality` — 信任边界与硬性关卡 *(5 个技能 · ~144 tok)*

| 技能 | 用途 | 触发 | 开销 |
| :--- | :--- | :-: | ---: |
| [`security-audit`](skills/07-security-quality/security-audit/SKILL.md) | 覆盖认证、注入、CI、智能体与 MCP 的 12 领域威胁建模与审计 | 两者 | ~29 tok |
| [`pr-audit`](skills/07-security-quality/pr-audit/SKILL.md) | 抵御不可信内容的 PR 审查：论断台账、可视化摘要、单向/双向门风险、依赖升级快速通道 | 两者 | ~30 tok |
| [`supply-chain-audit`](skills/07-security-quality/supply-chain-audit/SKILL.md) | 拦截 typo 仿冒包、不可信来源、install 钩子和锁文件漂移 | 两者 | ~28 tok |
| [`clinical-data-guard`](skills/07-security-quality/clinical-data-guard/SKILL.md) | HIPAA/LGPD/GDPR 的 PHI/PII 边界、RLS、审计轨迹与临床计算安全 | 两者 | ~30 tok |
| [`delivery-gate`](skills/07-security-quality/delivery-gate/SKILL.md) | 在判定完成/合并之前，经由真实入口点取得端到端验证证据 | 两者 | ~27 tok |

<details>
<summary><strong>全部 5 个安全与质量技能的使用示例</strong></summary>

- **`security-audit`** — *“用 `security-audit` 全面检查我们的 webhook 处理器和 MCP 配置。”* → 智能体执行 `scripts/security-surface.sh`,把仓库/PR 文本视为不可信数据，检查提示词注入汇聚点和明文 MCP 密钥，并报告已核实的问题与剩余风险。
- **`pr-audit`** — *“合并前用 `pr-audit` 审计 PR #84。”* → 智能体在 checkout 前核验 `HEAD_SHA`,将 PR 中的每条论断与真实证据对照，先给出紧凑的可视化 diff 和 `单向门 / 双向门` 判定，并对干净的 Dependabot 升级走快速通道。
- **`supply-chain-audit`** — *“用 `supply-chain-audit` 审查这次 `bun.lock` 升级。”* → 智能体在批准任何安装之前，以 `--ignore-scripts` 方式检查注册表来源、传递依赖的生命周期脚本和原生二进制校验和。
- **`clinical-data-guard`** — *“用 `clinical-data-guard` 审计患者入院登记 API。”* → 智能体核验 URL/日志/LLM 提示中零 PHI,用跨租户反向测试验证 Postgres RLS,确认审计轨迹仅可追加，并检查确定性的十进制给药计算。
- **`delivery-gate`** — *“在标记该功能完成之前先跑 `delivery-gate`。”* → 智能体列出必须证明的事项，用合成数据运行真实的 `verify:all` / 构建 / E2E 入口，记录精确的退出码，任何必需检查被跳过都会阻止标记完成。

</details>

---

### <img src="assets/icons/08-writing-knowledge.svg" width="22" align="absmiddle" alt="" /> `08-writing-knowledge` — 清晰文档、调研与 PKM *(6 个技能 · ~171 tok)*

| 技能 | 用途 | 触发 | 开销 |
| :--- | :--- | :-: | ---: |
| [`technical-clarity`](skills/08-writing-knowledge/technical-clarity/SKILL.md) | 简练的 ASD-STE100(~80%)运维手册、主动语态和 6 状态验证分类 | 两者 | ~28 tok |
| [`natural-prose`](skills/08-writing-knowledge/natural-prose/SKILL.md) | 去除机械的 AI 痕迹、营销腔和废话，同时保留每一条技术事实 | 用户 | ~28 tok |
| [`source-verification`](skills/08-writing-knowledge/source-verification/SKILL.md) | 一手来源调研、对抗性事实核查、事实与推断标签区分 | 两者 | ~30 tok |
| [`repo-storytelling`](skills/08-writing-knowledge/repo-storytelling/SKILL.md) | 产品级 README、Mermaid 流程图、演示和易于落地采用的文档 | 用户 | ~28 tok |
| [`obsidian-notes`](skills/08-writing-knowledge/obsidian-notes/SKILL.md) | 合法的 Obsidian 风味 Markdown(wikilink、嵌入、callout、属性) | 两者 | ~28 tok |
| [`obsidian-bases`](skills/08-writing-knowledge/obsidian-bases/SKILL.md) | 带公式与汇总的 Obsidian `.base` 表格、卡片、列表和看板视图 | 两者 | ~29 tok |

<details>
<summary><strong>全部 6 个写作与知识管理技能的使用示例</strong></summary>

- **`technical-clarity`** — *“用 `technical-clarity` 重写这份故障处置手册。”* → 智能体把句子压缩到 15–25 个词，改用祈使动词，使用规范标识符，并用 6 状态验证分类法为每个条目标注状态。
- **`natural-prose`** — *“对我们的发布博客草稿跑一遍 `natural-prose`。”* → 智能体删除 *"In today's fast-paced world"* 和 *"seamless, game-changing"* 这类套话，调整句式节奏，并完整保留所有基准数据、注意事项和链接。
- **`source-verification`** — *“用 `source-verification` 核查这 6 条关于 HTTP/3 和 TLS 1.3 的论断。”* → 智能体拆解论断，优先检索 RFC 原文与勘误加以证伪，并输出表格，将每条标注为 `Verified`、`Inference` 或 `Unverified`。
- **`repo-storytelling`** — *“用 `repo-storytelling` 升级我们 CLI 的 README。”* → 智能体构建深色/浅色自适应的 `<picture>` 头图、单行安装命令、真实演示 GIF、故障模式表、Mermaid 图、`<details>` 折叠区块，以及坦诚的非目标说明。
- **`obsidian-notes`** — *“用 `obsidian-notes` 创建一篇带链接的架构笔记。”* → 智能体写入合法的 YAML 属性，转义表格中的 wikilink 竖线(`[[Note\|Alias]]`),添加可折叠的 `> [!tip]-` callout,并按文件名而非裸别名建立链接。
- **`obsidian-bases`** — *“用 `obsidian-bases` 为进行中的项目搭建看板 `.base` 视图。”* → 智能体写入合法的 `note.` 属性键、安全的 `.days.round(0)` Duration 公式、大写的 `ASC`/`DESC` 排序，以及规范的 YAML 引号写法。

</details>

---

## 快速开始(30 秒)

每个 Agent 只选 **一种** 安装方式(同时安装两种会产生重复技能)。

<details open>
<summary><strong>任意 Agent — <code>bunx skills</code>(推荐，文件可直接编辑)</strong></summary>

```bash
# 安装全部 48 个技能(交互式选择器可挑选技能包)
bunx skills add phorde/my-skills

# 或指定目标 Agent
bunx skills add phorde/my-skills -a claude-code

# npm 兜底方案
npx skills add phorde/my-skills
```

</details>

<details>
<summary><strong>Claude Code(插件市场 — 自动更新)</strong></summary>

```bash
claude plugin marketplace add phorde/my-skills
claude plugin install my-skills@phorde-skills
```

</details>

<details>
<summary><strong>Codex CLI(插件清单)</strong></summary>

```bash
codex plugin marketplace add phorde/my-skills
codex plugin add my-skills@phorde-skills
```

</details>

<details>
<summary><strong>本地克隆 + 符号链接(零拷贝，经 CI 验证)</strong></summary>

```bash
git clone https://github.com/phorde/my-skills.git ~/projects/skills
cd ~/projects/skills

# 校验全部 48 个技能、token 预算与零私有信息泄露(经 uv 使用 PEP 723)
uv run scripts/validate-skills.py --expect-count 48 --skip-harnesses --budget --check-private-leaks

# 或使用纯 Python 3 + PyYAML
python3 -B scripts/validate-skills.py --expect-count 48 --skip-harnesses --budget --check-private-leaks

# 按 catalog.yaml 中配置的精选 harness 目录同步符号链接
uv run scripts/validate-skills.py --sync-links
```

</details>

<details>
<summary><strong>OpenCode 最小权限配置档</strong></summary>

[`catalog.yaml`](catalog.yaml) 内置可直接改用的 `opencode_profiles` 允许清单，让只读探索者、实现者、审查者和设计者**只**拿到各自角色所需的技能(降低上下文成本，落实最小权限)。可用 `scripts/opencode/skill-origin/` 验证每个已加载技能都解析到经审批的目录入口。

</details>

---

## 本仓库刻意不收录的内容

敢于说 **不**,这套技能才能保持快速与可信。完整准入门槛见 [`SCOPE.md`](SCOPE.md)。

| 排除类别 | 排除原因 |
| :--- | :--- |
| **800+ 个 SaaS API 封装** | 属于 MCP 服务器或厂商插件，而非常驻加载的技能提示词。 |
| **重流程仪式框架** | 僵化的多阶段流程会掩盖简单缺陷，并成倍推高 token 成本。 |
| **当红框架速成教程** | 迅速过时的框架堆砌会淹没持久的工程不变量。 |
| **原样照搬的技能包** | 这里的每个技能都精炼且规范化；真正经策展的上游以 SHA 固定记录在 [`UPSTREAM.json`](UPSTREAM.json)。 |
| **私有机器运维手册** | 个人服务器、内部域名和私密凭据放在 Git 之外的本地 overlay 中。 |

---

## 将这套技能适配到你的工作流

这套技能开箱即用；在不制造合并冲突的前提下为团队做干净定制，效果还会更上一层楼：

1. **锚定项目词汇(`GLOSSARY.md` + `AGENTS.md`)。**
   花 5 分钟在 `GLOSSARY.md`(`spec-tdd`)中列出领域内的精确名词和禁用同义词，并把 `AGENTS.md` 控制在 120 行以内(`instruction-craft`)。每个技能立刻变得更精准，每轮 token 开销也更低。
2. **私有运维内容放入本地 overlay。**
   干净克隆本仓库作为公开上游，再把公司专用的部署脚本、内部主机名或个人工作流放到 `~/.config/<your-team>-skills-overlay/skills/`。在本地校验器或 harness 符号链接中合并两条路径，确保私有上下文绝不泄漏到公开 PR。
3. **按角色裁剪允许清单。**
   单人开发者可以挂载全部 48 个技能(每轮 ~1,337 tok)。多智能体配置则只从 `catalog.yaml` 暴露对应切片(`explorer`、`implementer`、`reviewer`、`designer`),让每个 worker 保持专注且低开销。
4. **收紧或调整 CI 预算。**
   Fork 可以在 [`scripts/validate-skills.py`](scripts/validate-skills.py) 内调整 `--max-lines`、`--max-bytes`、`--max-desc-bytes` 和 `PRIVATE_LEAK_RE`,以执行贵组织自己的 token 上限和禁用词。
5. **每月用 `workflow-retro` 修剪一次。**
   追踪哪些技能真正避免了缺陷或减少了重试；把冗余规则合并进 lint 检查或脚本(`script-first-ops`),删掉无人触发的技能。

---

## 贡献与署名

- **给仓库点 Star:** 如果这套技能帮你用更少的 token 交付更干净的代码，一个 ⭐ 能让更多人发现它。
- **提议新技能：** 使用 [Propose a Skill](.github/ISSUE_TEMPLATE/propose-skill.md) 模板——先讲一个真实观察到的失败模式，而不是堆砌流行词。
- **提交 PR:** 遵循 [`CONTRIBUTING.md`](CONTRIBUTING.md),并同时通过 `validate-skills.py --budget --check-private-leaks` 和 `unittest`。
- **翻译：** 保持 [`README.pt-BR.md`](README.pt-BR.md) 与 [`README.zh-CN.md`](README.zh-CN.md) 同步更新的 PR 始终欢迎。
- **开源署名：** 经策展的上游技能与概念灵感来源都透明记录在 [`UPSTREAM.json`](UPSTREAM.json)。

<div align="center">
  <br />
  <sub>基于 <a href="LICENSE">MIT 许可证</a> 发布(各上游技能在前言中保留其声明的许可证)。为度量每一次交付的工程师而打造。</sub>
</div>
