---
type: architecture
title: Arquitetura da LLM Wiki
description: Camadas, fronteiras de acesso e componentes da base de 
  conhecimento.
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
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# Arquitetura da LLM Wiki

## Objetivo

A Wiki é uma base acadêmica privada, persistente e versionada. O agente de IA transforma fontes em páginas interligadas; a consulta posterior usa o conhecimento registrado. A aplicação Tatu Wallet é independente desta Wiki. Não há servidor de IA, banco vetorial, chatbot próprio ou treinamento de modelo neste projeto.

## Componentes e fronteiras

| Componente | Responsabilidade |
|---|---|
| raw/ | Fontes locais originais, não versionadas |
| AGENTS.md | Regras de ingestão, consulta e manutenção |
| SECURITY.md | Política de acesso e proteção de informações |
| SOURCES.md | Catálogo de fontes e identificadores |
| wiki/ | Bundle OKF adotado: Markdown, YAML e relações |
| docs/ | Evidências de avaliação, fora do bundle |
| scripts/ | Validação local determinística |
| Git / GitHub privado | Versionamento e colaboração autorizada |
| Obsidian | Navegação local e visualização das relações |

```mermaid
flowchart TD
    A[Fontes locais] --> B[Seleção e revisão humana]
    B --> C[Agente de IA autorizado]
    R[Instruções e política] --> C
    C --> D[Wiki Markdown e YAML]
    D --> E[Consulta por pessoas e IA]
    D --> F[Validador Python local]
    F --> G[Revisão antes do commit]
    G --> H[GitHub privado]
    D --> I[Obsidian local]
```

O fluxo representa a arquitetura adotada, não um pipeline executável. O acesso do agente deve ser limitado tecnicamente aos materiais autorizados; regras textuais e `.gitignore` não são isolamento de segurança. A pasta de originais não precisa ser entregue ao agente para consultas.

## Operações

- [INGEST: ingestão](knowledge-ingestion.md).
- [QUERY: consulta](knowledge-retrieval.md).
- [LINT: validação](knowledge-validation.md).
- [Decisões arquiteturais](architectural-decisions.md).

A raiz de navegação é o [índice da Wiki](../index.md); o [histórico](../log.md) registra operações e alterações.
