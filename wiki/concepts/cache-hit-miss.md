---
type: concept
title: Cache Hit e Cache Miss
description: Resultados de uma consulta à camada de cache.
tags:
- cache
- database
- redis
sources:
- id: SRC-001
  resource: /sources/relatorio-bd2.md
  title: Relatório BD II, páginas 9–10
- id: SRC-006
  resource: /sources/database-scaling-slides.md
  title: Slides de escalabilidade, página 9
- id: SRC-007
  resource: /sources/redis-documentation.md
  title: Documentação oficial Redis — Cache-aside
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# Cache Hit e Cache Miss

## Definições

- Hit: a consulta ao cache encontra uma entrada utilizável.
- Miss: não encontra uma entrada utilizável; a aplicação precisa recorrer à origem.

Erros de conexão com o cache devem ser medidos separadamente de misses normais.

## Medição

Taxa de acerto = hits / (hits + misses), quando o denominador for positivo. Exemplo fictício: 80 hits e 20 misses correspondem a 80% de acerto. A taxa não informa sozinha a latência nem o impacto sobre o banco; acompanhe p95, volume de requisições e erros.

## Relações

- [Workload](workload.md)
- [Escalabilidade](database-scalability.md)
- [Cache Aside](cache-aside.md)
- [TTL](ttl.md)

## Fontes

- [SRC-001 — Relatório BD II, páginas 9–10](../sources/relatorio-bd2.md)
- [SRC-006 — Slides de escalabilidade, página 9](../sources/database-scaling-slides.md)
- [SRC-007 — Documentação oficial Redis — Cache-aside](../sources/redis-documentation.md)
