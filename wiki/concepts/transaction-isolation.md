---
type: concept
title: Isolamento e concorrência
description: Controle da interferência entre operações concorrentes.
tags:
- database
- transactions
sources:
- id: SRC-009
  resource: /sources/acid-base-cap-pacelc-slides.md
  title: Slides ACID, BASE, CAP e PACELC, páginas 22–36, 110–113
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# Isolamento e concorrência

## Problema

Duas transações podem ler o mesmo estado e calcular alterações incompatíveis. Sem controle adequado, uma atualização pode sobrescrever a outra ou uma regra de negócio pode ser violada. A aula ilustra esse risco com duas transferências concorrentes.

## Mecanismos

O PostgreSQL usa MVCC e oferece níveis de isolamento como Read Committed, Repeatable Read e Serializable. Eles não oferecem exatamente as mesmas garantias. Bloqueios pessimistas reservam a linha antes de alterá-la; bloqueios otimistas detectam conflito na escrita pela versão observada.

## Escolha

A estratégia depende do tipo de conflito, duração da transação, volume de concorrência e invariantes a preservar. Um conflito pode exigir nova leitura, recálculo e tentativa controlada; não basta repetir um valor calculado sobre um estado antigo. Um nível mais forte pode impor espera ou abortos que precisam ser tratados.

## Relações

- [ACID](acid.md).
- [Bloqueio otimista](optimistic-locking.md).
- [Bloqueio pessimista](pessimistic-locking.md).
- [Timeout de consultas](query-timeout.md).
- [Laboratório 06](../laboratories/lab-06-acid-cap.md).

## Fontes

- [SRC-009 — Slides da disciplina](../sources/acid-base-cap-pacelc-slides.md), páginas 22–36, 110–113.
