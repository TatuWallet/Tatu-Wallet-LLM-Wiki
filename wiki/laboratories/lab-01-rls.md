---
type: laboratory
title: Laboratório 01 — Row Level Security
description: Síntese da atividade de autorização no banco relacional.
tags:
- laboratory
- postgresql
- security
sources:
- id: SRC-001
  resource: /sources/relatorio-bd2.md
  title: Relatório Final de Banco de Dados II, páginas 2–4
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# Laboratório 01 — Row Level Security

## Objetivo

Aplicar autorização por linha ao banco relacional do projeto, reduzindo a dependência exclusiva dos filtros da aplicação.

## Implementação relatada

O grupo descreveu a adoção de políticas em seis tabelas, com controle baseado na propriedade dos registros, leitura de dados compartilhados e separação de responsabilidades de escrita. [^SRC-001]

O relatório distingue registros próprios, registros relacionados e catálogos compartilhados. Os nomes das tabelas, campos, expressões reais e configurações foram omitidos deliberadamente.

## Conhecimento aplicado

- [Row Level Security](../concepts/row-level-security.md)
- [Políticas de segurança](../concepts/security-policies.md)
- [Menor privilégio](../concepts/least-privilege.md)

## Revisão pendente

Conferir com o grupo se a síntese representa a atividade. Código e banco não foram acessados nem testados; não há confirmação independente da eficácia das políticas. Os exemplos conceituais são fictícios.

[^SRC-001]: [Relatório, pp. 2–4](../sources/relatorio-bd2.md).
