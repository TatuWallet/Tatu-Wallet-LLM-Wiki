---
type: concept
title: Escalabilidade de banco de dados
description: Evolução de capacidade orientada por gargalos medidos.
tags:
- database
- scalability
sources:
- id: SRC-006
  resource: /sources/database-scaling-slides.md
  title: SRC-006, páginas 2–7, 19–21
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# Escalabilidade de banco de dados

## Princípio

Escalar significa ampliar a capacidade de atender uma carga de trabalho sem degradar excessivamente o serviço. A aula propõe começar com uma arquitetura simples e justificar cada mudança por uma pressão observável. O número de usuários sozinho não determina a necessidade de distribuir dados.

## Diagnóstico e decisões

Avalie o [workload](workload.md), a latência p95, utilização de CPU, filas de escrita e planos de execução. Compare as medições antes e depois de cada alteração. As métricas dos slides são ilustrativas, não resultados do Tatu Wallet.

| Pressão | Técnica | Limite ou custo |
|---|---|---|
| Recursos saturados | [Escala vertical e horizontal](scaling-strategies.md) | Teto de hardware e custo |
| Muitas conexões | [Connection pooling](connection-pooling.md) | Espera no pool |
| Varreduras caras | [Índices B-tree](btree-indexes.md) | Escrita e espaço |
| Leituras repetidas | [Cache](database-caching.md) | Coerência |
| Excesso de leitura | [Réplicas](read-replicas.md) | Atraso de replicação |
| Tabelas extensas | [Particionamento](table-partitioning.md) | Gestão das partições |
| Trabalho não imediato | [Processamento assíncrono](async-processing.md) | Falhas e reprocessamento |
| Escrita acima do limite de um nó | [Sharding](sharding.md) | Coordenação e distribuição desigual |

A sequência é uma heurística econômica, não uma regra fixa. A [persistência poliglota](polyglot-persistence.md) também pode adequar tecnologias a cargas específicas.

## Contexto acadêmico

O [Laboratório 03](../laboratories/lab-03-scalability.md) estudou essas estratégias em pesquisa, sem comprovar adoção em produção.

## Fontes

- [SRC-006 — Slides de escalabilidade](../sources/database-scaling-slides.md), páginas 2–7, 19–21.
