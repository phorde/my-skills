<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="assets/hero-light.svg" />
  <img alt="my-skills: 48 个精选 Agent Skills，覆盖 8 个生命周期领域" src="assets/hero-light.svg" width="100%" />
</picture>

<br />

<p>
  <a href="README.md">🇺🇸 English</a> ·
  <a href="README.pt-BR.md">🇧🇷 Português (Brasil)</a> ·
  <strong>🇨🇳 简体中文</strong>
</p>

<h3>48 个经 CI 检查的短小 Agent Skills，覆盖真实仓库的规划、构建、审查、安全和文档环节。</h3>

<p>
  <a href="https://github.com/phorde/my-skills/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/phorde/my-skills/ci.yml?branch=main&style=flat-square&label=CI&color=10B981" alt="CI 状态" /></a>
  <a href="https://github.com/phorde/my-skills/stargazers"><img src="https://img.shields.io/github/stars/phorde/my-skills?style=flat-square&color=F59E0B" alt="GitHub Star 数" /></a>
  <img src="https://img.shields.io/badge/skills-48-0284C7?style=flat-square" alt="48 个 Skills" />
  <img src="https://img.shields.io/badge/domains-8-7C3AED?style=flat-square" alt="8 个领域" />
  <img src="https://img.shields.io/badge/index_cost-1%2C366_tok_(o200k)-D97706?style=flat-square" alt="1,366 token 紧凑索引 (o200k_base)" />
  <img src="https://img.shields.io/badge/size_cap-%E2%89%A4150L_%2F_skill-059669?style=flat-square" alt="每个 skill 最多 150 行" />
  <a href="https://agentskills.io"><img src="https://img.shields.io/badge/spec-Agent_Skills-0F172A?style=flat-square" alt="Agent Skills 规范" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-334155?style=flat-square" alt="MIT 许可证" /></a>
</p>

</div>

---

## 安装

```bash
bunx skills add phorde/my-skills
```

