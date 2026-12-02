---
id: DEC-0003
status: Accepted
repos: [DeltaZulu.Forward, DeltaZulu.Kql]
governs:
  types:
    DeltaZulu.Forward: [ForwardValueNormalizer, ForwardObjectFormatter, ForwardLogBatchCodec, ForwardLogRecordCodec, ForwardConversionLoss, ForwardConversionLossValidator]
    DeltaZulu.Kql: [KqlTypes, KqlValue, KqlLossReason]
  paths:
    DeltaZulu.Forward: [src/DeltaZulu.Forward/ForwardValueNormalizer.cs, src/DeltaZulu.Forward/ForwardObjectFormatter.cs, src/DeltaZulu.Forward/ForwardLogBatchCodec.cs, src/DeltaZulu.Forward/ForwardLogRecordCodec.cs, src/DeltaZulu.Forward/ForwardConversionLoss.cs]
    DeltaZulu.Kql: [src/DeltaZulu.Kql/KqlTypes.cs]
cites: [CON-0001, CON-0009, CON-0014, CON-0015]
supersedes: D3
---

# DEC-0003 — Ten-type tagged encoding; normalise-or-reject

## Context

Plain MessagePack inference cannot distinguish a `DateTimeOffset` from a `decimal` from a `string` at an `object` boundary — all three decode as ambiguous strings.

## Decision

Values are encoded as a two-element array `[tag, payload]` (or explicit nil). Preserve canonical KQL `int` and `long` separately: the current C03 source assigns tag 10 to Int32 alongside tag 1 for Int64. The earlier ten-tag implementation widened Int32 and is not sufficient for independently type-preserving V0 persistence. Forward integrated the corrected source at c6eb7eb9 after three-host qualification; current packed-consumer adoption remains required, not historical compatibility (DEC-0039). Unmappable values are rejected rather than coerced, passed through, or dropped. Do not infer declared KQL types from CLR shapes.

Silent coercion is the mechanism by which type-loss boundaries reappear after being closed. Failing visibly converts a data-quality defect into an engineering defect, which is the kind that gets fixed.

## Consequences

`DeltaZulu.Kql` implements the conversion half of this Decision as
`KqlTypes.TryNormalize`, which reports ordinary conversion failures or retained narrowing through the `KqlLossReason` enumeration. The non-throwing guarantee applies to normal data conversion failures, not invalid API arguments, process resource exhaustion or cancellation. The 1 December dynamic formatter correction retains successful invariant formatting and rejects failed rendering as a typed null with Unrepresentable; it does not define a new dynamic serialization policy. `DeltaZulu.Forward` implements the
encoding half. Both repositories are governed here because a change to either
without the other reopens the boundary this Decision closes.

**Refined, not reversed, by the per-field policy.** Rejecting the whole batch with a `NotSupportedException` and rejecting a single field with a typed null plus a `KqlLossReason` both refuse to coerce; they differ only in blast radius. The per-field form is preferred because it preserves the rest of the record. Anyone reading the narrowing as an overturn of reject-not-coerce has read it wrongly.

### Conversion-loss provenance — owner-approved 1 December 2026

Collection-absence provenance (`ForwardNullReason`, CON-0015) and scalar conversion-loss provenance (`KqlLossReason`) are independent. Producers at the schema-aware normalization boundary supply the canonical Kql reason and declared type; Forward validates and transports the evidence but does not infer a type or perform a replacement semantic conversion. A sparse conversion-loss map is keyed by exact field name; absent and empty maps are distinguishable. Use the existing Kql reason names as wire identifiers, not a third enum or a new dependency on the Kusto parser. `None` has no entry. `Narrowed` carries a value; `OutOfRange`, `Unrepresentable` and `Malformed` carry explicit null fields with the declared type in provenance. Unknown reasons, unknown declared scalar types and inconsistent loss/value pairs are rejected by both current record and batch codecs. This does not change ordinary tagged nulls, authorize new dynamic/precision semantics or convert corrupt persisted records into raw fallback.

CON-0014 applies: tag 5 is ticks. The former registry microseconds default was the defect, not the wire; the 1 December correction aligns the metadata default without changing the codec or explicitly declared source units.

### UTC datetime carrier correction — authorised 1 December 2026

The canonical field carrier is UTC System.DateTime (CON-0001). Accept an explicit DateTimeOffset as its UTC instant; accept local DateTime only when the host source timezone establishes an unambiguous in-range instant; reject unspecified, ambiguous, invalid and out-of-range values. The schema-aware producer records declared conversion failures as typed nulls and retained narrowing as loss provenance; Forward rejects unsupported or invalid carriers that reach the codec. Do not fabricate provenance or typed nulls inside Forward. Preserve container representation; the separately qualified Int32 tag does not establish a new dynamic policy.

Tag 4 uses MessagePack array [4, string], invariant ISO 8601 round-trip text with seven fractional digits and a numeric offset. Corrected writers emit +00:00; readers decode explicit offsets to UTC DateTime with identical ticks. No tag number, MessagePack payload shape, protocol version, timestamp precision or tag 5 change is currently required for correctness. CreatedAt is separate transport provenance: retain DateTimeOffset and normalise to UTC on encode/decode. Text fields are not interpreted as time. These current representations may change without backward compatibility obligations under DEC-0039.

Historical tag-4 payloads that were produced from unspecified clocks cannot be distinguished from genuinely UTC inputs; do not claim recovery of lost provenance. Current consumers must be qualified against the current decoded field carrier; historical consumer compatibility is not required (DEC-0039). Existing Agent durable JSON records erase field type distinctions before the wire codec. Replace their development persistence representation directly with Agent-owned tagged MessagePack V0, without legacy JSON readers, migration or rollback support. Do not infer timestamps from strings. Publication/adoption of new package versions remains separately tracked. The [1 December qualification evidence](../reports/2026-12-01-forward-utc-wire-qualification.md) records historical tests, not continuing compatibility obligations.

### Receiving-schema compatibility — owner-approved 3 December 2026

The original native or structural extraction boundary establishes applicable declared field types; Kql supplies canonical carriers and conversion-loss semantics. A receiving profile validates and preserves compatible typed values and their provenance. Without a receiving declaration it preserves the incoming typed value and provenance. A conflicting declaration is a profile incompatibility, not evidence corruption: reject statically detectable conflicts before activation; diagnose runtime conflicts, retain original evidence and do not execute against the falsely asserted schema. Preserve previous conversion failures with their original declared type and reason, and retained narrowed values with their narrowing evidence. Invalid wire representations remain subject to Forward rejection. The runtime retention and accounting route requires executable qualification. No universal conversion history or new reason taxonomy is authorised.

## Alternatives rejected

| Alternative | Why not | Constraint it failed |
|---|---|---|
| Untagged inference | Cannot round-trip `DateTimeOffset` or `decimal` | CON-0010 |
| Coerce-to-string on failure | Reintroduces the type-loss boundary the catalogue exists to close | — |
| Silent drop | Destroys the absent-versus-negative-evidence distinction | — |

## Revisit trigger

Any future change to the datetime carrier or tag-4 encoding requires revisiting this Decision and qualifying the current writer, reader, packed consumers and persistence correctness. Under DEC-0039, qualification against obsolete development versions is not required.
