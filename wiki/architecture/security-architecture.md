---
type: architecture
title: Arquitetura de segurança e privacidade
description: Separação entre controles da Wiki e mecanismos estudados para o 
  produto.
tags:
- architecture
- tatu-wallet
sources:
- id: SRC-001
  resource: /sources/relatorio-bd2.md
  title: Relatório Final de Banco de Dados II, páginas 2–12
- id: SRC-004
  resource: /sources/postgresql-rls.md
  title: PostgreSQL — Row Security Policies
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# Arquitetura de segurança e privacidade

## Segurança da Wiki

O repositório é privado, com acesso autorizado pelo grupo. Os materiais originais ficam na pasta `raw/`, excluída do versionamento. Segredos não pertencem à Wiki nem ao Git, mesmo privado. Antes de cada commit, revisar as alterações e rodar o validador. O LINT local informou zero caminhos restritos rastreados na validação inicial; não é uma auditoria do histórico.

Agentes externos devem receber somente documentos autorizados e revisados. `.gitignore` não impede leitura de arquivos locais. Para reduzir exposição, usar uma cópia de trabalho contendo apenas os Markdown aprovados ou permissões efetivamente restritas. Desativar sincronização não autorizada e evitar publicar o grafo privado.

Se um segredo for exposto, revogar ou rotacionar imediatamente, comunicar responsáveis e avaliar remoção do histórico. O procedimento de segurança está em `SECURITY.md` na raiz.

## Segurança do Tatu Wallet

O [Laboratório 01](../laboratories/lab-01-rls.md) relata políticas no PostgreSQL. O [RLS](../concepts/row-level-security.md) atua sobre linhas de tabela e complementa autenticação e autorização da aplicação. A eficácia depende da identidade e dos privilégios utilizados. Aplicar [menor privilégio](../concepts/least-privilege.md).

A aula de Object Storage aborda [URLs pré-assinadas](../concepts/presigned-urls.md) e controle de acesso temporário. Isso é conteúdo estudado, não prova de adoção dessas URLs no projeto.

## Fronteira de confiança

Os controles relatados para o produto não garantem a segurança da Wiki, e a validação da Wiki não demonstra a segurança do banco de dados. Ambos exigem revisão própria. Ver [validação do conhecimento](knowledge-validation.md).
