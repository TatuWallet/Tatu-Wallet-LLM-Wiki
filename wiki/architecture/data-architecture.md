---
type: architecture
title: Arquitetura conceitual de dados
description: Papéis das tecnologias estudadas e relatadas, com limites de 
  evidência.
tags:
- architecture
- tatu-wallet
sources:
- id: SRC-001
  resource: /sources/relatorio-bd2.md
  title: Relatório Final de Banco de Dados II, páginas 2–12
- id: SRC-006
  resource: /sources/database-scaling-slides.md
  title: Escalando um banco de dados — armazenamento especializado
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# Arquitetura conceitual de dados

## Perspectivas de persistência

| Tecnologia | Papel estudado ou relatado | Estado da evidência |
|---|---|---|
| PostgreSQL | Modelo relacional e RLS | Relatado nos laboratórios 01 e 06 |
| MongoDB | Alternativa de modelagem orientada a documentos | Atividade relatada no laboratório 02; coexistência em produção não demonstrada |
| Redis | Cache de leitura com expiração e fallback | Relatado no laboratório 04 |
| Object Storage | Armazenamento externo de arquivos, interface S3 | Relatado no laboratório 05 |

O desenho abaixo é um mapa de responsabilidades acadêmicas, não uma topologia real ou declaração de que todas as tecnologias estejam implantadas em conjunto.

```mermaid
flowchart TD
    A[Aplicação - contexto acadêmico] --> B[PostgreSQL - dados relacionais]
    A --> C[Redis - cache]
    A --> D[Object Storage - arquivos]
    A -. alternativa estudada .-> E[MongoDB - documentos]
```

## Critérios de decisão

- [Modelagem documental](../concepts/document-modeling.md): agrupar dados conforme o workload.
- [Persistência poliglota](../concepts/polyglot-persistence.md): selecionar armazenamento pela necessidade real, sem multiplicar serviços sem motivo.
- [Escalabilidade](../concepts/database-scalability.md): medir gargalos antes de mudar a arquitetura.
- [Cache Aside](../concepts/cache-aside.md): cache como otimização, com expiração e possibilidade de fallback à origem.
- [Consistência banco/bucket](../concepts/object-storage-consistency.md): operações entre sistemas não são automaticamente uma transação única.

## Limites

Não há evidência de métricas de produção, sharding implantado, protocolo de transação distribuída ou adoção de todas as estratégias estudadas. As decisões aqui são sínteses acadêmicas, não recomendações de alteração imediata da infraestrutura.

Ver [visão do projeto](tatu-wallet-overview.md) e [decisões arquiteturais](architectural-decisions.md).
