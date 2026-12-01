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

This clarifies the storage policy, not an approval to change Forward tag 4's wire encoding or carrier incompatibly, round timestamps or introduce another precision representation. Qualify old/new readers, writers and persisted data before any incompatible migration. DuckDB provider precision/range and dynamic carrier deferrals remain binding.

## Consequences

- The CLR carrier is `System.DateTime` with `Kind = Utc`. Never
  `System.DateTimeOffset` — that type carries an offset KQL cannot express, so
  it silently loses information the moment it crosses the boundary.
- `DateTime` with `Kind = Unspecified` is not convertible. It is not UTC and
  claiming otherwise invents a fact. It must be rejected, not assumed.
- `DateTime` with `Kind = Local` is convertible when the source's local zone establishes an unambiguous, representable instant. Reject ambiguous/invalid wall clocks and out-of-range conversion instead of clamping; Kql implements these checks. Do not reinterpret a remote machine's unspecified wall time using the consumer's local zone.

## Verified

Language reference, and the absence of any offset-bearing member in
`ScalarTypes.All` on both 9.2.0 and 12.4.1 (`reports/2026-08-15-kusto-language-preflight.md`).
