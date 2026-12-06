---
type: concept
title: Embedding e referencing
description: Critérios de incorporação e referência entre documentos.
tags:
- mongodb
- nosql
sources:
- id: SRC-005
  resource: /sources/mongodb-slides.md
  title: SRC-005, páginas 18–21
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# Embedding e referencing

## Embedding

Incorporar dados no mesmo documento favorece leitura conjunta, simplicidade, atualização conjunta e arquivamento em conjunto. Exemplo fictício: módulos pequenos dentro de um curso.

## Referencing

Guardar documentos separados e relacioná-los por identificadores favorece entidades independentes, cardinalidade alta, crescimento não limitado e atualizações em momentos distintos. Também evita duplicação difícil de manter.

## Trade-offs

| Critério | Embedding | Referencing |
|---|---|---|
| Leitura conjunta | Favorecido | Pode exigir consultas adicionais |
| Crescimento ilimitado | Desfavorável | Favorecido |
| Ciclo de vida independente | Desfavorável | Favorecido |

Não existe escolha universal. Analise o [workload](workload.md). A atomicidade de uma operação sobre um documento não equivale à atomicidade entre documentos (complemento técnico).

Veja a [aplicação no laboratório](../laboratories/lab-02-nosql.md).

## Fontes

- [SRC-005](../sources/mongodb-slides.md), páginas 18–21.
