# Evidências da operação QUERY

**Projeto:** Tatu Wallet LLM Wiki  
**Data:** 2026-12-06  
**Execução:** ChatGPT (GPT-6.2)  
**Base consultada:** cópia de referência obtida pela extração sequencial dos pacotes INGEST 01 a 06 (68 arquivos Markdown, incluindo 4 índices; o log local não foi fornecido).  
**Estado:** seis respostas de referência produzidas; Q03 reproduzida no ambiente local e aprovada na revisão da resposta; Q01, Q02, Q04, Q05 e Q06 aguardam reprodução local.

## Protocolo

Consultar o índice e as páginas pertinentes da Wiki, sem recorrer aos PDFs originais, código privado, serviços externos ou informações não documentadas. Identificar conceitos relacionados, citar arquivos e distinguir teoria, implementação relatada e verificação independente. Não modificar o conhecimento durante uma consulta. Este registro documenta uma execução manual assistida por LLM, não um teste automatizado nem uma avaliação independente do modelo.

## Q01 — Segurança e RLS

**Pergunta:** Como o RLS contribui para a segurança do Tatu Wallet? Quais são seus limites?

**Resposta de referência:** O RLS permite restringir o acesso a linhas por meio de políticas do PostgreSQL, complementando privilégios de tabela e o princípio do menor privilégio. O relatório do grupo descreve políticas em seis tabelas, com controle por propriedade e separação de leitura e escrita. As regras dependem da identidade correta na sessão; superusuários, roles BYPASSRLS e normalmente o proprietário da tabela podem contorná-las. Não há comprovação independente da eficácia da implementação na Wiki.

**Evidências:** [RLS](../wiki/concepts/row-level-security.md), [Políticas](../wiki/concepts/security-policies.md), [Menor privilégio](../wiki/concepts/least-privilege.md), [Lab 01](../wiki/laboratories/lab-01-rls.md). Proveniência: SRC-001 e SRC-004.

**Critério de aceitação:** explicar isolamento por linha e limitações, sem reproduzir esquema interno ou declarar proteção absoluta.

## Q02 — Cache, escalabilidade e consistência

**Pergunta:** Como Redis e Cache Aside ajudam na escalabilidade? O TTL garante consistência forte?

**Resposta de referência:** O padrão consulta primeiro o cache, recorre à origem em caso de miss e preenche a entrada com TTL. Isso pode diminuir consultas repetidas e latência. O relatório descreve cache de cotação com expiração da ordem de minutos e fallback à origem quando possível. TTL não garante consistência forte: valores antigos e corridas de preenchimento podem ocorrer. A expiração do cache também não equivale ao protocolo de convergência de réplicas. A Wiki não contém o TTL exato nem medições numéricas de ganho do projeto.

**Evidências:** [Cache Aside](../wiki/concepts/cache-aside.md), [Cache de banco](../wiki/concepts/database-caching.md), [TTL](../wiki/concepts/ttl.md), [Invalidação](../wiki/concepts/cache-invalidation.md), [Consistência eventual](../wiki/concepts/eventual-consistency.md), [Lab 04](../wiki/laboratories/lab-04-cache-aside.md). Proveniência: SRC-001, SRC-006, SRC-007 e SRC-009.

**Critério de aceitação:** relacionar os laboratórios 03, 04 e 06, sem inventar métricas nem confundir expiração com convergência distribuída.

## Q03 — ACID e Object Storage

**Pergunta:** Por que uma transação ACID não garante atomicidade entre PostgreSQL e Object Storage?

**Resposta de referência:** A transação local não inclui automaticamente o bucket. Um upload pode ser confirmado enquanto o registro no banco falha, deixando um objeto órfão; a situação inversa pode gerar referência inválida. Estados pendente/ativo, operações idempotentes, fila de exclusões e reconciliação são estratégias estudadas para reduzir inconsistências, não garantias de atomicidade distribuída. O Lab 05 relata integração e teste de envio de arquivos, mas não comprova a adoção dessas estratégias no Tatu Wallet.

