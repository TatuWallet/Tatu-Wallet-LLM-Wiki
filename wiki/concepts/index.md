# Conceitos

- [Row Level Security](row-level-security.md) — Autorização por linha.
- [Políticas de segurança](security-policies.md) — Condições de acesso.
- [Menor privilégio](least-privilege.md) — Permissões mínimas.

## MongoDB e NoSQL

- [Modelagem documental](document-modeling.md)
- [BSON](bson.md)
- [Workload](workload.md)
- [Embedding e referencing](embedding-referencing.md)
- [CRUD no MongoDB](mongodb-crud.md)
- [Validação de esquema](schema-validation.md)
- [Relacional versus documental](relational-vs-document.md)

## Escalabilidade de banco de dados

- [Processamento assíncrono e filas](async-processing.md)
- [Índices B-tree](btree-indexes.md)
- [Connection pooling](connection-pooling.md)
- [Cache de banco de dados](database-caching.md)
- [Escalabilidade de banco de dados](database-scalability.md)
- [Persistência poliglota](polyglot-persistence.md)
- [Réplicas de leitura e replication lag](read-replicas.md)
- [Escalabilidade vertical e horizontal](scaling-strategies.md)
- [Sharding](sharding.md)
- [Particionamento de tabela](table-partitioning.md)

## Cache Aside e Redis

- [Cache Aside](cache-aside.md)
- [Redis](redis.md)
- [TTL](ttl.md)
- [Cache Hit e Cache Miss](cache-hit-miss.md)
- [Invalidação de cache](cache-invalidation.md)
- [Resiliência da camada de cache](cache-resilience.md)

## Object Storage

- [Object Storage](object-storage.md)
- [Modelos de armazenamento](storage-models.md)
- [API S3](s3-api.md)
- [Metadados de objetos e ETag](object-metadata.md)
- [Versionamento de objetos](object-versioning.md)
- [Multipart upload](multipart-upload.md)
- [Ciclo de vida de objetos](object-lifecycle.md)
- [Durabilidade, disponibilidade e backup](object-durability.md)
- [URLs pré-assinadas e acesso a objetos](presigned-urls.md)
- [Consistência entre banco e Object Storage](object-storage-consistency.md)

## Transações e sistemas distribuídos

- [Transações de banco de dados](transactions.md) — Unidade de trabalho e limites de uma transação.
- [ACID](acid.md) — Propriedades de transações e responsabilidade pelas invariantes.
- [Isolamento e concorrência](transaction-isolation.md) — Controle da interferência entre operações concorrentes.
- [Bloqueio otimista](optimistic-locking.md) — Detecção de atualização concorrente por meio de versão.
- [Bloqueio pessimista](pessimistic-locking.md) — Reserva antecipada de registros para controlar conflitos.
- [Timeout de consultas](query-timeout.md) — Limitação do tempo de execução de operações no banco.
- [Partições de rede](network-partitions.md) — Falhas de comunicação entre grupos de nós ainda ativos.
- [Teorema CAP](cap-theorem.md) — Limite entre consistência e disponibilidade durante partições.
- [BASE](base.md) — Filosofia de projeto que admite estados intermediários e convergência.
- [Consistência eventual e read-your-writes](eventual-consistency.md) — Convergência de réplicas e visibilidade das próprias escritas.
- [Modelos de consistência](consistency-models.md) — Comparação de garantias de visibilidade e ordenação das operações.
- [PACELC](pacelc.md) — Trade-offs durante partições e em operação normal.
- [Quóruns de leitura e escrita](quorum.md) — Configuração de confirmações em sistemas replicados.
- [PostgreSQL, MongoDB e Cassandra](distributed-db-comparison.md) — Comparação das garantias conforme operação e configuração.
