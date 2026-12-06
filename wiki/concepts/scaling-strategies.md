---
type: concept
title: Escalabilidade vertical e horizontal
description: Aumento de capacidade por recursos ou distribuição de carga.
tags:
- database
- scalability
sources:
- id: SRC-006
  resource: /sources/database-scaling-slides.md
  title: SRC-006, páginas 6–7, 11–15
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# Escalabilidade vertical e horizontal

## Vertical (scale-up)

Aumentar CPU, memória ou capacidade de uma máquina evita, inicialmente, a coordenação entre nós. Há limites de hardware, preço e ganhos não proporcionais.

## Horizontal (scale-out)

Adicionar nós para dividir a carga. [Réplicas de leitura](read-replicas.md) distribuem consultas, enquanto [sharding](sharding.md) distribui subconjuntos de dados e pode ampliar capacidade de escrita. Adicionar cópias de um primário não equivale a distribuir suas escritas.

## Escolha

Medir antes de mudar a arquitetura. A escala horizontal acrescenta custos de rede, operação e falhas parciais. Relacionar a escolha à [escalabilidade](database-scalability.md) e ao [workload](workload.md).

## Fontes

- [SRC-006 — Slides de escalabilidade](../sources/database-scaling-slides.md), páginas 6–7, 11–15.
