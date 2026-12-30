<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="assets/hero-light.svg" />
  <img alt="my-skills — 48 Skills Cirúrgicas para Agentes em 8 domínios de ciclo de vida" src="assets/hero-light.svg" width="100%" />
</picture>

<br />

<p>
  <a href="README.md">🇺🇸 English</a> ·
  <strong>🇧🇷 Português (Brasil)</strong> ·
  <a href="README.zh-CN.md">🇨🇳 简体中文</a>
</p>

<h3>A suíte opinativa e validada em CI para engenheiros que querem menos retrabalho, menor gasto de tokens e software que realmente vai para produção.</h3>

<p>
  <a href="https://github.com/phorde/my-skills/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/phorde/my-skills/ci.yml?branch=main&style=flat-square&label=CI&color=10B981" alt="Status da CI" /></a>
  <a href="https://github.com/phorde/my-skills/stargazers"><img src="https://img.shields.io/github/stars/phorde/my-skills?style=flat-square&color=F59E0B" alt="Estrelas no GitHub" /></a>
  <img src="https://img.shields.io/badge/skills-48-0284C7?style=flat-square" alt="48 Skills" />
  <img src="https://img.shields.io/badge/dom%C3%ADnios-8_etapas-7C3AED?style=flat-square" alt="8 Domínios" />
  <img src="https://img.shields.io/badge/custo_fixo-~1.337_tok%2Fturno-D97706?style=flat-square" alt="~1.337 tokens por turno" />
  <img src="https://img.shields.io/badge/teto-%E2%89%A4150L_%2F_skill-059669?style=flat-square" alt="<=150 linhas por skill" />
  <a href="https://agentskills.io"><img src="https://img.shields.io/badge/spec-Agent_Skills-0F172A?style=flat-square" alt="Agent Skills Spec" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/licen%C3%A7a-MIT-334155?style=flat-square" alt="Licença MIT" /></a>
</p>

</div>

---

## Instale em 10 Segundos

```bash
bunx skills add phorde/my-skills
```

