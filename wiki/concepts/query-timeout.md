---
type: concept
title: Timeout de consultas
description: Limitação do tempo de execução de operações no banco.
tags:
- database
- transactions
sources:
- id: SRC-001
  resource: /sources/relatorio-bd2.md
  title: Relatório BD II, páginas 11–12
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# Timeout de consultas

## Implementação relatada

O relatório do grupo registra a configuração de um timeout de 5 segundos em consultas do repositório, com `@QueryHint` e `jakarta.persistence.query.timeout`, e tratamento de `QueryTimeoutException` com resposta HTTP 503. O código não foi inspecionado.

## Interpretação técnica complementar

Timeout limita o tempo que a aplicação aceita aguardar uma consulta; o comportamento real depende do provedor JPA, driver e servidor. Não garante por si só que todo trabalho remoto foi cancelado ou que toda transação foi revertida. Também não equivale a consistência ou tolerância a partições no sentido do CAP.

## Validação sugerida

Em ambiente de testes autorizado, provocar uma consulta lenta, observar o tempo de resposta, conferir o tratamento da exceção e verificar o estado da transação e dos recursos. Não há evidência dessa validação no relatório.

## Relações

- [Connection pooling](connection-pooling.md).
- [Bloqueio pessimista](pessimistic-locking.md).
- [Resiliência do cache](cache-resilience.md).
- [Escalabilidade](database-scalability.md).
- [Laboratório 06](../laboratories/lab-06-acid-cap.md).

## Fontes

- [SRC-001 — Relatório BD II](../sources/relatorio-bd2.md), páginas 11–12.
