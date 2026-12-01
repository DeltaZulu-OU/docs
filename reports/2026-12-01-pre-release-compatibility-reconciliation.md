# Pre-release compatibility reconciliation — 1 December 2026

## Scope and policy

[DEC-0039](../decisions/DEC-0039-pre-release-compatibility-policy.md) excludes backward compatibility requirements for unsupported DeltaZulu development versions, not correctness of current contracts, external source formats, security controls, durable recovery, or current package interoperability. Historical reports remain historical evidence. No live data was migrated, discarded or deleted and no package was published.

This pass reconciled central active documents, reviewed 83 Markdown files across the nine component repositories (including RxKql), and inspected source candidates returned by targeted compatibility, migration, legacy, downgrade and related searches. Indexed searches are not exhaustive source proof. Closure of every compatibility-only mechanism is not established.

## Integrated source and documentation

| Repository | Integrated revision | Disposition |
| --- | --- | --- |
| docs | [9579a3ca](https://github.com/DeltaZulu-OU/docs/commit/9579a3ca03bdf6cf19fe532520257926bbab5954) | 17 active documents reconciled; [governance checks](https://github.com/DeltaZulu-OU/docs/actions/runs/46684510726) passed. |
| DeltaZulu.Kql | [63b2de76](https://github.com/DeltaZulu-OU/DeltaZulu.Kql/commit/63b2de7622a31e18118b1135a558dca524ee9070) | Documentation. |
| DeltaZulu.LocalStream | [e621c8b0](https://github.com/DeltaZulu-OU/DeltaZulu.LocalStream/commit/e621c8b00726cc0e31311fddacd4e10feb175fe3) | Documentation, including removal of hypothetical legacy facades. |
| DeltaZulu.Agent | [93a2d0a5](https://github.com/DeltaZulu-OU/DeltaZulu.Agent/commit/93a2d0a5f60fa58b41436c348cddaa4dba48cde0) | Documentation; no persisted-record format change yet. |
| DeltaZulu.Platform | [26468336](https://github.com/DeltaZulu-OU/DeltaZulu.Platform/commit/26468336083d398e90921727c703a6829bd75140) | Documentation. |
| DeltaZulu.DurableBuffer | [95a3c800](https://github.com/DeltaZulu-OU/DeltaZulu.DurableBuffer/commit/95a3c8000652b71db23e2729ff5467700f82bfec) | Removed automatic obsolete dispatching-directory migration. Non-empty unsupported layouts are explicitly rejected without moving or deleting files. Current recovery remains. [Three-host qualification](https://github.com/DeltaZulu-OU/DeltaZulu.DurableBuffer/actions/runs/46685092164) passed; permanent unit-test run 46685561012 passed. |
| DeltaZulu.Forward | [96ec7b91](https://github.com/DeltaZulu-OU/DeltaZulu.Forward/commit/96ec7b91caf7adac3642f3c09284a1e426ad1e76) | Shared individual tagged MessagePack record codec and symmetric required-field validation. [Final three-host qualification](https://github.com/DeltaZulu-OU/DeltaZulu.Forward/actions/runs/46686748696) passed; integrated tree verified identical except restoration of permanent CI trigger. Source only; permanent integration runs not yet complete. |
| DeltaZulu.Parse, DeltaZulu.LogCluster, RxKql | No changes | No confirmed documentation conflict; native source syntax, algorithm parity and query semantics are not development-version compatibility. |

Forward retains current scalar tags, timestamp/tick semantics, literal text and optional provenance. Individual record decoding rejects nil, missing required reference fields and trailing bytes. Agent still owns its V0 persistence envelope; DurableBuffer must remain payload-opaque. The shared codec is not evidence that Agent persistence, crash/replay or actual-package adoption is complete.

## Platform candidate — not integrated

Branch `fix/remove-development-schema-migrations`, source commit [4a54fdf7](https://github.com/DeltaZulu-OU/DeltaZulu.Platform/commit/4a54fdf77490ac2dd6c4f1c6329f2563d07577b7), qualification commit `a9f5e7082848fcd409a1a2d3756428a4274c91f8`.

Remove automatic SQLite schema alterations and legacy lifecycle translations, retire the superseded Request issue-type alias, update current seed data and tests, and preserve the accepted-version unique index in current schema initialization. Unsupported governance issue schema is rejected transactionally. Replace migration acceptance tests with current-schema and unsupported-input checks. [Qualification run 46687873049](https://github.com/DeltaZulu-OU/DeltaZulu.Platform/actions/runs/46687873049) was in progress when recorded. No default-branch integration without passing tests.

## Verified distinction requiring owner clarification — C03

The accepted loss-provenance mapping must not conflate distinct domains. At the pinned Kql and Forward revisions, KqlLossReason expresses scalar conversion (None, OutOfRange, Narrowed, Unrepresentable, Malformed). ForwardNullReason expresses collection failure or absence (NotAvailableAtTier, ProcessExited, AccessDenied, FileDeleted, PolicyDisabled, HashFailed, EnrichmentSourceUnavailable, RecordSourceMissing); its source documentation explicitly distinguishes conversion loss. Narrowed can accompany a non-null value. A faithful mapping cannot be achieved by assigning those collection codes to scalar conversion outcomes. Clarify a distinct sparse conversion-loss representation using the existing Kql semantic contract, without introducing false collection provenance or a third independent reason taxonomy. No such wire/persistence extension is implemented by this pass.

Agent still serializes its durable delivery records using JSON. Replacing the serializer requires qualified current Forward package adoption, the approved Agent-owned V0 envelope, schema-aware normalization, structural raw-only fallback and durable acceptance/replay verification. The existing JSON normalizer also serves current source values and must not be deleted indiscriminately. No automatic legacy-record migration or historical reader is needed. Actual persisted development data disposal or relocation requires explicit operational approval.

## Remaining scope

- C03/C05: qualify actual current packages, Agent V0 typed persistence, structural fallback, loss propagation and crash/replay.
- C08/C16: complete Platform candidate qualification, current consumers and obsolete runtime removal; CSS aliases, old wrappers and Proton replacement remain source-validation tasks. Schema drift guards and transaction rollback are current safety controls and remain.
- Audit remaining source candidates (including DurableBuffer legacy retry-field test and current metadata parser, and Platform adapters) before removal. Preserve Windows source-version semantics, liblognorm v2 grammar, external dependency restrictions and actual current consumer contracts.
- Deferred DuckDB precision/dynamic semantics and all other owner decisions remain unchanged. No new roadmap items, issues or PRs. Temporary qualification branches remain until verified cleanup is possible.
