---
type: concept
title: Multipart upload
description: Transferência de objetos grandes em partes, com reenvio seletivo.
tags:
- database
- object-storage
sources:
- id: SRC-008
  resource: /sources/object-storage-slides.md
  title: Slides de Object Store, páginas 17–18
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# Multipart upload

## Fluxo

1. Inicializar o envio multipart.
2. Dividir os bytes em partes e enviar cada parte.
3. Repetir somente as partes que falharem.
4. Finalizar o envio após confirmar as partes necessárias.

A paralelização pode reduzir o tempo de transferência. Partes incompletas podem ocupar espaço; é importante abortar uploads abandonados ou configurar limpeza quando suportada.

Os limites de tamanho de partes, quantidade de partes e tamanho máximo do objeto devem ser consultados no fornecedor. Os números dos slides são exemplos do serviço discutido na aula, não limites universais.

## Exemplo

Um vídeo fictício de grande tamanho pode ser dividido em partes; se a conexão cair durante uma parte, não é necessário retransmitir todo o arquivo.

## Relações

- [Object Storage](object-storage.md)
- [API S3](s3-api.md)
- [Ciclo de vida](object-lifecycle.md)
- [Processamento assíncrono](async-processing.md)

## Fontes

- [SRC-008 — Slides de Object Store](../sources/object-storage-slides.md), páginas 17–18.
