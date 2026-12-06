---
type: concept
title: Metadados de objetos e ETag
description: Identificação, descrição e operações condicionais sobre objetos.
tags:
- database
- object-storage
sources:
- id: SRC-008
  resource: /sources/object-storage-slides.md
  title: Slides de Object Store, páginas 9–14
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# Metadados de objetos e ETag

## Anatomia

Um objeto pode possuir chave, bytes, tamanho, tipo de conteúdo, data de modificação, ETag, metadados personalizados e identificador de versão, quando suportado.

## Leitura condicional

Um cliente que já possui um ETag pode enviar `If-None-Match` em uma nova leitura. Se a representação não mudou, o servidor pode retornar 304 sem reenviar o conteúdo.

## Escrita condicional

`If-None-Match: *` pode impedir sobrescrita de uma chave existente. `If-Match` pode exigir que o ETag ainda corresponda ao observado anteriormente; se a condição falhar, a operação pode retornar 412. Essas operações ajudam a evitar conflitos de atualização onde há suporte.

ETag é um identificador de versão da representação, não necessariamente um hash MD5 nem prova universal de integridade. Para checagem de bytes, use mecanismos de checksum documentados pelo fornecedor.

## Relações

- [Object Storage](object-storage.md)
- [API S3](s3-api.md)
- [Invalidação de cache](cache-invalidation.md)
- [Versionamento](object-versioning.md)

## Fontes

- [SRC-008 — Slides de Object Store](../sources/object-storage-slides.md), páginas 9–14.
