# Validação local da Wiki

Requisitos: Python 3.10+ e Git. No PowerShell, a partir da raiz do repositório:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r scripts/requirements-lint.txt
.\.venv\Scripts\python.exe scripts/validate_wiki.py
.\.venv\Scripts\python.exe -m unittest discover -s scripts -p "test_validate_wiki.py" -v
```

O validador é somente leitura, não utiliza IA, não faz requisições de rede e não abre `raw/`. A instalação das dependências requer acesso ao índice de pacotes Python. O comando Git apenas lista caminhos rastreados; não examina o histórico nem o conteúdo fora do bundle. Os testes unitários usam arquivos temporários sintéticos. A saída não exibe os valores suspeitos de segredos.

## Escopo

Verificação de frontmatter YAML 1.2, chaves duplicadas, `type`, campos de proveniência e geração adotados, índices, datas do histórico, links internos Markdown e resources, alcançabilidade pelo índice, títulos duplicados e alguns padrões de credenciais. A checagem de arquivos restritos usa `git ls-files`.

Regras de qualidade do projeto são adicionais às regras mínimas de OKF 0.3. Consulte https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md (seções 3, 4, 5, 6, 8, 9 e 11). Não é um certificador completo da especificação. Não valida âncoras, links externos, corretude semântica, todos os campos opcionais, segredos arbitrários ou o histórico Git. Não executa exemplos de código. Avisos requerem revisão. Código de saída 1 para erros, 0 caso contrário.

O projeto exige um índice raiz com `okf_version: "0.3"` e um log, ainda que esses arquivos sejam opcionais no padrão OKF. Links internos quebrados são erros de qualidade do projeto, não necessariamente violações de conformidade OKF.

## Resultado de referência

Sobre uma cópia reconstruída dos seis pacotes INGEST, com um log mínimo sintético: 69 Markdown, 64 páginas de conhecimento, 467 links internos Markdown, 76 referências internas em `sources`, 0 erros e 0 avisos. Git não foi conferido nesse teste; o repositório real precisa ser validado localmente.
