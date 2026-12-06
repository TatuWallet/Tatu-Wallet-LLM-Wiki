---
type: concept
title: Modelagem orientada a documentos
description: Organização dos dados segundo padrões de acesso.
tags:
- mongodb
- nosql
sources:
- id: SRC-005
  resource: /sources/mongodb-slides.md
  title: SRC-005, páginas 2–7, 14–23
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# Modelagem orientada a documentos

MongoDB organiza dados em bancos, coleções, documentos e campos. Documentos podem conter objetos e arrays aninhados. O modelo flexível permite variações de estrutura; validação de esquema pode impor regras quando necessário.

## Decisão de modelagem

Comece pelas operações que a aplicação realiza, não pela tradução direta de tabelas. Identifique frequência de leitura e escrita, cardinalidade, crescimento e dados consultados em conjunto. Escolha entre [embedding e referencing](embedding-referencing.md) de acordo com o [workload](workload.md).

## Relações

- [BSON](bson.md): representação dos documentos.
- [CRUD](mongodb-crud.md): operações sobre documentos.
- [Validação de esquema](schema-validation.md): restrições explícitas.
- [Relacional versus documental](../concepts/relational-vs-document.md).
- [Laboratório 02](../laboratories/lab-02-nosql.md).

## Fontes

- [SRC-005](../sources/mongodb-slides.md), páginas 2–7, 14–23.
