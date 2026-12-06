---
type: concept
title: Cache Aside
description: Padrão de leitura sob demanda com cache gerenciado pela aplicação.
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

# Cache Aside

## Definição

A aplicação consulta o cache antes da fonte de verdade e preenche o cache apenas quando necessário. O banco ou serviço de origem continua sendo responsável pelos dados persistentes.

## Fluxo

1. Buscar a chave no cache.
2. Se existir valor válido, retorná-lo (hit).
3. Caso contrário, buscar na fonte (miss).
4. Armazenar o resultado com prazo de expiração e retornar.

```mermaid
flowchart TD
    A[Requisição] --> B{Valor no cache?}
    B -->|Sim| C[Retornar valor]
    B -->|Não| D[Consultar fonte]
    D --> E[Preencher cache com TTL]
    E --> C
```

## Escritas e limites

Em uma estratégia comum, a aplicação confirma a escrita na fonte e invalida a chave correspondente. Falhas ou concorrência podem deixar cópias antigas temporariamente. Não há atomicidade automática entre Redis e banco.

Uma aplicação deve escolher o que pode tolerar desatualizado. Dados que exigem leitura atual não devem depender de um cache potencialmente atrasado.

## Relações

- [Cache de banco de dados](database-caching.md)
- [Redis](redis.md)
- [Hit e miss](cache-hit-miss.md)
- [TTL](ttl.md)
- [Invalidação](cache-invalidation.md)
- [Resiliência](cache-resilience.md)
- [Laboratório 04](../laboratories/lab-04-cache-aside.md)

## Fontes

- [SRC-001 — Relatório BD II, páginas 9–10](../sources/relatorio-bd2.md)
- [SRC-006 — Slides de escalabilidade, página 9](../sources/database-scaling-slides.md)
- [SRC-007 — Documentação oficial Redis — Cache-aside](../sources/redis-documentation.md)
