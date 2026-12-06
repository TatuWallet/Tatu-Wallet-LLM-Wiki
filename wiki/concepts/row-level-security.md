---
type: concept
title: Row Level Security
description: Autorização de acesso às linhas de tabelas.
tags:
- postgresql
- security
- rls
sources:
- id: SRC-004
  resource: https://www.postgresql.org/docs/current/ddl-rowsecurity.html
  title: PostgreSQL — Row Security Policies
- id: SRC-001
  resource: /sources/relatorio-bd2.md
  title: Relatório Final de Banco de Dados II, páginas 2–4
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# Row Level Security (RLS)

RLS acrescenta condições de autorização aos privilégios de tabela. Com RLS habilitado, sem política aplicável o acesso normal às linhas é negado. [^SRC-004]

## Aplicação

Habilitar com `ALTER TABLE ... ENABLE ROW LEVEL SECURITY` e definir [políticas de segurança](security-policies.md). O mecanismo complementa o [menor privilégio](least-privilege.md).

## Limites

Superusuários e roles BYPASSRLS não são restringidos; o dono da tabela normalmente também não, salvo FORCE ROW LEVEL SECURITY. Operações como TRUNCATE não são filtradas por RLS. [^SRC-004]

A identidade do usuário da aplicação precisa ser associada corretamente à sessão do banco. Não se deve pressupor que `current_user` identifica cada cliente quando todos compartilham uma role.

## Prática

[Laboratório 01](../laboratories/lab-01-rls.md). O grupo relatou isolamento dos registros no banco; a implementação não foi testada nesta ingestão. [^SRC-001]

[^SRC-004]: [Documentação oficial](../sources/postgresql-rls.md).
[^SRC-001]: [Relatório, pp. 2–4](../sources/relatorio-bd2.md).
