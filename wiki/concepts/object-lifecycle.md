---
type: concept
title: Ciclo de vida de objetos
description: Políticas de retenção, transição de classes e expiração.
tags:
- database
- object-storage
sources:
- id: SRC-008
  resource: /sources/object-storage-slides.md
  title: Slides de Object Store, páginas 18, 21–22, 29
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# Ciclo de vida de objetos

## Políticas

Regras baseadas em idade, prefixos ou outros critérios podem remover objetos temporários, mover objetos antigos para classes menos acessadas ou expirar versões antigas, se suportado pelo serviço.

## Exemplo fictício

| Categoria | Regra ilustrativa |
|---|---|
| Artefatos temporários | Expirar após um dia |
| Capas de livros em uso | Manter em classe de acesso frequente |
| Exportações históricas | Avaliar classe de arquivo após período definido |

## Trade-offs

Classes de armazenamento mais econômicas podem trazer custos de recuperação, permanência mínima e latência maior. A política precisa respeitar requisitos de retenção e recuperação. Não presumir que expiração de objetos equivale a TTL de um cache: são mecanismos diferentes, com objetivos e garantias distintos.

## Relações

- [Object Storage](object-storage.md)
- [Versionamento](object-versioning.md)
- [Durabilidade](object-durability.md)
- [TTL](ttl.md)
- [Multipart upload](multipart-upload.md)

## Fontes

- [SRC-008 — Slides de Object Store](../sources/object-storage-slides.md), páginas 18, 21–22, 29.
