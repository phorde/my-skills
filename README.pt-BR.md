<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="assets/hero-light.svg" />
  <img alt="my-skills: 48 Agent Skills em 8 domínios de ciclo de vida" src="assets/hero-light.svg" width="100%" />
</picture>

<br />

<p>
  <a href="README.md">🇺🇸 English</a> ·
  <strong>🇧🇷 Português (Brasil)</strong> ·
  <a href="README.zh-CN.md">🇨🇳 简体中文</a>
</p>

<h3>48 Agent Skills curtas e validadas em CI para planejar, implementar, revisar, proteger e documentar repositórios reais.</h3>

<p>
  <a href="https://github.com/phorde/my-skills/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/phorde/my-skills/ci.yml?branch=main&style=flat-square&label=CI&color=10B981" alt="Status da CI" /></a>
  <a href="https://github.com/phorde/my-skills/stargazers"><img src="https://img.shields.io/github/stars/phorde/my-skills?style=flat-square&color=F59E0B" alt="Estrelas no GitHub" /></a>
  <img src="https://img.shields.io/badge/skills-48-0284C7?style=flat-square" alt="48 Skills" />
  <img src="https://img.shields.io/badge/dom%C3%ADnios-8-7C3AED?style=flat-square" alt="8 Domínios" />
  <img src="https://img.shields.io/badge/index_cost-1%2C366_tok_(o200k)-D97706?style=flat-square" alt="1.366 tokens no índice compacto (o200k_base)" />
  <img src="https://img.shields.io/badge/teto-%E2%89%A4150L_%2F_skill-059669?style=flat-square" alt="Máximo 150 linhas por skill" />
  <a href="https://agentskills.io"><img src="https://img.shields.io/badge/spec-Agent_Skills-0F172A?style=flat-square" alt="Agent Skills Spec" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/licen%C3%A7a-MIT-334155?style=flat-square" alt="Licença MIT" /></a>
</p>

</div>

---

## Instalação

```bash
bunx skills add phorde/my-skills
```

