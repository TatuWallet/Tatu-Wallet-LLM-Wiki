---
type: concept
title: BSON
description: Formato binário utilizado pelo MongoDB.
tags:
- mongodb
- nosql
sources:
- id: SRC-005
  resource: /sources/mongodb-slides.md
  title: SRC-005, páginas 5–7
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# BSON

BSON é a representação binária de documentos utilizada pelo MongoDB. A estrutura lembra JSON e suporta tipos próprios, como ObjectId e datas (complemento técnico).

O exemplo abaixo é uma representação JSON ilustrativa, não os bytes BSON nem dados reais:

```json
{"titulo":"Curso fictício","aulas":[{"nome":"Introdução","duracao":10}]}
```

O documento contém um array de objetos. Veja [modelagem documental](document-modeling.md) e [embedding](embedding-referencing.md).

## Fontes

- [SRC-005](../sources/mongodb-slides.md), páginas 5–7.
