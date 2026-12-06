---
type: architecture
title: Arquitetura da consulta de conhecimento
description: Protocolo QUERY, rastreabilidade e evidência de reprodução local.
tags:
- architecture
- tatu-wallet
sources:
- id: SRC-002
  resource: https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
  title: LLM Wiki — referência metodológica registrada no projeto
- id: SRC-003
  resource: 
    https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md
  title: OKF v0.3 — referência adotada pelo projeto
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# Arquitetura da consulta de conhecimento

## Protocolo QUERY

A consulta começa pelo [índice raiz](../index.md), segue pelos índices de conceitos, laboratórios e fontes, e seleciona páginas relevantes. Um agente autorizado sintetiza a resposta com referências a caminhos relativos à raiz do repositório e, quando possível, seções utilizadas. Não há necessidade de consultar os PDFs para uma pergunta coberta pela Wiki.

A operação é somente leitura por padrão. Se faltarem evidências, declarar a lacuna, sem inventar números, código ou funcionalidades. A decisão de incorporar uma síntese nova pertence à operação de manutenção revisada.

## Demonstração reproduzida

Em 2026-12-06, a consulta Q03 foi reproduzida em um agente de IA no VS Code. A pergunta relacionou a atomicidade do PostgreSQL à consistência entre banco e Object Storage. A primeira resposta trouxe títulos; após correção, passou a incluir caminhos e seções consultadas.

O resultado distinguiu falhas parciais, estados intermediários, filas, idempotência e reconciliação de funcionalidades realmente comprovadas no Tatu Wallet. O registro está em `docs/query-validation.md`, fora do bundle.

Páginas centrais da consulta:

- [ACID](../concepts/acid.md).
- [Consistência entre banco e bucket](../concepts/object-storage-consistency.md).
- [Processamento assíncrono](../concepts/async-processing.md).
- [Consistência eventual](../concepts/eventual-consistency.md).
- [Laboratório 05](../laboratories/lab-05-object-storage.md) e [Laboratório 06](../laboratories/lab-06-acid-cap.md).

## Limites

A resposta Q03 foi aprovada na revisão da resposta apresentada; os outros cinco casos de referência permanecem pendentes de reprodução local. Não houve auditoria independente dos arquivos acessados pelo agente. Instruções de acesso devem ser acompanhadas por isolamento e permissões apropriados.
