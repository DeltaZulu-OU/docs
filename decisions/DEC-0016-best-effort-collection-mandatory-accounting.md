---
id: DEC-0016
status: Accepted
repos: []
governs:
  types: []
  paths: []
cites: [CON-0015]
supersedes: D16
---

# DEC-0016 — Best-effort collection, mandatory loss accounting

## Context

Collection is best-effort because it must be: no engineering recovers a `CurrentDirectory` from an exited process. Accounting is not best-effort, and it is cheap in a way collection improvements are not.

## Decision

Every Golden record carries `CollectionTier`, field provenance, and null reasons from the closed `KqlNullReason` enumeration (CON-0015). The catalogue holds a versioned tier-by-field availability matrix.

## Consequences

**This is the only design property that cannot be retrofitted.** A year of rows written without tier stamps and null reasons cannot be given them later, because the information was never captured at write time.

The hazard is specific to Golden. Silver is self-documenting about its limits — a source family lacking a field simply has no such column. Golden has the column for everyone, so a Sysmon-derived null and a 4688-derived null are indistinguishable. The layer analysts query is the layer where absence becomes ambiguous.

The matrix must be versioned: a row written under version 3 must be interpreted with version 3, or adding an enrichment tier next year silently rewrites the meaning of every null already in the lake.

**Implementation status (source check 2026-11-23): partial, not demonstrated end to end.** `DeltaZulu.Forward` already declares `ForwardCollectionTier`, `ForwardNullReason`, `CollectionTier`, `NullReasons` and `MatrixVersion` in its record contract. That refutes the earlier claim that no repository carries the tier or null-reason enums. It does **not** establish that every Gold record persists these fields, or that a versioned tier-by-field availability matrix is implemented and enforced. Those remain verification requirements; this Decision remains `Accepted`.

### Preservation of known and unknown provenance — owner-approved 3 December 2026

Incomplete provenance alone does not justify discarding otherwise valid evidence. Preserve known Forward CollectionTier, MatrixVersion, TimestampOrigin, ParserId, ParserVersion, RulebaseHash, ParserLocationAgentId, OriginAgentId, HopCount, ConversionLosses and NullReasons. Qualify actual hop semantics; do not fabricate unknown values or blindly copy/increment hops. Distinguish an unreported map (null), a reported map with no applicable entries (empty) and a populated map. Collection-absence reasons use the existing ForwardNullReason contract for established causes; scalar conversion losses use KqlLossReason under DEC-0003. This clarifies the earlier KqlNullReason terminology; it does not introduce another enumeration. Gold provenance and the versioned availability matrix remain binding. End-to-end propagation and accounting are implementation obligations, not established conformance.

### Observation clock and accounting scope — owner direction, 9 December 2026

Apply DEC-0029's temporal-domain distinction to collection, filtering,
output and transport observations. Source-event analytics and event-based
log utilisation use extracted, normalised source time. Operational counts
may use explicitly identified measurement intervals for acquisition,
submission or processing; do not mislabel these as source-event windows.
A delayed output outcome resolves the original local attempt scope, while
acceptance/acknowledgement time remains separately observable. Preserve
profile/filter scope and known timestamp provenance; do not invent missing
scope or time labels. Cumulative health totals are not interval counts.
Separate operational and event-time measurement contracts where required,
without duplicating accounting merely to provide different clock labels.

No production interval duration, retention, retirement, export contract or
late-event policy is selected here. The current Agent processing-time
candidate remains experimental until those requirements are reconciled and
qualified. The Platform remains responsible for authoritative utilisation,
coverage and detection interpretation.

### Effective-time provenance — owner-approved 9 December 2026

Apply DEC-0029's explicit effective-time fallback without substituting for
nullable observed `EventTime`. Preserve the original acquisition instant
and known timestamp origin, and the applicable cause of missing/unusable
source time. Distinguish ordinary source absence, conversion failure,
ambiguous/unavailable context and unknown provenance; use existing
collection-absence and conversion-loss contracts where applicable rather
than fabricating reasons or renumbering closed enums. Reconcile reason
coverage before approving any extension. Fallback and unknown-observed-time
records remain measurable and retained according to the existing selection
and failure contracts; do not count them as observed-time records. Preserve
pre-filter attribution and distinguish effective-time reporting from
source-event cohorts and operational attempt accounting.

## Alternatives rejected

| Alternative | Why not | Constraint it failed |
|---|---|---|
| Infer tier from which fields are populated | Destroys the absent-versus-negative-evidence distinction — the exact failure this exists to prevent | — |
| Per-field reason columns | Schema doubling. The derivable-plus-exceptions design is what keeps this affordable | — |
| Defer to a later wave | Converts a scheduling decision into permanent data loss | — |

## Revisit trigger

None. This Decision does not get deferred; deferral is the failure mode it names. If it is not implemented before rows are written at volume, record that as accepted permanent loss rather than as a delay.
