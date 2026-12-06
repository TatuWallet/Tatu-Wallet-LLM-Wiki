---
type: concept
title: Modelos de armazenamento
description: Comparação entre armazenamento em blocos, arquivos, objetos e BLOBs no banco.
tags:
- database
- object-storage
sources:
- id: SRC-008
  resource: /sources/object-storage-slides.md
  title: Slides de Object Store, páginas 2–8, 22, 30
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# Modelos de armazenamento

## Comparação

| Modelo | Interface | Uso comum | Limite típico |
|---|---|---|---|
| Bloco | Blocos de um volume | Disco de um SGBD | Gestão de volumes |
| Arquivo | Caminhos e diretórios | Arquivos compartilhados | Dependência de filesystem/rede |
| Objeto | Chaves e API HTTP | Mídia e artefatos | Substituição em vez de edição no meio |
| BLOB no banco | Coluna ou large object | Dados binários transacionais | Mais carga em backups e replicação |

## Decisão

Uma pasta local pode servir a uma aplicação pequena de instância única, mas réplicas da aplicação não compartilham automaticamente os mesmos arquivos. Volumes persistentes e sistemas de arquivos em rede podem resolver parte do problema. Em object storage, o armazenamento é acessado de maneira independente da instância que atende a requisição.

Considere padrão de acesso, necessidade de edição parcial, consistência transacional, backup e custo operacional antes de escolher.

## Relações

- [Object Storage](object-storage.md)
- [Workload](workload.md)
- [Persistência poliglota](polyglot-persistence.md)
- [Escalabilidade](database-scalability.md)

## Fontes

- [SRC-008 — Slides de Object Store](../sources/object-storage-slides.md), páginas 2–8, 22, 30.
