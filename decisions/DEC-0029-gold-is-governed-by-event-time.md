---
id: DEC-0029
status: Accepted
repos: [DeltaZulu.Kql, DeltaZulu.Parse, DeltaZulu.Forward, DeltaZulu.LocalStream, DeltaZulu.Agent, DeltaZulu.Platform]
governs:
  types: []
  paths: []
cites: [CON-0001]
---

# DEC-0029 — Gold is governed by extracted event time; ingest time is provenance, never detection input

## Context

Every record in the pipeline carries at least two candidate timestamps: when the
event happened at the source, and when the estate received it. Detections,
ordering and windowing all need one clock, and picking it per component produces
a system where the answer depends on which component is asked.

Ingest time measures the pipeline, not the world. Even where it is available
and well formed, it is the wrong default for source-event analytics.

## Decision

Gold is governed by **extracted, parsed and normalised source event time**.
Detection windows, event-time ordering and correlation use that instant.
Platform establishes the canonical observed-time mapping in Silver/Gold using
authoritative source extraction under DEC-0005/0006 and DEC-0038.

Ingest time is **stored** on the record as provenance. It is never a substitute
for source event time in detection or source-event analytics.

LocalStream.Query processing must use the **same extracted event time** for
windowing and correlation. Any lake-sink ordering design must preserve that
clock. The superseded Proton-to-DuckLake buffer in `DEC-0031` does not
establish a replacement ordering guarantee.

CON-0001 applies to the carrier: KQL `datetime` is UTC-only, the carrier is
`System.DateTime` with `Kind=Utc`, and never `DateTimeOffset`.

### Missing or untrustworthy observed time — approved 25 November 2026

Retain the original Bronze record and its ingest-time provenance. Keep the
record in Silver with a nullable observed timestamp and an explicit reason
when the source does not establish a trustworthy instant. Exclude those
records from event-time detection, ordering, correlation and watermark
advancement. They remain available for evidence inspection. A later arrival
with a valid source timestamp retains that observed instant.

### UTC storage clarification — approved 1 December 2026

All interpreted stored instants are UTC; local-time conversion is a consumer/query presentation concern. Preserve raw evidence, including original offset-bearing text, and keep ingest time distinct. A commit that does not update temporal progress must preserve the previous complete watermark snapshot. This does not authorize a new reset policy, future-time plausibility threshold or production detection implementation before the existing joint approval gates.

### Source-time authority and temporal domains — owner direction, 9 December 2026

Batch collection, durable buffering, transport delay, replay and out-of-order
arrival can compress or spread the observed ingestion-time distribution
independently of the distribution at the source. Extract, parse and normalise
the source timestamp using explicit source-specific contracts. Native source
decoding and endpoint extraction establish the original timestamp and its
provenance when available; Platform maps the authoritative value to the
canonical observed-time field. Do not routinely reparse authoritative Agent
fields (DEC-0005/0006). Preserve the available original timestamp representation
and evidence, including offset-bearing text, independently of the interpreted
UTC instant. A source-local timestamp requires sufficient timezone or offset
context to establish that instant; do not silently resolve an ambiguous,
invalid or unavailable value by using a pipeline clock.

The following domains are distinct logical facts, not a mandate for additional
physical fields where the existing contract already represents them:

| Domain | Meaning | Permitted primary use |
|---|---|---|
| Source event time | Interpreted instant established by original source evidence | Source-event analytics, historical correlation, frequency/distribution and detection windows |
| Acquisition time | Agent acquisition of the record | Collection health and acquisition throughput |
| Output attempt time | Submission to the local output boundary | Output-attempt accounting and congestion |
| Local acceptance time | Acceptance by the configured local sink/buffer | Operational health; not receiver acknowledgement |
| Platform ingestion time | Receipt at the Platform ingestion boundary | Ingestion provenance and monitoring |
| Processing time | Evaluation by a component | Execution diagnostics |
| Transport send/acknowledgement time | Observed transport attempt or matching receiver acknowledgement | Transport diagnostics; not proof of central storage |

