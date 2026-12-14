---
id: DEC-0040
status: Accepted
repos: [DeltaZulu.Platform]
governs:
  types: []
  paths: []
cites: [CON-0001, CON-0009, CON-0013, CON-0014, CON-0020]
---

# DEC-0040 — Keep DuckDB management within DeltaZulu

## Context

Owner approval, 14 December 2026: retain DeltaZulu-managed DuckDB rather
than require Quack on Demand (QOD). Platform already owns physical schema
generation, application, validation and analytical execution, with partial
implementation and outstanding correctness gates. The objective is a typed
C# interface to the designated analytical engine, not database portability.

The [reconciliation report](../reports/2026-12-14-duckdb-management-reconciliation.md) records source
observations, candidate dependencies and unresolved runtime qualification.
It does not establish production readiness.

## Decision

1. Platform owns the analytical database management boundary. Extend its
   existing infrastructure; do not introduce a mandatory external database
   control plane or a standalone DeltaZulu management product by default.
   DuckDB remains the designated analytical engine.
2. Use structured C# schema definitions, object identifiers, operations and
   data representations at application boundaries. Confine SQL generation,
   controlled catalogue statements and execution to the existing DuckDB
   infrastructure. Compiler-generated SQL remains legitimate. Values must
   retain the declared type and be bound separately where the execution
   mechanism supports binding; any alternative mechanism requires equivalent
   correctness and safety qualification. No ORM, general-purpose SQL compiler
   or database-portability abstraction is required.
3. Preserve the KQL scalar authority (DEC-0003, DEC-0032), Platform-owned
   canonical schema contract (DEC-0038), UTC and duration semantics and
   evidence identity/provenance (DEC-0036/0037). Physical DuckDB schema types
   must not redefine logical scalar semantics. Unresolved temporal precision,
   range and dynamic representation decisions remain open under C03.
4. Platform coordinates database initialisation, schema deployment,
   inspection, validation, connection lifecycle, typed ingestion,
   transaction boundaries, retention, backup/restore orchestration and
   operational diagnostics. Reuse native engine facilities and deployment
   infrastructure for transactions, checkpointing, recovery, supervision
   and resource constraints. Do not duplicate those mechanisms. Preserve
   Forward transport and LocalStream delivery, replay and checkpoint
   ownership (DEC-0033, CON-0013). Retain evidence and scoped idempotency
   requirements; successful transfer is not proof of durable acceptance.
5. Keep the existing embedded DuckDB.NET execution path as the reference
   baseline. A DuckDB 2.0/provider update must be independently qualified
   before adoption. Remote execution through Quack remains optional and
   experimental; no new client, server, protocol revision or dependency
   is selected by this Decision. Remote access must stay behind controlled
   service boundaries and requires explicit authentication, authorisation,
   isolation, cancellation, transaction and failure/replay qualification.
   Do not expose unrestricted SQL access to analysts or untrusted clients.
6. QOD and its additional management PostgreSQL dependency are not required.
   No AI or MCP capability enters the product. This Decision does not
   supersede DEC-0018 or DEC-0033: DuckLake remains the accepted durable
   evidence and analyst read architecture. The choice of native file versus
   DuckLake as durable lake, catalogue deployment and any change to the
   existing application persistence store require separate decisions where
   applicable. DEC-0004 still prohibits Arrow as a shared collector
   intermediate; a proposed Arrow/ADBC adapter must be reconciled with that
   Decision before production adoption.

## Consequences

The existing Platform schema and execution implementation must be consolidated
and qualified rather than replaced speculatively. Platform remains responsible
for operational and access-control correctness at its application-owned
database boundary. Advanced independent database-user administration,
generic database RBAC and distributed query routing are not mandatory product
features. If they become requirements, the build-versus-adopt decision must be
reopened rather than assuming a thin manager can provide them safely.

The finite consolidation roadmap carries applicable implementation work
under existing C identifiers. No separate roadmap or mandatory remote
protocol migration is introduced. DEC-0039 removes historical development
compatibility obligations but does not permit unapproved destructive
operations or waive current-version, evidence, replay or recovery tests.
This Decision records approved intent, not an implementation or release.

## Alternatives rejected

| Alternative | Why not selected | Constraint or decision boundary |
|---|---|---|
| Mandatory QOD control plane | Additional runtime, management store and overlapping governance without a demonstrated requirement | Application-owned analytical boundary |
| Independent generic database management product | Duplicates native and existing Platform responsibilities | DEC-0032, DEC-0038 |
| ORM or database-portable SQL abstraction | Unnecessary for a single designated engine and existing KQL/schema infrastructure | DEC-0032, DEC-0038 |
| Immediate remote-only Quack migration | Protocol, client fidelity and durability remain unqualified | CON-0001, CON-0009, CON-0014; DEC-0037 |
| Replace the accepted lake or collector type contract implicitly | Ownership does not decide storage layout or a new exchange representation | DEC-0018, DEC-0033, DEC-0004 |

## Revisit trigger

Reopen if verified deployment requirements demand independently administered
SQL clients, database-level tenant isolation, distributed workload routing or
multi-node DuckLake management that the application-owned boundary cannot
satisfy safely with existing infrastructure. Reassess remote execution only
when a reproducible client/server qualification and a concrete deployment
requirement establish its value. Record any change to lake or type-contract
policy separately.
