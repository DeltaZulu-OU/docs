---
id: DEC-0039
status: Accepted
repos: []
governs:
  types: []
  paths: []
cites: []
---

# DEC-0039 — No backward compatibility obligations before the first supported release

## Context

Owner decision of 1 December 2026: DeltaZulu is still under active development and has no deployed consumers. Earlier development versions are not supported compatibility baselines. Maintaining them creates migration, compatibility and rollback work that does not serve a supported user.

This estate-wide policy replaces development-version compatibility requirements wherever they appear in active decisions, specifications, roadmaps or acceptance criteria. Dated reports and frozen imports retain the evidence and decisions applicable when they were written; they are not current compatibility commitments.

## Decision

**There is no backward compatibility requirement for any DeltaZulu development step or component until an explicit future decision establishes a supported release contract.** This includes internal and public APIs, package and binary interfaces, wire encoding and framing, serialisation, persisted records and query state, database schemas, configuration, source-to-canonical mappings and inter-component contracts.

During development, breaking changes are permitted and should be made directly when necessary for correctness, architectural consistency, simplicity or maintainability. Do not retain legacy readers/writers, dual formats, compatibility adapters, old aliases, migrations, transitional toggles, deprecated APIs or downgrade/rollback support **solely** to accommodate previous development versions.

Version labels may be used for clear identification and deterministic rejection of unsupported data. A version number by itself does not imply support for older versions. Establish new persisted-record tagged MessagePack as **V0**, not a migration from historical JSON. Agent owns its persistence envelope and uses Forward's tagged record codec; DurableBuffer remains payload-opaque. Do not interpret text as timestamps or reconstruct typed fields from historically untyped JSON. Existing development-only persisted data may be drained, discarded or regenerated through an explicitly authorised operational action; this decision does not itself authorise destructive operations.

The current working versions of components must still interoperate. Continue to require locked and reproducible dependency resolution, actual current-package qualification, cross-platform tests where applicable, type fidelity, UTC and tick semantics, failure propagation, source-evidence preservation, durable acceptance, crash/replay recovery and end-to-end integration. External standards, upstream API restrictions, correctness of imported historical evidence and explicit source-format requirements remain relevant. No backward compatibility policy can waive these correctness requirements.

Changes across components must update consumers, tests and central documentation together; do not make a breaking change and leave a known incompatibility in the current estate. No new implementation, data mutation or publication is authorised by this documentation decision alone.

### C03 implementation application

- Use Agent-owned format identification and version **V0** for tagged MessagePack individual persisted records; Forward supplies the shared codec, not the persistence envelope.
- Do not implement legacy JSON read/replay, mixed-format recovery, a reader-first migration, writer activation toggles or dual writing. Remove obsolete development persistence mechanisms in the authorised implementation work.
- Preserve original evidence. On structural parsing failure use the approved raw-only fallback through normal durable delivery; operational failures and corrupt persistence remain explicit failures.
- Keep collection absence and scalar conversion loss separate (owner-approved 1 December 2026, Q16 refinement; CON-0015). Preserve `ForwardNullReason` exclusively for collection absence. Carry the existing `KqlLossReason` semantics in sparse conversion-loss provenance with the declared KQL type. `None` is not a loss entry; `Narrowed` retains a value, while `OutOfRange`, `Unrepresentable` and `Malformed` require an explicit typed null. Do not infer either the reason or the declared type, map conversion loss to collection codes, add a third reason taxonomy or introduce a Kusto parser dependency into Forward.
- Unparsed records can be analysed asynchronously on Platform by LogCluster for **operator-reviewed** parser suggestions; Agent does not perform inline mining.
- Datetime precision and dynamic semantic representation remain deferred. This policy does not settle either.

## Consequences

This decision supersedes backward-compatibility-only provisions of earlier Accepted decisions, including DEC-0003's old/new wire interoperability gates and DEC-0038's historical schema compatibility and alias-lifetime provisions. Their canonical semantics, provenance, source fidelity, schema identities and other correctness requirements remain binding. Revisions should remove conflicting prospective compatibility language without rewriting dated qualification evidence.

C03 and C14 should qualify the **current** architecture and actual current consumer graph, not historical developmental protocols, binaries or persisted formats. Retain all independent correctness, replay and reliability gates.

## Alternatives rejected

| Alternative | Why rejected |
|---|---|
| Preserve every development-version interface and encoding | No deployed consumers or supported compatibility baseline; unnecessary permanent complexity |
| Staged JSON-to-MessagePack migration with dual-format readers | Historical development state is disposable with explicit operational approval; no legacy format support required |
| Downgrade and binary compatibility testing against earlier development packages as a standing gate | Validates unsupported versions rather than current correctness; current package and consumer integration remain mandatory |
| Drop format versioning and interoperability qualification altogether | Would conceal malformed/unsupported data and current-version integration defects |

## Revisit trigger

Reopen this decision when DeltaZulu establishes a supported release or an explicitly supported external consumer, on-disk deployment, fleet upgrade contract or retention obligation requiring backward compatibility. Record the supported contract baseline and scope at that time; do not infer them from an arbitrary development version.
