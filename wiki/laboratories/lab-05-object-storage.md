---
type: laboratory
title: Laboratório 05 — Object Storage
description: Integração acadêmica de uma aplicação Spring Boot com armazenamento de objetos.
tags:
- laboratory
- spring-boot
- object-storage
sources:
- id: SRC-001
  resource: /sources/relatorio-bd2.md
  title: Relatório BD II, página 11
- id: SRC-008
  resource: /sources/object-storage-slides.md
  title: Slides de Object Store, páginas 2–31
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# Laboratório 05 — Object Storage

## Objetivo

Integrar um serviço externo para armazenamento de arquivos, usando uma interface compatível com S3.

## Implementação relatada

Segundo o relatório do grupo (página 11), a API Spring Boot foi conectada ao Neon Object Storage. Foram desenvolvidos componentes para configuração, teste de conexão, serviço de arquivos e controlador; um bucket foi configurado. O relatório afirma que o envio de arquivos foi testado com sucesso.

Não são reproduzidos nomes internos de buckets, endpoints, credenciais, código privado ou configurações de produção. O código e os resultados não foram verificados independentemente nesta ingestão.

## Relação com a teoria

- [Object Storage](../concepts/object-storage.md) — separação entre bytes e dados consultáveis.
- [API S3](../concepts/s3-api.md) — interface utilizada na integração relatada.
- [Modelos de armazenamento](../concepts/storage-models.md) — alternativas e critérios.
- [Metadados](../concepts/object-metadata.md) — identificação e informações sobre objetos.
- [Persistência poliglota](../concepts/polyglot-persistence.md) — seleção de tecnologias por carga.
- [URLs pré-assinadas](../concepts/presigned-urls.md) e [consistência](../concepts/object-storage-consistency.md) — estratégias estudadas, não comprovadas no projeto.

## Verificação e próximos testes

O relatório confirma, como relato do grupo, configuração da integração e teste de envio. Não comprova uso de versionamento, multipart, URLs pré-assinadas, políticas de retenção ou reconciliação. Testes futuros sugeridos: upload e download autorizados, negação de acesso indevido, objeto ausente, indisponibilidade do serviço e falha parcial entre os armazenamentos, caso haja integração com o banco.

## Fontes

- [SRC-001 — Relatório BD II](../sources/relatorio-bd2.md), página 11.
- [SRC-008 — Slides de Object Store](../sources/object-storage-slides.md), páginas 2–31. Teoria da disciplina.
