---
type: concept
title: Object Storage
description: Armazenamento de objetos endereçados por chave, separado da aplicação.
tags:
- database
- object-storage
sources:
- id: SRC-008
  resource: /sources/object-storage-slides.md
  title: Slides de Object Store, páginas 2–11, 22–23, 28–31
- id: SRC-006
  resource: /sources/database-scaling-slides.md
  title: Slides de escalabilidade, página 18
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# Object Storage

## Definição

Um armazenamento de objetos mantém dados binários e metadados identificados por uma chave dentro de um bucket. O acesso normalmente ocorre por uma API de rede, em vez de operações de edição de um arquivo aberto.

## Quando utilizar

Arquivos grandes, imagens, vídeos, exportações e outros artefatos entregues como unidades completas são candidatos. Um banco relacional pode guardar a chave, tamanho, tipo de conteúdo e relacionamento com a entidade; o bucket guarda os bytes.

Para arquivos pequenos cuja atualização precise participar da mesma transação que o registro, armazenar os bytes no banco pode ser uma escolha válida. A separação não é uma regra absoluta.

## Exemplo didático

Uma biblioteca fictícia guarda a capa de um livro no bucket e mantém no banco seu identificador e a chave do objeto. A aplicação autoriza o acesso antes de entregar o arquivo. A aplicação e o bucket podem escalar separadamente.

## Limites

Armazenamento de objetos não substitui consultas relacionais, e uma operação entre banco e bucket exige tratamento próprio de falhas. A compatibilidade com S3 varia por fornecedor.

## Relações

- [Modelos de armazenamento](storage-models.md)
- [API S3](s3-api.md)
- [Metadados](object-metadata.md)
- [Persistência poliglota](polyglot-persistence.md)
- [Consistência entre sistemas](object-storage-consistency.md)
- [Laboratório 05](../laboratories/lab-05-object-storage.md)

## Fontes

- [SRC-008 — Slides de Object Store](../sources/object-storage-slides.md), páginas 2–11, 22–23, 28–31.
- [SRC-006 — Escalabilidade](../sources/database-scaling-slides.md), página 18.