No domain implicitly substitutes for another. Preserve known timestamp origin
and null/loss reasons under DEC-0016; unknown observations remain unknown.
Replay or batching must not rewrite source event time. The difference between
clocks is a measurement with possible clock skew and transport delay, not by
itself a decomposition of those causes.

Use source event time for event-based log utilisation and historical event
distributions. Operational collection and delivery observations may instead
use explicitly identified acquisition, attempt, acceptance or processing
intervals. They must not be presented as event-time distributions. Define
measurement scope and the relevant clock at the reporting boundary; do not
compare or combine unlike cohorts as if they were one event-time funnel.
Delayed local output outcomes remain attributable to their originating
attempt; a later completion is not a second attempt.

The internal Agent processing-time interval candidate is an experiment for
operational accounting, not an accepted production event-time implementation.
Keep production interval activation withheld until reporting, attribution,
retirement and consumer semantics are qualified. The choice of required
Agent utilisation observation families, duration, finalisation, retention,
late-arrival and clock-quality policies remains open. This clarification
does not approve DEC-0021 or resolve the C06/C07/C11 temporal gates,
physical timestamp representation or source-specific plausibility thresholds.

## Consequences

- A source with a broken or absent clock degrades detection rather than ingest.
  That is the correct place for the damage to land — the record still arrives,
  is still stored, and is still huntable — but it means clock quality becomes a
  detection-quality concern and needs to be measurable.
- Keeping ingest time makes the gap between the two observable, which is the only
  way to see source clock skew and transport delay at all. Discarding it would
  make both permanently invisible.
- Detection windows are subject to late arrival: an event arriving after its
  window has closed is late by event time even though it is prompt by ingest
  time. This is inherent to choosing event time and is not a defect to be fixed
  by quietly reverting to ingest time.
- `TimestampOrigin`, among the **ten named provenance properties in nine
  historical DQM inventory rows**, becomes load-bearing rather than merely
  useful: a fallback-assigned time and an observed one are indistinguishable
  once written, and this Decision makes the difference govern detection.

## Implementation discrepancy — verified 2026-11-23

The Platform Silver contributor implementation currently uses source-event-time
`TRY_CAST` with `ingest_time` as a fallback in all eight source-specific
contributors (seven via `EventTimestamp`, one explicitly for DNS server).
This is **not** an exception to this Accepted Decision. Track under C11 and
[`reports/2026-11-23-c03-c10-source-verification.md`](../reports/2026-11-23-c03-c10-source-verification.md).
The eventual correction must distinguish unavailable source time from a
trustworthy observed event time; no source-level tests were executed in
this review.

## Alternatives rejected

| Alternative | Why not | Constraint it failed |
|---|---|---|
| Govern Gold by ingest time | Measures the pipeline rather than the world; two events that happened seconds apart at the source correlate or fail to correlate depending on transport delay | — |
| Carry both and let each rule choose | Makes correlation between two rules undefined whenever they chose differently, and moves a system-wide invariant into per-rule metadata | — |
| Let each Agent define its own canonical event-time semantics | Source-specific extraction is necessary, but canonical observed-time mapping must remain consistent under DEC-0005/0006/0038; endpoint extraction and UTC interpretation of source evidence are not rejected | — |
| Use acquisition, processing or arrival time when source time is unavailable | Fabricates observed time; retain evidence with nullable observed time and explicit reason instead | CON-0001; DEC-0029 missing-time policy |
| Discard ingest time once event time is extracted | Removes the only signal that reveals source clock skew and transport delay | — |

## Revisit trigger

Reopen if a detection class requires arrival-order semantics that event time
cannot express — for example a rule about the transport itself rather than about
the events it carries. Such a rule is a statement about the pipeline, and should
be examined for whether it belongs in DQM rather than in the detection catalogue.
