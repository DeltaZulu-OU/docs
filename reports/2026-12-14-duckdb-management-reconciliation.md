# DuckDB management research reconciliation — 14 December 2026

**Status:** Source-review observations and candidate experiments; no runtime
qualification or product implementation in this increment. Owner-approved
management policy is in [DEC-0040](../decisions/DEC-0040-deltazulu-managed-duckdb.md).
Existing work is tracked in the [consolidated roadmap](../roadmaps/CONSISTENCY-CORRECTNESS-ROADMAP.md);
this report is not an independent work list.

## Evidence boundary

The research inspected Platform at
[a92dc986](https://github.com/DeltaZulu-OU/DeltaZulu.Platform/tree/a92dc9868aaa5ce1e97c8870412b20e67092016a)
and selected default-branch files; rebaseline on the implementation branch
before changing code. Relevant source includes
[SchemaObjectDef](https://github.com/DeltaZulu-OU/DeltaZulu.Platform/blob/a92dc9868aaa5ce1e97c8870412b20e67092016a/src/DeltaZulu.Platform.Domain/Analytics/Schema/SchemaObjectDef.cs),
[SchemaEmitter](https://github.com/DeltaZulu-OU/DeltaZulu.Platform/blob/a92dc9868aaa5ce1e97c8870412b20e67092016a/src/DeltaZulu.Platform.Data.DuckDb/Sql/SchemaEmitter.cs),
[SchemaApplier](https://github.com/DeltaZulu-OU/DeltaZulu.Platform/blob/a92dc9868aaa5ce1e97c8870412b20e67092016a/src/DeltaZulu.Platform.Data.DuckDb/SchemaApplier.cs),
[DuckDbSqlText](https://github.com/DeltaZulu-OU/DeltaZulu.Platform/blob/a92dc9868aaa5ce1e97c8870412b20e67092016a/src/DeltaZulu.Platform.Data.DuckDb/Sql/DuckDbSqlText.cs),
[DuckDbRawLogSubscriber](https://github.com/DeltaZulu-OU/DeltaZulu.Platform/blob/a92dc9868aaa5ce1e97c8870412b20e67092016a/src/DeltaZulu.Platform.Data.DuckDb/Ingestion/DuckDbRawLogSubscriber.cs)
and [QueryRuntime.DataOnly](https://github.com/DeltaZulu-OU/DeltaZulu.Platform/blob/a92dc9868aaa5ce1e97c8870412b20e67092016a/src/DeltaZulu.Platform.Data.DuckDb/QueryRuntime.DataOnly.cs).
The preceding research used native Quack development revision
[a8b97ef](https://github.com/duckdb/duckdb-quack/tree/a8b97ef67a46194f22ea9d59cb2c1d99fc28e9ac),
[quack-net](https://github.com/CurtHagenlocher/quack-net),
[GizmoData driver v1.1.0](https://github.com/gizmodata/adbc-driver-quack/tree/v1.1.0)
and [Arrow ADBC release source](https://github.com/apache/arrow-adbc/tree/apache-arrow-adbc-25/csharp).
These observations do not constitute a complete SQL call-site inventory or
prove release interoperability. No live C# Quack test was executed.

## Finding disposition

F labels identify observations from the research, not additional roadmap
items. Confirm effective current behaviour with focused regressions before
changing implementation. A design characteristic is not necessarily a defect.

| Findings | Observation or hypothesis | Existing ownership / disposition |
|---|---|---|
| F01–F04 | String physical-type overrides, omitted declared nullability in table emission and validation, NUMERIC/DOUBLE alias discrepancy | C03/C10/C16: reproduce effective type, precision, nullability and reconciliation defects; distinguish view metadata from enforceable table constraints |
| F05–F06 | Concatenated qualified identifiers, conditional quoting | C16: qualify identifier identity and generated SQL, including reserved words and punctuation |
| F07–F10 | Raw internal-view bodies, SQL execution entry points, Dapper and startup SQL | C16: classify production, compiler and fixture paths; consolidate application-facing typed operations; remove dependencies only where redundant |
| F11–F14 | Managed Quack protocol 1 versus inspected upstream protocol 3; changed append protocol; no independent parameter collection in inspected prepare request | Deferred remote candidate research, not a current product defect or adoption obligation |
| F15–F16 | Parameterised multi-row inserts and duplicated writer construction | C05/C07/C16: consolidate typed ingestion where justified; preserve binding, provenance and durable acceptance |
| F17 | Per-writer locking with shared connection may not establish connection-wide coordination | C16/C05/C07: reproduce concurrent behaviour; no confirmed runtime failure yet |
| F18 | Public streaming API exposes DuckDB.NET reader types | C16: inspect consumers and avoid exposing provider details where not needed; no new general-purpose abstraction |
| F19 | Remote durability/replay unqualified | Deferred remote candidate; existing C05/C07 durability gates remain mandatory for the selected path |
| F20 | DuckDB 2.0 scalar representation decisions open | C03: retain existing DB02/DB06 and dynamic policy gates; C14 qualifies any approved provider change |
| F21–F23 | Quack protocol maturity; GizmoData v1.1.0 protocol support; ADBC native loading | Candidate research only; no dependency selection |
| F24–F26 | Arrow-derived table creation, incomplete DDL model and non-bijective native-type conversion | Candidate research; physical schema authority stays in Platform; reconcile DEC-0004 before adoption |
| F27–F29 | Decimal128(38,0) precision does not cover the full 128-bit integer domains; positional ingestion; multi-query metadata | Candidate-specific tests if Arrow/ADBC is selected; current C03/C05/C16 semantic and ordering obligations unchanged |
| F30–F31 | Candidate cancellation/heartbeat support and DuckDB 2.0.1 duplicate-match mutation behaviour | C05/C07/C14/C16 if affected by an approved engine/transport choice; require deterministic replay and recovery |
| F32 | Live C# qualification unavailable during research | Experimental evidence absent; do not claim passed tests |

## Work-package reconciliation

DBM labels were sequencing aids in the management discussion. The
consolidated roadmap retains its existing C identifiers.

| Proposed DBM work | Placement |
|---|---|
| 01–03: inventory, reconcile, ownership | C08 documentation; C16 implementation inventory and scope |
| 04–06: correct schema defects, physical types, typed command boundary | C03/C10/C16; C06 compiler semantic qualification remains intact |
| 07: typed ingestion and connections | C05/C07/C16 |
| 08: DuckDB 2.0/provider qualification | C14 when an upgrade is proposed; C03 for scalar impact |
| 09: maintenance and recovery | C04/C05/C07/C16; retain evidence/restore and durability requirements |
| 10: optional Quack evaluation | Deferred candidate, not an adoption or milestone gate |
| 11: integrated Linux/Windows qualification | C14 and affected existing work items; preserve all applicable existing CI gates |

The mandatory work is correctness of the selected application-owned path,
not implementation of every experimental alternative. QOD is deferred;
DuckLake, the collector intermediate contract, unrelated SQLite persistence
and previously unresolved temporal policies are not changed. No production
dependencies, source, release or workflow changes are authorised by this
report.


## Implementation checkpoint — 15 December 2026

Work is consolidated on [Platform's management branch](https://github.com/DeltaZulu-OU/DeltaZulu.Platform/tree/test/duckdb-management-operations). The accepted policy remains DEC-0040; the following evidence does not close the parent C items or authorise integration.

| Evidence | Disposition |
|---|---|
| [4fa1081](https://github.com/DeltaZulu-OU/DeltaZulu.Platform/commit/4fa10811ff6e55807a8125276d84aacb3bbb812e), [CI 49304405226](https://github.com/DeltaZulu-OU/DeltaZulu.Platform/actions/runs/49304405226) | Linux and Windows: 1,494/1,494 each, zero warnings/errors/skips; macOS cancelled. Typed physical declarations, identifiers, ordering, nullability, composite receipt keys, transaction-wide insertion, shared session coordination, native standalone snapshot and transactional applied-declaration provenance are qualified within the tested scope. |
| [19eecb4](https://github.com/DeltaZulu-OU/DeltaZulu.Platform/commit/19eecb49a8e75dc7240105c5ac2636667ea7c77a), [CI 49553989339](https://github.com/DeltaZulu-OU/DeltaZulu.Platform/actions/runs/49553989339) | Linux and macOS: 1,497/1,497 each, zero warnings/errors/skips; Windows superseded by subsequent branch update. Native internal-view statements moved from the domain catalogue to infrastructure without a new query compiler. Public raw execution and native reader callbacks restricted; built-in development seeding exposed as a bounded operation. |
| [600c9dd](https://github.com/DeltaZulu-OU/DeltaZulu.Platform/commit/600c9dd8435e7dc33f65cb5d63c18e54262871c9), [CI 49554500064](https://github.com/DeltaZulu-OU/DeltaZulu.Platform/actions/runs/49554500064) | Linux: 1,500/1,500, zero failures/skips, one MSTEST0017 warning; Windows/macOS superseded. Validate current-catalogue object existence and kind, unexpected as well as missing primary keys, and invariant numeric literals. Restrict caller-defined startup SQL to internal infrastructure/test access. |
| [c244cf2](https://github.com/DeltaZulu-OU/DeltaZulu.Platform/commit/c244cf26a02b84886297d3bafe965a8b7b678744), [CI 49554822143](https://github.com/DeltaZulu-OU/DeltaZulu.Platform/actions/runs/49554822143) | Linux, Windows and macOS: 1,502/1,502 each, zero failures/skips, one MSTEST0017 assertion-order warning per build. Typed maintenance status and integrated active-catalogue reapplication, 500 fixture rows and unchanged declaration provenance verified. |
| [642f85a](https://github.com/DeltaZulu-OU/DeltaZulu.Platform/commit/642f85a23396828ea1af77b5b25143a9bd6fba6f) | [CI 49555393583](https://github.com/DeltaZulu-OU/DeltaZulu.Platform/actions/runs/49555393583): Linux, Windows and macOS: 1,502/1,502 each; zero warnings, errors, failures and skips. |

F07/F08/F10/F18 passed integrated three-platform functional and clean-build qualification at 642f85a within the tested scope. F09 (Dapper) remains an implementation detail of fixed-shape infrastructure operations; removal is not a mandatory architectural requirement and requires demonstrated parity. The SQL inventory remains subject to final source/consumer review. Schema fingerprints describe applied declarations, not an independent proof of live view definitions. Live view-definition equivalence, process-crash/recovery, multi-store and DuckLake recovery, retention and operational deployment remain distinct acceptance obligations under the existing roadmap. No provider upgrade, Quack/QOD adoption, DuckLake or evidence-lifecycle policy change, or release is implied.


## Internal-view, migration and recovery checkpoint — 15 December 2026

| Evidence | Disposition |
|---|---|
| [5963152](https://github.com/DeltaZulu-OU/DeltaZulu.Platform/commit/596315276b3474900fc0401f0be809fa9cc58754) | Complete SourceUtilization column metadata by inheriting SourceLatest's columns; preserve native wide SUM accumulation and explicitly enforce existing BIGINT result contracts through checked casts; widen the source forwarding-failure denominator before addition. Validate internal-view name/order/physical types at application, not inferred view nullability. Tests verify all nine views and signed Int64 boundary/overflow behaviour. |
| [0bd17f9](https://github.com/DeltaZulu-OU/DeltaZulu.Platform/commit/0bd17f9798e02dd0a8aaf331fcd41ce6e4ca0c40), [CI 49613790393](https://github.com/DeltaZulu-OU/DeltaZulu.Platform/actions/runs/49613790393) | Invoke the existing conservative provenance classifier and safety guard before DDL when the current catalogue has an existing declaration ledger. Block changed and omitted recorded definitions, allow additions; verify no change to previous rows, views or ledger on rejection. Linux and Windows: 1,506/1,506 each, zero warnings/errors/failures/skips; macOS superseded by the next run. |
| [20cce50](https://github.com/DeltaZulu-OU/DeltaZulu.Platform/commit/20cce5028f256334f0ddaa5a797c702eff719be1), [CI 49614459526](https://github.com/DeltaZulu-OU/DeltaZulu.Platform/actions/runs/49614459526) | Native snapshot/restore with actual retained LocalStream records, one occurrence already persisted at the snapshot point and a later occurrence in the stream. Restore to a new file, replay both records, verify matching receipt count, raw text and no duplication; checkpoint only through the existing consumer after accepted writes. Qualification pending at this checkpoint. |

The migration guard is declaration-ledger-based; it does not independently prove
that a live view has the same semantic definition as its recorded hash. A missing
ledger is first application, not evidence that an existing database was
previously qualified. Internal-view nullability remains a logical/result
contract, not a physical table constraint. No automatic migration or
AllowUnsafe production override was introduced.

### Recovery and retention acceptance boundary

DEC-0033 keeps LocalStream as bounded replay storage and DuckLake as the
durable evidence surface. C05/C07 require coordinated durable acceptance
and scoped idempotency, not merely a successful native database copy.

| Scenario | Required outcome |
|---|---|
| Standalone native file snapshot after lake commit and before stream checkpoint | Restore evidence and matching receipt together; retained stream replay is idempotent. Qualification fixture at 20cce50. |
| Lake restored behind the surviving subscription checkpoint | Do not treat the later checkpoint as proof of restored durable acceptance. Require a verified replay range and explicit recovery of progress; never silently skip the lost interval. |
| Replay range has expired | Report an unrecoverable gap explicitly; do not fabricate evidence or mark the interval complete. |
| Abrupt process termination before and after the database transaction commit | Qualify native recovery and receipt/evidence atomicity using an isolated subprocess, rather than orderly disposal. |
| Multiple attached stores or DuckLake | Require a coordinated recovery point and restoration validation for participating stores; the standalone native snapshot deliberately rejects additional attachments. |
| Production retention, receipt reclamation and checkpoint compaction | Keep under C04/C05/C07 and existing owner approval gates; no new expiration threshold or destructive deletion rule is implied by standalone backup support. |

No deletion of evidence, retention implementation, checkpoint rewind, provider
upgrade, product merge or package publication is authorised by this report.
The C-item status and the parallel Phase 1A/1B work remain unchanged.
