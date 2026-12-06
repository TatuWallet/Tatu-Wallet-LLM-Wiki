---
type: concept
title: Consistência entre banco e Object Storage
description: Tratamento de falhas parciais em operações entre dois armazenamentos.
tags:
- database
- object-storage
sources:
- id: SRC-008
  resource: /sources/object-storage-slides.md
  title: Slides de Object Store, páginas 16, 27–29, 31
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# Consistência entre banco e Object Storage

## Consistência do serviço e da aplicação

O fornecedor pode oferecer consistência forte para determinadas operações sobre objetos ou consistência eventual. É necessário verificar sua documentação. Mesmo com consistência forte dentro de cada serviço, não surge automaticamente uma transação única entre o banco e o bucket.

## Falhas parciais

- Objeto órfão: upload confirmado, registro no banco não criado.
- Referência inválida: registro aponta para objeto ausente.
- Exclusão incompleta: um dos sistemas conclui a operação e o outro falha.

## Estratégias

Em um fluxo simples, criar o objeto antes de publicar sua referência e remover a referência antes de excluir os bytes reduz referências inválidas, mas pode gerar órfãos. Estados pendente/ativo permitem verificar o upload antes de publicar. Uma fila durável de exclusões pode registrar tentativas e repetir operações de forma idempotente. Reconciliação periódica pode identificar divergências; políticas de expiração ajudam a limpar temporários. A limpeza deve verificar referências e evitar apagar objetos válidos.

## Exemplo didático

Uma biblioteca fictícia só publica a capa depois de validar sua existência. Se a confirmação no banco falhar, uma rotina pode detectar o objeto sem referência e removê-lo após um período de segurança. Não se trata de atomicidade distribuída.

## Relações

- [Object Storage](object-storage.md)
- [Processamento assíncrono](async-processing.md)
- [Persistência poliglota](polyglot-persistence.md)
- [URLs pré-assinadas](presigned-urls.md)
- [Cache Aside](cache-aside.md)
- [Laboratório 05](../laboratories/lab-05-object-storage.md)

- [Transações](transactions.md) e [ACID](acid.md) — limites da atomicidade local.
- [Teorema CAP](cap-theorem.md) — problema distinto, de coordenação durante partições.

## Fontes

- [SRC-008 — Slides de Object Store](../sources/object-storage-slides.md), páginas 16, 27–29, 31.
