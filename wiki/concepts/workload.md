---
type: concept
title: Workload e padrões de acesso
description: Levantamento das operações que orientam a modelagem.
tags:
- mongodb
- nosql
sources:
- id: SRC-005
  resource: /sources/mongodb-slides.md
  title: SRC-005, páginas 17–21
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# Workload e padrões de acesso

O workload descreve como os dados são usados: consultas, gravações e sua frequência. Antes de escolher um esquema documental, identifique quais informações são recuperadas juntas e quais são modificadas independentemente.

Exemplo fictício: em um catálogo de cursos, títulos e módulos curtos são consultados juntos; eventos de acesso são escritos continuamente. Essas características favorecem estratégias distintas de [embedding e referencing](embedding-referencing.md).

Relacione a decisão à [modelagem documental](document-modeling.md) e ao [Laboratório 02](../laboratories/lab-02-nosql.md).

## Fontes

- [SRC-005](../sources/mongodb-slides.md), páginas 17–21.
