---
type: concept
title: Cache de banco de dados
description: Reutilização de resultados para reduzir leituras repetidas.
tags:
- database
- scalability
sources:
- id: SRC-006
  resource: /sources/database-scaling-slides.md
  title: SRC-006, páginas 9, 19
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

# Cache de banco de dados

## Funcionamento

Uma camada de cache pode responder a consultas repetidas sem consultar a fonte original em todas as requisições. Redis é um exemplo citado na aula.

## Benefícios e custos

Pode reduzir latência e trabalho do banco quando há reutilização suficiente. Dados muito voláteis exigem cuidado com expiração e invalidação. Não é solução geral para saturação de escrita.

## Exemplo fictício

Um catálogo de produtos consultado frequentemente pode manter uma representação temporária de cada item. Uma alteração do catálogo exige uma estratégia para evitar respostas desatualizadas.

O padrão [Cache Aside](cache-aside.md) foi aprofundado no [Laboratório 04](../laboratories/lab-04-cache-aside.md), que relata a utilização de Redis para uma leitura repetida de cotação.

## Relações

- [Escalabilidade](database-scalability.md).
- [Workload](workload.md).
- [Persistência poliglota](polyglot-persistence.md).

- [TTL](ttl.md).
- [Invalidação](cache-invalidation.md).

## Fontes

- [SRC-006 — Slides de escalabilidade](../sources/database-scaling-slides.md), páginas 9, 19.

- [SRC-001 — Relatório BD II](../sources/relatorio-bd2.md), páginas 9–10.
- [SRC-007 — Redis](../sources/redis-documentation.md).
