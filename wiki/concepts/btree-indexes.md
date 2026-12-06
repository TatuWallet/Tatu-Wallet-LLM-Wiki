---
type: concept
title: Índices B-tree
description: Estruturas ordenadas para localizar registros com menos trabalho.
tags:
- database
- scalability
sources:
- id: SRC-006
  resource: /sources/database-scaling-slides.md
  title: SRC-006, páginas 8
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# Índices B-tree

## Funcionamento

Um índice B-tree organiza chaves de modo a facilitar buscas por igualdade e intervalos. Sem um índice adequado, uma consulta pode percorrer a tabela. Com um índice, o planejador pode localizar registros candidatos com menos leituras.

## Exemplo didático (não executado)

```sql
CREATE INDEX idx_catalogo_codigo ON catalogo (codigo);
EXPLAIN SELECT * FROM catalogo WHERE codigo = 'ITEM-01';
```

O exemplo pressupõe uma tabela fictícia existente. O planejador pode preferir varredura sequencial quando ela é mais barata; o índice não garante ganho em toda consulta. Essa ressalva é complemento técnico.

## Custos

Índices ocupam armazenamento e precisam ser mantidos durante escritas. Compare planos e métricas com cargas representativas, sem assumir que tempos ilustrativos dos slides se repetem no projeto.

## Relações

- [Escalabilidade](database-scalability.md).
- [Workload](workload.md).
- [Particionamento](table-partitioning.md).

## Fontes

- [SRC-006 — Slides de escalabilidade](../sources/database-scaling-slides.md), páginas 8.
