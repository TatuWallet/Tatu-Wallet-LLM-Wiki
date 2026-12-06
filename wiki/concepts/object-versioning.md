---
type: concept
title: Versionamento de objetos
description: Retenção de versões e recuperação após sobrescrita ou exclusão.
tags:
- database
- object-storage
sources:
- id: SRC-008
  resource: /sources/object-storage-slides.md
  title: Slides de Object Store, páginas 15, 18, 21
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# Versionamento de objetos

## Funcionamento

Em um bucket versionado, novas gravações podem criar versões independentes. Em APIs S3 com versionamento ativo, uma exclusão comum pode criar um marcador de exclusão sem remover imediatamente as versões antigas.

## Benefícios e limites

Versões antigas ajudam a recuperar alterações acidentais, mas consomem armazenamento. É necessário controlar permissões de exclusão definitiva e combinar o mecanismo com retenção e ciclo de vida. Versionamento não é um backup independente.

## Exemplo

Uma capa fictícia substituída por uma imagem errada pode ser recuperada a partir de uma versão anterior, se esta ainda estiver retida e acessível.

## Relações

- [Object Storage](object-storage.md)
- [Ciclo de vida](object-lifecycle.md)
- [Durabilidade e disponibilidade](object-durability.md)
- [Metadados](object-metadata.md)

## Fontes

- [SRC-008 — Slides de Object Store](../sources/object-storage-slides.md), páginas 15, 18, 21.
