---
type: concept
title: Persistência poliglota
description: Seleção de mecanismos de armazenamento conforme o tipo de carga.
tags:
- database
- scalability
sources:
- id: SRC-006
  resource: /sources/database-scaling-slides.md
  title: SRC-006, páginas 18–21
- id: SRC-008
  resource: /sources/object-storage-slides.md
  title: Slides de Object Store, páginas 7–8, 30–31
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# Persistência poliglota

## Princípio

Escolher tecnologias conforme necessidades de leitura, escrita, integridade e volume, em vez de forçar um único armazenamento a atender toda carga.

| Carga ilustrativa da aula | Tecnologia |
|---|---|
| Registros transacionais | Banco relacional |
| Sessões e acesso rápido por chave | Redis |
| Busca textual | Motor de busca |
| Arquivos grandes | Object storage |
| Análises e agregações | Banco colunar |

## Trade-offs

Mais tecnologias podem exigir mais operação, monitoramento e integração. A escolha deve responder a necessidades comprovadas, não à popularidade de uma ferramenta.

## Relações

- [Relacional versus documental](relational-vs-document.md).
- [Cache](database-caching.md).
- [Escalabilidade](database-scalability.md).

O [Object Storage](object-storage.md) separa os bytes dos dados consultáveis. A aula de Object Store também apresenta a separação entre computação analítica e armazenamento de dados em buckets. Quando os dados são mantidos em sistemas distintos, a [consistência entre banco e bucket](object-storage-consistency.md) precisa ser tratada explicitamente. Consulte o [Laboratório 05](../laboratories/lab-05-object-storage.md).

## Fontes

- [SRC-006 — Slides de escalabilidade](../sources/database-scaling-slides.md), páginas 18–21.
- [SRC-008 — Slides de Object Store](../sources/object-storage-slides.md), páginas 7–8 e 30–31.
