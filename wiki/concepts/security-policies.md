---
type: concept
title: Políticas de segurança
description: Expressões e operações que controlam o acesso por linha.
tags:
- postgresql
- security
sources:
- id: policy
  resource: https://www.postgresql.org/docs/current/sql-createpolicy.html
  title: PostgreSQL — CREATE POLICY
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# Políticas de segurança

Uma política pode limitar operações e roles. `USING` avalia linhas existentes; `WITH CHECK` valida os novos valores de INSERT e UPDATE. Uma condição falsa ou nula não autoriza a linha; a falha em WITH CHECK gera erro. [^policy]

Políticas permissivas aplicáveis combinam-se por OR; restritivas por AND, exigindo também uma permissiva aplicável. [^policy]

# Examples

Exemplo fictício, não extraído do banco do grupo. Pressupõe uma tabela documentos com coluna proprietario do tipo text e uma role de teste sem privilégios de bypass, com SELECT concedido.

```sql
ALTER TABLE documentos ENABLE ROW LEVEL SECURITY;
CREATE POLICY leitura_propria ON documentos
FOR SELECT USING (proprietario = current_user::text);
```

Para testar, use duas identidades de teste e registros fictícios com proprietários distintos. Confirme que cada identidade vê somente seus registros. O exemplo não foi executado nesta ingestão.

## Relações

- [RLS](row-level-security.md)
- [Menor privilégio](least-privilege.md)
- [Laboratório 01](../laboratories/lab-01-rls.md)

[^policy]: [CREATE POLICY](../sources/postgresql-rls.md).
