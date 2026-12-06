---
type: concept
title: Redis
description: Uso de armazenamento em memória como camada de cache.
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

# Redis

## Características

Redis permite acessar valores associados a chaves e manipular diferentes estruturas de dados. No cenário deste laboratório, atua como cache de respostas, não como fonte definitiva dos dados.

## Exemplo fictício

```redis
SET cache:catalogo:item-42 '{"nome":"Caderno"}' EX 60
GET cache:catalogo:item-42
TTL cache:catalogo:item-42
DEL cache:catalogo:item-42
```

O exemplo usa uma chave inventada. `EX` define expiração em segundos; `GET` lê a chave; `TTL` informa o prazo restante; `DEL` remove a entrada. Não é uma configuração do Tatu Wallet.

## Cuidados

Dimensionar memória, definir política de descarte e controlar acesso. Expiração por tempo e descarte por pressão de memória são fenômenos distintos. Uma chave pode deixar de existir antes do TTL.

## Relações

- [Cache Aside](cache-aside.md)
- [TTL](ttl.md)
- [Persistência poliglota](polyglot-persistence.md)
- [Menor privilégio](least-privilege.md)

## Fontes

- [SRC-001 — Relatório BD II, páginas 9–10](../sources/relatorio-bd2.md)
- [SRC-007 — Documentação oficial Redis — Cache-aside](../sources/redis-documentation.md)
