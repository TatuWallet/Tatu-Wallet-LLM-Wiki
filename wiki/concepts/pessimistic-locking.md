---
type: concept
title: Bloqueio pessimista
description: Reserva antecipada de registros para controlar conflitos.
tags:
- database
- transactions
sources:
- id: SRC-009
  resource: /sources/acid-base-cap-pacelc-slides.md
  title: Slides ACID, BASE, CAP e PACELC, páginas 30–36
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# Bloqueio pessimista

## Princípio

A estratégia pessimista assume que conflitos podem ocorrer e bloqueia o recurso antes da alteração. A aula apresenta `SELECT ... FOR UPDATE` como forma de reservar a linha durante a transação.

## Exemplo didático (SQL)

```sql
BEGIN;
SELECT quantidade FROM itens WHERE id = 42 FOR UPDATE;
-- Validar o estado e efetuar a alteração necessária.
COMMIT;
```

A tabela é fictícia; o exemplo não foi executado. Uma operação concorrente incompatível pode precisar aguardar a liberação do bloqueio. O bloqueio deve ser mantido apenas pelo tempo necessário.

## Custos

Espera, contenção e possibilidade de deadlocks são custos do bloqueio. O timeout limita esperas de consultas conforme a configuração adotada. O relatório não confirma que o Tatu Wallet utilizou essa estratégia; ela é conteúdo teórico.

## Relações

- [Bloqueio otimista](optimistic-locking.md).
- [Isolamento](transaction-isolation.md).
- [Timeout de consultas](query-timeout.md).
- [Laboratório 06](../laboratories/lab-06-acid-cap.md).

## Fontes

- [SRC-009 — Slides da disciplina](../sources/acid-base-cap-pacelc-slides.md), páginas 30–36.
