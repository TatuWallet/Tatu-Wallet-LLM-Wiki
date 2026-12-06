---
type: architecture
title: Registro de decisões arquiteturais
description: Decisões adotadas na Wiki e lições técnicas do projeto acadêmico.
tags:
- architecture
- tatu-wallet
sources:
- id: SRC-002
  resource: https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
  title: LLM Wiki — referência metodológica registrada no projeto
- id: SRC-003
  resource: 
    https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md
  title: OKF v0.3 — referência adotada pelo projeto
- id: SRC-001
  resource: /sources/relatorio-bd2.md
  title: Relatório Final de Banco de Dados II, páginas 2–12
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# Registro de decisões arquiteturais

## Decisões da Wiki

Este registro consolida decisões tomadas durante a construção; não substitui aprovação do grupo para mudanças na infraestrutura do produto.

| ID | Decisão | Justificativa e consequência |
|---|---|---|
| ADR-001 | GitHub privado e originais locais | Colaboração controlada; compartilhar fontes apenas com autorização |
| ADR-002 | Markdown e YAML, bundle em wiki/ | Portabilidade entre agentes e Obsidian; exige índices e manutenção de links |
| ADR-003 | Proveniência por fontes | Distinguir teoria, relato e verificação; acrescenta responsabilidade de revisão |
| ADR-004 | Ingestão assistida por IA, incremental | Atualizar conhecimento acumulado; revisão humana é necessária |
| ADR-005 | LINT determinístico em Python | Verificação local repetível; não substitui avaliação semântica |
| ADR-006 | Evidências em docs/ | Separar documentação de avaliação do bundle de conhecimento |
| ADR-007 | Minimização de informações internas | Evitar exposição desnecessária; a Wiki não representa inventário de produção |

## Lições arquiteturais dos laboratórios

- [RLS](../concepts/row-level-security.md): defesa em profundidade, respeitando os limites de privilégios.
- [Embedding e referencing](../concepts/embedding-referencing.md): modelagem conforme acesso e crescimento dos dados.
- [Escalabilidade](../concepts/database-scalability.md): medir antes de aumentar complexidade.
- [Cache Aside](../concepts/cache-aside.md): otimização com falhas e expiração consideradas.
- [Consistência entre banco e bucket](../concepts/object-storage-consistency.md): reconhecer falhas parciais.
- [Bloqueio otimista](../concepts/optimistic-locking.md): detectar concorrência por versão, sem presumir garantias distribuídas.

As lições representam conhecimento estudado ou práticas relatadas. Nenhuma alteração no produto é proposta como já executada. Ver [arquitetura da Wiki](llm-wiki-architecture.md) e [visão do Tatu Wallet](tatu-wallet-overview.md).
