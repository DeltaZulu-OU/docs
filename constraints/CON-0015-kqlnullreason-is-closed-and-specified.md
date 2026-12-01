---
id: CON-0015
status: Accepted
subject: Collection-loss enumeration
---

# CON-0015 — `KqlNullReason` is closed and specified

`KqlNullReason` answers *why is this field absent* — a **collection**-time fact.
Its members are specified and the enumeration is closed:

```
NotAvailableAtTier, ProcessExited, AccessDenied, FileDeleted,
PolicyDisabled, HashFailed, EnrichmentSourceUnavailable, RecordSourceMissing
```

It is owned by the type-contract catalogue. **Do not modify it.**

## The other enumeration

`KqlLossReason` answers a different question — *why could this value not be
represented* — a **conversion**-time fact. Its members are
`None, OutOfRange, Narrowed, Unrepresentable, Malformed`, and it is owned by
`DeltaZulu.Kql`. `Narrowed` may describe a retained non-null value rather than a failure to produce a value. The 1 December 2026 owner clarification (DEC-0039 / Q16) requires a separate sparse conversion-loss representation in Forward with the canonical reason identifier and declared type. No conversion loss may be translated into a collection-absence code. No independent conversion-loss taxonomy or Kusto parser dependency in Forward is needed.

## Consequences

- The two enumerations must never be merged. Merging them would make "the
  process exited" and "the decimal overflowed" the same kind of fact, and no
  consumer could then distinguish a collection gap from a representation
  failure — which is precisely the distinction provenance exists to record.
- Neither enumeration may be switched over with a `_ =>` fallthrough arm. Both
  are closed; a fallthrough silently absorbs a member added later.
