---
id: DEC-0005
status: Accepted
repos: [DeltaZulu.Parse]
governs:
  types: [KqlType]
  paths: [src/DeltaZulu.Parse/KqlType.cs]
cites: []
supersedes: D5
---

# DEC-0005 — Agent extraction is authoritative for Silver

## Context

The agent must parse anyway in order to evaluate `filter.query`. The question is whether the server discards that work and reparses.

## Decision

Fields extracted on the endpoint are authoritative for Silver. The server does not reparse.

**Platform ADR 0007's clause stating that agents do not map into Silver or enrichments contradicts this and must be struck.**

**Boundary clarification (2026-11-25):** JSON field projection, typed decoding and canonical mapping are not by themselves evidence of discarded endpoint extraction. Current Silver contributors read `raw_log`; C10 must trace Agent → Forward → Bronze → Silver to establish whether declared agent fields survive. The rule against routinely discarding authoritative endpoint extraction remains binding. Direct non-agent source handling and assurance/replay exceptions must be explicitly scoped; no new exception is approved here.

### Original evidence and non-destructive extraction — owner-approved 3 December 2026

For events selected for transmission, retain the original representation available through acquisition independently of projection and normalization. Successful extraction retains authoritative fields and original evidence; failed scalar conversion retains explicit null, declared-type loss provenance and original evidence. Structural extraction failure uses the existing raw-only fallback. Record unavailable original representation accurately (Windows event XML, for example, is not EVTX bytes). Corrupt persisted wire data is rejected, not disguised as fallback. Declared filtering remains governed by DEC-0008. An in-memory source dictionary is not retained evidence; do not duplicate every original field when an existing raw representation satisfies the contract. DEC-0033 retains the Bronze evidence invariant; DEC-0024 remains Proposed.

Native acquired and authoritatively extracted facts cannot be destructively overwritten by computed values. Direct selections and aliases remain query representations subject to evidence, exact naming and lineage constraints; new derived fields remain distinguishable and do not inherit unrelated provenance. Platform retains canonical Silver/Gold mapping responsibility under DEC-0006 and DEC-0038. No new physical envelope or naming prefix is mandated.

### Source timestamp extraction — owner direction, 9 December 2026

Extract and parse the source event timestamp at the authoritative source
decoding/extraction boundary using the source-specific format and available
timezone context. Preserve the original timestamp representation where
available, the interpreted UTC instant and its provenance. Platform owns
canonical observed-time mapping under DEC-0029/0006/0038 without routinely
re-extracting authoritative endpoint fields. Acquisition, receipt and
processing times are independent operational facts; never substitute them
for an invalid, ambiguous or unavailable observed source timestamp.
Under DEC-0038/0032/0008 the source profile establishes nullable
`EventTime:datetime` through KQL before filtering, using native/Parse
extraction and qualified scalar expressions. DEC-0029 permits a separately
identified effective-time fallback without changing the original evidence
or observed-time authority. This clarifies
ownership without requiring a new wire field or approving physical timestamp
precision or source-specific timestamp inference policies.

## Consequences

Discarding and reparsing would double CPU for no gain. Silver's quality becomes a function of the agent generation that produced each row, which is why the reparse sample (a stratified ~1% of Bronze) exists as an assurance mechanism rather than a correction mechanism.

## Alternatives rejected

| Alternative | Why not | Constraint it failed |
|---|---|---|
| Server-side reparse from Bronze | Doubles CPU; the agent has already parsed to filter | — |
| Agent sends raw only | Loses the typing established at PDAG compile time | — |

## Revisit trigger

If agent-side parser defects are found at a rate the stratified reparse sample cannot absorb, server-side reparse becomes the cheaper correctness mechanism and this should be reopened.
