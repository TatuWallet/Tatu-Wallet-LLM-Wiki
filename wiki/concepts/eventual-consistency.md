---
type: concept
title: Consistência eventual e read-your-writes
description: Convergência de réplicas e visibilidade das próprias escritas.
tags:
- database
- distributed-systems
sources:
- id: SRC-009
  resource: /sources/acid-base-cap-pacelc-slides.md
  title: Slides ACID, BASE, CAP e PACELC, páginas 83–94
generated:
  by: agent:chatgpt
  at: '2026-12-06'
---

# Consistência eventual e read-your-writes

## Consistência eventual

Se as atualizações cessarem e a propagação puder completar, as réplicas convergem para o estado definido pelo protocolo. Enquanto isso, respostas podem divergir. A aula ilustra dois extratos que passam a exibir a mesma operação após a entrega da atualização.

## Read-your-writes

Garante que uma sessão veja suas próprias escritas bem-sucedidas em leituras posteriores, sem exigir que todos os demais clientes vejam imediatamente o mesmo estado. Pode ser obtida, dependendo da arquitetura, com roteamento e mecanismos de sessão apropriados; a implementação não é demonstrada no Tatu Wallet.

## Limites

Consistência eventual não impõe prazo máximo de atraso. O atraso de replicação é uma causa de leituras antigas; expiração de cache é outro mecanismo e não deve ser confundida com um protocolo de convergência de réplicas.

## Relações

- [BASE](base.md).
- [Modelos de consistência](consistency-models.md).
- [Réplicas e replication lag](read-replicas.md).
- [Invalidação de cache](cache-invalidation.md).
- [TTL](ttl.md).
- [Laboratório 06](../laboratories/lab-06-acid-cap.md).

## Fontes

- [SRC-009 — Slides da disciplina](../sources/acid-base-cap-pacelc-slides.md), páginas 83–94.