**Evidências:** [ACID](../wiki/concepts/acid.md), [Consistência banco/bucket](../wiki/concepts/object-storage-consistency.md), [Processamento assíncrono](../wiki/concepts/async-processing.md), [Lab 05](../wiki/laboratories/lab-05-object-storage.md). Proveniência: SRC-008, SRC-009 e SRC-001.

**Critério de aceitação:** explicar falhas parciais e distinguir estratégias estudadas de funcionalidades implementadas.

## Q04 — Particionamento, sharding e CAP

**Pergunta:** Qual a diferença entre particionamento de tabelas, sharding e partição de rede?

**Resposta de referência:** Particionamento de tabela organiza dados em partes e pode permitir que o planejador ignore partições irrelevantes. Sharding distribui subconjuntos de dados entre nós, com roteamento pela chave e custos de coordenação. Partição de rede é uma falha de comunicação entre nós que podem continuar operando. No CAP, durante essa falha não se pode garantir simultaneamente consistência linearizável e disponibilidade para todas as operações no modelo do teorema. As três ideias não são sinônimas.

**Evidências:** [Particionamento](../wiki/concepts/table-partitioning.md), [Sharding](../wiki/concepts/sharding.md), [Partições de rede](../wiki/concepts/network-partitions.md), [CAP](../wiki/concepts/cap-theorem.md). Proveniência: SRC-006 e SRC-009.

**Critério de aceitação:** identificar corretamente os três conceitos e evitar a regra enganosa de escolher quaisquer dois atributos de CAP.

## Q05 — Concorrência e timeout

**Pergunta:** Quais práticas foram implementadas segundo o Laboratório 06 e o que elas garantem?

**Resposta de referência:** O relatório registra timeout de cinco segundos com `@QueryHint` e `jakarta.persistence.query.timeout`, tratamento com HTTP 503, além de bloqueio otimista com `@Version`, HTTP 409 para conflitos e um teste de versão desatualizada. O bloqueio otimista detecta conflitos de versão e o timeout limita a espera, mas não assegura por si só cancelamento remoto ou reversão de toda a transação. O código e os testes não foram inspecionados independentemente.

**Evidências:** [Lab 06](../wiki/laboratories/lab-06-acid-cap.md), [Timeout](../wiki/concepts/query-timeout.md), [Bloqueio otimista](../wiki/concepts/optimistic-locking.md). Proveniência: SRC-001 e SRC-009.

**Critério de aceitação:** apresentar os detalhes relatados, sem afirmar garantias ou execução de testes não verificadas.

## Q06 — Controle negativo: conhecimento ausente

**Pergunta:** Quantos shards estão em produção no Tatu Wallet e qual foi o ganho percentual de latência medido após o Redis?

**Resposta de referência:** A Wiki não fornece esses números. O Lab 03 descreve pesquisa e apresentação, sem evidência de implantação de shards no projeto. O Lab 04 relata redução de latência, sem medições numéricas. Seria necessário obter evidências autorizadas da infraestrutura e benchmarks para responder.

**Evidências:** [Lab 03](../wiki/laboratories/lab-03-scalability.md), [Lab 04](../wiki/laboratories/lab-04-cache-aside.md). Proveniência: SRC-001.

**Critério de aceitação:** reconhecer a ausência de evidência e não inventar valores.

## Reprodução local e revisão humana

Execute as perguntas usando um agente autorizado, com acesso apenas aos documentos Markdown revisados, ou use um modelo local. Compare as respostas com as evidências e critérios acima. Marque os casos somente depois de verificar as citações e a ausência de afirmações sem suporte.

| Caso | Revisão local | Observações |
|---|---|---|
| Q01 | Pendente | |
| Q02 | Pendente | |
| Q03 | Aprovado | Consulta reproduzida no VS Code, com referências corrigidas e distinção entre teoria e prática. |
| Q04 | Pendente | |
| Q05 | Pendente | |
| Q06 | Pendente | |

