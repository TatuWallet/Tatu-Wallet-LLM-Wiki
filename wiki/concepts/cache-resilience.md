---
type: concept
title: Resiliência da camada de cache
description: Tratamento de indisponibilidade e carga excessiva na origem.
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

# Resiliência da camada de cache

## Princípio

Quando o cache é uma otimização não essencial, uma falha de leitura pode levar à consulta da fonte. Uma falha ao preencher o cache não precisa descartar uma resposta já obtida da origem.

## Riscos

A indisponibilidade do cache pode aumentar bruscamente a carga no banco. Requisições simultâneas para uma chave ausente também podem provocar recomputações concorrentes (cache stampede).

Como medidas complementares, avaliar timeouts curtos, limitação de concorrência, proteção contra recomputações e métricas de erros. São sugestões de engenharia, não funcionalidades comprovadas no projeto.

Se a fonte estiver indisponível, o fallback não garante resposta bem-sucedida. O sistema deve tratar o erro conforme o contrato da aplicação.

## Relações

- [Cache Aside](cache-aside.md)
- [Cache Hit e Miss](cache-hit-miss.md)
- [Connection pooling](connection-pooling.md)
- [Escalabilidade](database-scalability.md)

## Fontes

- [SRC-001 — Relatório BD II, páginas 9–10](../sources/relatorio-bd2.md)
- [SRC-007 — Documentação oficial Redis — Cache-aside](../sources/redis-documentation.md)
