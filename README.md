# Tatu Wallet LLM Wiki

> Base de conhecimento privada e colaborativa — Banco de Dados II, IFPB, Campus Esperança.

Projeto acadêmico de LLM Wiki inspirado na metodologia de Andrej Karpathy e estruturado segundo a versão 0.3 do Open Knowledge Format (OKF) adotada pelo grupo. Organiza conhecimentos de seis laboratórios por meio de documentos Markdown, metadados YAML, referências e links entre páginas. Não é a aplicação Tatu Wallet nem um chatbot próprio.

## Objetivo

Transformar fontes autorizadas em conhecimento persistente, navegável por pessoas e reutilizável por agentes de IA. Documentar os conceitos e as atividades relatadas pelo grupo, com rastreabilidade e revisão humana, sem expor segredos ou a infraestrutura privada do produto.

## Navegação

- [Índice principal](wiki/index.md)
- [Conceitos](wiki/concepts/index.md)
- [Laboratórios](wiki/laboratories/index.md)
- [Fontes](wiki/sources/index.md)
- [Arquitetura](wiki/architecture/index.md)
- [Histórico](wiki/log.md)

## Conteúdo acadêmico

| Laboratório | Tema |
|---|---|
| [01](wiki/laboratories/lab-01-rls.md) | Row Level Security |
| [02](wiki/laboratories/lab-02-nosql.md) | MongoDB e modelagem documental |
| [03](wiki/laboratories/lab-03-scalability.md) | Escalabilidade de bancos de dados |
| [04](wiki/laboratories/lab-04-cache-aside.md) | Cache Aside, Redis e Spring Boot |
| [05](wiki/laboratories/lab-05-object-storage.md) | Object Storage |
| [06](wiki/laboratories/lab-06-acid-cap.md) | ACID, BASE, CAP, PACELC e concorrência |

O laboratório 07 consiste na construção desta Wiki.

## Arquitetura

```mermaid
flowchart TD
    A[Fontes locais autorizadas] --> B[INGEST assistido por IA]
    B --> C[Wiki Markdown + YAML]
    C --> D[QUERY por IA autorizada]
    C --> E[Obsidian]
    C --> F[LINT Python local]
    F --> G[Revisão humana e Git privado]
```

O fluxo é conceitual. A ingestão e a consulta são operações manuais assistidas por IA, não um pipeline automatizado. O validador é um programa executável local.

```text
Tatu-Wallet-LLM-Wiki/
├── AGENTS.md
├── SECURITY.md
├── SOURCES.md
├── README.md
├── .gitignore
├── raw/                    # Local, fora do Git
├── docs/                   # Evidências de QUERY e LINT
├── scripts/                # Validador, dependências e testes
└── wiki/                   # Bundle OKF
    ├── index.md
    ├── log.md
    ├── architecture/
    ├── concepts/
    ├── laboratories/
    └── sources/
```

## Como usar

Para colaboradores autorizados, clonar o repositório privado e abrir a pasta local no Obsidian (sem sincronização externa não autorizada). Iniciar em `wiki/index.md`. Para visualizar o grafo, filtrar por `path:wiki/` e agrupar por conceitos, laboratórios, fontes e arquitetura.

Para uma consulta por IA, fornecer apenas os Markdown revisados e autorizados, seguindo [AGENTS.md](AGENTS.md) e [SECURITY.md](SECURITY.md). Pedir referências aos caminhos dos arquivos e exigir declaração de lacunas. Não conceder acesso indiscriminado ao workspace nem à pasta raw/.

## Validação local

Requisitos: Python 3.10+ e Git. Comandos PowerShell, a partir da raiz:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r scripts/requirements-lint.txt
.\.venv\Scripts\python.exe scripts/validate_wiki.py
.\.venv\Scripts\python.exe -m unittest discover -s scripts -p "test_validate_wiki.py" -v
```

A instalação das dependências pode exigir rede; o validador não faz chamadas externas e não modifica arquivos. Ver [documentação do LINT](scripts/LINT.md).

## Evidências de funcionamento

- INGEST: seis laboratórios representados em páginas de conhecimento interligadas, com ingestão temática dos materiais autorizados.
- QUERY: seis casos de referência e reprodução local aprovada da pergunta Q03 após ajuste das citações; demais casos locais pendentes. [Registro de consulta](docs/query-validation.md).
- LINT: execução local inicial com 69 arquivos Markdown, 64 páginas de conhecimento, 467 links internos, zero erros e avisos, zero arquivos restritos rastreados e sete testes unitários aprovados. [Evidência de validação](docs/lint-validation.md).

Esses números registram a execução anterior à documentação de arquitetura. A validação deve ser repetida após novas alterações. Não representam certificação integral do OKF, auditoria de segurança ou comprovação da implementação do produto.

## Privacidade e créditos

Repositório privado, destinado aos colaboradores e avaliadores autorizados. Nunca versionar senhas, tokens, chaves privadas, configurações reais ou documentos restritos. Os PDFs originais não são necessários para navegar a Wiki e não devem ser redistribuídos sem autorização.

Conteúdo acadêmico fundamentado no relatório do grupo Tatu Wallet e nos materiais da disciplina Banco de Dados II, ministrada pelo Prof. Dr. Hugo Feitosa de Figueirêdo, além de documentação técnica registrada no [catálogo de fontes](SOURCES.md). O conteúdo foi organizado com auxílio de ChatGPT e permanece sujeito à revisão humana. A referência aos laboratórios não implica verificação independente do código do produto.

Referências metodológicas registradas no projeto:

- [Andrej Karpathy — LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)
- [Open Knowledge Format — especificação](https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md)

Não publicar ou relicenciar os materiais sem autorização de seus titulares.
