---
type: concept
title: Particionamento de tabela
description: Divisão lógica de uma tabela em partes menores.
tags:
- database
- scalability
sources:
- id: SRC-006
  resource: /sources/database-scaling-slides.md
  title: SRC-006, páginas 17, 19
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# Particionamento de tabela

## Funcionamento

A aula ilustra partições por mês dentro de um mesmo banco. Quando o filtro corresponde à chave de particionamento, o SGBD pode excluir partições irrelevantes do plano (partition pruning).

## Exemplo fictício

Uma tabela de eventos dividida por mês permite que uma consulta limitada a um mês examine apenas a partição pertinente, se o planejador conseguir aplicar o pruning.

## Limites

A manutenção das partições e consultas que abrangem muitos períodos ainda têm custos. Particionamento local não implica distribuir a escrita em máquinas independentes.

## Relações

- [Sharding](sharding.md).
- [Índices B-tree](btree-indexes.md).
- [Escalabilidade](database-scalability.md).

## Fontes

- [SRC-006 — Slides de escalabilidade](../sources/database-scaling-slides.md), páginas 17, 19.
