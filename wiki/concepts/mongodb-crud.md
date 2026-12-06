---
type: concept
title: CRUD no MongoDB
description: Operações de criação, leitura, atualização e exclusão.
tags:
- mongodb
- nosql
sources:
- id: SRC-005
  resource: /sources/mongodb-slides.md
  title: SRC-005, páginas 8–13
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# CRUD no MongoDB

Exemplos autorais em uma coleção fictícia de cursos, para uso apenas em ambiente de teste:

```javascript
db.cursos.insertOne({_id: 101, titulo: "Introdução", ativo: true})
db.cursos.find({ativo: true})
db.cursos.updateOne({_id: 101}, {$set: {titulo: "Fundamentos"}})
db.cursos.updateMany({ativo: false}, {$set: {arquivado: true}})
db.cursos.deleteOne({_id: 101})
```

`updateOne` modifica um documento correspondente; `updateMany` pode modificar vários. A exclusão deve usar filtro específico. Os exemplos não foram executados.

Veja [BSON](bson.md) e [validação de esquema](schema-validation.md).

## Fontes

- [SRC-005](../sources/mongodb-slides.md), páginas 8–13.
