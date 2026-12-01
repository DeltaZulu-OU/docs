---
id: CON-0014
status: Accepted
subject: Timespan unit
---

# CON-0014 — Canonical duration unit is ticks

The Forward wire format encodes `TimeSpan` under tag 5 as **ticks** (100 ns).
Platform's former `LogicalSchemaRegistry` default for logical duration was **microseconds** (1000 ns).

These differ by a factor of ten. Misinterpreting a tick count as microseconds or vice versa produces an order-of-magnitude error. The source observation did not establish that every runtime duration crossed this boundary.

## The canonical unit is ticks

The registry's former microseconds default was the defect (DEC-0003). The 1 December correction adds `Ticks` without changing the existing enum values and makes it the default. Explicit source-specific duration units remain explicit; the CEF source contract still declares microseconds. Convert to canonical ticks only at a qualified normalization boundary. Do not reinterpret existing integers, change tag 5, or infer native INTERVAL sub-microsecond precision. See [qualification evidence](../reports/2026-12-01-immediate-correctness-follow-up.md).

## Consequences

- `DeltaZulu.Kql`'s carrier for `timespan` is `System.TimeSpan`, whose own
  resolution is ticks — so the wire and the carrier already agree and the
  registry is the outlier.
- A factor-of-ten error in a duration does not look like corruption. It looks
  like a plausible number, which is why this must be fixed at the contract
  rather than patched where it is noticed.
