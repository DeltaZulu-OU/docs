---
id: DEC-0029
status: Accepted
repos: [DeltaZulu.Kql, DeltaZulu.Parse, DeltaZulu.Forward, DeltaZulu.LocalStream, DeltaZulu.Agent, DeltaZulu.Platform]
governs:
  types: []
  paths: []
cites: [CON-0001]
---

# DEC-0029 — Source event time governs detection; effective time has explicit fallback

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

Ingest time is **stored** on the record as provenance. It is never a
substitute for observed source event time. The separately defined effective
timestamp may use an explicitly identified ingest-time fallback under the
9 December refinement below; this does not establish observed time or
event-time detection eligibility.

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
invalid or unavailable value by using a pipeline clock as observed time.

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

### KQL-established observed time and computed effective time — owner-approved 9 December 2026

This refinement supersedes any reading of the earlier missing-time policy
that prohibits an explicitly identified **effective-time** fallback for
non-detection uses. It does not reverse the observed-time integrity or
detection exclusion requirements.

The production profile defines `EventTime:datetime` through KQL under
DEC-0038/0032/0008. It identifies the source-derived instant (or null);
native decoding and Parse provide the source fields and evidence. No
separate YAML event-time selector or format configuration is needed.
The Agent establishes the authoritative value before filtering, using UTC
representation under CON-0001. It preserves the original representation,
source lineage and applicable absence/conversion-loss reason. The logical
contract is:

| Fact | Meaning |
|---|---|
| EventTime | Nullable interpreted source event time, established by qualified KQL |
| Acquisition time | First Agent ingestion/acquisition instant for this occurrence, independent of source time |
| Effective timestamp | EventTime when established and trustworthy, otherwise the recorded acquisition time |
| Timestamp origin and reason | Known observed origin or explicit fallback basis and applicable reason why observed time is unavailable |

The effective timestamp is logically `coalesce(EventTime, acquisition time)`.
The selected ingest boundary for Agent-originated records is original Agent
acquisition, not later Forward creation, relay receipt, buffer replay or
Platform receipt. Establish and preserve that clock once per acquisition;
do not recompute the fallback from the current clock on replay or at each
hop. An unavailable original acquisition time must not be manufactured
from an unrelated timestamp; qualify the contract for relayed and directly
ingested records without known Agent acquisition separately. Platform maps
the authoritative observed time and effective time without routine reparsing.
These are logical facts, not a requirement to duplicate a source field or
persist a redundant computed column. Reuse existing metadata and provenance
where semantics are compatible; physical representation and reason mapping
remain to be qualified.

The effective timestamp may support search, presentation and explicitly
labelled non-detection accounting. Source-event distributions and detection,
correlation, event-time ordering and watermark advancement remain governed
by trustworthy observed EventTime. Fallback records must not advance
event-time progress, enter observed-time cohorts as if observed, or silently
change detection semantics. Keep them retained and distinguishable, including
an unknown-observed-time population. Any future admission of estimated time
to temporal detection requires a separate explicit decision; retention,
late-arrival, watermark and other C06/C07/C11 gates remain open. No new
physical wire field, production interval activation or DEC-0021 approval
follows from this amendment.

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

## Historical implementation discrepancy — verified 2026-11-23

The 23 November source review found Silver contributors using source-event-time
`TRY_CAST` with `ingest_time` as a fallback in all eight source-specific
contributors (seven via `EventTimestamp`, one explicitly for DNS server).
This was not an authorised observed-time substitution. The dated
[`reports/2026-11-23-c03-c10-source-verification.md`](../reports/2026-11-23-c03-c10-source-verification.md)
remains historical evidence, not a claim about current source. C11 must
qualify the current producer-to-consumer temporal contract; the 9 December
effective-time refinement does not authorise a fallback in observed time.

## Alternatives rejected

| Alternative | Why not | Constraint it failed |
|---|---|---|
| Govern Gold by ingest time | Measures the pipeline rather than the world; two events that happened seconds apart at the source correlate or fail to correlate depending on transport delay | — |
| Carry both and let each rule choose | Makes correlation between two rules undefined whenever they chose differently, and moves a system-wide invariant into per-rule metadata | — |
| Let each Agent define its own canonical event-time semantics | Source-specific extraction is necessary, but canonical observed-time mapping must remain consistent under DEC-0005/0006/0038; endpoint extraction and UTC interpretation of source evidence are not rejected | — |
| Substitute acquisition, processing or arrival time for observed EventTime | Fabricates observed time; keep nullable observed time and explicit reason, and use only the separately identified effective-time fallback | CON-0001; DEC-0029 missing-time policy |
| Discard ingest time once event time is extracted | Removes the only signal that reveals source clock skew and transport delay | — |

## Revisit trigger

Reopen if a detection class requires arrival-order semantics that event time
cannot express — for example a rule about the transport itself rather than about
the events it carries. Such a rule is a statement about the pipeline, and should
be examined for whether it belongs in DQM rather than in the detection catalogue.
