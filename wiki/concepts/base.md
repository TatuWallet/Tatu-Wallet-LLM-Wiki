---
type: concept
title: BASE
description: Filosofia de projeto que admite estados intermediários e convergência.
tags:
- database
- distributed-systems
sources:
- id: SRC-009
  resource: /sources/acid-base-cap-pacelc-slides.md
  title: Slides ACID, BASE, CAP e PACELC, páginas 77–87, 108–109
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# BASE

## Significado

- Basically Available: priorizar a capacidade de atender operações, admitindo degradação conforme o projeto.
- Soft state: o estado pode mudar por propagação ou sincronização, sem nova ação direta do cliente.
- Eventually consistent: na ausência de novas escritas, as réplicas convergem, dadas as condições previstas pelo sistema.

## Aplicação

A aula distingue operações que exigem garantias fortes de visualizações e notificações que podem tolerar atraso. BASE é uma filosofia de projeto, não um teorema nem sinônimo obrigatório de NoSQL. Um mesmo sistema pode combinar garantias transacionais e leituras eventualmente consistentes, conforme o caso.

Consistência eventual não assegura um prazo fixo para a convergência.

## Relações

- [Consistência eventual](eventual-consistency.md).
- [ACID](acid.md).
- [CAP](cap-theorem.md).
- [Modelos de consistência](consistency-models.md).
- [Laboratório 06](../laboratories/lab-06-acid-cap.md).

## Fontes

- [SRC-009 — Slides da disciplina](../sources/acid-base-cap-pacelc-slides.md), páginas 77–87, 108–109.