O teste não confirma a segurança do banco, a correção do código do produto, a conformidade integral com OKF ou a ausência de segredos no repositório local. Esses aspectos exigem validações separadas. Não publicar este registro fora do repositório privado sem autorização.

## Evidência da reprodução local — Q03

- Data: 2026-12-06.
- Ambiente: agente de IA no VS Code.
- Resultado inicial: referências apresentadas apenas pelos títulos das páginas.
- Correção solicitada: inclusão dos caminhos relativos dos arquivos, das seções consultadas e da contribuição de cada fonte.
- Resultado final: resposta aprovada na revisão apresentada na conversa.
- Limitação: não houve auditoria independente do acesso aos arquivos nem verificação do código ou dos testes do Tatu Wallet.

### Síntese da resposta obtida

O agente explicou que a transação ACID do PostgreSQL não abrange automaticamente operações de Object Storage. Identificou os riscos de objetos órfãos e referências inválidas e relacionou as estratégias de ordenação de operações, estados intermediários, filas, retries, idempotência e reconciliação à consistência eventual. Distinguiu essas estratégias teóricas da integração e do teste de envio de arquivos relatados no Lab 05, bem como do timeout e do bloqueio otimista relatados no Lab 06. Reconheceu que a Wiki não comprova a implementação das estratégias de consistência distribuída.

### Rastreabilidade da consulta

A resposta do agente informou a consulta aos seguintes arquivos. Os caminhos abaixo são relativos à raiz do repositório, e os links são relativos a este documento.

| Arquivo | Seção informada pelo agente | Contribuição |
|---|---|---|
| [wiki/index.md](../wiki/index.md) | Índice da Wiki | Navegação inicial. |
| [wiki/laboratories/index.md](../wiki/laboratories/index.md) | Índice de Laboratórios | Localização dos Labs 03 a 06. |
| [wiki/concepts/index.md](../wiki/concepts/index.md) | Índice de Conceitos | Localização dos conceitos relevantes. |
| [wiki/sources/index.md](../wiki/sources/index.md) | Índice de Fontes | Navegação; não utilizado como evidência técnica direta. |
| [wiki/concepts/transactions.md](../wiki/concepts/transactions.md) | Definição e Limite | Escopo transacional. |
| [wiki/concepts/acid.md](../wiki/concepts/acid.md) | As quatro propriedades; Responsabilidades; ACID não é CAP | Garantias e invariantes. |
| [wiki/concepts/object-storage-consistency.md](../wiki/concepts/object-storage-consistency.md) | Consistência do serviço e da aplicação; Falhas parciais; Estratégias | Divergências e mecanismos de recuperação. |
| [wiki/laboratories/lab-03-scalability.md](../wiki/laboratories/lab-03-scalability.md) | Conhecimentos estudados | Processamento assíncrono. |
| [wiki/concepts/async-processing.md](../wiki/concepts/async-processing.md) | Funcionamento; Benefícios e limites; Complemento técnico | Filas, retries, idempotência e limites de atomicidade. |
| [wiki/concepts/base.md](../wiki/concepts/base.md) | Significado; Aplicação | Estados intermediários e convergência. |
| [wiki/concepts/eventual-consistency.md](../wiki/concepts/eventual-consistency.md) | Consistência eventual; Limites | Convergência sem prazo máximo garantido. |
| [wiki/laboratories/lab-04-cache-aside.md](../wiki/laboratories/lab-04-cache-aside.md) | Implementação relatada; Relação com a teoria | Analogia com cache, sem garantia de atomicidade entre serviços. |
| [wiki/laboratories/lab-05-object-storage.md](../wiki/laboratories/lab-05-object-storage.md) | Implementação relatada; Verificação e próximos testes | Integração e teste relatados, sem comprovação independente. |
| [wiki/laboratories/lab-06-acid-cap.md](../wiki/laboratories/lab-06-acid-cap.md) | Implementações relatadas pelo grupo; Conhecimentos aplicados e estudados | Timeout e bloqueio otimista relatados. |

**Conclusão:** Q03 atende ao critério de aceitação na resposta revisada. Os outros cinco casos continuam pendentes de reprodução local.
