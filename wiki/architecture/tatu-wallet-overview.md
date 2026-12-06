---
type: architecture
title: Visão acadêmica do Tatu Wallet
description: Síntese do propósito do projeto e dos seis laboratórios, sem 
  detalhes operacionais privados.
tags:
- architecture
- tatu-wallet
sources:
- id: SRC-001
  resource: /sources/relatorio-bd2.md
  title: Relatório Final de Banco de Dados II, páginas 2–12
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# Visão acadêmica do Tatu Wallet

## Contexto

O Tatu Wallet foi descrito pelo grupo como carteira didática para aprendizado de educação financeira e blockchain em ambiente de testes, sem recursos financeiros reais. Esta página não é uma especificação de produção nem inventário completo da infraestrutura.

## Atividades e evidências

| Laboratório | O que foi relatado |
|---|---|
| [01 — RLS](../laboratories/lab-01-rls.md) | Políticas de controle de acesso em PostgreSQL |
| [02 — NoSQL](../laboratories/lab-02-nosql.md) | Adaptação do modelo para MongoDB Atlas |
| [03 — Escalabilidade](../laboratories/lab-03-scalability.md) | Pesquisa e apresentação; não comprova implantação de shards |
| [04 — Cache Aside](../laboratories/lab-04-cache-aside.md) | Integração de cache Redis em consulta de cotação |
| [05 — Object Storage](../laboratories/lab-05-object-storage.md) | Integração Spring Boot com armazenamento de objetos e teste de envio relatado |
| [06 — ACID e CAP](../laboratories/lab-06-acid-cap.md) | Timeout de consultas e bloqueio otimista |

Essas informações derivam do [relatório do grupo](../sources/relatorio-bd2.md); não houve verificação independente do código ou dos serviços.

A documentação é intencionalmente abstrata: não inclui esquema interno, endpoints, nomes de buckets, endereços, segredos ou configurações. Ver [arquitetura de dados](data-architecture.md) e [segurança](security-architecture.md).
