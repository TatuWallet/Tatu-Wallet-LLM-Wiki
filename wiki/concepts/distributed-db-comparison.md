---
type: comparison
title: PostgreSQL, MongoDB e Cassandra
description: Comparação das garantias conforme operação e configuração.
tags:
- database
- distributed-systems
sources:
- id: SRC-009
  resource: /sources/acid-base-cap-pacelc-slides.md
  title: Slides ACID, BASE, CAP e PACELC, páginas 110–121
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# PostgreSQL, MongoDB e Cassandra

## Comparação didática

| Sistema | Garantias e mecanismos destacados na aula | Cuidado |
|---|---|---|
| PostgreSQL | Transações ACID, MVCC, WAL e replicação primário/standby | Replicação síncrona e assíncrona têm custos e garantias distintos |
| MongoDB | Atomicidade por documento, transações multidocumento, replica sets, read/write concern | A combinação de configuração, sessão e operação determina a garantia |
| Cassandra | Replicação entre nós, níveis de consistência por operação e quóruns | Operações condicionais (LWT) têm semântica e custo próprios; não se deve generalizar para toda transação |

## Leitura crítica

A aula destaca que os rótulos CAP e PACELC dependem de escolhas de operação e configuração. Por exemplo, confirmar uma escrita em maioria no MongoDB não transforma automaticamente qualquer leitura em linearizável. No PostgreSQL, durabilidade local e confirmação de uma réplica são garantias distintas. Em Cassandra, um quórum que cruza não basta sozinho para provar linearizabilidade.

A comparação é teórica: o relatório não registra adoção de Cassandra nem de quóruns distribuídos no Tatu Wallet.

## Relações

- [ACID](acid.md).
- [Modelagem documental](document-modeling.md).
- [Réplicas](read-replicas.md).
- [Quóruns](quorum.md).
- [PACELC](pacelc.md).
- [Relacional versus documental](relational-vs-document.md).
- [Laboratório 06](../laboratories/lab-06-acid-cap.md).

## Fontes

- [SRC-009 — Slides da disciplina](../sources/acid-base-cap-pacelc-slides.md), páginas 110–121.
