---
id: DEC-0003
status: Accepted
repos: [DeltaZulu.Forward, DeltaZulu.Kql]
governs:
  types:
    DeltaZulu.Forward: [ForwardValueNormalizer, ForwardObjectFormatter, ForwardLogBatchCodec]
    DeltaZulu.Kql: [KqlTypes, KqlValue, KqlLossReason]
  paths:
    DeltaZulu.Forward: [src/DeltaZulu.Forward/ForwardValueNormalizer.cs, src/DeltaZulu.Forward/ForwardObjectFormatter.cs, src/DeltaZulu.Forward/ForwardLogBatchCodec.cs]
    DeltaZulu.Kql: [src/DeltaZulu.Kql/KqlTypes.cs]
cites: [CON-0001, CON-0009, CON-0014, CON-0015]
supersedes: D3
---

# DEC-0003 — Ten-type tagged encoding; normalise-or-reject

## Context

Plain MessagePack inference cannot distinguish a `DateTimeOffset` from a `decimal` from a `string` at an `object` boundary — all three decode as ambiguous strings.

## Decision

Values are encoded as a two-element array `[tag, payload]` over ten tags. Unmappable values are rejected rather than coerced, passed through, or dropped.

Silent coercion is the mechanism by which type-loss boundaries reappear after being closed. Failing visibly converts a data-quality defect into an engineering defect, which is the kind that gets fixed.

## Consequences

`DeltaZulu.Kql` implements the conversion half of this Decision as
`KqlTypes.TryNormalize`, which never throws and never rounds, and reports loss
through the `KqlLossReason` enumeration. The non-throwing guarantee applies to normal data conversion failures, not invalid API arguments, process resource exhaustion or cancellation. The 1 December dynamic formatter correction retains successful invariant formatting and rejects failed rendering as a typed null with Unrepresentable; it does not define a new dynamic serialization policy. `DeltaZulu.Forward` implements the
encoding half. Both repositories are governed here because a change to either
without the other reopens the boundary this Decision closes.

**Refined, not reversed, by the per-field policy.** Rejecting the whole batch with a `NotSupportedException` and rejecting a single field with a typed null plus a `KqlLossReason` both refuse to coerce; they differ only in blast radius. The per-field form is preferred because it preserves the rest of the record. Anyone reading the narrowing as an overturn of reject-not-coerce has read it wrongly.

CON-0014 applies: tag 5 is ticks. The former registry microseconds default was the defect, not the wire; the 1 December correction aligns the metadata default without changing the codec or explicitly declared source units.

### UTC datetime carrier correction — authorised 1 December 2026

The canonical field carrier is UTC System.DateTime (CON-0001). Accept an explicit DateTimeOffset as its UTC instant; accept local DateTime only when the host source timezone establishes an unambiguous in-range instant; reject unspecified, ambiguous, invalid and out-of-range values. Existing rejection granularity remains whole-batch for Forward; do not fabricate provenance or typed nulls. Existing scalar and nested map/array shapes remain unchanged.

Tag 4 uses MessagePack array [4, string], invariant ISO 8601 round-trip text with seven fractional digits and a numeric offset. Corrected writers emit +00:00; readers decode explicit offsets to UTC DateTime with identical ticks. No tag number, MessagePack payload shape, protocol version, timestamp precision or tag 5 change is currently required for correctness. CreatedAt is separate transport provenance: retain DateTimeOffset and normalise to UTC on encode/decode. Text fields are not interpreted as time. These current representations may change without backward compatibility obligations under DEC-0039.

Historical tag-4 payloads that were produced from unspecified clocks cannot be distinguished from genuinely UTC inputs; do not claim recovery of lost provenance. Current consumers must be qualified against the current decoded field carrier; historical consumer compatibility is not required (DEC-0039). Existing Agent durable JSON records erase field type distinctions before the wire codec. Replace their development persistence representation directly with Agent-owned tagged MessagePack V0, without legacy JSON readers, migration or rollback support. Do not infer timestamps from strings. Publication/adoption of new package versions remains separately tracked. The [1 December qualification evidence](../reports/2026-12-01-forward-utc-wire-qualification.md) records historical tests, not continuing compatibility obligations.

## Alternatives rejected

| Alternative | Why not | Constraint it failed |
|---|---|---|
| Untagged inference | Cannot round-trip `DateTimeOffset` or `decimal` | CON-0010 |
| Coerce-to-string on failure | Reintroduces the type-loss boundary the catalogue exists to close | — |
| Silent drop | Destroys the absent-versus-negative-evidence distinction | — |

## Revisit trigger

Any future change to the datetime carrier or tag-4 encoding requires revisiting this Decision and qualifying the current writer, reader, packed consumers and persistence correctness. Under DEC-0039, qualification against obsolete development versions is not required.
