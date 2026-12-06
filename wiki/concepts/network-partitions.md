---
type: concept
title: Partições de rede
description: Falhas de comunicação entre grupos de nós ainda ativos.
tags:
- database
- distributed-systems
sources:
- id: SRC-009
  resource: /sources/acid-base-cap-pacelc-slides.md
  title: Slides ACID, BASE, CAP e PACELC, páginas 46–61, 62–72
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# Partições de rede

## Definição

A aula apresenta duas réplicas que continuam executando, mas deixam de trocar mensagens. Uma partição de rede é uma falha de comunicação; não é o mesmo que dividir uma tabela em partes nem necessariamente desligar um servidor.

## Consequência

Durante a falha, um grupo pode não saber se o outro confirmou uma escrita. Responder com o estado local pode produzir uma resposta desatualizada; aguardar ou recusar uma operação pode preservar consistência ao custo de disponibilidade.

## Recuperação

Se escritas foram aceitas nos dois lados, o sistema precisa de regras de reconciliação. A escolha de comportamento depende da operação e das invariantes de negócio.

## Relações

- [CAP](cap-theorem.md).
- [Réplicas](read-replicas.md).
- [Particionamento de tabelas](table-partitioning.md).
- [Sharding](sharding.md).
- [Laboratório 06](../laboratories/lab-06-acid-cap.md).

## Fontes

- [SRC-009 — Slides da disciplina](../sources/acid-base-cap-pacelc-slides.md), páginas 46–61, 62–72.
