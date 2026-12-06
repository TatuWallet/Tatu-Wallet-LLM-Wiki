---
type: concept
title: ACID
description: Propriedades de transações e responsabilidade pelas invariantes.
tags:
- database
- transactions
sources:
- id: SRC-009
  resource: /sources/acid-base-cap-pacelc-slides.md
  title: Slides ACID, BASE, CAP e PACELC, páginas 10–45, 110–113
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# ACID

## As quatro propriedades

| Propriedade | Significado | Exemplo didático |
|---|---|---|
| Atomicidade | Operações da transação confirmam juntas ou são desfeitas | Débito sem crédito não deve persistir |
| Consistência | A transação preserva as regras e invariantes que o sistema efetivamente impõe | Restrição de quantidade não negativa |
| Isolamento | Controla a interferência entre transações concorrentes | Duas operações não devem consumir o mesmo recurso indevidamente |
| Durabilidade | Dados confirmados sobrevivem às falhas cobertas pelas garantias de persistência | Recuperar uma operação confirmada após reinício |

## Responsabilidades

A página 21 mostra que uma restrição de saldo não negativo não assegura, sozinha, a conservação do total. O código de negócio também precisa preservar invariantes que o banco não conhece. O isolamento depende do nível e das operações escolhidas; não se deve presumir serialização em qualquer configuração. A aula usa WAL no PostgreSQL como mecanismo de durabilidade, sujeito às opções de confirmação.

## ACID não é CAP

A consistência em ACID diz respeito a estados válidos e regras de negócio. Em CAP, consistência tem o sentido de uma visão linearizável dos dados. Uma transação local não resolve por si só uma falha de rede entre serviços.

## Relações

- [Transações](transactions.md).
- [Isolamento](transaction-isolation.md).
- [CAP](cap-theorem.md).
- [Durabilidade de objetos](object-durability.md).
- [Laboratório 06](../laboratories/lab-06-acid-cap.md).

## Fontes

- [SRC-009 — Slides da disciplina](../sources/acid-base-cap-pacelc-slides.md), páginas 10–45, 110–113.
