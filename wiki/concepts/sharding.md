---
type: concept
title: Sharding
description: Distribuição de subconjuntos de dados entre nós.
tags:
- database
- scalability
sources:
- id: SRC-006
  resource: /sources/database-scaling-slides.md
  title: SRC-006, páginas 14–15, 19–20
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# Sharding

## Funcionamento

Uma chave de distribuição determina a localização de um registro. O roteamento direciona a operação ao shard apropriado. Cada shard guarda parte do conjunto de dados; pode também ter suas próprias réplicas.

## Custos

- Hot shard: tráfego ou volume desproporcional em uma partição distribuída.
- Consultas entre shards: exigem combinar resultados de múltiplos nós.
- Coordenação e falhas parciais: acrescentam complexidade operacional.

## Exemplo fictício

Distribuir itens de um catálogo por uma função hash do identificador pode espalhar carga. Consultas sem essa chave podem precisar alcançar vários shards. A estratégia depende do workload e não garante distribuição uniforme de tráfego.

A aula posiciona sharding após alternativas mais simples; não é necessário apenas por existir crescimento.

## Relações

- [Particionamento de tabela](table-partitioning.md).
- [Réplicas](read-replicas.md).
- [Modelagem documental](document-modeling.md).
- [Escalabilidade](database-scalability.md).

## Fontes

- [SRC-006 — Slides de escalabilidade](../sources/database-scaling-slides.md), páginas 14–15, 19–20.
