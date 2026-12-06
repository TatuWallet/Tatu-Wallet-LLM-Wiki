---
type: laboratory
title: Laboratório 02 — Modelagem NoSQL
description: Adaptação acadêmica do modelo relacional para documentos.
tags:
- mongodb
- nosql
sources:
- id: SRC-001
  resource: /sources/relatorio-bd2.md
  title: SRC-001, páginas 5–7
- id: SRC-005
  resource: /sources/mongodb-slides.md
  title: Slides MongoDB, páginas 17–21
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# Laboratório 02 — Modelagem NoSQL

## Objetivo

Adaptar o modelo relacional anterior para MongoDB Atlas considerando padrões de acesso, sem copiar automaticamente cada tabela para uma coleção.

## Implementação relatada

O grupo descreveu seis coleções. Informações de leitura conjunta foram incorporadas em documentos; entidades independentes, históricos e registros com crescimento contínuo foram separados e relacionados por identificadores. A estrutura interna, nomes de campos e configurações não são reproduzidos por decisão de privacidade.

## Conhecimentos aplicados

- [Modelagem documental](../concepts/document-modeling.md).
- [Embedding e referencing](../concepts/embedding-referencing.md).
- [Workload](../concepts/workload.md).
- [Comparação relacional e documental](../concepts/relational-vs-document.md).

## Estado de verificação

Implementação relatada pelo grupo; código, configuração do Atlas e testes não foram verificados independentemente. CRUD e schema validation são conteúdos teóricos, não evidência de implementação específica.

Fonte teórica: [slides MongoDB](../sources/mongodb-slides.md), páginas 17–21.

## Fontes

- [SRC-001](../sources/relatorio-bd2.md), páginas 5–7.
