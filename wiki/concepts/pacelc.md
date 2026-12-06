---
type: concept
title: PACELC
description: Trade-offs durante partições e em operação normal.
tags:
- database
- distributed-systems
sources:
- id: SRC-009
  resource: /sources/acid-base-cap-pacelc-slides.md
  title: Slides ACID, BASE, CAP e PACELC, páginas 95–100
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# PACELC

## Modelo

PACELC amplia a análise de CAP: se há uma partição (P), existe uma escolha entre disponibilidade (A) e consistência (C); caso contrário (E, else), pode existir uma escolha entre latência (L) e consistência (C).

| Situação | Trade-off |
|---|---|
| Durante uma partição | Disponibilidade ou consistência |
| Sem partição | Latência ou consistência, conforme a coordenação necessária |

## Classificações didáticas

A notação PA/EL, PA/EC, PC/EL e PC/EC representa as preferências nas duas situações. Não é uma garantia universal de todo produto: a configuração de replicação e o tipo de operação importam.

## Exemplo

Se uma escrita exige confirmação de uma réplica distante, a comunicação adicional pode aumentar a latência mesmo com a rede funcionando. Responder antes de coordenar as réplicas pode reduzir a espera, mas algumas leituras podem observar um estado anterior.

## Relações

- [CAP](cap-theorem.md).
- [Réplicas](read-replicas.md).
- [Quóruns](quorum.md).
- [Modelos de consistência](consistency-models.md).
- [Laboratório 06](../laboratories/lab-06-acid-cap.md).

## Fontes

- [SRC-009 — Slides da disciplina](../sources/acid-base-cap-pacelc-slides.md), páginas 95–100.