> Prefere npm? `npx skills add phorde/my-skills` funciona do mesmo jeito. Configuração de plugins e perfis para Claude Code, Codex, Gemini CLI e OpenCode está em [Início Rápido](#início-rápido-30-segundos).

| Menos Retrabalho | Dieta de Tokens Provada | Portável em Qualquer Harness |
| :--- | :--- | :--- |
| Cada skill resolve um **modo de falha real** — raio de impacto oculto, over-engineering, testes frágeis, UI genérica de IA ou afirmações sem fonte. | As 48 descrições somam apenas **5.281 B (~1.337 tokens/turno)** — validado automaticamente na CI a cada commit. | Markdown puro na spec Agent Skills. Zero lock-in: funciona em Claude Code, Codex, OpenCode, Cursor e Gemini CLI. |

> **Curtiu a proposta?** Se uma única skill aqui evitar um retrabalho doloroso ou enxugar sua conta semanal de tokens, **[deixe uma estrela no repositório](https://github.com/phorde/my-skills)** para ajudar outros devs a encontrarem o projeto.

<br />

<div align="center">
  <img src="assets/demo.gif" alt="Execução real validando 48 skills, orçamento exato de tokens, guarda de vazamentos e testes unitários" width="900" />
</div>

---

## Sumário

- [Escolha Seu Pacote](#escolha-seu-pacote)
- [Por Que Estas Skills Existem](#por-que-estas-skills-existem)
- [Catálogo Cirúrgico vs. Mega-Packs](#catálogo-cirúrgico-vs-mega-packs)
- [Arquitetura do Ciclo de Vida](#arquitetura-do-ciclo-de-vida)
- [Catálogo Completo e Exemplos de Uso (48 Skills)](#catálogo-completo-e-exemplos-de-uso-48-skills)
- [Início Rápido (30 Segundos)](#início-rápido-30-segundos)
- [O Que Deliberadamente NÃO Entra Aqui](#o-que-deliberadamente-não-entra-aqui)
- [Adaptando a Suíte ao Seu Workflow](#adaptando-a-suíte-ao-seu-workflow)
- [Contribuição e Créditos](#contribuição-e-créditos)

---

## Escolha Seu Pacote

Você **não** precisa ativar tudo no primeiro dia. Comece pelo conjunto do seu perfil:

| Perfil | Conjunto Recomendado | Ganho Principal |
| :--- | :--- | :--- |
| **Solo Full-Stack / Indie Builder** | `spec-tdd`, `minimal-change`, `interface-craft`, `api-design`, `db-design`, `delivery-gate`, `launch-pricing` | Entregar rápido sem reescrever código gerado duas vezes |
| **Engenheiro de IA & Agentes** | `context-budget`, `terse-output`, `model-tiering`, `instruction-craft`, `model-evals`, `semantic-routing`, `workflow-retro` | Cortar gasto de quota e medir prompts/modelos com rigor |
| **Backend / Plataforma / DevOps** | `blast-radius`, `db-migrate`, `pg-tuning`, `container-hardening`, `ci-pipelines`, `gitops-deploy`, `service-telemetry`, `release-lifecycle` | Mudanças sem downtime, deploys imutáveis e rollback rápido |
| **Segurança / Dados Regulados / Saúde** | `security-audit`, `pr-audit`, `supply-chain-audit`, `clinical-data-guard`, `source-verification`, `adversarial-review` | Fronteiras fail-closed, zero vazamento PHI/PII e evidência real |
| **Maintainer OSS / Redator Técnico** | `issue-triage`, `decision-records`, `repo-storytelling`, `natural-prose`, `technical-clarity`, `obsidian-notes`, `obsidian-bases` | Docs, ADRs e READMEs que engenheiros realmente leem e confiam |

---

## Por Que Estas Skills Existem

A maioria dos desastres com agentes nasce dos mesmos **seis modos de falha previsíveis** — não de modelos fracos:

| # | Modo de Falha | O Que Costuma Dar Errado | A Solução Nesta Suíte |
| :-: | :--- | :--- | :--- |
| **1** | **Construir a coisa errada rápido** | Prompts vagos ignoram vocabulário do domínio, impacto e casos de borda — o problema só explode no review. | [`spec-tdd`](skills/01-planning/spec-tdd/SKILL.md) · [`blast-radius`](skills/01-planning/blast-radius/SKILL.md) · [`decision-records`](skills/01-planning/decision-records/SKILL.md) |
| **2** | **Context rot e queima de quota** | Agentes relêem o repo inteiro, carregam 80 tools, quebram cache de prefixo e respondem com textões cheios de enrolação. | [`context-budget`](skills/02-token-economy/context-budget/SKILL.md) · [`terse-output`](skills/02-token-economy/terse-output/SKILL.md) · [`model-tiering`](skills/02-token-economy/model-tiering/SKILL.md) · [`script-first-ops`](skills/02-token-economy/script-first-ops/SKILL.md) |
| **3** | **Retrabalho e over-engineering** | Abstrações especulativas, wrappers vazando e loops de remendo em cima do sintoma. | [`minimal-change`](skills/04-implementation/minimal-change/SKILL.md) · [`root-cause-debug`](skills/04-implementation/root-cause-debug/SKILL.md) · [`safe-refactoring`](skills/04-implementation/safe-refactoring/SKILL.md) |
| **4** | **"Parece bom" sem verificação** | A mesma sessão revisa o próprio código, pula testes negativos e declara pronto sem rodar os entry points reais. | [`adversarial-review`](skills/03-agent-engineering/adversarial-review/SKILL.md) · [`test-harness`](skills/04-implementation/test-harness/SKILL.md) · [`delivery-gate`](skills/07-security-quality/delivery-gate/SKILL.md) |
| **5** | **UI e texto com cara de IA** | Grids de cards idênticos, sopa de props booleanas, teclado/a11y esquecidos e copy cheia de *"revolucionário e fluido"*. | [`interface-craft`](skills/05-design-ui/interface-craft/SKILL.md) · [`a11y-audit`](skills/05-design-ui/a11y-audit/SKILL.md) · [`natural-prose`](skills/08-writing-knowledge/natural-prose/SKILL.md) · [`repo-storytelling`](skills/08-writing-knowledge/repo-storytelling/SKILL.md) |
| **6** | **Pontos cegos de segurança e dados** | Prompt injection alcançando tools, actions sem SHA fixo, segredos em JSON de MCP ou dados sensíveis em logs. | [`security-audit`](skills/07-security-quality/security-audit/SKILL.md) · [`pr-audit`](skills/07-security-quality/pr-audit/SKILL.md) · [`supply-chain-audit`](skills/07-security-quality/supply-chain-audit/SKILL.md) · [`clinical-data-guard`](skills/07-security-quality/clinical-data-guard/SKILL.md) |

---

## Catálogo Cirúrgico vs. Mega-Packs

| Dimensão | `phorde/my-skills` (48 Skills) | Mega-Pack Típico (1.000–4.000+ Skills) |
| :--- | :--- | :--- |
| **Custo fixo sempre carregado** | **~1.337 tok/turno** (`5.281 B` somando todas) | Frequentemente 15.000–80.000+ tok/turno |
| **Teto por `SKILL.md`** | **<= 150 linhas / 10 KiB** (média **40,9 linhas**) | Sem limite (tutoriais de 300–1.000+ linhas) |
| **Portões automáticos na CI** | **Sim** — YAML estrito, links, orçamento, leak guard, testes | Raramente padronizado |
| **Proveniência e licenças** | [`UPSTREAM.json`](UPSTREAM.json) com **SHA fixo** · 100% coberto | Mistura de cópias sem rastreio |
| **Multi-harness nativo** | `bunx skills`, Claude Code, Codex, Gemini CLI, OpenCode | Frequentemente preso a uma ferramenta |
| **Higiene de dados privados** | Regex anti-vazamento rodando na CI | Fácil vazar caminhos/domínios pessoais |
| **Filosofia de manutenção** | Curada, orientada a falhas e podada com rigor | Depósito que só cresce |

*Estimativa calculada por `~4 bytes/token` diretamente em [`scripts/validate-skills.py`](scripts/validate-skills.py).*

---

## Arquitetura do Ciclo de Vida

As skills seguem exatamente a ordem real em que software é planejado, financiado em tokens, implementado, refinado, publicado, protegido e documentado:

```mermaid
flowchart LR
    D1["01 · Planejamento<br/>(6 skills)"] --> D2["02 · Economia de Tokens<br/>(6 skills)"]
    D2 --> D3["03 · Eng. de Agentes<br/>(6 skills)"]
    D3 --> D4["04 · Implementação<br/>(4 skills)"]
    D4 --> D5["05 · Design & UI<br/>(5 skills)"]
    D4 --> D6["06 · Backend & Infra<br/>(10 skills)"]
    D5 --> D7["07 · Segurança & Qualidade<br/>(5 skills)"]
    D6 --> D7
    D7 --> D8["08 · Escrita & Conhecimento<br/>(6 skills)"]
    D8 -. "workflow-retro / decision-records" .-> D1
```

---

## Catálogo Completo e Exemplos de Uso (48 Skills)

> **Legenda de gatilho:** **User** = chame explicitamente quando quiser o modo · **Model** = entra sozinha pelo contexto · **Both** = funciona dos dois jeitos.

---

### <img src="assets/icons/01-planning.svg" width="22" align="absmiddle" alt="" /> `01-planning` — Alinhe Antes de Codar *(6 skills · ~170 tok)*

| Skill | Propósito | Gatilho | Custo |
| :--- | :--- | :-: | ---: |
| [`spec-tdd`](skills/01-planning/spec-tdd/SKILL.md) | Specs contract-first, `GLOSSARY.md` de domínio, spike descartável e fatias verticais | Both | ~28 tok |
| [`goal-framing`](skills/01-planning/goal-framing/SKILL.md) | Rascunha `/goal` verificável com critérios objetivos de passagem e parada | User | ~28 tok |
| [`blast-radius`](skills/01-planning/blast-radius/SKILL.md) | Mapeia impacto pré-edição (chamadores, schema, CI, testes, docs) e reconcilia pós-diff | Both | ~28 tok |
| [`issue-triage`](skills/01-planning/issue-triage/SKILL.md) | Transforma bugs/pedidos vagos em tickets priorizados com reprodução e escopo | Both | ~29 tok |
| [`decision-records`](skills/01-planning/decision-records/SKILL.md) | ADRs concisos com alternativas rejeitadas, trade-offs e reversibilidade | Both | ~28 tok |
| [`launch-pricing`](skills/01-planning/launch-pricing/SKILL.md) | Posicionamento direto, 2–3 planos, margem real e checklist de lançamento | User | ~29 tok |

<details>
<summary><strong>Exemplos práticos das 6 skills de planejamento</strong></summary>

- **`spec-tdd`** — *"Use `spec-tdd` para definir brief, termos de `GLOSSARY.md` e fatias para retry de webhooks."* → O agente inspeciona o repo primeiro, define invariantes, entrevista nas decisões abertas, faz spike descartável se necessário e constrói fatia por fatia (red→green).
- **`goal-framing`** — *"Transforme essa migração longa em um `/goal` claro."* → Pergunta se quer refinar via popup, fecha critérios mensuráveis e entrega um único bloco `/goal` pronto para colar (sem executar sozinho).
- **`blast-radius`** — *"Mapeie o `blast-radius` antes de renomear `tenantId` para `workspaceId`."* → Lista chamadores, schemas, caches, fixtures, CI e docs numa tabela, sinaliza portas de mão única e confirma zero sobras pós-diff.
- **`issue-triage`** — *"Faça `issue-triage` da issue #142 antes de codar."* → Checa duplicatas, reproduz no código real, classifica severidade (`P0–P3`) e devolve ticket enxuto com non-goals e critérios testáveis.
- **`decision-records`** — *"Crie um ADR com `decision-records` sobre SQLite WAL vs. Postgres."* → Grava `docs/adr/0004-storage-engine.md` com contexto, restrições reais de rejeição, consequências e reversibilidade.
- **`launch-pricing`** — *"Estruture os planos do meu SaaS de monitoramento CLI com `launch-pricing`."* → Fecha posicionamento em 4 linhas, escolhe uma métrica de valor, checa margem considerando custos de LLM/infra e gera checklist de 7 itens.

</details>

---

### <img src="assets/icons/02-token-economy.svg" width="22" align="absmiddle" alt="" /> `02-token-economy` — Mais Entrega por Quota *(6 skills · ~174 tok)*

| Skill | Propósito | Gatilho | Custo |
| :--- | :--- | :-: | ---: |
| [`context-budget`](skills/02-token-economy/context-budget/SKILL.md) | Leituras delimitadas, estabilidade de cache de prefixo e offload local opcional | Model | ~28 tok |
| [`terse-output`](skills/02-token-economy/terse-output/SKILL.md) | Modo ultra-enxuto opt-in: zero enrolação, preservando código, fatos e provas | User | ~28 tok |
| [`session-handoff`](skills/02-token-economy/session-handoff/SKILL.md) | Compacta sessões longas sem perdas para continuar em uma nova thread limpa | User | ~29 tok |
| [`repo-atlas`](skills/02-token-economy/repo-atlas/SKILL.md) | Mapas `codemap.md` incrementais para repositórios grandes e desconhecidos | Both | ~31 tok |
| [`model-tiering`](skills/02-token-economy/model-tiering/SKILL.md) | Roteia tarefas entre scripts, modelos rápidos, padrão e fronteira com privacidade | Both | ~29 tok |
| [`script-first-ops`](skills/02-token-economy/script-first-ops/SKILL.md) | Troca trabalho repetitivo de LLM por scripts Python/SQLite/Typst de custo zero | Both | ~29 tok |

<details>
<summary><strong>Exemplos práticos das 6 skills de economia de tokens</strong></summary>

- **`context-budget`** — *"Esta sessão está cara — aplique `context-budget`."* → Lê apenas faixas de linha necessárias, mantém tools/instruções estáveis para cache de prefixo e delega leituras >350 linhas a um leitor CLI barato quando configurado.
- **`terse-output`** — *"Ative `terse-output` durante esta rodada de debug."* → Corta saudações e explicações óbvias: `Causa: config.yaml:14. Correção: timeout 5s -> 30s. Check: pytest -> exit=0 (18 passed).`
- **`session-handoff`** — *"Gere um `session-handoff` antes de abrir outra thread."* → Roda `git status`, lista commits, concluídos, tentativas falhas a não repetir, status das verificações e próximo comando exato sem segredos.
- **`repo-atlas`** — *"Gere um `repo-atlas` de `src/` para novos agentes."* → Executa `bun skills/02-token-economy/repo-atlas/scripts/codemap.mjs init`, documenta fluxos e adiciona o ponteiro curto no `AGENTS.md`.
- **`model-tiering`** — *"Divida esse backlog usando `model-tiering`."* → Manda lint/parsing para scripts (Tier 0), resumos em lote para modelo rápido (Tier 1), features para Tier 2 e segurança/arquitetura para Tier 3.
- **`script-first-ops`** — *"Pare de validar frontmatter no olho — use `script-first-ops`."* → Cria script Python PEP 723 (`uv run`) determinístico com testes unitários e exit codes claros.

</details>

---

### <img src="assets/icons/03-agent-engineering.svg" width="22" align="absmiddle" alt="" /> `03-agent-engineering` — Engenharia de Agentes Confiável *(6 skills · ~164 tok)*

| Skill | Propósito | Gatilho | Custo |
| :--- | :--- | :-: | ---: |
| [`instruction-craft`](skills/03-agent-engineering/instruction-craft/SKILL.md) | Escrever/auditar `SKILL.md` e `AGENTS.md` enxutos com `<important if>` | Both | ~28 tok |
| [`model-evals`](skills/03-agent-engineering/model-evals/SKILL.md) | Evals de regressão comparando prompts, skills e modelos com métricas reais | Both | ~28 tok |
| [`workflow-retro`](skills/03-agent-engineering/workflow-retro/SKILL.md) | Retrospectiva de sessão ranqueando correções em lint, scripts, glossário ou skills | User | ~27 tok |
| [`semantic-routing`](skills/03-agent-engineering/semantic-routing/SKILL.md) | Classificadores de escolha fechada com abstenção, holdout e fail-closed | Both | ~28 tok |
| [`worktrees`](skills/03-agent-engineering/worktrees/SKILL.md) | Isola agentes em paralelo via Git worktrees (com alerta de cota compartilhada) | Both | ~26 tok |
| [`adversarial-review`](skills/03-agent-engineering/adversarial-review/SKILL.md) | Crítica independente em contexto limpo e família de modelo diferente | Both | ~27 tok |

<details>
<summary><strong>Exemplos práticos das 6 skills de engenharia de agentes</strong></summary>

- **`instruction-craft`** — *"Audite nosso `AGENTS.md` com `instruction-craft` e corte gordura."* → Remove obviedades, envolve regras críticas em `<important if="...">` e substitui parágrafos longos por links para scripts reais.
- **`model-evals`** — *"Use `model-evals` para validar um modelo mais barato na triagem."* → Congela 20 casos reais com split holdout, avalia de forma determinística primeiro, mede `pass@1`, tokens e latência, e barra regressões de segurança.
- **`workflow-retro`** — *"Rode `workflow-retro` para entender por que houve 5 retries."* → Entrega até 5 melhorias ranqueadas priorizando gates automáticos e scripts antes de inflar instruções em prosa.
- **`semantic-routing`** — *"Projete um classificador com `semantic-routing` para urgência de suporte."* → Define rótulos claros, caminho `escalate`, shadow mode e comparação com baseline puramente por regras.
- **`worktrees`** — *"Separe essas duas correções independentes com `worktrees`."* → Checa caminhos disjuntos, evita copiar `.env` e lembra que worktrees isolam arquivos, não limites de quota da API.
- **`adversarial-review`** — *"Rode `adversarial-review` no diff da migração de auth."* → Envia pacote neutro (diff + invariantes, sem narrativa persuasiva) para um revisor novo de outra família caçar `Blocker`/`Major`.

</details>

---

### <img src="assets/icons/04-implementation.svg" width="22" align="absmiddle" alt="" /> `04-implementation` — Código Limpo, Zero Over-Engineering *(4 skills · ~113 tok)*

| Skill | Propósito | Gatilho | Custo |
| :--- | :--- | :-: | ---: |
| [`minimal-change`](skills/04-implementation/minimal-change/SKILL.md) | Reusar antes, menor mudança completa, pure core/I-O shell, ledger `shortcut:` | Model | ~30 tok |
| [`root-cause-debug`](skills/04-implementation/root-cause-debug/SKILL.md) | Repro mínimo, hipótese única por vez e disjuntor após 2–3 tentativas | Both | ~26 tok |
| [`safe-refactoring`](skills/04-implementation/safe-refactoring/SKILL.md) | Refactors que preservam comportamento com testes de caracterização | Both | ~29 tok |
| [`test-harness`](skills/04-implementation/test-harness/SKILL.md) | Testes unitários, integração e contrato determinísticos sem sopa de mocks | Both | ~28 tok |

<details>
<summary><strong>Exemplos práticos das 4 skills de implementação</strong></summary>

- **`minimal-change`** — *"Corrija a paginação usando `minimal-change`."* → Reaproveita helpers existentes, evita wrappers especulativos, valida bordas, marca atalhos com `# shortcut:` e roda `scripts/engineering-db-gate.py`.
- **`root-cause-debug`** — *"A CI quebra de vez em quando nos webhooks — use `root-cause-debug`."* → Isola o primeiro estado inválido, testa uma hipótese por vez, aciona o disjuntor após 2–3 falhas e corrige a causa raiz.
- **`safe-refactoring`** — *"Achatar esses 4 wrappers intermediários com `safe-refactoring`."* → Fixa comportamento com testes no código intacto primeiro, aprofunda o módulo em passos curtos verde→verde e preserva contratos.
- **`test-harness`** — *"Adicione testes de idempotência de cobrança com `test-harness`."* → Exercita constraints reais de banco pela borda pública, cobre duplicatas/retries/erros e bane `sleep()` aleatórios.

</details>

---

### <img src="assets/icons/05-design-ui.svg" width="22" align="absmiddle" alt="" /> `05-design-ui` — Design de Verdade, Sem Cara de IA *(5 skills · ~132 tok)*

| Skill | Propósito | Gatilho | Custo |
| :--- | :--- | :-: | ---: |
| [`interface-craft`](skills/05-design-ui/interface-craft/SKILL.md) | Tokens versionados, composição limpa (sem sopa booleana) e direção anti-slop | Both | ~28 tok |
| [`a11y-audit`](skills/05-design-ui/a11y-audit/SKILL.md) | Auditoria WCAG 2.2 AA com `axe-core`/`pa11y`, teclado, leitor de tela e contraste | Both | ~24 tok |
| [`perf-audit`](skills/05-design-ui/perf-audit/SKILL.md) | Medição antes de otimizar: CWV (`LCP`/`INP`/`CLS`), waterfalls React/Next e N+1 | Both | ~26 tok |
| [`interactive-explainers`](skills/05-design-ui/interactive-explainers/SKILL.md) | Prosa + gráficos, diagramas, simulações e áudio acessíveis com fallback | Both | ~28 tok |
| [`agent-browser`](skills/05-design-ui/agent-browser/SKILL.md) | CLI headless CDP rápida para E2E, formulários e screenshots | Both | ~26 tok |

<details>
<summary><strong>Exemplos práticos das 5 skills de design e UI</strong></summary>

- **`interface-craft`** — *"Redesenhe a tela de faturamento com `interface-craft`."* → Abre com plano de 4 linhas (`Operate`, tokens, tipografia, foco), evita `<Card isCompact hasBorder />`, entrega estados vazios/erro/loading e valida claro/escuro e mobile.
- **`a11y-audit`** — *"Audite `http://localhost:3000/checkout` com `a11y-audit`."* → Roda `bunx @axe-core/cli` e `pa11y` pinados, verifica foco/Escape, contraste `4.5:1`/`3:1`, alvos `24x24` px e corrige com HTML nativo.
- **`perf-audit`** — *"O painel está travando — investigue com `perf-audit`."* → Mede baseline, corrige um único gargalo real (N+1 ou waterfall), só mantém ganho acima do ruído e trava orçamento na CI.
- **`interactive-explainers`** — *"Explique juros compostos vs. taxas com `interactive-explainers`."* → Separa matemática pura da renderização, cria gráfico SVG acessível com fallback estático, reset e `prefers-reduced-motion`.
- **`agent-browser`** — *"Faça smoke test do cadastro com `agent-browser`."* → Carrega `skills get core`, navega via refs `@eN` compactas da árvore de acessibilidade e salva evidências visuais.

</details>

---

### <img src="assets/icons/06-backend-infra.svg" width="22" align="absmiddle" alt="" /> `06-backend-infra` — APIs, Dados e Produção Resiliente *(10 skills · ~269 tok)*

| Skill | Propósito | Gatilho | Custo |
| :--- | :--- | :-: | ---: |
| [`api-design`](skills/06-backend-infra/api-design/SKILL.md) | Contratos REST/GraphQL, erros uniformes, paginação e idempotência atômica | Both | ~27 tok |
| [`db-design`](skills/06-backend-infra/db-design/SKILL.md) | Modelagem 3NF, ACID, tipos exatos, Postgres/SQLite WAL+FTS5/Redis e backups | Both | ~25 tok |
| [`db-migrate`](skills/06-backend-infra/db-migrate/SKILL.md) | Migrações sem downtime (expand-contract), índices concorrentes e backfill em lote | Both | ~27 tok |
| [`pg-tuning`](skills/06-backend-infra/pg-tuning/SKILL.md) | Planos `EXPLAIN`, RLS, locks, `pgvector` e pooling em PostgreSQL | Both | ~26 tok |
| [`mcp-builder`](skills/06-backend-infra/mcp-builder/SKILL.md) | Criar, testar e avaliar servidores MCP em TypeScript v2 ou Python | Both | ~26 tok |
| [`container-hardening`](skills/06-backend-infra/container-hardening/SKILL.md) | Dockerfiles multi-stage, digests, non-root, FS read-only e limites OOM | Both | ~27 tok |
| [`ci-pipelines`](skills/06-backend-infra/ci-pipelines/SKILL.md) | CI/CD rápido com actions fixadas por SHA, permissões mínimas e cache seguro | Both | ~28 tok |
| [`gitops-deploy`](skills/06-backend-infra/gitops-deploy/SKILL.md) | Deploy imutável `@sha256`, proxy seguro, rollback e wizard bash interativo | Both | ~28 tok |
| [`service-telemetry`](skills/06-backend-infra/service-telemetry/SKILL.md) | Logs estruturados redigidos, SLOs, canário pós-deploy e postmortem sem culpa | Both | ~27 tok |
| [`release-lifecycle`](skills/06-backend-infra/release-lifecycle/SKILL.md) | Semver, changelogs, janela de depreciação e smoke test em ambiente limpo | Both | ~28 tok |

<details>
<summary><strong>Exemplos práticos das 10 skills de backend e infra</strong></summary>

- **`api-design`** — *"Projete `POST /api/invoices` com `api-design`."* → Define schemas tipados, envelope `{ error: { code, message } }`, paginação keyset e `Idempotency-Key` atômica por constraint única.
- **`db-design`** — *"Modele tabelas financeiras com `db-design`."* → Usa `numeric(18, 4)`, `timestamptz` UTC, transações curtas, ordem correta de índice B-tree e checagem de backup real.
- **`db-migrate`** — *"Separe `users.full_name` sem downtime usando `db-migrate`."* → Planeja expand (dual write) → backfill em lotes de 1.000 → contract, com `CREATE INDEX CONCURRENTLY` e `lock_timeout`.
- **`pg-tuning`** — *"Por que este relatório no Postgres leva 4s? Use `pg-tuning`."* → Roda `EXPLAIN (ANALYZE, BUFFERS)`, consulta regras exatas (`query-*`, `security-*`, `conn-*`) e prova o ganho antes/depois.
- **`mcp-builder`** — *"Crie um MCP read-only de releases com `mcp-builder`."* → Usa TypeScript v2, pagina respostas para poupar contexto, marca `readOnlyHint: true` e valida com `bunx @modelcontextprotocol/inspector`.
- **`container-hardening`** — *"Endureça este Dockerfile e Compose com `container-hardening`."* → Aplica multi-stage, `@sha256`, UID `10001`, `read_only: true`, `cap_drop: ["ALL"]`, `mem_limit`, rede interna e `/health`.
- **`ci-pipelines`** — *"Audite e acelere `.github/workflows/ci.yml` com `ci-pipelines`."* → Coloca `permissions: contents: read`, fixa SHAs completos, cancela runs obsoletos e elimina armadilhas de `pull_request_target`.
- **`gitops-deploy`** — *"Monte deploy imutável + script de onboarding com `gitops-deploy`."* → Fixa digest `@sha256` com rollback pronto e gera `setup-wizard.sh` interativo para passos manuais (DNS/OAuth/segredos).
- **`service-telemetry`** — *"Valide o último deploy com `service-telemetry`."* → Testa `/health/ready`, rotas críticas/SSE, checa logs estruturados dos últimos 5 min e produz postmortem blameless em incidentes.
- **`release-lifecycle`** — *"Corte a `v2.0.0` usando `release-lifecycle`."* → Redige changelog focado no usuário, checa janela de depreciação, roda smoke test em ambiente limpo e inclui nota de rollback.

</details>

---

### <img src="assets/icons/07-security-quality.svg" width="22" align="absmiddle" alt="" /> `07-security-quality` — Fronteiras de Confiança e Gates Reais *(5 skills · ~144 tok)*

| Skill | Propósito | Gatilho | Custo |
| :--- | :--- | :-: | ---: |
| [`security-audit`](skills/07-security-quality/security-audit/SKILL.md) | Threat model e auditoria em 12 domínios: código, CI, agentes e servidores MCP | Both | ~29 tok |
| [`pr-audit`](skills/07-security-quality/pr-audit/SKILL.md) | Revisão de PR hostil-safe: claim ledger, resumo visual, risco e fast-path de deps | Both | ~30 tok |
| [`supply-chain-audit`](skills/07-security-quality/supply-chain-audit/SKILL.md) | Bloqueia typosquats, origens não confiáveis, install hooks e drift de lockfile | Both | ~28 tok |
| [`clinical-data-guard`](skills/07-security-quality/clinical-data-guard/SKILL.md) | Proteção HIPAA/LGPD/GDPR, zero PHI em logs/LLM, RLS, auditoria e matemática segura | Both | ~30 tok |
| [`delivery-gate`](skills/07-security-quality/delivery-gate/SKILL.md) | Evidência ponta a ponta nos entry points reais antes de concluir ou mergear | Both | ~27 tok |

<details>
<summary><strong>Exemplos práticos das 5 skills de segurança e qualidade</strong></summary>

- **`security-audit`** — *"Audite webhooks e config MCP com `security-audit`."* → Executa `scripts/security-surface.sh`, trata conteúdo externo como dado não confiável, caça prompt-injection e segredos em texto plano e lista risco residual.
- **`pr-audit`** — *"Revise o PR #84 com `pr-audit` antes do merge."* → Fixa `HEAD_SHA` antes do checkout, prova cada afirmação do PR em tabela, abre com resumo visual + porta de mão única/dupla e usa fast-path em bumps limpos.
- **`supply-chain-audit`** — *"Revise esse upgrade de `bun.lock` com `supply-chain-audit`."* → Verifica origem, scripts `postinstall` e checksums de binários nativos com `--ignore-scripts`.
- **`clinical-data-guard`** — *"Audite a API de cadastro clínico com `clinical-data-guard`."* → Garante zero PHI em URLs/logs/prompts externos, RLS testada com caso negativo cross-tenant, log de auditoria append-only e cálculo decimal exato.
- **`delivery-gate`** — *"Rode `delivery-gate` antes de marcar a entrega como pronta."* → Lista critérios, roda `verify:all`/build/E2E com dados sintéticos, registra exit codes reais e bloqueia conclusão se algum gate obrigatório for pulado.

</details>

---

### <img src="assets/icons/08-writing-knowledge.svg" width="22" align="absmiddle" alt="" /> `08-writing-knowledge` — Documentação Clara e Pesquisa Verificada *(6 skills · ~171 tok)*

| Skill | Propósito | Gatilho | Custo |
| :--- | :--- | :-: | ---: |
| [`technical-clarity`](skills/08-writing-knowledge/technical-clarity/SKILL.md) | Runbooks e relatórios ASD-STE100 (~80%), voz ativa e taxonomia de 6 estados | Both | ~28 tok |
| [`natural-prose`](skills/08-writing-knowledge/natural-prose/SKILL.md) | Remove vícios mecânicos de IA e hype mantendo 100% dos fatos técnicos | User | ~28 tok |
| [`source-verification`](skills/08-writing-knowledge/source-verification/SKILL.md) | Pesquisa em fontes primárias, fact-check adversarial e fato vs. inferência | Both | ~30 tok |
| [`repo-storytelling`](skills/08-writing-knowledge/repo-storytelling/SKILL.md) | READMEs de produto com fluxogramas, demos e narrativa sem exagero | User | ~28 tok |
| [`obsidian-notes`](skills/08-writing-knowledge/obsidian-notes/SKILL.md) | Obsidian Flavored Markdown válido (wikilinks, embeds, callouts, properties) | Both | ~28 tok |
| [`obsidian-bases`](skills/08-writing-knowledge/obsidian-bases/SKILL.md) | Views `.base` (tabela, cards, lista, kanban) com filtros, fórmulas e resumos | Both | ~29 tok |

<details>
<summary><strong>Exemplos práticos das 6 skills de escrita e conhecimento</strong></summary>

- **`technical-clarity`** — *"Reescreva esse runbook de incidente com `technical-clarity`."* → Frases curtas (15–25 palavras), verbos no imperativo, nomes canônicos e status classificado na taxonomia de 6 estados.
- **`natural-prose`** — *"Passe `natural-prose` neste rascunho de lançamento."* → Corta clichês (*"no mundo acelerado de hoje"*, *"revolucionário"*), varia o ritmo e preserva números, alertas e links originais.
- **`source-verification`** — *"Cheque estas 6 afirmações sobre HTTP/3 e TLS 1.3 com `source-verification`."* → Consulta RFCs/erratas primárias tentando falsificar primeiro e devolve tabela `Verificado | Inferência | Não verificado`.
- **`repo-storytelling`** — *"Transforme o README da minha CLI usando `repo-storytelling`."* → Estrutura hero dark/light, install em 1 linha, demo real, modos de falha, Mermaid, blocos `<details>` e non-goals honestos.
- **`obsidian-notes`** — *"Crie uma nota de arquitetura com `obsidian-notes`."* → Gera properties YAML válidas, escapa pipes em tabelas (`[[Nota\|Alias]]`), usa callouts dobráveis e links pelo nome do arquivo.
- **`obsidian-bases`** — *"Monte uma view kanban `.base` de projetos ativos com `obsidian-bases`."* → Escreve chaves `note.` corretas, fórmulas `Duration` seguras com `.days.round(0)` e ordenação `ASC`/`DESC`.

</details>

---

## Início Rápido (30 Segundos)

Escolha **um** método por agente (instalar dois duplica as skills).

<details open>
<summary><strong>Qualquer Agente — <code>bunx skills</code> (Recomendado, Arquivos Editáveis)</strong></summary>

```bash
# Instala as 48 skills (seletor interativo para escolher subconjuntos)
bunx skills add phorde/my-skills

# Ou direto para um agente específico
bunx skills add phorde/my-skills -a claude-code

# Alternativa via npm
npx skills add phorde/my-skills
```

</details>

<details>
<summary><strong>Claude Code (Marketplace de Plugins — Auto-Update)</strong></summary>

```bash
claude plugin marketplace add phorde/my-skills
claude plugin install my-skills@phorde-skills
```

</details>

<details>
<summary><strong>Codex CLI (Manifesto de Plugin)</strong></summary>

```bash
codex plugin marketplace add phorde/my-skills
codex plugin add my-skills@phorde-skills
```

</details>

<details>
<summary><strong>Clone Local + Symlinks (Validado em CI)</strong></summary>

```bash
git clone https://github.com/phorde/my-skills.git ~/projects/skills
cd ~/projects/skills

# Valida as 48 skills, orçamento de tokens e zero vazamentos (PEP 723 via uv)
uv run scripts/validate-skills.py --expect-count 48 --skip-harnesses --budget --check-private-leaks

# Ou Python 3 puro + PyYAML
python3 -B scripts/validate-skills.py --expect-count 48 --skip-harnesses --budget --check-private-leaks

# Sincroniza symlinks nos diretórios configurados em catalog.yaml
uv run scripts/validate-skills.py --sync-links
```

</details>

<details>
<summary><strong>Perfis de Menor Privilégio no OpenCode</strong></summary>

O [`catalog.yaml`](catalog.yaml) traz allowlists `opencode_profiles` prontas para adaptar (`explorer`, `implementer`, `reviewer`, `designer`), entregando **somente** as skills que cada papel precisa. Use `scripts/opencode/skill-origin/` para garantir que toda skill carregada venha do catálogo aprovado.

</details>

---

## O Que Deliberadamente NÃO Entra Aqui

Saber dizer **não** mantém a suíte rápida e confiável. Veja os critérios completos em [`SCOPE.md`](SCOPE.md).

| Categoria Excluída | Motivo |
| :--- | :--- |
| **800+ wrappers de APIs SaaS** | Pertencem a servidores MCP ou plugins de fornecedor — não a prompts carregados sempre. |
| **Frameworks pesados de cerimônia** | Processos rígidos demais escondem bugs simples e multiplicam o gasto de tokens. |
| **Tutoriais passageiros de framework** | Conteúdo que envelhece rápido e sufoca invariantes duráveis de engenharia. |
| **Cópias literais de terceiros** | Todas as skills seguem nosso padrão enxuto; upstreams genuínos ficam fixados por SHA em [`UPSTREAM.json`](UPSTREAM.json). |
| **Runbooks pessoais/privados** | Servidores próprios, domínios internos e credenciais vivem em um overlay local fora do Git. |

---

## Adaptando a Suíte ao Seu Workflow

Funciona pronta para uso — e rende ainda mais quando ajustada com limpeza ao seu contexto **sem** gerar conflitos de merge:

1. **Ancore o vocabulário do domínio (`GLOSSARY.md` + `AGENTS.md`).**
   Invista 5 minutos listando termos exatos e sinônimos proibidos em `GLOSSARY.md` (`spec-tdd`) e mantenha seu `AGENTS.md` abaixo de 120 linhas (`instruction-craft`). Todas as skills ficam mais precisas e baratas por turno.
2. **Separe operação privada em um overlay local.**
   Mantenha este repositório limpo como upstream público e coloque deploys, domínios internos e rotinas pessoais em `~/.config/<seu-time>-skills-overlay/skills/`. Combine os dois caminhos nos symlinks locais para nunca vazar contexto privado em PRs públicos.
3. **Monte allowlists por papel.**
   Devs solo podem montar as 48 skills (~1.337 tok/turno). Em times multi-agente, exponha apenas o recorte de `catalog.yaml` (`explorer`, `implementer`, `reviewer`, `designer`).
4. **Calibre seus próprios tetos na CI.**
   Em forks, ajuste `--max-lines`, `--max-bytes`, `--max-desc-bytes` e `PRIVATE_LEAK_RE` em [`scripts/validate-skills.py`](scripts/validate-skills.py) para travar o orçamento e termos proibidos da sua empresa.
5. **Pode todo mês com `workflow-retro`.**
   Observe quais skills evitaram retrabalho de verdade. Converta regras mecânicas em lint/scripts (`script-first-ops`) e apague o que ninguém usa.

---

## Contribuição e Créditos

- **Deixe uma estrela:** se esta suíte economizar tokens ou evitar uma refatoração dolorosa, uma ⭐ ajuda mais pessoas a encontrá-la.
- **Proponha uma skill:** abra uma issue com o template [Propose a Skill](.github/ISSUE_TEMPLATE/propose-skill.md) partindo de um modo de falha real.
- **Envie um PR:** siga [`CONTRIBUTING.md`](CONTRIBUTING.md) com `validate-skills.py --budget --check-private-leaks` e `unittest` verdes.
- **Traduções:** PRs mantendo [`README.md`](README.md), `README.pt-BR.md` e [`README.zh-CN.md`](README.zh-CN.md) alinhados são muito bem-vindos.
- **Créditos open-source:** upstreams curados e influências conceituais estão documentados em [`UPSTREAM.json`](UPSTREAM.json).

<div align="center">
  <br />
  <sub>Publicado sob a <a href="LICENSE">Licença MIT</a> (skills originadas de upstream mantêm suas respectivas licenças no frontmatter). Feito para engenheiros que medem o que entregam.</sub>
</div>
