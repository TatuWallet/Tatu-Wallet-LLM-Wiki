---
type: source
title: ACID, BASE, CAP e PACELC — material didático
description: Mapa temático e proveniência do material didático da disciplina.
tags:
- source
- academic
- distributed-systems
sources:
- id: original
  resource: Material didático privado, cópia local raw/ACID-BASE-CAP-PACELC.pdf
  title: SRC-009
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# ACID, BASE, CAP e PACELC — material didático

Identificador: SRC-009. Autor: Prof. Dr. Hugo Feitosa de Figueirêdo, IFPB Campus Esperança, Banco de Dados II, outubro de 2026. Original local: `raw/ACID-BASE-CAP-PACELC.pdf` (fora do bundle e do Git).

## Mapa temático

| Páginas | Assunto | Páginas de conhecimento |
|---|---|---|
| 2–13 | Contexto e unidade transacional | [Transações](../concepts/transactions.md) |
| 14–45 | Propriedades ACID, concorrência, bloqueios, limite local | [ACID](../concepts/acid.md), [Isolamento](../concepts/transaction-isolation.md), [Otimista](../concepts/optimistic-locking.md), [Pessimista](../concepts/pessimistic-locking.md) |
| 46–76 | Replicação, partição de rede e CAP | [Partições](../concepts/network-partitions.md), [CAP](../concepts/cap-theorem.md) |
| 77–94 | BASE, convergência e modelos de consistência | [BASE](../concepts/base.md), [Eventual](../concepts/eventual-consistency.md), [Modelos](../concepts/consistency-models.md) |
| 95–100 | PACELC | [PACELC](../concepts/pacelc.md) |
| 101–109 | Quóruns e mitos sobre CAP | [Quóruns](../concepts/quorum.md) |
| 110–121 | PostgreSQL, MongoDB e Cassandra | [Comparação](../concepts/distributed-db-comparison.md) |
| 122–131 | Síntese e referências bibliográficas | [Laboratório 06](../laboratories/lab-06-acid-cap.md) |

## Método e limites da ingestão

O PDF é composto de imagens com revelações progressivas do mesmo slide. Foram inspecionados os títulos de todas as páginas e as principais páginas de cada bloco, inclusive os estados finais das sequências. Esta é uma síntese temática, não uma transcrição integral nem uma conferência individual de todos os elementos de todas as 131 páginas. Revisão humana pendente.

Os exemplos são autorais e fictícios. As referências bibliográficas apresentadas no material não foram consultadas individualmente nesta etapa. O documento original não é distribuído.