用 npm 也一样：`npx skills add phorde/my-skills`。Claude Code、Codex、Gemini CLI 和 OpenCode 的插件命令见[快速开始](#快速开始)。

许多技能包会占用大量上下文，有的会一次载入 2,000 个仅做过粗略编辑的 Markdown 文件，有的会给单一厂商的工作流叠加繁琐的流程规则。本仓库收录 48 个简短文件，按实际开发顺序组织。CI 会严格检查每份 `SKILL.md` 的 YAML、相对链接、行数和字节数上限及敏感信息泄露，并使用 BPE 分词器实测 token 数。

如果这些技能减少了反复调试的次数，或节省了上下文开销，可以[给仓库点个 Star](https://github.com/phorde/my-skills)，方便其他开发者找到它。

<br />

<div align="center">
  <img src="assets/demo.gif" alt="终端实况运行：校验 48 个 skills、tiktoken o200k_base 计数、泄漏防护和单元测试" width="900" />
</div>

---

## 目录

- [选择起始组合](#选择起始组合)
- [这些技能针对的六种 Agent 错误](#这些技能针对的六种-agent-错误)
- [Token 成本到底怎么算（方法论）](#token-成本到底怎么算方法论)
- [与大型技能包的对比](#与大型技能包的对比)
- [生命周期顺序](#生命周期顺序)
- [技能目录与用法示例（48 个 Skills）](#技能目录与用法示例48-个-skills)
- [快速开始](#快速开始)
- [本仓库不收录的内容](#本仓库不收录的内容)
- [按你的工作流改造这套技能库](#按你的工作流改造这套技能库)
- [贡献与致谢](#贡献与致谢)

---

## 选择起始组合

可以安装整套，也可以从符合你日常工作的子集开始：

| 角色 | 入门技能 | 适用场景 |
| :--- | :--- | :--- |
| **单人全栈 / 独立开发者** | `spec-tdd`, `minimal-change`, `interface-craft`, `api-design`, `db-design`, `delivery-gate`, `launch-pricing` | 按能端到端验证的功能增量交付，省去重写凌乱初稿的工作 |
| **AI 与 Agent 工程师** | `context-budget`, `terse-output`, `model-tiering`, `instruction-craft`, `model-evals`, `semantic-routing`, `workflow-retro` | 控制会话成本，用真实数据测试 prompt 和模型改动 |
| **后端 / 平台 / DevOps** | `blast-radius`, `db-migrate`, `pg-tuning`, `container-hardening`, `ci-pipelines`, `gitops-deploy`, `service-telemetry`, `release-lifecycle` | 更安全的 schema 变更、可复现的容器部署、更快的回滚 |
| **安全 / 受监管数据** | `security-audit`, `pr-audit`, `supply-chain-audit`, `clinical-data-guard`, `source-verification`, `adversarial-review` | 更严的信任边界、日志和 prompt 中零 PHI/PII 泄漏、附有出处的证据 |
| **OSS 维护者 / 写作者** | `issue-triage`, `decision-records`, `repo-storytelling`, `natural-prose`, `technical-clarity`, `obsidian-notes`, `obsidian-bases` | 范围清晰的 issue、可读的 ADR、没有营销套话的清晰文档 |

---

## 这些技能针对的六种 Agent 错误

可预见的工作流疏漏，比模型能力不足更常导致 PR 出问题。

| # | 常见失败 | 典型症状 | 对应技能 |
| :-: | :--- | :--- | :--- |
| **1** | **还没对齐范围就开始写代码** | 模糊的 prompt 漏掉领域术语、调用方和边界情况，到代码审查时，这些遗漏才集中暴露。 | [`spec-tdd`](skills/01-planning/spec-tdd/SKILL.md), [`blast-radius`](skills/01-planning/blast-radius/SKILL.md), [`decision-records`](skills/01-planning/decision-records/SKILL.md) |
| **2** | **把上下文浪费在噪音上** | 反复读整个仓库、预加载用不到的工具、破坏 prompt 缓存、写冗长的回复。 | [`context-budget`](skills/02-token-economy/context-budget/SKILL.md), [`terse-output`](skills/02-token-economy/terse-output/SKILL.md), [`model-tiering`](skills/02-token-economy/model-tiering/SKILL.md), [`script-first-ops`](skills/02-token-economy/script-first-ops/SKILL.md) |
| **3** | **过度工程和重试循环** | 没人要求的多余封装，以及对症状一遍遍打补丁。 | [`minimal-change`](skills/04-implementation/minimal-change/SKILL.md), [`root-cause-debug`](skills/04-implementation/root-cause-debug/SKILL.md), [`safe-refactoring`](skills/04-implementation/safe-refactoring/SKILL.md) |
| **4** | **没验证就宣布代码完成** | 同一个会话审查自己生成的 diff，跳过异常场景测试，只凭 mock 测试通过就认定真实入口可用。 | [`adversarial-review`](skills/03-agent-engineering/adversarial-review/SKILL.md), [`test-harness`](skills/04-implementation/test-harness/SKILL.md), [`delivery-gate`](skills/07-security-quality/delivery-gate/SKILL.md) |
| **5** | **千篇一律的 UI 和僵硬的文案** | 一模一样的卡片网格、布尔 prop 大杂烩、键盘焦点失效、满是流行词的填充文案。 | [`interface-craft`](skills/05-design-ui/interface-craft/SKILL.md), [`a11y-audit`](skills/05-design-ui/a11y-audit/SKILL.md), [`natural-prose`](skills/08-writing-knowledge/natural-prose/SKILL.md), [`repo-storytelling`](skills/08-writing-knowledge/repo-storytelling/SKILL.md) |
| **6** | **安全和数据盲区** | 不可信文本触达特权工具、CI action 未固定版本、MCP 密钥明文存放、敏感信息进日志。 | [`security-audit`](skills/07-security-quality/security-audit/SKILL.md), [`pr-audit`](skills/07-security-quality/pr-audit/SKILL.md), [`supply-chain-audit`](skills/07-security-quality/supply-chain-audit/SKILL.md), [`clinical-data-guard`](skills/07-security-quality/clinical-data-guard/SKILL.md) |

---

## Token 成本到底怎么算（方法论）

不少技能仓库宣传一个拍脑袋的 `"~1,000 tokens"`，由 `bytes / 4` 推算而来。这掩盖了 agent harness 实际加载技能的方式。

按照 [Agent Skills Specification](https://agentskills.io/specification) 的渐进披露模型，技能的 token 消耗分为**三个独立层级**：

1. **Tier 1（始终载入系统提示词）：** 每轮只加载每个技能的 `name` 和 `description`（使用 XML 索引的运行环境还会加载路径）。
2. **Tier 2（按需加载）：** 只有智能体激活该技能后，才加载完整的 `SKILL.md` 正文。
3. **Tier 3（选择性加载）：** 只有某个步骤明确引用时，才加载 `references/` 下的对应文件（未引用时消耗 `0` token）。

### 全部 48 个 Skills 的精确测量

以下所有计数由 [`scripts/validate-skills.py`](scripts/validate-skills.py) 用 OpenAI 的 BPE 分词器 [`tiktoken`](https://github.com/openai/tiktoken)（`o200k_base`）计算。用 `cl100k_base` 复核后，XML 索引的计数相差约 2.6% 以内（`cl100k_base` 为 `2,951`，`o200k_base` 为 `3,028`）。

| 层级 | 测量格式 | 总计（全部 48 个） | 单技能均值 | 范围 | 规范建议 |
| :--- | :--- | ---: | ---: | ---: | :--- |
| **Tier 1A** | 仅原始 `description` | `1,125` tok | `23.4` tok | `19–36` tok | N/A |
| **Tier 1B** | 紧凑列表（`- name: description\n`） | **`1,366` tok** | **`28.5` tok** | `22–41` tok | 低开销 |
| **Tier 1C** | Agent Skills XML 块（`<skill>...</skill>`） | **`3,028` tok** | **`63.1` tok** | `55–76` tok | ~100 tok / skill |
| **Tier 2** | 完整 `SKILL.md` 正文（按需） | `31,498` tok（*从不同时全部加载*） | **`656` tok** | `427–1,123` tok | `< 5,000` tok / skill |

*（后续技能表中的**索引（tok）**对应 Tier 1B 和 Tier 1C，**正文**对应激活后加载的 Tier 2。）*

### 真实场景 20 轮会话成本（含 prompt 缓存）

在稳定的系统前缀下，prompt 缓存能大幅削减重复的 Tier 1 输入。采用 [Anthropic Prompt Caching](https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching) 的倍率（第 1 轮缓存写入 `1.25×`，第 2 到 20 轮缓存读取 `0.1×`）：

按未缓存的输入价格折算，`20 轮有效倍率 = 1.25 + (19 × 0.1) = 3.15×`。

| 场景（安装全部 48 个 skills，20 轮，激活 2 个 skills） | 无缓存等效值 |
| :--- | ---: |
| 紧凑列表索引（`1,366 × 3.15`）+ 2 个技能的正文，按平均值估算（`2 × 656`） | **`~5,615` tokens**，整个 20 轮会话合计 |
| Agent Skills XML 索引（`3,028 × 3.15`）+ 2 个技能的正文，按平均值估算（`2 × 656`） | **`~10,850` tokens**，整个 20 轮会话合计 |
| 无缓存时，紧凑索引（`1,366 × 20`）+ 2 个正文 | `~28,632` tokens |

*注意事项：* `o200k_base` 直接对应 GPT-4o、Codex 和 o 系列模型。Claude 原生分词器的计数与这里的英文 BPE 计数相比，通常落在 5–15% 的偏差范围内；精确计费检查请用 Anthropic 的 `messages.count_tokens` API。OpenAI 的缓存读取价格因模型档位而异。用以下命令可复现本 README 中的每个数字：

```bash
uv run scripts/validate-skills.py --expect-count 48 --skip-harnesses --budget --check-private-leaks
```

---

## 与大型技能包的对比

| 维度 | `phorde/my-skills`（48） | 典型大型包（1,000–4,000+） |
| :--- | :--- | :--- |
| **常驻加载的 Tier 1 成本** | `1,366` 紧凑 / `3,028` XML tok（`o200k_base`） | 若一起加载，很容易达到 15,000–80,000+ tok |
| **单个 `SKILL.md` 大小上限** | `<= 150` 行 / `10 KiB`（平均 **40.9** 行，**656** tok） | 无上限（常见 300–1,000+ 行） |
| **自动化 CI 门禁** | 严格 YAML、链接、预算、泄漏防护、单元测试 | 很少对所有文件统一执行 |
| **上游来源** | SHA 固定的 [`UPSTREAM.json`](UPSTREAM.json)，覆盖全部 48 个技能 | 混杂的复制文件，漂移情况不明 |
| **跨 harness 安装** | `bunx skills`、Claude Code、Codex、OpenCode、Gemini CLI | 常绑定单一编辑器或 SaaS 封装 |
| **私有路径泄露防护** | CI 使用正则检查私有路径泄漏 | 容易把硬编码的本地路径一并发布 |

---

## 生命周期顺序

各领域按研发工作在仓库中的推进顺序编号，从需求规划到文档沉淀，并通过复盘与 ADR 闭环反馈：

<div align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/lifecycle-zh-cn-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="assets/lifecycle-zh-cn-light.svg" />
  <img alt="生命周期顺序：01 规划、02 Token 成本控制、03 智能体工程、04 实现，并行进入 05 设计与 UI 与 06 后端与基础设施，再汇入 07 安全与质量、08 写作与知识，最后经复盘与 ADR 反馈至 01" src="assets/lifecycle-zh-cn-light.svg" width="100%" />
</picture>
</div>

---

## 技能目录与用法示例（48 个 Skills）

> **触发方式**：**手动**由用户显式调用。**自动**在任务匹配时加载。**手动或自动**支持这两种方式。
> **Token 计数**：**索引（tok）**列出每个会话的紧凑列表与 XML 索引开销（`o200k_base`）。**正文**列出技能激活后才加载的正文开销。

---

### <img src="assets/icons/01-planning.svg" width="22" align="absmiddle" alt="" /> `01-planning` · 编码前先对齐 *(6 个技能 | 156 / 359 tok 索引 | 正文均值 637 tok)*

| 技能 | 作用 | 触发 | 索引（tok） | 正文 |
| :--- | :--- | :-: | ---: | ---: |
| [`spec-tdd`](skills/01-planning/spec-tdd/SKILL.md) | 契约先行的规格、`GLOSSARY.md` 术语表、用完即弃的 spike、垂直切片测试 | 手动或自动 | 28 / 61 | 772 tok |
| [`goal-framing`](skills/01-planning/goal-framing/SKILL.md) | 起草可直接复制的 `/goal` 提示词，包含明确的验收条件和停止规则 | 手动 | 28 / 62 | 492 tok |
| [`blast-radius`](skills/01-planning/blast-radius/SKILL.md) | 改动前梳理调用方、schema、CI、测试和文档，改完后逐一核对 | 手动或自动 | 26 / 59 | 656 tok |
| [`issue-triage`](skills/01-planning/issue-triage/SKILL.md) | 把模糊的 bug 报告和需求转成带复现、范围明确的工单 | 手动或自动 | 25 / 60 | 644 tok |
| [`decision-records`](skills/01-planning/decision-records/SKILL.md) | 简短 ADR，记录背景、被否决的方案、权衡和可逆性 | 手动或自动 | 23 / 57 | 593 tok |
| [`launch-pricing`](skills/01-planning/launch-pricing/SKILL.md) | 定位、2 到 3 档定价、单位经济模型和发布清单 | 手动 | 26 / 60 | 663 tok |

<details>
<summary><strong>使用示例（6 个规划技能）</strong></summary>

- **`spec-tdd`**：*“用 `spec-tdd` 为 webhook 重试拟定简要规格、`GLOSSARY.md` 和垂直切片。”* 智能体会先读现有代码，确定不变量，只就未定的权衡发问，状态流转不清晰时写个临时原型验证，然后逐个交付功能切片，每次先让测试失败，再实现到测试通过。
- **`goal-framing`**：*“把这场耗时数小时的迁移整理成一条清晰的 `/goal` 指令。”* 智能体会询问是否需要交互式细化，锁定可度量的检查项和回滚边界，输出一段可直接复制的 `/goal`，但不会执行它。
- **`blast-radius`**：*“把 `tenantId` 改名为 `workspaceId` 之前先检查 `blast-radius`。”* 它把调用方、数据库 schema、缓存、fixtures、CI 和文档整理成一张表，标出不可逆的破坏性变更，改完后重新 grep，确认没有残留旧名称。
- **`issue-triage`**：*“写代码前先对 issue #142 跑一遍 `issue-triage`。”* 它会查重复项，在本地磁盘上复现 bug，设定严重级别（`P0` 到 `P3`），然后写出范围明确的工单，包含非目标和验收标准。
- **`decision-records`**：*“用 `decision-records` 写一份 ADR，对比这里的 SQLite WAL 和 Postgres。”* 它会保存 `docs/adr/0004-storage-engine.md`，记录背景、导致方案被否决的实际约束、后果和可逆性。
- **`launch-pricing`**：*“用 `launch-pricing` 给一个 CLI 监控工具规划定价档位。”* 它会写一份 4 行的定位摘要，选定一个价值指标，核算计入 LLM 和基础设施成本后的毛利，并输出一份 7 项的发布清单。

</details>

---

### <img src="assets/icons/02-token-economy.svg" width="22" align="absmiddle" alt="" /> `02-token-economy` · 每个任务少花 token *(6 个技能 | 161 / 374 tok 索引 | 正文均值 656 tok)*

| 技能 | 作用 | 触发 | 索引（tok） | 正文 |
| :--- | :--- | :-: | ---: | ---: |
| [`context-budget`](skills/02-token-economy/context-budget/SKILL.md) | 定向读取、稳定前缀缓存、可选的廉价模型分流 | 自动 | 28 / 62 | 743 tok |
| [`terse-output`](skills/02-token-economy/terse-output/SKILL.md) | 可选的精简回复，零废话，代码和检查结果原样保留 | 手动 | 26 / 63 | 675 tok |
| [`session-handoff`](skills/02-token-economy/session-handoff/SKILL.md) | 无损交接笔记，让新会话冷启动接手时不丢事实 | 手动 | 25 / 60 | 610 tok |
| [`repo-atlas`](skills/02-token-economy/repo-atlas/SKILL.md) | 为大型陌生仓库维护增量式 `codemap.md` 地图 | 手动或自动 | 25 / 61 | 590 tok |
| [`model-tiering`](skills/02-token-economy/model-tiering/SKILL.md) | 遵守隐私约束，在脚本以及快速、标准、前沿模型之间分配任务 | 手动或自动 | 29 / 64 | 637 tok |
| [`script-first-ops`](skills/02-token-economy/script-first-ops/SKILL.md) | 用零 token 的 Python、SQLite 或 Typst 脚本替代重复的 LLM 工作 | 手动或自动 | 28 / 64 | 681 tok |

<details>
<summary><strong>使用示例（6 个 Token 开销优化技能）</strong></summary>

- **`context-budget`**：*“这个对话开销越来越大了，应用 `context-budget`。”* 只读指定行段，并保持工具调用顺序稳定以利用前缀缓存。若已配置低成本的 CLI 读取工具，单次读取超过 350 行时就交给该工具。
- **`terse-output`**：*“这轮调试用 `terse-output`。”* 寒暄和总结性文字消失：`Root cause: config.yaml:14. Fix: timeout 5s -> 30s. Check: pytest -> exit=0 (18 passed).`
- **`session-handoff`**：*“在我开新对话之前创建一份 `session-handoff`。”* 它会检查 `git status`，记录提交、已完成的工作、不要重复的失败尝试、检查结果，以及确切的下一步命令，全程不含任何密钥。
- **`repo-atlas`**：*“为 `src/` 生成一份 `repo-atlas`。”* 它会运行 `bun skills/02-token-economy/repo-atlas/scripts/codemap.mjs init`，写出简洁的目录地图，并在 `AGENTS.md` 里加一条短链接。
- **`model-tiering`**：*“用 `model-tiering` 分配这批待办任务。”* Lint 检查交给 Tier 0 脚本，批量摘要交给 Tier 1 快速模型，功能切片交给 Tier 2，安全或架构评审交给 Tier 3。
- **`script-first-ops`**：*“别再手动检查 frontmatter 链接了，用 `script-first-ops`。”* 它会写一个可移植的 PEP 723 Python 脚本（`uv run`），带行为明确、可重复的退出码和单元测试。

</details>

---

### <img src="assets/icons/03-agent-engineering.svg" width="22" align="absmiddle" alt="" /> `03-agent-engineering` · 可靠的智能体工作流 *(6 个技能 | 154 / 361 tok 索引 | 正文均值 619 tok)*

| 技能 | 作用 | 触发 | 索引（tok） | 正文 |
| :--- | :--- | :-: | ---: | ---: |
| [`instruction-craft`](skills/03-agent-engineering/instruction-craft/SKILL.md) | 编写并审计精简的 `SKILL.md` 和 `AGENTS.md`，含 `<important if>` 块 | 手动或自动 | 30 / 65 | 657 tok |
| [`model-evals`](skills/03-agent-engineering/model-evals/SKILL.md) | 回归评测，按准确率、成本、速度对比提示词、技能和模型 | 手动或自动 | 27 / 61 | 638 tok |
| [`workflow-retro`](skills/03-agent-engineering/workflow-retro/SKILL.md) | 复盘过往会话，按优先级排列修复项：lint 门禁、脚本、术语表或技能 | 手动 | 26 / 61 | 570 tok |
| [`semantic-routing`](skills/03-agent-engineering/semantic-routing/SKILL.md) | 封闭选项的分类器，带弃权路径、留出集划分和 fail-closed 默认值 | 手动或自动 | 24 / 58 | 623 tok |
| [`worktrees`](skills/03-agent-engineering/worktrees/SKILL.md) | 用 Git worktree 隔离并行写入者（会提示共享的限流池） | 手动或自动 | 22 / 55 | 529 tok |
| [`adversarial-review`](skills/03-agent-engineering/adversarial-review/SKILL.md) | 全新上下文、不同模型家族的评审者，独立于构建线程 | 手动或自动 | 25 / 61 | 699 tok |

<details>
<summary><strong>使用示例（6 个智能体工程技能）</strong></summary>

- **`instruction-craft`**：*“用 `instruction-craft` 审计 `AGENTS.md`，删掉噪音。”* 泛泛的建议被删除，脆弱的规则移入 `<important if="...">` 块，文字提醒变成指向可运行检查的链接。
- **`model-evals`**：*“用 `model-evals` 看看更便宜的模型能否胜任工单分诊。”* 它锁定 20 个真实案例并做留出集划分，先做确定性评分，测量 `pass@1`、token 数和延迟，并阻断安全回归。
- **`workflow-retro`**：*“跑一下 `workflow-retro`，分析这个修复为什么重试了 5 次。”* 它最多返回 5 条按优先级排列的修复建议，优先考虑自动化 lint 检查和小脚本，而不是堆文字规则。
- **`semantic-routing`**：*“为客服紧急程度设计一个 `semantic-routing` 分类器。”* 它会定义边界清晰的标签、`escalate` 弃权路径、影子模式，以及与纯规则基线的对比。
- **`worktrees`**：*“用 `worktrees` 把这两个互不相关的 API 修复分开做。”* 它会检查路径不相交，避免复制 `.env`，并提示并行工作者共享提供商的配额窗口。
- **`adversarial-review`**：*“对这份 auth 迁移 diff 跑一遍 `adversarial-review`。”* 它把中立材料（diff 和不变量，不带原对话的偏向性信息）发给使用另一模型系列、从全新上下文开始的评审者，查找 `Blocker` 和 `Major` 级别的 bug。

</details>

---

### <img src="assets/icons/04-implementation.svg" width="22" align="absmiddle" alt="" /> `04-implementation` · 用更少代码减少缺陷 *(4 个技能 | 106 / 241 tok 索引 | 正文均值 610 tok)*

| 技能 | 作用 | 触发 | 索引（tok） | 正文 |
| :--- | :--- | :-: | ---: | ---: |
| [`minimal-change`](skills/04-implementation/minimal-change/SKILL.md) | 复用优先、最小的完整 diff、纯核心加 I-O 壳层、`shortcut:` 技术债标签 | 自动 | 28 / 61 | 774 tok |
| [`root-cause-debug`](skills/04-implementation/root-cause-debug/SKILL.md) | 最小复现，一次只验证一个假设，失败 2 到 3 次后停止 | 手动或自动 | 26 / 61 | 488 tok |
| [`safe-refactoring`](skills/04-implementation/safe-refactoring/SKILL.md) | 结构性重构，动代码前先用特征化测试锁住行为 | 手动或自动 | 28 / 62 | 566 tok |
| [`test-harness`](skills/04-implementation/test-harness/SKILL.md) | 快速的单元、集成和契约测试，不用脆弱的 mock 链 | 手动或自动 | 24 / 57 | 614 tok |

<details>
<summary><strong>使用示例（4 个实现技能）</strong></summary>

- **`minimal-change`**：*“用 `minimal-change` 修复分页。”* 复用现有的游标辅助函数，不做为假想需求预先添加的封装，明确校验分页边界，故意走的捷径打上 `# shortcut:` 标签，并运行 `scripts/engineering-db-gate.py`。
- **`root-cause-debug`**：*“Webhook 测试在 CI 中偶发失败，用 `root-cause-debug`。”* 找出第一个非法状态，一次只测一个假设，补丁失败 2 到 3 次就停下而不是烧配额，在源头恢复被破坏的不变量。
- **`safe-refactoring`**：*“用 `safe-refactoring` 合并这四个纯透传的包装函数。”* 先针对未改动的代码添加黑盒行为固定测试，再小步简化并确保测试持续通过，保持公开行为不变。
- **`test-harness`**：*“用 `test-harness` 覆盖计费幂等性。”* 通过公开入口测试真实的 SQLite/Postgres 约束，覆盖重复/重试/错误场景，禁止用 `sleep()` 猜测时序。

</details>

---

### <img src="assets/icons/05-design-ui.svg" width="22" align="absmiddle" alt="" /> `05-design-ui` · 真正好用的界面 *(5 个技能 | 148 / 317 tok 索引 | 正文均值 722 tok)*

| 技能 | 作用 | 触发 | 索引（tok） | 正文 |
| :--- | :--- | :-: | ---: | ---: |
| [`interface-craft`](skills/05-design-ui/interface-craft/SKILL.md) | 版本化的设计 token、干净的组件组合、明确的 UI 状态 | 手动或自动 | 27 / 60 | 874 tok |
| [`a11y-audit`](skills/05-design-ui/a11y-audit/SKILL.md) | 用 `axe-core` 和 `pa11y` 做 WCAG 2.2 AA 审计，覆盖键盘、屏幕阅读器、对比度 | 手动或自动 | 37 / 71 | 757 tok |
| [`perf-audit`](skills/05-design-ui/perf-audit/SKILL.md) | 度量优先的 CWV（`LCP`、`INP`、`CLS`）、React/Next.js 请求瀑布、数据库 N+1 | 手动或自动 | 32 / 66 | 771 tok |
| [`interactive-explainers`](skills/05-design-ui/interactive-explainers/SKILL.md) | 文字加无障碍的交互式图表、示意图、模拟和音频 | 手动或自动 | 26 / 61 | 692 tok |
| [`agent-browser`](skills/05-design-ui/agent-browser/SKILL.md) | 快速的无头 CDP 浏览器 CLI，用于 E2E 检查、表单和截图 | 手动或自动 | 26 / 59 | 517 tok |

<details>
<summary><strong>使用示例（5 个设计与 UI 技能）</strong></summary>

- **`interface-craft`**：*“用 `interface-craft` 重做账单设置页。”* 先写一份 4 行的设计方案（`Operate` 模式、token、字号层级、视觉重心），避免 `<Card isCompact hasBorder />` 这种布尔 prop 堆砌，接好加载/空态/错误状态，并检查移动端和深色模式。
- **`a11y-audit`**：*“对 `http://localhost:3000/checkout` 跑一遍 `a11y-audit`。”* 执行锁定版本的 `bunx @axe-core/cli` 和 `pa11y`，检查焦点返回、`4.5:1` / `3:1` 对比度、`24x24` px 触控目标，并用原生 HTML 修复根因。
- **`perf-audit`**：*“仪表盘感觉慢，用 `perf-audit` 做性能分析。”* 记录基线指标，修一个真实瓶颈（N+1 查询或客户端瀑布），若测得的收益没有超过测量噪声，就撤回该改动，并加入 CI 预算。
- **`interactive-explainers`**：*“用 `interactive-explainers` 交互式展示按复利方式累积的费用。”* 纯数学计算与渲染分离，提供可访问的静态替代版本、键盘控制、重置按钮和 `prefers-reduced-motion` 支持。
- **`agent-browser`**：*“用 `agent-browser` 冒烟测试注册流程并抓取报错。”* 运行 CLI 的 `skills get core` 读取当前文档，再用无障碍树中的简短 `@eN` 元素引用执行点击，并保存截图证据。

</details>

---

### <img src="assets/icons/06-backend-infra.svg" width="22" align="absmiddle" alt="" /> `06-backend-infra` · API、存储与生产运维 *(10 个技能 | 索引 299 / 653 tok | 正文均值 661 tok)*

| 技能 | 作用 | 触发 | 索引（tok） | 正文 |
| :--- | :--- | :-: | ---: | ---: |
| [`api-design`](skills/06-backend-infra/api-design/SKILL.md) | 契约优先的 REST/GraphQL、统一错误格式、分页、原子幂等 | 手动或自动 | 27 / 61 | 697 tok |
| [`db-design`](skills/06-backend-infra/db-design/SKILL.md) | 第三范式（3NF）建模、ACID、精确类型、Postgres/SQLite WAL+FTS5/Redis、备份 | 手动或自动 | 31 / 65 | 723 tok |
| [`db-migrate`](skills/06-backend-infra/db-migrate/SKILL.md) | 零停机 DDL 迁移（先扩展、后收缩）、并发创建索引、分批回填 | 手动或自动 | 27 / 62 | 661 tok |
| [`pg-tuning`](skills/06-backend-infra/pg-tuning/SKILL.md) | PostgreSQL 查询计划、RLS、锁、`pgvector` 与连接池规则 | 手动或自动 | 32 / 69 | 565 tok |
| [`mcp-builder`](skills/06-backend-infra/mcp-builder/SKILL.md) | 使用 TypeScript 版 MCP SDK v2 或 Python SDK 构建、测试并评估 MCP 服务器 | 手动或自动 | 30 / 65 | 597 tok |
| [`container-hardening`](skills/06-backend-infra/container-hardening/SKILL.md) | 多阶段 Dockerfile、摘要锁定、非 root 用户、只读文件系统、OOM 限制 | 手动或自动 | 30 / 66 | 777 tok |
| [`ci-pipelines`](skills/06-backend-infra/ci-pipelines/SKILL.md) | 快速的 GitHub Actions：固定 action SHA、最小权限、缓存 | 手动或自动 | 29 / 65 | 701 tok |
| [`gitops-deploy`](skills/06-backend-infra/gitops-deploy/SKILL.md) | 不可变 `@sha256` 部署、反向代理规范、回滚、初始化配置向导 | 手动或自动 | 29 / 65 | 671 tok |
| [`service-telemetry`](skills/06-backend-infra/service-telemetry/SKILL.md) | 结构化脱敏日志、SLO 信号、灰度发布监控、无责复盘 | 手动或自动 | 34 / 69 | 660 tok |
| [`release-lifecycle`](skills/06-backend-infra/release-lifecycle/SKILL.md) | Semver 发版、变更日志、弃用窗口、干净环境冒烟测试 | 手动或自动 | 30 / 66 | 561 tok |

<details>
<summary><strong>使用示例（10 个后端与基础设施技能）</strong></summary>

- **`api-design`**：*“用 `api-design` 设计 `POST /api/invoices`。”* 定义带类型的 schema、`{ error: { code, message } }`、列表接口的 keyset 分页，以及唯一约束下的原子 `Idempotency-Key` 处理。
- **`db-design`**：*“用 `db-design` 建模账本表。”* 金额用 `numeric(18, 4)`，时间用 UTC `timestamptz`，事务保持短小，为复合 B-tree 索引明确指定列顺序，并验证备份（`PRAGMA quick_check` 或 `pg_restore`）。
- **`db-migrate`**：*“用 `db-migrate` 安全拆分 `users.full_name`。”* 先扩展表结构（新增可空列并启用双写），再按每批 1,000 行回填，最后发布收缩阶段的变更，并使用 `CREATE INDEX CONCURRENTLY` 和较短的 `lock_timeout`。
- **`pg-tuning`**：*“这份 Postgres 报表为什么耗时 4 秒？用 `pg-tuning` 查一下。”* 执行 `EXPLAIN (ANALYZE, BUFFERS)`，只加载相关的 `query-*` / `security-*` / `conn-*` 规则，并验证优化效果。
- **`mcp-builder`**：*“用 `mcp-builder` 构建一个只读的 GitHub release MCP 服务器。”* 选用 TypeScript 版 MCP SDK v2（`@modelcontextprotocol/server`），对响应分页，设置 `readOnlyHint: true`，并用 `bunx @modelcontextprotocol/inspector` 测试。
- **`container-hardening`**：*“用 `container-hardening` 加固这个 Dockerfile 和 Compose 栈。”* 改为多阶段、按摘要锁定的镜像，UID `10001`、`read_only: true`、`cap_drop: ["ALL"]`、`mem_limit`，数据库走内部网络，并配置 `/health` 健康检查端点。
- **`ci-pipelines`**：*“用 `ci-pipelines` 审计 `.github/workflows/ci.yml`。”* 设置 `permissions: contents: read`，固定 40 位 action SHA，配置同组任务的并发取消策略，移除 `pull_request_target` 风险，并先跑开销小的检查。
- **`gitops-deploy`**：*“用 `gitops-deploy` 搭建不可变部署和上手流程。”* 按精确的 `@sha256` 摘要部署并保留回滚指针，为需要手工操作的 DNS/OAuth 步骤生成幂等的交互式 `setup-wizard.sh`。
- **`service-telemetry`**：*“用 `service-telemetry` 检查最近一次部署。”* 请求 `/health/ready`，测试关键 JSON/SSE 路由，扫描 5 分钟内的结构化脱敏日志找新异常，故障时提供无责复盘模板。
- **`release-lifecycle`**：*“用 `release-lifecycle` 规范发布 `v2.0.0`。”* 按 `Keep a Changelog` 格式起草面向用户的变更说明，核对弃用窗口，在干净环境冒烟测试，并附带回滚说明。

</details>

---

### <img src="assets/icons/07-security-quality.svg" width="22" align="absmiddle" alt="" /> `07-security-quality` · 信任边界与可执行的质量门禁 *(5 个技能 | 索引 165 / 335 tok | 正文均值 715 tok)*

| 技能 | 作用 | 触发 | 索引（tok） | 正文 |
| :--- | :--- | :-: | ---: | ---: |
| [`security-audit`](skills/07-security-quality/security-audit/SKILL.md) | 覆盖 12 个领域的威胁建模与审计（代码、CI、agent 和 MCP 服务器） | 手动或自动 | 32 / 65 | 837 tok |
| [`pr-audit`](skills/07-security-quality/pr-audit/SKILL.md) | 防恶意输入的 PR 审查：断言核对清单、视觉 diff、合并可逆性判断、依赖更新快速通道 | 手动或自动 | 33 / 66 | 1,123 tok |
| [`supply-chain-audit`](skills/07-security-quality/supply-chain-audit/SKILL.md) | 拦截拼写仿冒包、不可信来源、安装钩子和 lockfile 漂移 | 手动或自动 | 32 / 67 | 427 tok |
| [`clinical-data-guard`](skills/07-security-quality/clinical-data-guard/SKILL.md) | HIPAA/LGPD/GDPR 的 PHI/PII 边界、RLS、审计日志、安全的临床数值计算 | 手动或自动 | 41 / 76 | 738 tok |
| [`delivery-gate`](skills/07-security-quality/delivery-gate/SKILL.md) | 标记完成前，通过真实入口做端到端检查 | 手动或自动 | 27 / 61 | 451 tok |

<details>
<summary><strong>使用示例（5 个安全与质量技能）</strong></summary>

- **`security-audit`**：*“对我们的 webhook 和 MCP 配置跑一遍 `security-audit`。”* 执行 `scripts/security-surface.sh`，把仓库和 PR 文本当不可信数据处理，检查提示注入路径和明文 MCP 密钥，并列出残余风险。
- **`pr-audit`**：*“合并前用 `pr-audit` 审查 PR #84。”* 在 checkout 前固定 `HEAD_SHA`，逐条对照证据核查断言，先给出简短的可视化摘要，再判断合并是否可逆，确认无风险的 Dependabot 依赖升级走简化审查流程。
- **`supply-chain-audit`**：*“用 `supply-chain-audit` 检查这次 `bun.lock` 升级。”* 核查包来源、传递依赖的安装脚本和二进制文件的校验和。检查期间使用 `--ignore-scripts` 禁用安装脚本。
- **`clinical-data-guard`**：*“用 `clinical-data-guard` 审查患者登记 API。”* 确认 URL/日志/LLM 提示中零 PHI，跨租户测试 Postgres RLS，检查只追加的审计日志，并强制使用十进制数进行剂量计算。
- **`delivery-gate`**：*“在把这个功能标记为完成前，先运行 `delivery-gate`。”* 列出必须证明的内容，用人工构造的测试数据执行 `verify:all`、构建和端到端测试，记录真实退出码，若必经关卡被跳过则阻止标记完成。

</details>

---

### <img src="assets/icons/08-writing-knowledge.svg" width="22" align="absmiddle" alt="" /> `08-writing-knowledge` · 清晰文档、研究与 PKM *(6 个技能 | 索引 177 / 388 tok | 正文均值 631 tok)*

| 技能 | 作用 | 触发 | 索引（tok） | 正文 |
| :--- | :--- | :-: | ---: | ---: |
| [`technical-clarity`](skills/08-writing-knowledge/technical-clarity/SKILL.md) | 编写简明的运维手册，约 80% 遵循 ASD-STE100，使用主动语态，按六类状态汇报 | 手动或自动 | 31 / 67 | 616 tok |
| [`natural-prose`](skills/08-writing-knowledge/natural-prose/SKILL.md) | 删除 AI 套话、营销腔和填充词，同时保留全部技术事实 | 手动 | 25 / 60 | 571 tok |
| [`source-verification`](skills/08-writing-knowledge/source-verification/SKILL.md) | 一手来源研究、对抗式事实核查、事实与推断标注 | 手动或自动 | 26 / 60 | 581 tok |
| [`repo-storytelling`](skills/08-writing-knowledge/repo-storytelling/SKILL.md) | 清晰的 README：真实演示、图示、快速上手，如实说明项目范围 | 手动 | 28 / 63 | 589 tok |
| [`obsidian-notes`](skills/08-writing-knowledge/obsidian-notes/SKILL.md) | 符合规范的 Obsidian Flavored Markdown（wikilink、嵌入、callout、属性） | 手动或自动 | 32 / 68 | 698 tok |
| [`obsidian-bases`](skills/08-writing-knowledge/obsidian-bases/SKILL.md) | Obsidian `.base` 的表格、卡片、列表和看板视图，带公式与汇总 | 手动或自动 | 35 / 70 | 729 tok |

<details>
<summary><strong>使用示例（6 个写作与知识技能）</strong></summary>

- **`technical-clarity`**：*“用 `technical-clarity` 压缩这份事故 runbook。”* 句子压到 15 到 25 词，用祈使动词，统一使用规范标识符，并用 6 状态分类标注状态。
- **`natural-prose`**：*“用 `natural-prose` 清理这篇发布公告。”* 删掉填充式开头和流行词，调整句式节奏，所有数字、注意事项和链接保持不变。
- **`source-verification`**：*“用 `source-verification` 核实这六条 HTTP/3 和 TLS 1.3 断言。”* 先查一手 RFC 和勘误表找反例，再逐条标注 `Verified`、`Inference` 或 `Unverified`。
- **`repo-storytelling`**：*“用 `repo-storytelling` 重写我 CLI 的 README。”* 加入适配深色和浅色主题的首屏主图、一行安装命令、真实演示 GIF、故障模式表、纵向 Mermaid 图、`<details>` 块，并明确列出项目范围之外的事项。
- **`obsidian-notes`**：*“用 `obsidian-notes` 建一篇架构笔记。”* 编写有效的 YAML 属性，转义表格内 wikilink 的竖线（`[[Note\|Alias]]`），加可折叠 callout，并按文件名建立链接。
- **`obsidian-bases`**：*“用 `obsidian-bases` 给进行中的项目建看板 `.base` 视图。”* 使用 `note.` 属性前缀、安全的 `.days.round(0)` Duration 公式、大写 `ASC`/`DESC` 排序，以及正确的 YAML 引号用法。

</details>

---

## 快速开始

每个 agent 只选 **一种** 安装方式，避免加载重复副本。

<details open>
<summary><strong>任意 Agent：<code>bunx skills</code>（可编辑文件）</strong></summary>

```bash
bunx skills add phorde/my-skills
bunx skills add phorde/my-skills -a claude-code

# npm 兜底
npx skills add phorde/my-skills
```

</details>

<details>
<summary><strong>Claude Code（插件市场）</strong></summary>

```bash
claude plugin marketplace add phorde/my-skills
claude plugin install my-skills@phorde-skills
```

</details>

<details>
<summary><strong>Codex CLI（插件清单）</strong></summary>

```bash
codex plugin marketplace add phorde/my-skills
codex plugin add my-skills@phorde-skills
```

</details>

<details>
<summary><strong>本地克隆 + 符号链接（经 CI 验证）</strong></summary>

```bash
git clone https://github.com/phorde/my-skills.git ~/projects/skills
cd ~/projects/skills

# 校验全部 48 个技能、真实 tiktoken 计数，并确保无私有信息泄露
uv run scripts/validate-skills.py --expect-count 48 --skip-harnesses --budget --check-private-leaks

# 纯 Python 3（安装 pyyaml 和 tiktoken 以获得精确 BPE 计数）
python3 -B scripts/validate-skills.py --expect-count 48 --skip-harnesses --budget --check-private-leaks

# 按 catalog.yaml 列出的 harness 目录同步符号链接
uv run scripts/validate-skills.py --sync-links
```

</details>

<details>
<summary><strong>OpenCode 最小权限配置</strong></summary>

[`catalog.yaml`](catalog.yaml) 提供可直接改用的 `opencode_profiles` 白名单，让 `explorer`、`implementer`、`reviewer` 和 `designer` agent 只看到自己角色的技能。配合 `scripts/opencode/skill-origin/` 使用，确保每个加载的技能都解析到已批准的入口。

</details>

---

## 本仓库不收录的内容

为控制技能目录的规模，仓库只收录符合条件的内容。完整的收录规则见 [`SCOPE.md`](SCOPE.md)。

| 不收录的内容 | 原因 |
| :--- | :--- |
| **数百个 SaaS API 封装** | 该放进 MCP 服务器或厂商插件，不该变成常驻加载的 skill prompt。 |
| **重流程框架** | 僵化的多阶段流程掩盖简单 bug，还推高 token 账单。 |
| **追逐流行框架的教程** | 过时快，挤掉可长期复用的工程习惯。 |
| **原样照搬的技能包** | 每个文件都遵循同一套紧凑标准；纳入的上游项目都在 [`UPSTREAM.json`](UPSTREAM.json) 中记录，并固定到具体的提交 SHA。 |
| **个人服务器运维手册** | 私有主机、内部域名和凭据放在 Git 之外的本地 overlay 里。 |

---

## 按你的工作流改造这套技能库

五个快速调整，帮你定制技能目录，减少合并上游更新时的冲突：

1. **添加 `GLOSSARY.md`，保持 `AGENTS.md` 简短。**
   在 `GLOSSARY.md`（`spec-tdd`）里列出精确的领域名词和禁用同义词，让 `AGENTS.md` 少于 120 行（`instruction-craft`）。精简并统一术语，可以减少每轮对话里的歧义。
2. **私有工作流放在本地 overlay。**
   保留一份原样克隆，用于跟踪公开上游。内部部署、公司域名或个人流程放进 `~/.config/<team>-skills-overlay/skills/`，只在本地符号链接或校验器里合并两条路径。
3. **只向每个智能体提供其角色所需的技能。**
   单人工作可以挂载全部 48 个技能（compact 格式 1,366 / XML 格式 3,028 token）。多 agent 环境应按 `catalog.yaml` 映射 `explorer`、`implementer`、`reviewer` 和 `designer` 的白名单。
4. **按你的组织调整 CI 限制。**
   在 fork 里调整 [`scripts/validate-skills.py`](scripts/validate-skills.py) 的 `--max-lines`、`--max-bytes`、`--max-desc-bytes` 和 `--deny-pattern`，匹配自己的预算和内部禁用词。
5. **每月用 `workflow-retro` 清理技能目录。**
   留意哪些技能真的抓到过 bug 或省掉过重试。把机械性规则下沉到 lint 检查或脚本（`script-first-ops`），删掉没人触发的技能。

---

## 贡献与致谢

- **给仓库点 Star：** 如果它帮你省了 token 或避免了一次糟糕重构，一个 ⭐ 能让更多开发者找到它。
- **提议新技能：** 用 [Propose a Skill](.github/ISSUE_TEMPLATE/propose-skill.md) 模板开 issue，先讲清楚你遇到的真实故障。
- **提交 PR：** 遵循 [`CONTRIBUTING.md`](CONTRIBUTING.md)，通过 `validate-skills.py --budget --check-private-leaks` 和 `unittest`。
- **翻译：** 欢迎提交保持 [`README.pt-BR.md`](README.pt-BR.md) 和 [`README.zh-CN.md`](README.zh-CN.md) 同步的 PR。
- **致谢：** 精选的上游仓库和概念来源记录在 [`UPSTREAM.json`](UPSTREAM.json)。

<div align="center">
  <br />
  <sub><a href="LICENSE">MIT 许可证</a>。各上游技能保留其 frontmatter 中声明的许可证。</sub>
</div>
