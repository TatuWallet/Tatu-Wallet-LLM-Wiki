---
type: concept
title: Invalidação de cache
description: Estratégias para reduzir respostas desatualizadas.
tags:
- cache
- database
- redis
sources:
- id: SRC-001
  resource: /sources/relatorio-bd2.md
  title: Relatório BD II, páginas 9–10
- id: SRC-006
  resource: /sources/database-scaling-slides.md
  title: Slides de escalabilidade, página 9
- id: SRC-007
  resource: /sources/redis-documentation.md
  title: Documentação oficial Redis — Cache-aside
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# Invalidação de cache

## Problema

Uma entrada pode continuar no cache depois de uma alteração na fonte. É preciso decidir como e quando deixar de utilizá-la.

## Estratégias

- Expiração: aguardar o TTL e consultar novamente a fonte no próximo miss.
- Invalidação explícita: remover a chave após confirmar uma alteração na origem.

A remoção pode falhar; outra requisição concorrente pode repopular uma versão antiga. TTL, retentativas controladas ou mecanismos de versionamento podem reduzir riscos, sem garantir consistência forte por si sós.

## Segurança

Dados dependentes da identidade não devem compartilhar uma chave global sem autorização adequada. O cache não substitui o controle de acesso da aplicação ou do banco.

## Relações

- [TTL](ttl.md)
- [Cache Aside](cache-aside.md)
- [Row Level Security](row-level-security.md)
- [Políticas de segurança](security-policies.md)

## Fontes

- [SRC-001 — Relatório BD II, páginas 9–10](../sources/relatorio-bd2.md)
- [SRC-006 — Slides de escalabilidade, página 9](../sources/database-scaling-slides.md)
- [SRC-007 — Documentação oficial Redis — Cache-aside](../sources/redis-documentation.md)
