---
type: concept
title: Modelos de consistência
description: Comparação de garantias de visibilidade e ordenação das operações.
tags:
- database
- distributed-systems
sources:
- id: SRC-009
  resource: /sources/acid-base-cap-pacelc-slides.md
  title: Slides ACID, BASE, CAP e PACELC, páginas 83–94
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# Modelos de consistência

## Espectro apresentado na aula

| Modelo | Garantia central |
|---|---|
| Linearizável | Operações parecem ocorrer em uma única cópia, respeitando a ordem temporal real |
| Causal | Se uma operação depende de outra, observadores não devem ver o efeito antes da causa |
| Read-your-writes | O cliente observa suas próprias escritas anteriores |
| Eventual | Réplicas convergem quando não há novas escritas e a propagação completa |

## Interpretação

A aula apresenta os modelos como um espectro didático de coordenação e latência. As garantias não são necessariamente uma hierarquia total: read-your-writes é uma garantia de sessão, e causalidade trata dependências entre operações. Mais coordenação pode aumentar latência, mas o custo concreto depende da topologia e do protocolo.

A seleção deve partir das invariantes da operação e do atraso tolerável, não apenas do nome do banco.

## Relações

- [Consistência eventual](eventual-consistency.md).
- [CAP](cap-theorem.md).
- [PACELC](pacelc.md).
- [Réplicas](read-replicas.md).
- [Laboratório 06](../laboratories/lab-06-acid-cap.md).

## Fontes

- [SRC-009 — Slides da disciplina](../sources/acid-base-cap-pacelc-slides.md), páginas 83–94.
