# Evidências da operação LINT

Data: 2026-12-06. Ambiente: Windows, PowerShell e ambiente virtual Python. Evidência: saída de terminal fornecida pelo responsável, antes da inclusão da arquitetura. Não foi realizada auditoria independente do computador.

## Execução local

```text
=== TATU WALLET | LINT ===
Arquivos Markdown: 69
Páginas de conhecimento: 64
Conceitos: 49
Comparações: 1
Laboratórios: 6
Fontes: 8
Arquitetura: 0
Índices: 4
Logs: 1
Links Markdown internos: 467
Referências internas em sources: 76
Referências externas não acessadas: 11
Arquivos restritos rastreados: 0
Git conferido: sim
Erros: 0 | Avisos: 0
Resultado: PASSOU
```

## Testes unitários

| Teste | Resultado |
|---|---|
| test_broken_link | OK |
| test_duplicate_yaml | OK |
| test_reserved_log | OK |
| test_root_relative_source | OK |
| test_secret_redaction | OK |
| test_unreachable | OK |
| test_valid | OK |

Total: 7 testes em 0,044 s — OK.

## Escopo e limitações

Aprovado no escopo do validador existente. Não comprova correção semântica, ausência de todos os segredos, segurança do banco, histórico Git limpo ou conformidade integral com OKF. O resultado acima é uma fotografia anterior à etapa de arquitetura. Reexecutar após instalar o novo pacote, registrar o novo resultado separadamente e revisar eventuais avisos.

- [Instruções do validador](../scripts/LINT.md)
- [Evidência da QUERY](query-validation.md)


## Validação final após integração da arquitetura

- Data: 2026-12-06.
- Ambiente: Windows, PowerShell e Python em ambiente virtual.
- Execução: repositório local.

| Métrica | Resultado |
|---|---:|
| Arquivos Markdown na Wiki | 78 |
| Páginas de conhecimento | 72 |
| Conceitos | 49 |
| Comparações | 1 |
| Laboratórios | 6 |
| Fontes | 8 |
| Páginas de arquitetura | 8 |
| Índices | 5 |
| Logs | 1 |
| Links Markdown internos | 528 |
| Referências internas de fontes | 83 |
| Referências externas não acessadas | 21 |
| Arquivos restritos rastreados | 0 |
| Erros | 0 |
| Avisos | 0 |
| Testes unitários aprovados | 7/7 |

### Resultado

PASSOU.

A validação estrutural foi executada com sucesso
no ambiente local após a integração dos documentos
de arquitetura.

Todos os sete testes unitários foram aprovados.

### Limitações

A validação não comprova a correção semântica de
todo o conhecimento, a segurança da infraestrutura
do Tatu Wallet ou a ausência absoluta de credenciais.

As referências externas não foram acessadas durante
a execução do validador.
