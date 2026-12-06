---
type: concept
title: Durabilidade, disponibilidade e backup
description: Distinção entre preservar os dados e mantê-los acessíveis.
tags:
- database
- object-storage
sources:
- id: SRC-008
  resource: /sources/object-storage-slides.md
  title: Slides de Object Store, páginas 19–21
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# Durabilidade, disponibilidade e backup

## Distinção

Durabilidade representa a capacidade de preservar os objetos ao longo do tempo. Disponibilidade representa a capacidade de atender operações no momento em que são solicitadas. Um objeto pode continuar preservado mesmo durante indisponibilidade temporária.

## Proteção física

Replicação mantém cópias. Erasure coding separa dados em fragmentos e adiciona redundância para reconstrução após perdas. A aula ilustra que três cópias de 120 TB ocupam 360 TB, enquanto um esquema idealizado 8+4 ocupa 180 TB, sem contabilizar metadados e outros custos. A reconstrução pode exigir CPU e tráfego de rede.

## Backup

Replicar dados não protege necessariamente contra exclusão indevida ou comprometimento de credenciais. Versionamento, retenção protegida e cópias independentes podem reduzir esses riscos. Testar restauração é indispensável. Garantias numéricas de serviço dependem do fornecedor e da classe contratada.

## Relações

- [Object Storage](object-storage.md)
- [Versionamento](object-versioning.md)
- [Ciclo de vida](object-lifecycle.md)
- [Réplicas de leitura](read-replicas.md)

## Fontes

- [SRC-008 — Slides de Object Store](../sources/object-storage-slides.md), páginas 19–21.
