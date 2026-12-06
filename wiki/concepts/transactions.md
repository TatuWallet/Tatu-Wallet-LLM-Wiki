---
type: concept
title: Transações de banco de dados
description: Unidade de trabalho e limites de uma transação.
tags:
- database
- transactions
sources:
- id: SRC-009
  resource: /sources/acid-base-cap-pacelc-slides.md
  title: Slides ACID, BASE, CAP e PACELC, páginas 10–18, 40–45
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# Transações de banco de dados

## Definição

Uma transação reúne operações que precisam ser tratadas como uma unidade de trabalho. O exemplo da aula usa débito e crédito para mostrar por que duas escritas relacionadas devem ser confirmadas juntas.

`BEGIN` inicia a transação, `COMMIT` confirma as alterações e `ROLLBACK` desfaz alterações não confirmadas. Uma falha antes da confirmação não deve deixar metade da operação aplicada.

## Exemplo didático

Em uma aplicação fictícia, a transferência de 20 unidades entre dois estoques deve validar a quantidade disponível, debitar a origem e creditar o destino na mesma transação. Se uma validação falhar, a operação inteira é desfeita. Trata-se de um exemplo conceitual, não de código do Tatu Wallet.

## Limite

Duas transações locais, em sistemas independentes, não formam automaticamente uma transação global. A aula distingue essa garantia local de problemas de coordenação distribuída. Uma operação que combina banco e bucket exige tratamento próprio de falhas parciais.

## Relações

- [ACID](acid.md).
- [Isolamento](transaction-isolation.md).
- [Consistência entre banco e Object Storage](object-storage-consistency.md).
- [Laboratório 06](../laboratories/lab-06-acid-cap.md).

## Fontes

- [SRC-009 — Slides da disciplina](../sources/acid-base-cap-pacelc-slides.md), páginas 10–18, 40–45.
