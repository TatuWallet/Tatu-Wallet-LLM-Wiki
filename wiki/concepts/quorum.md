---
type: concept
title: Quóruns de leitura e escrita
description: Configuração de confirmações em sistemas replicados.
tags:
- database
- distributed-systems
sources:
- id: SRC-009
  resource: /sources/acid-base-cap-pacelc-slides.md
  title: Slides ACID, BASE, CAP e PACELC, páginas 101–109, 118–121
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# Quóruns de leitura e escrita

## Parâmetros

- N: número de réplicas consideradas para um dado.
- W: quantidade de confirmações necessárias para concluir uma escrita.
- R: quantidade de réplicas consultadas para uma leitura.

Quando as leituras e escritas usam conjuntos do mesmo universo de N réplicas, a condição R + W > N garante interseção entre esses conjuntos. Isso, sozinho, não garante linearizabilidade: protocolo, versões, falhas, escritas concorrentes e resolução de conflitos também importam.

## Exemplos da aula

| N | W | R | Interseção garantida? |
|---|---|---|---|
| 3 | 2 | 2 | Sim |
| 3 | 1 | 1 | Não |
| 3 | 3 | 1 | Sim, mas a escrita não conclui se uma réplica estiver indisponível |

## Trade-off

Esperar por mais réplicas pode aumentar latência e reduzir a capacidade de concluir operações sob falha. Esperar por menos pode permitir respostas desatualizadas. O quórum é uma peça do protocolo, não uma prova isolada de consistência forte.

## Relações

- [CAP](cap-theorem.md).
- [PACELC](pacelc.md).
- [Modelos de consistência](consistency-models.md).
- [Réplicas](read-replicas.md).
- [Laboratório 06](../laboratories/lab-06-acid-cap.md).

## Fontes

- [SRC-009 — Slides da disciplina](../sources/acid-base-cap-pacelc-slides.md), páginas 101–109, 118–121.
