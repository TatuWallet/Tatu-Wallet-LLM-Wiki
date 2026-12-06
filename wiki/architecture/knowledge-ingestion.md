---
type: architecture
title: Arquitetura da ingestão de conhecimento
description: Processo de transformação incremental de fontes em conhecimento 
  rastreável.
tags:
- architecture
- tatu-wallet
sources:
- id: SRC-002
  resource: https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
  title: LLM Wiki — referência metodológica registrada no projeto
- id: SRC-003
  resource: 
    https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md
  title: OKF v0.3 — referência adotada pelo projeto
- id: SRC-001
  resource: /sources/relatorio-bd2.md
  title: Relatório Final de Banco de Dados II, páginas 2–12
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# Arquitetura da ingestão de conhecimento

## Processo adotado

A ingestão foi realizada por laboratório, com assistência de IA e instalação manual de pacotes Markdown. Não existe um serviço de ingestão automática. Os documentos originais permanecem locais; páginas de fonte registram sua origem e escopo.

1. Selecionar material autorizado e revisar informações sensíveis antes do processamento.
2. Identificar a fonte e registrar seu ID no catálogo.
3. Extrair conceitos e sínteses, distinguindo teoria e prática relatada.
4. Criar ou atualizar páginas com `type`, título, descrição, `sources` e `generated`.
5. Conectar páginas por links Markdown e atualizar índices.
6. Registrar a operação no histórico, validar e solicitar revisão humana antes de publicar alterações no GitHub privado.

## Evidências e cobertura

Os seis [laboratórios](../laboratories/index.md) foram representados. Antes da documentação de arquitetura, o LINT local contou 64 páginas de conhecimento: 49 conceitos, uma comparação, seis laboratórios e oito fontes. O número não mede a cobertura integral dos materiais.

- O [relatório acadêmico](../sources/relatorio-bd2.md) fundamenta a implementação relatada.
- As [fontes de conhecimento](../sources/index.md) registram material teórico e documentação técnica.
- O [material de ACID e CAP](../sources/acid-base-cap-pacelc-slides.md) recebeu ingestão temática; não houve transcrição integral de todas as páginas.

## Atualização incremental

Se uma nova fonte amplia um conceito já existente, preferir atualizar a página e acrescentar proveniência, em vez de duplicar o conhecimento. Exemplo: [cache de banco de dados](../concepts/database-caching.md) e [Cache Aside](../concepts/cache-aside.md).

Se fontes divergirem, registrar a divergência, a data e o escopo; não decidir silenciosamente qual é correta. A geração pela IA não equivale a verificação do produto. Ver também [validação](knowledge-validation.md).
