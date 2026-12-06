---
type: concept
title: Connection pooling
description: Reutilização de um conjunto limitado de conexões ao banco.
tags:
- database
- scalability
sources:
- id: SRC-006
  resource: /sources/database-scaling-slides.md
  title: SRC-006, páginas 7
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# Connection pooling

## Funcionamento

O pool mantém sessões reutilizáveis. A aplicação obtém uma conexão, executa o trabalho e a devolve, evitando criar uma sessão a cada requisição.

## Benefícios e limites

Reduz overhead de abertura de conexão e controla concorrência. Um pool pequeno pode criar filas; um pool excessivo pode saturar o banco. Como complemento técnico, dimensionar pelo tempo de uso, capacidade do servidor e número de instâncias da aplicação, não apenas pelo número de usuários.

Exemplo fictício: uma API com várias requisições reutiliza um pool limitado em vez de abrir uma conexão por chamada. Isso não elimina consultas lentas; avaliar também [índices](btree-indexes.md).

## Relações

- [Escalabilidade](database-scalability.md).
- [Laboratório 03](../laboratories/lab-03-scalability.md), que pesquisou PgBouncer.

## Fontes

- [SRC-006 — Slides de escalabilidade](../sources/database-scaling-slides.md), páginas 7.
