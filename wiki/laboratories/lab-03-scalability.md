---
type: laboratory
title: Laboratório 03 — Escalabilidade
description: Pesquisa acadêmica sobre estratégias progressivas de escala.
tags:
- laboratory
- scalability
sources:
- id: SRC-001
  resource: /sources/relatorio-bd2.md
  title: SRC-001, páginas 7–8
- id: SRC-006
  resource: /sources/database-scaling-slides.md
  title: SRC-006, páginas 2–21
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# Laboratório 03 — Escalabilidade

## Objetivo

Investigar como evoluir um banco relacional a partir de gargalos medidos, considerando custo e complexidade.

## Atividade relatada

O grupo realizou pesquisa e preparou uma apresentação, consultando material da disciplina, documentação PostgreSQL, literatura de sistemas intensivos em dados e o caso histórico de engenharia do Instagram. O relatório menciona PgBouncer, comparação entre planos de consulta e distribuição de dados com shards lógicos. Esses exemplos são referências estudadas, não medições próprias verificadas nesta Wiki.

## Conhecimentos estudados

- [Escalabilidade e diagnóstico](../concepts/database-scalability.md)
- [Escala vertical e horizontal](../concepts/scaling-strategies.md)
- [Connection pooling](../concepts/connection-pooling.md)
- [Índices B-tree](../concepts/btree-indexes.md)
- [Cache](../concepts/database-caching.md)
- [Réplicas](../concepts/read-replicas.md)
- [Sharding](../concepts/sharding.md)
- [Particionamento](../concepts/table-partitioning.md)
- [Processamento assíncrono](../concepts/async-processing.md)
- [Persistência poliglota](../concepts/polyglot-persistence.md)

## Conclusão e estado

O aprendizado relatado é adotar soluções proporcionais aos gargalos. Não há evidência neste material de implantação de réplicas, shards ou benchmarks no Tatu Wallet durante este laboratório. Aplicações futuras devem ser avaliadas por métricas reais.

A apresentação e as fontes externas citadas pelo grupo não foram verificadas independentemente nesta ingestão. Revisão humana pendente.

## Fontes

- [SRC-001 — Relatório](../sources/relatorio-bd2.md), páginas 7–8.
- [SRC-006 — Slides de escalabilidade](../sources/database-scaling-slides.md), páginas 2–21.
