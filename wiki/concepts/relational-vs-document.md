---
type: concept
title: Modelo relacional versus documental
description: Comparação baseada nos padrões de acesso.
tags:
- mongodb
- nosql
sources:
- id: SRC-001
  resource: /sources/relatorio-bd2.md
  title: SRC-001, páginas 5–7
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# Modelo relacional versus documental

O modelo relacional organiza dados em tabelas, relacionamentos e restrições. O documental organiza informações em documentos que podem ser aninhados e desnormalizados.

O relatório destaca que um sistema pequeno pode ser bem atendido por banco relacional; a escolha depende da carga, relações cruzadas e integridade. MongoDB pode ser útil quando informações são lidas em bloco ou a estrutura varia.

Escalabilidade e desempenho dependem da implementação e do workload; não são garantidos apenas pela escolha do modelo. Veja [workload](workload.md), [modelagem documental](document-modeling.md) e [Laboratório 02](../laboratories/lab-02-nosql.md).

## Fontes

- [SRC-001](../sources/relatorio-bd2.md), páginas 5–7.
