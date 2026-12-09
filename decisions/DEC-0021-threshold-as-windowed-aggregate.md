---
id: DEC-0021
status: Proposed
repos: []
governs:
  types: []
  paths: []
cites: []
supersedes: D21
---

# DEC-0021 — Detection threshold expressed inside the KQL as a windowed aggregate

## Context

"Alert on at least N matches" is ambiguous in a continuously updating view: a cumulative count crosses the threshold once and stays crossed.

## Decision

The threshold is expressed inside the KQL as a windowed aggregate with a predicate, rather than as a separate engine-specific scalar.

## Consequences

If adopted, the threshold must be explicit in the authored KQL, bound and tested using LocalStream.Query operators under DEC-0033. No Proton/DuckDB dual-dialect compilation is planned. The exact window, late-arrival, correction and output semantics remain Proposed and require conformance fixtures.

Under Accepted DEC-0029 (owner clarification, 9 December 2026), source-event
thresholds use extracted and normalised source event time, not ingestion or
processing time. Batched and replayed records retain their original event
instants. Operational pipeline measurements use distinct, explicit clocks
and do not establish detection-window semantics. Missing or untrustworthy
observed time follows DEC-0029's retention and exclusion policy.

**Status stays `Proposed`: the exact window semantics are not settled.**
This cross-reference does not approve duration, alignment, late-arrival,
watermark, correction, result revision or retention policies.

## Alternatives rejected

| Alternative | Why not | Constraint it failed |
|---|---|---|
| Engine-specific scalar alongside the rule | Invisible to the author; translates differently per engine | — |
| Cumulative count | Crosses once and stays crossed | — |

## Revisit trigger

Settle the window semantics before the first threshold rule is authored, or existing rules will encode whichever reading the implementation happened to take.