Com npm funciona igual: `npx skills add phorde/my-skills`. Comandos de plugin para Claude Code, Codex, Gemini CLI e OpenCode ficam em [Início Rápido](#início-rápido).

A maioria dos pacotes de skills despeja 2.000 arquivos Markdown soltos no contexto ou prende o fluxo a uma única ferramenta com burocracia pesada. Este repositório mantém 48 arquivos curtos, na ordem em que software realmente sai do papel. Cada `SKILL.md` passa por validação estrita de YAML, links relativos, limite de linhas/bytes, guarda de vazamentos e contagem real de tokens BPE na CI.

Se alguma skill aqui evitar um retrabalho ou cortar gasto de contexto, vale [dar uma estrela no repositório](https://github.com/phorde/my-skills) para ajudar outros devs a encontrarem o projeto.

<br />

<div align="center">
  <img src="assets/demo.gif" alt="Execução real validando 48 skills, contagem tiktoken o200k_base, guarda de vazamentos e testes unitários" width="900" />
</div>

---

## Sumário

- [Escolha Um Ponto de Partida](#escolha-um-ponto-de-partida)
- [Seis Erros Recorrentes de Agentes](#seis-erros-recorrentes-de-agentes)
- [Como o Custo em Tokens Realmente Funciona (Metodologia)](#como-o-custo-em-tokens-realmente-funciona-metodologia)
- [Comparativo com Pacotes Grandes](#comparativo-com-pacotes-grandes)
- [Ordem do Ciclo de Vida](#ordem-do-ciclo-de-vida)
- [Catálogo e Exemplos de Uso (48 Skills)](#catálogo-e-exemplos-de-uso-48-skills)
- [Início Rápido](#início-rápido)
- [O Que Fica de Fora](#o-que-fica-de-fora)
- [Adaptando ao Seu Workflow](#adaptando-ao-seu-workflow)
- [Contribuição e Créditos](#contribuição-e-créditos)

---

## Escolha Um Ponto de Partida

Você pode instalar tudo ou começar apenas pelo recorte do seu dia a dia:

| Perfil | Skills Base | Onde Ajuda |
| :--- | :--- | :--- |
| **Dev solo / full-stack / indie** | `spec-tdd`, `minimal-change`, `interface-craft`, `api-design`, `db-design`, `delivery-gate`, `launch-pricing` | Entregar fatias limpas sem precisar reescrever o primeiro rascunho |
| **Engenheiro de IA e agentes** | `context-budget`, `terse-output`, `model-tiering`, `instruction-craft`, `model-evals`, `semantic-routing`, `workflow-retro` | Gastar menos quota e testar mudanças de prompt/modelo com dados reais |
| **Backend / plataforma / DevOps** | `blast-radius`, `db-migrate`, `pg-tuning`, `container-hardening`, `ci-pipelines`, `gitops-deploy`, `service-telemetry`, `release-lifecycle` | Migrações seguras, deploy imutável por digest e rollback rápido |
| **Segurança / dados regulados** | `security-audit`, `pr-audit`, `supply-chain-audit`, `clinical-data-guard`, `source-verification`, `adversarial-review` | Fronteiras mais firmes, zero PHI/PII em logs/prompts e fontes checadas |
| **Maintainer OSS / redator técnico** | `issue-triage`, `decision-records`, `repo-storytelling`, `natural-prose`, `technical-clarity`, `obsidian-notes`, `obsidian-bases` | Issues bem recortadas, ADRs curtos e docs diretos sem marketing |

---

## Seis Erros Recorrentes de Agentes

Na prática, modelo fraco causa menos dor de cabeça do que esses seis buracos de processo:

| # | Falha Comum | Sintoma Típico | Skills Que Atacam Isso |
| :-: | :--- | :--- | :--- |
| **1** | **Codar antes de fechar escopo** | Pedido vago ignora termos do domínio, chamadores e bordas. O problema só aparece no review. | [`spec-tdd`](skills/01-planning/spec-tdd/SKILL.md), [`blast-radius`](skills/01-planning/blast-radius/SKILL.md), [`decision-records`](skills/01-planning/decision-records/SKILL.md) |
| **2** | **Queimar contexto com ruído** | Reler o repo inteiro, carregar tools ociosas, quebrar cache de prefixo e responder com textão. | [`context-budget`](skills/02-token-economy/context-budget/SKILL.md), [`terse-output`](skills/02-token-economy/terse-output/SKILL.md), [`model-tiering`](skills/02-token-economy/model-tiering/SKILL.md), [`script-first-ops`](skills/02-token-economy/script-first-ops/SKILL.md) |
| **3** | **Over-engineering e loop de remendo** | Wrappers desnecessários e vários patches empilhados em cima do sintoma. | [`minimal-change`](skills/04-implementation/minimal-change/SKILL.md), [`root-cause-debug`](skills/04-implementation/root-cause-debug/SKILL.md), [`safe-refactoring`](skills/04-implementation/safe-refactoring/SKILL.md) |
| **4** | **Declarar pronto sem prova real** | A mesma thread revisa o próprio diff, pula casos negativos e confia em mock fraco. | [`adversarial-review`](skills/03-agent-engineering/adversarial-review/SKILL.md), [`test-harness`](skills/04-implementation/test-harness/SKILL.md), [`delivery-gate`](skills/07-security-quality/delivery-gate/SKILL.md) |
| **5** | **UI genérica e texto artificial** | Grids de cards iguais, excesso de props booleanas, foco quebrado e prosa cheia de clichê. | [`interface-craft`](skills/05-design-ui/interface-craft/SKILL.md), [`a11y-audit`](skills/05-design-ui/a11y-audit/SKILL.md), [`natural-prose`](skills/08-writing-knowledge/natural-prose/SKILL.md), [`repo-storytelling`](skills/08-writing-knowledge/repo-storytelling/SKILL.md) |
| **6** | **Cegueira de segurança e dados** | Texto externo acionando tool privilegiada, CI sem SHA fixo, chave em MCP ou dado sensível em log. | [`security-audit`](skills/07-security-quality/security-audit/SKILL.md), [`pr-audit`](skills/07-security-quality/pr-audit/SKILL.md), [`supply-chain-audit`](skills/07-security-quality/supply-chain-audit/SKILL.md), [`clinical-data-guard`](skills/07-security-quality/clinical-data-guard/SKILL.md) |

---

## Como o Custo em Tokens Realmente Funciona (Metodologia)

Muito repositório de skills solta um número genérico feito por `bytes / 4`. Isso esconde como os clientes realmente carregam cada skill.

Pela [Agent Skills Specification](https://agentskills.io/specification) (*progressive disclosure*), o consumo acontece em **três camadas distintas**:

1. **Tier 1 (sempre carregado no prompt de sistema):** apenas `name` e `description` (mais o caminho em clientes XML) entram em todo turno.
2. **Tier 2 (sob demanda):** o corpo inteiro do `SKILL.md` só entra quando a skill é ativada.
3. **Tier 3 (seletivo):** arquivos em `references/` só abrem se uma etapa apontar para eles (`0` tokens enquanto parados).

### Medição Real das 48 Skills

Todos os números abaixo foram calculados com o tokenizador BPE oficial [`tiktoken`](https://github.com/openai/tiktoken) (`o200k_base`) dentro de [`scripts/validate-skills.py`](scripts/validate-skills.py). Na checagem cruzada com `cl100k_base`, a diferença fica em ~2,6% (`2.951` vs. `3.028` tokens no formato XML).

| Camada | Formato Medido | Total (as 48) | Média / Skill | Faixa | Referência da Spec |
| :--- | :--- | ---: | ---: | ---: | :--- |
| **Tier 1A** | Só `description` crua | `1.125` tok | `23,4` tok | `19–36` tok | N/A |
| **Tier 1B** | Lista compacta (`- name: description\n`) | **`1.366` tok** | **`28,5` tok** | `22–41` tok | Custo fixo baixo |
| **Tier 1C** | Bloco XML Agent Skills (`<skill>...</skill>`) | **`3.028` tok** | **`63,1` tok** | `55–76` tok | ~100 tok / skill |
| **Tier 2** | Corpo completo `SKILL.md` (sob demanda) | `31.498` tok *(nunca carrega tudo junto)* | **`656` tok** | `427–1.123` tok | `< 5.000` tok / skill |

*(Nas tabelas abaixo, **`Índice (tok)`** mostra `Tier 1B / Tier 1C` e **`Corpo`** mostra o `Tier 2` quando a skill é ativada.)*

### Conta Real de Uma Sessão de 20 Turnos (Com Prompt Caching)

Com prefixo de sistema estável, o cache de prompt reduz drasticamente o custo repetido do Tier 1. Pelos multiplicadores do [Anthropic Prompt Caching](https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching) (`1,25×` escrita no turno 1 e `0,1×` leitura nos turnos 2 a 20):

`multiplicador efetivo em 20 turnos = 1,25 + (19 × 0,1) = 3,15×` tokens equivalentes sem cache.

| Cenário (48 skills instaladas, 20 turnos, 2 skills ativadas) | Equivalente Sem Cache |
| :--- | ---: |
| Índice compacto (`1.366 × 3,15`) + 2 corpos médios (`2 × 656`) | **`~5.615` tokens** somando a sessão inteira |
| Índice XML (`3.028 × 3,15`) + 2 corpos médios (`2 × 656`) | **`~10.850` tokens** somando a sessão inteira |
| Sem cache, índice compacto (`1.366 × 20`) + 2 corpos | `~28.632` tokens |

*Observações:* `o200k_base` bate direto com GPT-4o, Codex e família o-series. O tokenizador nativo do Claude costuma variar entre 5% e 15% em inglês; para faturamento exato use `messages.count_tokens`. Descontos de cache da OpenAI variam conforme o modelo. Para reproduzir os números localmente:

```bash
uv run scripts/validate-skills.py --expect-count 48 --skip-harnesses --budget --check-private-leaks
```

---

## Comparativo com Pacotes Grandes

| Critério | `phorde/my-skills` (48) | Pacote Grande Típico (1.000–4.000+) |
| :--- | :--- | :--- |
| **Custo fixo Tier 1** | `1.366` compacto / `3.028` XML tok (`o200k_base`) | Facilmente 15.000–80.000+ tok se carregados juntos |
| **Teto por `SKILL.md`** | `<= 150` linhas / `10 KiB` (média **40,9** linhas, **656** tok) | Sem teto (tutoriais de 300–1.000+ linhas) |
| **Gates automáticos na CI** | YAML estrito, links, orçamento, leak guard e testes | Raramente uniforme |
| **Proveniência** | [`UPSTREAM.json`](UPSTREAM.json) com SHA fixo cobrindo 100% | Cópias misturadas sem rastreio |
| **Instalação multi-harness** | `bunx skills`, Claude Code, Codex, OpenCode, Gemini CLI | Muitas vezes preso a uma ferramenta |
| **Higiene de caminhos privados** | Regex anti-vazamento na CI | Fácil deixar path pessoal vazar |

---

## Ordem do Ciclo de Vida

Os domínios seguem a ordem natural de trabalho em um repositório, do escopo inicial à documentação e ao retorno via retrospectiva:

<div align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/lifecycle-pt-br-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="assets/lifecycle-pt-br-light.svg" />
  <img alt="Ordem do ciclo de vida: 01 Planejamento, 02 Economia de Tokens, 03 Eng. de Agentes, 04 Implementação, 05 Design e UI em paralelo com 06 Backend e Infra, 07 Segurança e Qualidade, 08 Escrita e Conhecimento, com retorno via workflow-retro e ADRs para 01" src="assets/lifecycle-pt-br-light.svg" width="100%" />
</picture>
</div>

---

## Catálogo e Exemplos de Uso (48 Skills)

> **Gatilho:** **User** = chame explicitamente quando quiser. **Model** = entra sozinha pelo contexto. **Both** = funciona dos dois jeitos.
> **Tokens:** **Índice (tok)** = `compacto / XML` por sessão (`o200k_base`). **Corpo** = carregado só na ativação.

---

### <img src="assets/icons/01-planning.svg" width="22" align="absmiddle" alt="" /> `01-planning` · Alinhar Antes de Codar *(6 skills | 156 / 359 tok índice | 637 tok corpo médio)*

| Skill | O Que Faz | Gatilho | Índice (tok) | Corpo |
| :--- | :--- | :-: | ---: | ---: |
| [`spec-tdd`](skills/01-planning/spec-tdd/SKILL.md) | Specs contract-first, termos em `GLOSSARY.md`, spike descartável e fatias | Both | 28 / 61 | 772 tok |
| [`goal-framing`](skills/01-planning/goal-framing/SKILL.md) | Rascunha um `/goal` copiável com critérios objetivos de passagem e parada | User | 28 / 62 | 492 tok |
| [`blast-radius`](skills/01-planning/blast-radius/SKILL.md) | Mapeia chamadores, schemas, CI, testes e docs antes de editar e confere depois | Both | 26 / 59 | 656 tok |
| [`issue-triage`](skills/01-planning/issue-triage/SKILL.md) | Converte bugs e pedidos vagos em tickets reproduzíveis e bem recortados | Both | 25 / 60 | 644 tok |
| [`decision-records`](skills/01-planning/decision-records/SKILL.md) | ADRs curtos com contexto, opções rejeitadas, trade-offs e reversibilidade | Both | 23 / 57 | 593 tok |
| [`launch-pricing`](skills/01-planning/launch-pricing/SKILL.md) | Posicionamento, 2 a 3 planos, margem real e checklist de lançamento | User | 26 / 60 | 663 tok |

<details>
<summary><strong>Exemplos de uso (6 skills de planejamento)</strong></summary>

- **`spec-tdd`**: *"Use `spec-tdd` para montar brief, `GLOSSARY.md` e fatias de retry de webhooks."* Lê o código antes de perguntar, fecha invariantes, roda spike descartável se o fluxo de estados estiver incerto e implementa fatia a fatia (red para green).
- **`goal-framing`**: *"Transforme esta migração longa em um `/goal` claro."* Pergunta se quer refinar via popup, define checagens e limites de rollback e entrega um bloco `/goal` pronto para colar sem executar sozinho.
- **`blast-radius`**: *"Rode `blast-radius` antes de renomear `tenantId` para `workspaceId`."* Mapeia chamadores, schemas, caches, fixtures, CI e docs em tabela, alerta sobre mudanças irreversíveis e confere zero sobras no final.
- **`issue-triage`**: *"Faça `issue-triage` na issue #142 antes de codar."* Checa duplicatas, reproduz localmente, define severidade (`P0` a `P3`) e devolve um ticket enxuto com non-goals e critérios testáveis.
- **`decision-records`**: *"Escreva um ADR com `decision-records` comparando SQLite WAL e Postgres aqui."* Cria `docs/adr/0004-storage-engine.md` com contexto, restrições reais, consequências e reversibilidade.
- **`launch-pricing`**: *"Defina planos para minha ferramenta de monitoramento CLI com `launch-pricing`."* Resume posicionamento em 4 linhas, escolhe uma métrica de valor, checa margem de LLM/infra e gera checklist de 7 pontos.

</details>

---

### <img src="assets/icons/02-token-economy.svg" width="22" align="absmiddle" alt="" /> `02-token-economy` · Gastar Menos Token por Tarefa *(6 skills | 161 / 374 tok índice | 656 tok corpo médio)*

| Skill | O Que Faz | Gatilho | Índice (tok) | Corpo |
| :--- | :--- | :-: | ---: | ---: |
| [`context-budget`](skills/02-token-economy/context-budget/SKILL.md) | Leituras por faixa, cache de prefixo estável e offload local opcional | Model | 28 / 62 | 743 tok |
| [`terse-output`](skills/02-token-economy/terse-output/SKILL.md) | Respostas curtas opt-in sem enrolação, mantendo código e evidência exatos | User | 26 / 63 | 675 tok |
| [`session-handoff`](skills/02-token-economy/session-handoff/SKILL.md) | Nota de passagem sem perdas para continuar em outra sessão limpa | User | 25 / 60 | 610 tok |
| [`repo-atlas`](skills/02-token-economy/repo-atlas/SKILL.md) | Atlas `codemap.md` incremental para repositórios grandes | Both | 25 / 61 | 590 tok |
| [`model-tiering`](skills/02-token-economy/model-tiering/SKILL.md) | Roteia tarefas entre scripts, modelos rápidos, padrão e fronteira | Both | 29 / 64 | 637 tok |
| [`script-first-ops`](skills/02-token-economy/script-first-ops/SKILL.md) | Troca tarefas repetitivas de LLM por scripts Python, SQLite ou Typst | Both | 28 / 64 | 681 tok |

<details>
<summary><strong>Exemplos de uso (6 skills de economia de tokens)</strong></summary>

- **`context-budget`**: *"Esta conversa está ficando cara; aplique `context-budget`."* Passa a ler só faixas de linha, preserva a ordem fixa do prefixo para cache e delega arquivos >350 linhas quando houver leitor CLI barato configurado.
- **`terse-output`**: *"Use `terse-output` nesta rodada de debug."* Corta saudações e explicações óbvias: `Causa: config.yaml:14. Fix: timeout 5s -> 30s. Check: pytest -> exit=0 (18 passed).`
- **`session-handoff`**: *"Gere um `session-handoff` antes de eu abrir outra thread."* Checa `git status`, lista commits, itens prontos, tentativas falhas a não repetir, verificações e próximo comando exato sem segredos.
- **`repo-atlas`**: *"Gere um `repo-atlas` de `src/`."* Roda `bun skills/02-token-economy/repo-atlas/scripts/codemap.mjs init`, cria mapas curtos e aponta para eles no `AGENTS.md`.
- **`model-tiering`**: *"Distribua este backlog com `model-tiering`."* Manda lint/parsing para scripts (Tier 0), resumos em lote para modelo rápido (Tier 1), features para Tier 2 e revisão de segurança/arquitetura para Tier 3.
- **`script-first-ops`**: *"Pare de validar frontmatter na mão; use `script-first-ops`."* Cria script Python PEP 723 (`uv run`) determinístico com testes e exit codes claros.

</details>

---

### <img src="assets/icons/03-agent-engineering.svg" width="22" align="absmiddle" alt="" /> `03-agent-engineering` · Fluxos de Agentes Confiáveis *(6 skills | 154 / 361 tok índice | 619 tok corpo médio)*

| Skill | O Que Faz | Gatilho | Índice (tok) | Corpo |
| :--- | :--- | :-: | ---: | ---: |
| [`instruction-craft`](skills/03-agent-engineering/instruction-craft/SKILL.md) | Cria e audita `SKILL.md` e `AGENTS.md` curtos com blocos `<important if>` | Both | 30 / 65 | 657 tok |
| [`model-evals`](skills/03-agent-engineering/model-evals/SKILL.md) | Evals de regressão comparando prompts, skills e modelos com métricas reais | Both | 27 / 61 | 638 tok |
| [`workflow-retro`](skills/03-agent-engineering/workflow-retro/SKILL.md) | Revisa sessões passadas e ranqueia ajustes em lint, script, glossário ou skill | User | 26 / 61 | 570 tok |
| [`semantic-routing`](skills/03-agent-engineering/semantic-routing/SKILL.md) | Classificadores de escolha fechada com abstenção, holdout e fail-closed | Both | 24 / 58 | 623 tok |
| [`worktrees`](skills/03-agent-engineering/worktrees/SKILL.md) | Isola escrita paralela em Git worktrees (avisa sobre cota compartilhada) | Both | 22 / 55 | 529 tok |
| [`adversarial-review`](skills/03-agent-engineering/adversarial-review/SKILL.md) | Crítico em contexto limpo e família diferente separado de quem codou | Both | 25 / 61 | 699 tok |

<details>
<summary><strong>Exemplos de uso (6 skills de engenharia de agentes)</strong></summary>

- **`instruction-craft`**: *"Audite o `AGENTS.md` com `instruction-craft` e corte excesso."* Remove frases genéricas, põe regras críticas em `<important if="...">` e troca lembretes em prosa por links para checagens executáveis.
- **`model-evals`**: *"Use `model-evals` para testar se um modelo mais barato dá conta da triagem."* Congela 20 casos reais com split holdout, avalia de forma determinística primeiro, mede `pass@1`, tokens e latência e barra regressões de segurança.
- **`workflow-retro`**: *"Rode `workflow-retro` para entender por que esta correção levou cinco tentativas."* Traz até cinco melhorias ranqueadas priorizando lint e scripts antes de escrever mais regras em prosa.
- **`semantic-routing`**: *"Desenhe um classificador com `semantic-routing` para urgência de suporte."* Define rótulos claros, caminho `escalate`, shadow mode e comparação com baseline por regras.
- **`worktrees`**: *"Separe estas duas correções independentes com `worktrees`."* Garante paths disjuntos, não copia `.env` e alerta que workers em paralelo dividem a mesma janela de rate limit.
- **`adversarial-review`**: *"Rode `adversarial-review` no diff de autenticação."* Manda pacote neutro (diff e invariantes, sem narrativa da thread) para um revisor de outra família procurar falhas `Blocker` e `Major`.

</details>

---

### <img src="assets/icons/04-implementation.svg" width="22" align="absmiddle" alt="" /> `04-implementation` · Menos Código, Menos Bug *(4 skills | 106 / 241 tok índice | 610 tok corpo médio)*

| Skill | O Que Faz | Gatilho | Índice (tok) | Corpo |
| :--- | :--- | :-: | ---: | ---: |
| [`minimal-change`](skills/04-implementation/minimal-change/SKILL.md) | Reuso primeiro, menor diff completo, pure core/I-O shell, tags `shortcut:` | Model | 28 / 61 | 774 tok |
| [`root-cause-debug`](skills/04-implementation/root-cause-debug/SKILL.md) | Repro mínimo, uma hipótese por vez e pausa após 2 ou 3 tentativas falhas | Both | 26 / 61 | 488 tok |
| [`safe-refactoring`](skills/04-implementation/safe-refactoring/SKILL.md) | Refactors estruturais protegidos por testes de caracterização antes de editar | Both | 28 / 62 | 566 tok |
| [`test-harness`](skills/04-implementation/test-harness/SKILL.md) | Testes unitários, integração e contrato sem mocks frágeis | Both | 24 / 57 | 614 tok |

<details>
<summary><strong>Exemplos de uso (4 skills de implementação)</strong></summary>

- **`minimal-change`**: *"Corrija a paginação usando `minimal-change`."* Reaproveita helpers existentes, evita wrappers especulativos, valida bordas, marca atalhos com `# shortcut:` e roda `scripts/engineering-db-gate.py`.
- **`root-cause-debug`**: *"Os testes de webhook oscilam na CI; use `root-cause-debug`."* Acha o primeiro estado inválido, testa uma hipótese por vez, para após 2 ou 3 remendos falhos em vez de queimar quota e corrige a invariante na origem.
- **`safe-refactoring`**: *"Enxugue estes quatro wrappers intermediários com `safe-refactoring`."* Cria testes fixando o comportamento atual primeiro, simplifica em passos curtos e preserva o contrato público.
- **`test-harness`**: *"Cubra idempotência de cobrança com `test-harness`."* Exercita constraints reais de SQLite/Postgres pela borda pública, cobre duplicata/retry/erro e evita `sleep()` aleatório.

</details>

---

### <img src="assets/icons/05-design-ui.svg" width="22" align="absmiddle" alt="" /> `05-design-ui` · Interfaces Que Funcionam Bem *(5 skills | 148 / 317 tok índice | 722 tok corpo médio)*

| Skill | O Que Faz | Gatilho | Índice (tok) | Corpo |
| :--- | :--- | :-: | ---: | ---: |
| [`interface-craft`](skills/05-design-ui/interface-craft/SKILL.md) | Tokens versionados, composição limpa de componentes e estados explícitos | Both | 27 / 60 | 874 tok |
| [`a11y-audit`](skills/05-design-ui/a11y-audit/SKILL.md) | Auditoria WCAG 2.2 AA com `axe-core` e `pa11y`, teclado, leitor de tela e contraste | Both | 37 / 71 | 757 tok |
| [`perf-audit`](skills/05-design-ui/perf-audit/SKILL.md) | Medição primeiro: CWV (`LCP`, `INP`, `CLS`), waterfalls React/Next e N+1 | Both | 32 / 66 | 771 tok |
| [`interactive-explainers`](skills/05-design-ui/interactive-explainers/SKILL.md) | Texto com gráficos, diagramas, simulações e áudio acessíveis | Both | 26 / 61 | 692 tok |
| [`agent-browser`](skills/05-design-ui/agent-browser/SKILL.md) | CLI headless CDP rápida para E2E, formulários e screenshots | Both | 26 / 59 | 517 tok |

<details>
<summary><strong>Exemplos de uso (5 skills de design e UI)</strong></summary>

- **`interface-craft`**: *"Refaça a tela de faturamento com `interface-craft`."* Abre com plano de 4 linhas (modo `Operate`, tokens, escala tipográfica, foco), evita `<Card isCompact hasBorder />`, trata estados vazios/erro/loading e revisa mobile e modo escuro.
- **`a11y-audit`**: *"Rode `a11y-audit` em `http://localhost:3000/checkout`."* Executa `bunx @axe-core/cli` e `pa11y` pinados, testa retorno de foco, contraste `4.5:1` / `3:1`, alvos `24x24` px e corrige com HTML nativo.
- **`perf-audit`**: *"O painel está lento; perfile com `perf-audit`."* Mede baseline, ataca um único gargalo (N+1 ou waterfall), descarta mudança dentro do ruído e trava orçamento na CI.
- **`interactive-explainers`**: *"Explique taxas compostas com um exemplo interativo via `interactive-explainers`."* Separa cálculo da renderização, entrega fallback estático acessível, teclado, reset e `prefers-reduced-motion`.
- **`agent-browser`**: *"Teste o cadastro e salve screenshots de erro com `agent-browser`."* Carrega `skills get core`, interage por refs `@eN` compactas da árvore de acessibilidade e registra as evidências.

</details>

---

### <img src="assets/icons/06-backend-infra.svg" width="22" align="absmiddle" alt="" /> `06-backend-infra` · APIs, Banco e Produção *(10 skills | 299 / 653 tok índice | 661 tok corpo médio)*

| Skill | O Que Faz | Gatilho | Índice (tok) | Corpo |
| :--- | :--- | :-: | ---: | ---: |
| [`api-design`](skills/06-backend-infra/api-design/SKILL.md) | REST/GraphQL contract-first, erros uniformes, paginação e idempotência atômica | Both | 27 / 61 | 697 tok |
| [`db-design`](skills/06-backend-infra/db-design/SKILL.md) | Modelagem 3NF, ACID, tipos exatos, Postgres/SQLite WAL+FTS5/Redis e backups | Both | 31 / 65 | 723 tok |
| [`db-migrate`](skills/06-backend-infra/db-migrate/SKILL.md) | DDL sem downtime (expand-contract), índices concorrentes e backfill em lote | Both | 27 / 62 | 661 tok |
| [`pg-tuning`](skills/06-backend-infra/pg-tuning/SKILL.md) | Planos `EXPLAIN`, RLS, locks, `pgvector` e regras de pooling no PostgreSQL | Both | 32 / 69 | 565 tok |
| [`mcp-builder`](skills/06-backend-infra/mcp-builder/SKILL.md) | Cria, testa e avalia servidores MCP em TypeScript v2 ou Python | Both | 30 / 65 | 597 tok |
| [`container-hardening`](skills/06-backend-infra/container-hardening/SKILL.md) | Dockerfiles multi-stage, digests, non-root, FS read-only e limites OOM | Both | 30 / 66 | 777 tok |
| [`ci-pipelines`](skills/06-backend-infra/ci-pipelines/SKILL.md) | GitHub Actions rápido com SHA fixo, permissão mínima e cache seguro | Both | 29 / 65 | 701 tok |
| [`gitops-deploy`](skills/06-backend-infra/gitops-deploy/SKILL.md) | Deploy imutável `@sha256`, proxy seguro, rollback e wizard bash interativo | Both | 29 / 65 | 671 tok |
| [`service-telemetry`](skills/06-backend-infra/service-telemetry/SKILL.md) | Logs estruturados redigidos, SLOs, canário pós-deploy e postmortem sem culpa | Both | 34 / 69 | 660 tok |
| [`release-lifecycle`](skills/06-backend-infra/release-lifecycle/SKILL.md) | Semver, changelogs, janela de depreciação e smoke test em ambiente limpo | Both | 30 / 66 | 561 tok |

<details>
<summary><strong>Exemplos de uso (10 skills de backend e infra)</strong></summary>

- **`api-design`**: *"Projete `POST /api/invoices` com `api-design`."* Define schemas tipados, `{ error: { code, message } }`, paginação keyset e `Idempotency-Key` atômica por constraint única.
- **`db-design`**: *"Modele tabelas de ledger usando `db-design`."* Usa `numeric(18, 4)` para dinheiro, `timestamptz` UTC, transações curtas, ordem certa de índice B-tree e backup checado (`PRAGMA quick_check` ou `pg_restore`).
- **`db-migrate`**: *"Separe `users.full_name` sem downtime com `db-migrate`."* Faz expand (colunas nulas + dual write), backfill em lotes de 1.000 e contract depois, usando `CREATE INDEX CONCURRENTLY` e `lock_timeout` curto.
- **`pg-tuning`**: *"Por que este relatório no Postgres leva 4s? Investigue com `pg-tuning`."* Analisa `EXPLAIN (ANALYZE, BUFFERS)`, puxa apenas as regras `query-*` / `security-*` / `conn-*` aplicáveis e mede o antes/depois.
- **`mcp-builder`**: *"Monte um MCP read-only de releases do GitHub com `mcp-builder`."* Usa TypeScript v2 (`@modelcontextprotocol/server`), pagina respostas, marca `readOnlyHint: true` e testa no `bunx @modelcontextprotocol/inspector`.
- **`container-hardening`**: *"Endureça este Dockerfile e Compose com `container-hardening`."* Aplica multi-stage, `@sha256`, UID `10001`, `read_only: true`, `cap_drop: ["ALL"]`, `mem_limit`, rede interna e `/health`.
- **`ci-pipelines`**: *"Audite `.github/workflows/ci.yml` com `ci-pipelines`."* Fixa `permissions: contents: read`, SHAs de 40 caracteres, cancelamento de runs antigas, remove risco de `pull_request_target` e roda checagens baratas antes.
- **`gitops-deploy`**: *"Prepare deploy imutável e onboarding com `gitops-deploy`."* Publica via digest `@sha256` com rollback pronto e gera `setup-wizard.sh` interativo para DNS/OAuth manuais.
- **`service-telemetry`**: *"Confira o último deploy com `service-telemetry`."* Bate em `/health/ready`, exercita rotas críticas/SSE, lê os últimos 5 minutos de logs estruturados redigidos e traz template de postmortem sem culpa em quedas.
- **`release-lifecycle`**: *"Corte a `v2.0.0` usando `release-lifecycle`."* Escreve changelog voltado ao usuário, confere janela de depreciação, testa em ambiente limpo e registra nota de rollback.

</details>

---

### <img src="assets/icons/07-security-quality.svg" width="22" align="absmiddle" alt="" /> `07-security-quality` · Segurança e Gates Reais *(5 skills | 165 / 335 tok índice | 715 tok corpo médio)*

| Skill | O Que Faz | Gatilho | Índice (tok) | Corpo |
| :--- | :--- | :-: | ---: | ---: |
| [`security-audit`](skills/07-security-quality/security-audit/SKILL.md) | Threat model e auditoria em 12 domínios: código, CI, agentes e MCP | Both | 32 / 65 | 837 tok |
| [`pr-audit`](skills/07-security-quality/pr-audit/SKILL.md) | Review hostil-safe de PR: claim ledger, resumo visual, risco e deps | Both | 33 / 66 | 1.123 tok |
| [`supply-chain-audit`](skills/07-security-quality/supply-chain-audit/SKILL.md) | Barra typosquats, origens suspeitas, install hooks e drift de lockfile | Both | 32 / 67 | 427 tok |
| [`clinical-data-guard`](skills/07-security-quality/clinical-data-guard/SKILL.md) | Limites HIPAA/LGPD/GDPR para PHI/PII, RLS, auditoria e cálculo clínico | Both | 41 / 76 | 738 tok |
| [`delivery-gate`](skills/07-security-quality/delivery-gate/SKILL.md) | Checagens ponta a ponta nos entry points reais antes de encerrar | Both | 27 / 61 | 451 tok |

<details>
<summary><strong>Exemplos de uso (5 skills de segurança e qualidade)</strong></summary>

- **`security-audit`**: *"Rode `security-audit` nos webhooks e na config de MCP."* Executa `scripts/security-surface.sh`, trata código/PR como dado não confiável, caça prompt-injection e segredos em texto plano e lista risco residual.
- **`pr-audit`**: *"Revise o PR #84 com `pr-audit` antes do merge."* Fixa `HEAD_SHA` antes do checkout, confronta cada afirmação com prova, abre com resumo visual e risco de reversibilidade e usa fast-path para bumps limpos.
- **`supply-chain-audit`**: *"Confira este upgrade de `bun.lock` com `supply-chain-audit`."* Revisa origem, scripts transitivos de instalação e checksums de binários nativos com `--ignore-scripts`.
- **`clinical-data-guard`**: *"Audite a API de cadastro clínico com `clinical-data-guard`."* Garante zero PHI em URLs/logs/prompts externos, testa RLS entre tenants, checa log append-only e valida cálculo decimal exato.
- **`delivery-gate`**: *"Execute `delivery-gate` antes de dar a tarefa como pronta."* Lista o que precisa provar, roda `verify:all`/build/E2E com fixtures sintéticas, registra exit codes e bloqueia se algum gate obrigatório foi pulado.

</details>

---

### <img src="assets/icons/08-writing-knowledge.svg" width="22" align="absmiddle" alt="" /> `08-writing-knowledge` · Docs Claros, Pesquisa e PKM *(6 skills | 177 / 388 tok índice | 631 tok corpo médio)*

| Skill | O Que Faz | Gatilho | Índice (tok) | Corpo |
| :--- | :--- | :-: | ---: | ---: |
| [`technical-clarity`](skills/08-writing-knowledge/technical-clarity/SKILL.md) | Runbooks curtos ASD-STE100 (~80%), voz ativa e taxonomia de 6 estados | Both | 31 / 67 | 616 tok |
| [`natural-prose`](skills/08-writing-knowledge/natural-prose/SKILL.md) | Limpa vícios de IA, hype e enchimento preservando todos os fatos técnicos | User | 25 / 60 | 571 tok |
| [`source-verification`](skills/08-writing-knowledge/source-verification/SKILL.md) | Pesquisa em fontes primárias, fact-check adversarial e fato vs. inferência | Both | 26 / 60 | 581 tok |
| [`repo-storytelling`](skills/08-writing-knowledge/repo-storytelling/SKILL.md) | READMEs claros com demos reais, diagramas, quickstarts e escopo honesto | User | 28 / 63 | 589 tok |
| [`obsidian-notes`](skills/08-writing-knowledge/obsidian-notes/SKILL.md) | Obsidian Flavored Markdown válido (wikilinks, embeds, callouts, properties) | Both | 32 / 68 | 698 tok |
| [`obsidian-bases`](skills/08-writing-knowledge/obsidian-bases/SKILL.md) | Views `.base` em tabela, cards, lista e kanban com fórmulas e resumos | Both | 35 / 70 | 729 tok |

<details>
<summary><strong>Exemplos de uso (6 skills de escrita e conhecimento)</strong></summary>

- **`technical-clarity`**: *"Enxugue este runbook de incidente com `technical-clarity`."* Corta frases para 15 a 25 palavras, põe verbos no imperativo, mantém identificadores canônicos e usa a taxonomia de 6 estados.
- **`natural-prose`**: *"Revise este post de release com `natural-prose`."* Apaga aberturas clichês e adjetivos inflados, varia o ritmo e preserva números, ressalvas e links.
- **`source-verification`**: *"Cheque estas seis afirmações sobre HTTP/3 e TLS 1.3 com `source-verification`."* Busca RFCs e erratas tentando falsificar primeiro e marca cada item como `Verificado`, `Inferência` ou `Não verificado`.
- **`repo-storytelling`**: *"Reescreva o README da minha CLI com `repo-storytelling`."* Organiza hero claro/escuro, instalação em 1 linha, GIF real, tabela de falhas, Mermaid vertical, blocos `<details>` e non-goals honestos.
- **`obsidian-notes`**: *"Crie uma nota de arquitetura com `obsidian-notes`."* Escreve properties YAML válidas, escapa pipes em tabelas (`[[Nota\|Alias]]`), cria callouts dobráveis e linka pelo nome do arquivo.
- **`obsidian-bases`**: *"Monte uma view kanban `.base` de projetos ativos com `obsidian-bases`."* Usa prefixo `note.`, fórmulas `Duration` seguras com `.days.round(0)`, ordenação `ASC`/`DESC` e YAML bem citado.

</details>

---

## Início Rápido

Escolha **um** método por agente para não duplicar skills carregadas.

<details open>
<summary><strong>Qualquer Agente: <code>bunx skills</code> (arquivos editáveis)</strong></summary>

```bash
bunx skills add phorde/my-skills
bunx skills add phorde/my-skills -a claude-code

# alternativa com npm
npx skills add phorde/my-skills
```

</details>

<details>
<summary><strong>Claude Code (plugin marketplace)</strong></summary>

```bash
claude plugin marketplace add phorde/my-skills
claude plugin install my-skills@phorde-skills
```

</details>

<details>
<summary><strong>Codex CLI (manifesto de plugin)</strong></summary>

```bash
codex plugin marketplace add phorde/my-skills
codex plugin add my-skills@phorde-skills
```

</details>

<details>
<summary><strong>Clone Local + Symlinks (validado em CI)</strong></summary>

```bash
git clone https://github.com/phorde/my-skills.git ~/projects/skills
cd ~/projects/skills

# Valida as 48 skills, contagem real via tiktoken e zero vazamentos
uv run scripts/validate-skills.py --expect-count 48 --skip-harnesses --budget --check-private-leaks

# Python 3 direto (instale pyyaml e tiktoken para contagem BPE exata)
python3 -B scripts/validate-skills.py --expect-count 48 --skip-harnesses --budget --check-private-leaks

# Sincroniza symlinks configurados em catalog.yaml
uv run scripts/validate-skills.py --sync-links
```

</details>

<details>
<summary><strong>Perfis de Menor Privilégio no OpenCode</strong></summary>

O [`catalog.yaml`](catalog.yaml) já traz allowlists `opencode_profiles` (`explorer`, `implementer`, `reviewer`, `designer`) para cada papel ver apenas as skills necessárias. Use junto com `scripts/opencode/skill-origin/` para garantir origem aprovada.

</details>

---

## O Que Fica de Fora

Manter o catálogo enxuto exige dizer não. Os critérios completos estão em [`SCOPE.md`](SCOPE.md).

| Categoria Excluída | Motivo |
| :--- | :--- |
| **Centenas de wrappers de APIs SaaS** | Cabem melhor em servidores MCP ou plugins de fornecedor, não em prompts sempre ativos. |
| **Frameworks pesados de processo** | Etapas rígidas demais escondem bugs simples e encarecem cada sessão. |
| **Tutoriais passageiros de framework** | Envelhecem rápido e enterram hábitos duráveis de engenharia. |
| **Cópias literais de terceiros** | Tudo aqui segue o mesmo formato curto; upstreams reais ficam fixados por SHA em [`UPSTREAM.json`](UPSTREAM.json). |
| **Runbooks privados de servidor** | Hosts, domínios internos e credenciais ficam em um overlay local fora do Git. |

---

## Adaptando ao Seu Workflow

Cinco ajustes simples deixam o repositório ajustado ao seu time sem complicar merges futuros:

1. **Crie um `GLOSSARY.md` e mantenha o `AGENTS.md` curto.**
   Liste termos exatos do domínio e sinônimos proibidos no `GLOSSARY.md` (`spec-tdd`) e mantenha o `AGENTS.md` abaixo de 120 linhas (`instruction-craft`). Vocabulário consistente reduz ruído em todo turno.
2. **Separe fluxos privados em um overlay local.**
   Deixe este clone limpo como upstream público. Guarde deploys internos, domínios ou rotinas pessoais em `~/.config/<time>-skills-overlay/skills/` e junte os dois caminhos só nos symlinks locais.
3. **Libere só o recorte de cada agente.**
   Quem trabalha solo pode montar as 48 skills (1.366 compacto / 3.028 XML tokens). Em times multi-agente, use as allowlists `explorer`, `implementer`, `reviewer` e `designer` do `catalog.yaml`.
4. **Ajuste os limites da CI no seu fork.**
   Mude `--max-lines`, `--max-bytes`, `--max-desc-bytes` e `--deny-pattern` em [`scripts/validate-skills.py`](scripts/validate-skills.py) para refletir o teto e os termos internos da sua organização.
5. **Faça uma poda mensal com `workflow-retro`.**
   Observe o que realmente evitou bug ou retry. Transforme regras mecânicas em lint ou script (`script-first-ops`) e apague o que ninguém chama.

---

## Contribuição e Créditos

- **Estrela no GitHub:** se isso economizar tokens ou evitar uma refatoração chata, uma ⭐ ajuda mais gente a achar o projeto.
- **Propor skill:** abra uma issue com [Propose a Skill](.github/ISSUE_TEMPLATE/propose-skill.md), descrevendo a falha real observada.
- **Abrir PR:** siga [`CONTRIBUTING.md`](CONTRIBUTING.md) com `validate-skills.py --budget --check-private-leaks` e `unittest` passando.
- **Traduções:** PRs mantendo [`README.md`](README.md), `README.pt-BR.md` e [`README.zh-CN.md`](README.zh-CN.md) alinhados são bem-vindos.
- **Créditos:** upstreams curados e influências conceituais ficam documentados em [`UPSTREAM.json`](UPSTREAM.json).

<div align="center">
  <br />
  <sub><a href="LICENSE">Licença MIT</a>. Skills adaptadas de upstream mantêm a licença indicada no próprio frontmatter.</sub>
</div>
