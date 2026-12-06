---
type: concept
title: API S3
description: Operações de armazenamento compatíveis com o modelo de objetos.
tags:
- database
- object-storage
sources:
- id: SRC-008
  resource: /sources/object-storage-slides.md
  title: Slides de Object Store, páginas 9–12, 23–24
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# API S3

## Operações

| Operação | Finalidade |
|---|---|
| PUT | Criar ou substituir um objeto |
| GET | Recuperar conteúdo; pode admitir leitura por intervalo |
| HEAD | Consultar metadados sem baixar o corpo |
| DELETE | Remover um objeto ou criar marcador de exclusão conforme configuração |
| ListObjects | Listar chaves, com prefixos e paginação |

## Chaves e prefixos

A chave `livros/exemplo/capa.png` é um identificador fictício. As barras podem ser interpretadas como prefixos pela listagem, mas não implicam necessariamente uma árvore de diretórios real. Renomear costuma envolver copiar e excluir.

## Compatibilidade

Uma API compatível com S3 permite reaproveitar bibliotecas, mas não garante suporte a todos os recursos. Verifique operações, autenticação, consistência e limites do serviço escolhido. Não utilizar credenciais reais em exemplos.

## Relações

- [Object Storage](object-storage.md)
- [Metadados](object-metadata.md)
- [Multipart upload](multipart-upload.md)
- [URLs pré-assinadas](presigned-urls.md)
- [Laboratório 05](../laboratories/lab-05-object-storage.md)

## Fontes

- [SRC-008 — Slides de Object Store](../sources/object-storage-slides.md), páginas 9–12, 23–24.
