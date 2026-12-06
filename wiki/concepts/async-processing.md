---
type: concept
title: Processamento assíncrono e filas
description: Separação de tarefas não imediatas do caminho de resposta.
tags:
- database
- scalability
sources:
- id: SRC-006
  resource: /sources/database-scaling-slides.md
  title: SRC-006, páginas 16, 19–20
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# Processamento assíncrono e filas

## Funcionamento

A aplicação conclui a parte necessária de uma requisição e publica trabalho posterior em uma fila. Workers processam tarefas em segundo plano. A aula usa a separação entre uma ação imediata e seus efeitos secundários.

## Benefícios e limites

A resposta ao usuário pode ser mais rápida e o trabalho pode ser distribuído. A fila não elimina o custo total; acrescenta espera, tratamento de falhas e monitoramento.

## Complemento técnico

Retries podem duplicar efeitos, portanto operações idempotentes e mecanismos de entrega confiável devem ser considerados. Não tratar a gravação no banco e a publicação na fila como automaticamente atômicas.

## Relações

- [Escalabilidade](database-scalability.md).
- [Persistência poliglota](polyglot-persistence.md).

## Fontes

- [SRC-006 — Slides de escalabilidade](../sources/database-scaling-slides.md), páginas 16, 19–20.
