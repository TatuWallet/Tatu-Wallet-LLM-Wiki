---
type: laboratory
title: Laboratório 06 — ACID, BASE, CAP e PACELC
description: Estudo de garantias transacionais e distribuídas e práticas de timeout
  e concorrência.
tags:
- laboratory
- transactions
- distributed-systems
sources:
- id: SRC-001
  resource: /sources/relatorio-bd2.md
  title: Relatório BD II, páginas 11–12
- id: SRC-009
  resource: /sources/acid-base-cap-pacelc-slides.md
  title: Slides ACID, BASE, CAP e PACELC, páginas 10–121
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# Laboratório 06 — ACID, BASE, CAP e PACELC

## Objetivo

Compreender garantias transacionais, concorrência e os limites da coordenação distribuída. O relatório identifica a atividade como ACID e CAP; os slides também abrangem BASE, PACELC e quóruns.

## Implementações relatadas pelo grupo

| Prática | O que o relatório registra |
|---|---|
| Timeout | Limite de 5 segundos em consultas do repositório, usando `@QueryHint` com `jakarta.persistence.query.timeout`; tratamento da exceção e resposta HTTP 503 |
| Bloqueio otimista | Uso de `@Version` em entidade JPA para detectar versões incompatíveis; tratamento de conflitos com HTTP 409; teste automatizado de atualização com versão desatualizada relatado pelo grupo |

O código, as configurações efetivas e os resultados dos testes não foram inspecionados nesta etapa. Não há comprovação de que foram implantados quóruns, Cassandra, replicação distribuída, bloqueio pessimista ou mecanismos específicos de CAP/PACELC. Não são expostos nomes internos de entidades, endpoints ou credenciais.

## Conhecimentos aplicados e estudados

- [Timeout de consultas](../concepts/query-timeout.md) e [bloqueio otimista](../concepts/optimistic-locking.md): práticas relatadas.
- [Transações](../concepts/transactions.md), [ACID](../concepts/acid.md), [isolamento](../concepts/transaction-isolation.md) e [bloqueio pessimista](../concepts/pessimistic-locking.md): fundamentação.
- [CAP](../concepts/cap-theorem.md), [BASE](../concepts/base.md), [PACELC](../concepts/pacelc.md), [quóruns](../concepts/quorum.md): teoria de sistemas distribuídos.
- [Consistência entre banco e bucket](../concepts/object-storage-consistency.md) e [réplicas](../concepts/read-replicas.md): conexões com os laboratórios anteriores.

## Validações sugeridas (não executadas)

Em ambiente de testes autorizado, conferir o comportamento de consultas demoradas, o tratamento de erros e a liberação de recursos. Executar o teste de atualização concorrente com a mesma versão e confirmar que o estado final preserva as regras da aplicação. Não usar dados reais ou credenciais na Wiki.

## Fontes

- [SRC-001 — Relatório BD II](../sources/relatorio-bd2.md), páginas 11–12.
- [SRC-009 — Slides da disciplina](../sources/acid-base-cap-pacelc-slides.md), páginas 10–121.
