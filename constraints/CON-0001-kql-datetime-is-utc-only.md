---
id: CON-0001
status: Accepted
subject: KQL datetime
---

# CON-0001 — KQL `datetime` is UTC-only

KQL's `datetime` scalar carries no timezone offset. There is no offset-bearing
scalar type in the language: a moment is either UTC or it is not representable.

## Estate-wide storage policy — owner confirmed 1 December 2026

All interpreted temporal instants stored by DeltaZulu are UTC. Consumers and query/presentation tools convert to the requested local timezone; storage and temporal comparisons do not use local wall time. Source-defined UTC and explicit offsets may establish an instant; otherwise preserve original evidence and record an unavailable/invalid timestamp rather than inventing a timezone. Original raw log text and original source timestamp representations remain unchanged as evidence. Ingest time is separate UTC provenance and never substitutes for observed time (DEC-0029).

The owner subsequently authorised the backward-compatible Forward carrier migration on 1 December. Tag 4 retains its number, two-element MessagePack array and offset-bearing round-trip text with seven fractional digits; corrected writers use +00:00 and corrected readers return UTC DateTime. Legacy readers continue to return DateTimeOffset with the same instant. This does not authorise incompatible persisted-format changes, rounding or new temporal precision representations. DuckDB provider precision/range and dynamic carrier deferrals remain binding. See DEC-0003 and [qualification evidence](../reports/2026-12-01-forward-utc-wire-qualification.md).

## Consequences

- The CLR carrier is `System.DateTime` with `Kind = Utc`. Never
  `System.DateTimeOffset` — that type carries an offset KQL cannot express, so
  it carries offset information outside the KQL datetime scalar contract. Explicitly offset-bearing inputs can establish a UTC instant without changing its ticks. Transport metadata such as Forward batch/record CreatedAt is not a KQL scalar; its public DateTimeOffset type is retained, normalised to zero offset at the codec boundary.
- `DateTime` with `Kind = Unspecified` is not convertible. It is not UTC and
  claiming otherwise invents a fact. It must be rejected, not assumed.
- `DateTime` with `Kind = Local` is convertible when the source's local zone establishes an unambiguous, representable instant. Reject ambiguous/invalid wall clocks and out-of-range conversion instead of clamping; Kql and the corrected Forward normalizer implement these checks. Do not reinterpret a remote machine's unspecified wall time using the consumer's local zone.

## Verified

Language reference, and the absence of any offset-bearing member in
`ScalarTypes.All` on both 9.2.0 and 12.4.1 (`reports/2026-08-15-kusto-language-preflight.md`).
