---
type: concept
title: Bloqueio otimista
description: Detecção de atualização concorrente por meio de versão.
tags:
- database
- transactions
sources:
- id: SRC-009
  resource: /sources/acid-base-cap-pacelc-slides.md
  title: Slides ACID, BASE, CAP e PACELC, páginas 30–36
- id: SRC-001
  resource: /sources/relatorio-bd2.md
  title: Relatório BD II, páginas 12
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# Bloqueio otimista

## Princípio

O bloqueio otimista pressupõe que conflitos são relativamente raros. Uma operação lê o registro e sua versão; na escrita, exige que essa versão continue válida. Se outra operação alterou o registro, a condição falha e o conflito precisa ser tratado.

## Exemplo didático (SQL)

```sql
UPDATE itens
SET quantidade = 15, versao = versao + 1
WHERE id = 42 AND versao = 3;
```

O exemplo pressupõe uma tabela fictícia e que a versão 3 foi lida anteriormente. Se nenhuma linha for atualizada, a aplicação deve investigar o conflito ou a ausência do registro. O exemplo não é o esquema do projeto e não foi executado.

## JPA e Hibernate

`@Version` permite que a camada de persistência confira a versão da entidade nas atualizações. Isso detecta conflitos em vez de resolver automaticamente todas as regras de concorrência. O relatório registra que o grupo adicionou esse mecanismo e tratou conflitos com HTTP 409. A implementação não foi verificada no código.

## Limitações

Alta taxa de conflitos pode aumentar novas tentativas. Uma repetição deve reler e revalidar o estado. Efeitos externos não devem ser repetidos indiscriminadamente.

## Relações

- [Isolamento](transaction-isolation.md).
- [Bloqueio pessimista](pessimistic-locking.md).
- [Metadados e escritas condicionais por ETag](object-metadata.md).
- [Laboratório 06](../laboratories/lab-06-acid-cap.md).

## Fontes

- [SRC-009 — Slides da disciplina](../sources/acid-base-cap-pacelc-slides.md), páginas 30–36.
- [SRC-001 — Relatório BD II](../sources/relatorio-bd2.md), páginas 12.
