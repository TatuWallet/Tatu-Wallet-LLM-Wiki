---
type: laboratory
title: Laboratório 04 — Cache Aside com Redis e Spring Boot
description: Aplicação do padrão de cache na consulta de cotações do projeto.
tags:
- laboratory
- redis
- spring-boot
- cache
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
- id: SRC-010
  resource: /sources/spring-data-redis.md
  title: Documentação oficial Spring Data Redis — Redis Cache
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# Laboratório 04 — Cache Aside com Redis e Spring Boot

## Objetivo

Aplicar cache sob demanda a uma leitura repetida para reduzir chamadas à fonte e potencialmente a latência.

## Implementação relatada

Segundo o relatório (páginas 9–10), o grupo selecionou uma consulta de cotação de Ethereum. O serviço consulta Redis antes de recorrer à fonte de cotação, e grava o resultado com expiração quando necessário. O relatório descreve uma arquitetura hexagonal: controlador, serviço, porta de cache e adaptador Redis. O adaptador utiliza Spring Data Redis com Lettuce e serialização JSON. O TTL relatado é da ordem de minutos, sem valor exato especificado.

A estratégia relatada para esse caso é expiração natural. Falhas de leitura ou escrita no cache são tratadas para permitir a consulta à fonte quando possível. Não são reproduzidos endpoints, configurações, nomes de chaves ou credenciais reais.

## Relação com a teoria

- [Cache de banco de dados](../concepts/database-caching.md) — técnica discutida no laboratório anterior.
- [Cache Aside](../concepts/cache-aside.md) — fluxo de leitura sob demanda.
- [Redis](../concepts/redis.md) — camada de armazenamento temporário.
- [TTL](../concepts/ttl.md) — expiração das entradas.
- [Invalidação](../concepts/cache-invalidation.md) — tratamento de dados antigos.
- [Hit e miss](../concepts/cache-hit-miss.md) — métricas de uso.
- [Resiliência](../concepts/cache-resilience.md) — fallback em caso de falha.

## Verificação e próximos testes

O relatório descreve a implementação e afirma redução de latência, porém não apresenta medições numéricas nessa seção. O código e o comportamento em execução não foram verificados nesta ingestão. Testes sugeridos: miss inicial, hit seguinte, expiração, Redis indisponível, fonte indisponível e comparação de latência sob carga controlada.

## Fontes

- [SRC-001 — Relatório BD II](../sources/relatorio-bd2.md), páginas 9–10.
- [SRC-006 — Escalabilidade](../sources/database-scaling-slides.md), página 9.
- [SRC-007 — Redis](../sources/redis-documentation.md).
- [SRC-010 — Spring Data Redis](../sources/spring-data-redis.md). Documentação complementar; não comprova o código do projeto.
