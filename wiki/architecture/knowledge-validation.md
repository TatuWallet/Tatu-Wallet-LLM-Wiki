---
type: architecture
title: Arquitetura da validação de conhecimento
description: Escopo da operação LINT e separação entre validação estrutural e 
  revisão humana.
tags:
- architecture
- tatu-wallet
sources:
- id: SRC-003
  resource: 
    https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md
  title: OKF v0.3 — referência adotada pelo projeto
- id: SRC-002
  resource: https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
  title: LLM Wiki — referência metodológica registrada no projeto
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# Arquitetura da validação de conhecimento

## Validação automatizada

O script `scripts/validate_wiki.py` utiliza Python, ruamel.yaml e markdown-it-py. Percorre a pasta `wiki/`, interpreta frontmatter, resolve links relativos e recursos internos de proveniência, verifica alcançabilidade pelo índice, títulos repetidos e datas do log. Também procura padrões conhecidos de credenciais e utiliza `git ls-files` para detectar caminhos restritos rastreados.

```mermaid
flowchart LR
    A[Wiki Markdown] --> B[Parser YAML e Markdown]
    B --> C[Validação estrutural e grafo]
    D[Git ls-files] --> C
    C --> E[Erros e avisos]
    E --> F[Revisão humana]
```

O script é local e somente leitura. Não consulta os PDFs nem acessa links externos. As regras do projeto são mais específicas que os requisitos mínimos do OKF e não constituem certificação integral.

## Resultado local de referência

Em 2026-12-06, antes da adição destas páginas de arquitetura, o resultado informado pelo usuário foi: 69 Markdown, 64 páginas de conhecimento, 467 links internos, 76 referências internas em `sources`, 11 referências externas não acessadas, zero arquivos restritos rastreados, zero erros e zero avisos. Os sete testes unitários passaram em 0,044 s. Evidência registrada em `docs/lint-validation.md`.

## Limitações e revisão

O LINT não verifica a verdade de afirmações, a qualidade de todo o conteúdo, exemplos SQL em execução, o código do Tatu Wallet, o histórico Git, âncoras Markdown, links externos ou todos os possíveis segredos. Revisão humana e testes autorizados do produto são complementares. Um resultado com zero erros não substitui essas etapas.

A cada alteração, executar novamente o validador e os testes. Registrar o resultado no [histórico](../log.md), sem sobrescrever resultados anteriores. Ver [ingestão](knowledge-ingestion.md) e [consulta](knowledge-retrieval.md).
