---
type: concept
title: URLs pré-assinadas e acesso a objetos
description: Acesso temporário autorizado sem distribuir credenciais permanentes.
tags:
- database
- object-storage
sources:
- id: SRC-008
  resource: /sources/object-storage-slides.md
  title: Slides de Object Store, páginas 24–27
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# URLs pré-assinadas e acesso a objetos

## Princípio

Um serviço autorizado pode gerar uma URL assinada que permite uma operação específica sobre um objeto durante um prazo limitado. Quem possuir a URL poderá utilizá-la dentro das condições de validade; por isso, trate-a como informação sensível.

## Download e upload direto

Para download, a aplicação verifica a autorização e entrega uma URL temporária. O cliente busca os bytes diretamente no bucket. Para upload, a aplicação pode registrar um estado pendente e emitir uma URL de escrita; após o envio, verifica o objeto e confirma o registro.

## Segurança

Manter buckets privados por padrão. Usar menor privilégio, prazo curto e restrições adequadas à operação. Não colocar URLs assinadas reais em logs ou documentação. Validar tipo, tamanho e propriedade do objeto antes de torná-lo disponível. A assinatura não substitui a autorização da aplicação, e expiração não significa revogação imediata.

## Relações

- [Object Storage](object-storage.md)
- [API S3](s3-api.md)
- [Menor privilégio](least-privilege.md)
- [Consistência](object-storage-consistency.md)
- [Laboratório 05](../laboratories/lab-05-object-storage.md)

## Fontes

- [SRC-008 — Slides de Object Store](../sources/object-storage-slides.md), páginas 24–27.
