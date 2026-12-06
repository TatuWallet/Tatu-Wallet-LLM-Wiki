---
type: concept
title: Princípio do menor privilégio
description: Concessão apenas das permissões necessárias.
tags:
- security
- authorization
sources:
- id: SRC-001
  resource: /sources/relatorio-bd2.md
  title: Relatório Final de Banco de Dados II, páginas 2–4
- id: SRC-004
  resource: https://www.postgresql.org/docs/current/ddl-rowsecurity.html
  title: PostgreSQL — Row Security Policies
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# Princípio do menor privilégio

O princípio consiste em conceder a cada identidade somente os acessos necessários às suas tarefas. No laboratório, o grupo relatou separar operações de leitura e escrita conforme as responsabilidades de cada identidade. [^SRC-001]

## Aplicação

Combine privilégios de tabela e [políticas RLS](security-policies.md). A política não substitui os privilégios SQL necessários à operação. [^SRC-004]

Como recomendação de revisão, teste acessos permitidos e negados com identidades sem privilégios administrativos; não utilize credenciais reais nos exemplos.

## Relações

- [RLS](row-level-security.md)
- [Laboratório 01](../laboratories/lab-01-rls.md)

[^SRC-001]: [Relatório, pp. 3–4](../sources/relatorio-bd2.md).
[^SRC-004]: [Documentação oficial](../sources/postgresql-rls.md).
