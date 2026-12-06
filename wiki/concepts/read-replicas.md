---
type: concept
title: Réplicas de leitura e replication lag
description: Distribuição de consultas e atraso de propagação das alterações.
tags:
- database
- scalability
sources:
- id: SRC-006
  resource: /sources/database-scaling-slides.md
  title: SRC-006, páginas 10–12
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# Réplicas de leitura e replication lag

## Funcionamento

Na arquitetura apresentada, um primário recebe escritas e réplicas recebem cópias dos dados para atender leituras. A aplicação roteia cada operação ao destino adequado.

## Replication lag

Se a replicação for assíncrona, uma leitura em uma réplica pode não refletir uma alteração recém-confirmada no primário. Atraso de propagação é o replication lag. Como complemento técnico, operações que exigem leitura imediatamente após escrita podem precisar de roteamento ao primário ou outra garantia explícita de consistência.

## Limites

Réplicas aliviam leituras, mas as escritas ainda convergem para o primário na topologia estudada. Não confundir replicação (cópias) com [sharding](sharding.md) (subconjuntos de dados).

## Relações

- [Escala vertical e horizontal](scaling-strategies.md).
- [Escalabilidade](database-scalability.md).

- [Consistência eventual](eventual-consistency.md).
- [PACELC](pacelc.md).
- [Quóruns](quorum.md).

## Fontes

- [SRC-006 — Slides de escalabilidade](../sources/database-scaling-slides.md), páginas 10–12.
