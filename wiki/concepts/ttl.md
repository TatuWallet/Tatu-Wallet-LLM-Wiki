---
type: concept
title: Time to Live (TTL)
description: Tempo de validade de uma entrada de cache.
tags:
- cache
- database
- redis
sources:
- id: SRC-001
  resource: /sources/relatorio-bd2.md
  title: Relatório BD II, páginas 9–10
- id: SRC-007
  resource: /sources/redis-documentation.md
  title: Documentação oficial Redis — Cache-aside
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# Time to Live (TTL)

## Definição

TTL é o tempo após o qual uma entrada se torna expirada. Escolher esse intervalo exige equilibrar frequência de atualização, tolerância a valores antigos e custo das consultas à fonte.

Um prazo de 60 segundos é apenas um exemplo didático: não é o valor utilizado no projeto. Prazo curto aumenta a frequência de misses; prazo longo pode ampliar a janela de dados antigos. A expiração não prova que a origem está atualizada, nem impede corridas de preenchimento.

## Exemplo fictício

Uma lista de categorias pouco alterada pode ser armazenada por alguns minutos. Uma informação que precisa refletir imediatamente uma transação confirmada exige outra estratégia, como leitura da fonte.

## Relações

- [Cache Aside](cache-aside.md)
- [Redis](redis.md)
- [Invalidação](cache-invalidation.md)
- [Hit e miss](cache-hit-miss.md)

## Fontes

- [SRC-001 — Relatório BD II, páginas 9–10](../sources/relatorio-bd2.md)
- [SRC-007 — Documentação oficial Redis — Cache-aside](../sources/redis-documentation.md)
