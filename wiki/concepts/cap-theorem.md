---
type: concept
title: Teorema CAP
description: Limite entre consistência e disponibilidade durante partições.
tags:
- database
- distributed-systems
sources:
- id: SRC-009
  resource: /sources/acid-base-cap-pacelc-slides.md
  title: Slides ACID, BASE, CAP e PACELC, páginas 52–76, 108–109
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# Teorema CAP

## Definições

- C — Consistência: no sentido de linearizabilidade, as operações parecem atuar sobre uma única cópia atual, respeitando a ordem real das operações concluídas.
- A — Disponibilidade: cada requisição recebida por um nó não falho obtém resposta válida segundo a definição do modelo; esperar indefinidamente ou rejeitar a operação para preservar C não satisfaz essa garantia.
- P — Tolerância a partições: o modelo admite perda de comunicação entre nós.

## Dilema

Durante uma partição, não é possível garantir simultaneamente C e A para todas as operações no modelo do teorema. A aula apresenta a decisão entre recusar operações incertas ou aceitá-las com risco de divergência. Sem partição, C e A podem coexistir; P não é uma opção que se desliga em um sistema que precisa lidar com falhas de rede.

## Interpretação

Evitar a fórmula simplista de escolher quaisquer dois atributos. A escolha pode variar por operação: uma alteração crítica pode exigir consistência, enquanto uma visualização pode tolerar atraso. CAP não descreve sozinho o comportamento em operação normal, nem classifica todos os produtos de forma imutável.

A consistência do CAP não equivale à consistência do ACID.

## Relações

- [Partição de rede](network-partitions.md).
- [ACID](acid.md).
- [PACELC](pacelc.md).
- [Modelos de consistência](consistency-models.md).
- [Quóruns](quorum.md).
- [Laboratório 06](../laboratories/lab-06-acid-cap.md).

## Fontes

- [SRC-009 — Slides da disciplina](../sources/acid-base-cap-pacelc-slides.md), páginas 52–76, 108–109.
