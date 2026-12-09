# Agent acquisition and endpoint boundary

Current target interpretation of Accepted DEC-0005–0009, DEC-0014–0016,
DEC-0029/0032/0033/0037/0038. This is not a claim of runtime conformance.
See the [source-document reconciliation](../reports/2026-11-27-agent-documentation-reconciliation.md) for inherited
requirements and unresolved implementation questions.

## Ownership and ordering

Acquire and frame source records, preserve native facts and acquisition
identity, structurally extract plaintext through Parse, and distinguish
native decoding from semantic normalization. Endpoint extraction is
authoritative for Silver; Platform maps canonical names and reconstructable
lookup enrichment. Preserve raw evidence and extraction lineage.
Only endpoint-perishable context belongs to Agent enrichment.

Every acquired event reaches applicable state machines before transmission
filtering under DEC-0009. Version and count declared filter drops under
DEC-0008. State update and output projection are distinct: the exact
position of output enrichment relative to filtering is not settled by
the historical RPC document. Reconstructable RPC operation-name lookup
belongs server-side unless an explicit exception is approved. Preserve
native interface/opnum and perishable context without inventing locality.

Forward owns inter-node typed MessagePack delivery. LocalStream is a
node-local payload-opaque substrate; DurableBuffer is an optional edge
queue. Platform owns the separate collector and DuckLake evidence.
No Proton or direct Agent lake sink is part of the target.
The two-topic Agent topology, parser-domain PDAG and coordinated dispatcher
are inherited candidate implementation details requiring C12 source and
test reconciliation, not newly approved requirements.

## Source schemas and local queries

Keep native ETW envelope/payload fields distinct from decoded, correlated
and enriched fields; retain provenance, source/schema versions and
explicit unresolved context. DEC-0014/0015 govern Windows collection and
derived process identity. Auditd assembly and native record grouping
must preserve constituent evidence and extraction lineage; verify
current parser/profile behavior before claiming support.

The local Rx.Kql profile and workbench engine is not the Platform detection
language contract. Qualify the pinned package, required current dependency adapters,
resource binding and actual profile execution separately from Platform
Kusto.Language binding. Local table aliases and schema navigation do not
establish Gold tables or multi-stream execution. Preserve the historical
resource catalogue, CLI discovery, daemon/workbench parity and schema
fixtures as C12/C13 candidates pending source verification.

## Production profile semantics and evidence (owner-approved 3 December 2026)

The governing refinements are recorded in DEC-0003 (receiving-schema compatibility), DEC-0005 (original evidence and derived information), DEC-0008 (qualified production scope), DEC-0016 (provenance), DEC-0032 (RxKql maintenance), DEC-0037 (identity) and DEC-0038 (schema and exact naming). These are accepted target requirements, not runtime conformance.

Native contracts and parser rules declare applicable field types; Kql owns their representation. Compatible incoming typed values and provenance are validated and preserved, including previous failures and narrowing. With no receiving declaration, retain the incoming value and provenance. Reject static profile conflicts before activation; diagnose runtime conflicts, retain original evidence, and do not execute against a false schema. Invalid wire records remain rejected. Verify native carriers against the automatically supplied WindowsEventLog.Native, WindowsEtw.Native, LinuxSyslog.Native and LinuxAuditd.AssembledEvent schemas. The conflict retention/accounting route is an open implementation obligation.

For transmitted events retain the original acquisition representation independently of normalized fields or projection. Successful extraction and scalar conversion failure both retain original evidence; structural extraction failure uses raw-only fallback. Record unavailable original representations accurately. Do not substitute fallback for corrupt persistence. Preserve native facts, authoritative extraction and acquisition identity; direct selection and aliases are query representations, and newly derived values must be distinguishable and non-destructive. Preserve exact authoritative field names. Neither aliases nor derived values establish canonical mapping or new acquisitions. No redundant full-record duplication, mandatory prefix or new wire envelope is implied.

Production profiles execute only explicitly qualified row-local filtering, scalar expressions, selection, aliases and non-destructive derived fields. Exclude aggregates, joins, windows and multi-row ordering; production detection is Platform-owned. Diagnose unsupported operations and unavailable lineage before activation where possible. Qualify actual row association and source provenance through chains of expressions and Forward round trips. Interactive workbench support is separately qualified under C13. Stateful acquisition enrichment remains unconditional before transmission filtering.

Keep known Forward provenance across boundaries, including tier, matrix version, timestamp origin, parser identity/version/hash/location, origin Agent, hop count, conversion losses and collection-absence reasons. Qualify hop semantics and preserve unreported, empty and populated maps; do not fabricate unknowns. Incomplete provenance does not alone prevent retention. Derived fields do not inherit unrelated source reasons. Account explicitly for conflicts, conversion failures, extraction failures, operational failures and declared filter drops.

RxKql modernisation is closed; demonstrated semantic fixes belong at their origin, with failing and passing regressions and current-consumer qualification. Null, missing and empty-string semantics must respect declared scalar types. UTC storage remains required; physical datetime precision and dynamic representation decisions remain unresolved. No release, new operator, new engine or attestation mechanism is approved here.

## Temporal authority and operational observations (9 December 2026)

DEC-0029 governs source event time and the separation of temporal domains.
Native decoding and source extraction preserve original timestamp evidence
and establish the interpreted UTC source instant when supported by the source
contract. Platform performs canonical observed-time mapping, not routine
re-extraction. Never substitute acquisition or ingest time for unavailable,
ambiguous or invalid observed source time. Preserve timestamp origin and
applicable null/loss reasons under DEC-0016.

Production profile schema and timestamp derivation are KQL-only
(DEC-0038/0032/0008). Remove the separate author-supplied YAML schema
declaration and do not introduce a YAML timestamp selector or format DSL.
Native and parser-rule declarations remain authoritative input contracts.
The existing query configuration must establish exact nullable
`EventTime:datetime` before any row-eliminating stage. Bind and lint with
Kusto.Language before activation/reload; qualify supported runtime
expressions separately. Capture the value and provenance before filtering
and event-time accounting, even for excluded rows. Preserve it independently
of query projection; no redundant payload alias for an already established
EventTime. The logical effective timestamp is coalesce(EventTime, original
Agent acquisition time), with untrustworthy source time treated as null.
Fallback origin and reason remain explicit. Preserve original acquisition
time across durable replay and relays; do not substitute a later receipt
or delivery creation clock. Effective-time reporting is not observed-time
detection or watermark progress. Reuse the current engine and contracts;
exact syntax, execution mechanism, physical carriers and reason mappings
require qualification before production adoption.

Batched collection, buffering and replay preserve event time. Source-event
analytics and event-based log utilisation use that clock; operational
acquisition and output accounting may use explicitly scoped pipeline clocks.
A delayed outcome retains its originating attempt scope. Cumulative health
measurements are not event-time distributions. The processing-time interval
candidate remains inactive for production reporting until the observation
and consumer contracts are qualified; no detection-window policy is
authorised at the endpoint.

## Coverage and management

Agent emits bounded source health, collection, filter and delivery facts;
Platform owns coverage evaluation, rule applicability and analyst verdicts.
Do not collapse parser no-match, declared filtering, operational failure,
unavailable source and unknown coverage into one discard counter.
A local counter is not ground truth; external canaries and explicit
unmeasurable sources remain governed by DEC-0023. Delivery success must
follow the qualified C05 durable acceptance boundary. Collection tier,
field provenance and closed null reasons remain required under DEC-0016.

Agent does not own detection rules, suppression, severity, tenant-wide
lookup or analyst alert identity. Management-plane security and CLI
qualification remain C17/C13. No new product scope or wire change is
authorized by this specification.
