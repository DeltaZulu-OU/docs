# Separate conversion-loss provenance — 1 December 2026

## Owner decision and implementation

The owner approved separation of collection absence from scalar conversion loss (Q16 refinement). [DEC-0003](../decisions/DEC-0003-tagged-encoding-normalise-or-reject.md), [DEC-0039](../decisions/DEC-0039-pre-release-compatibility-policy.md) and [CON-0015](../constraints/CON-0015-kqlnullreason-is-closed-and-specified.md) record the decision. No conversion loss is mapped to a collection code.

Candidate Forward branch `feat/separate-conversion-loss-provenance`, pinned qualification commit [22eda6f4](https://github.com/DeltaZulu-OU/DeltaZulu.Forward/commit/22eda6f4a984da59b335ef481706b9b23ed0a41a), adds the sparse `ForwardLogRecord.ConversionLosses` map alongside the unchanged `NullReasons`. Each entry carries the canonical Kql reason name and declared scalar type. This is a wire projection, not a third reason enum; no dependency on Kql or Kusto.Language is added to Forward. Producers must supply the declared type and actual semantic conversion result. Forward does not infer either.

Both record and batch encode/decode paths validate the map. Absence and an empty map remain distinct. None is omitted, unknown reason names and unknown types are rejected, and a loss must identify an exact existing field. Failed conversions have explicit null field values. Narrowed retains the corresponding real or decimal wire carrier, matching the current Kql narrowing paths. Ordinary nulls and collection absence are not labelled as conversion failures. No nested dynamic conversion policy is established.

## Qualification evidence

Compared the validator's reason identifiers and scalar type names to the actual enum and CLR carrier catalogue at Kql [63b2de76](https://github.com/DeltaZulu-OU/DeltaZulu.Kql/commit/63b2de7622a31e18118b1135a558dca524ee9070): all four non-None names and all ten scalar names match exactly. Source inspection established that current Kql narrowing occurs in real and decimal conversions. This is source parity, not a packed-consumer execution test.

[Forward qualification run 46691588553](https://github.com/DeltaZulu-OU/DeltaZulu.Forward/actions/runs/46691588553) tests both codecs, collection/semantic independence, typed nulls, narrowed retained values, map absence/emptiness, exact field identity and invalid diagnostics. Linux and Windows jobs passed; macOS was queued at the evidence snapshot. Do not integrate the candidate without the complete matrix. The earlier run was cancelled after the retained-carrier validation refinement.

[Central governance run 46691427129](https://github.com/DeltaZulu-OU/docs/actions/runs/46691427129) passed following the decision update.

## Related cleanup

Platform SQLite migration removal candidate passed all three hosts ([46687873049](https://github.com/DeltaZulu-OU/DeltaZulu.Platform/actions/runs/46687873049)). Integrated unchanged source at [4a54fdf7](https://github.com/DeltaZulu-OU/DeltaZulu.Platform/commit/4a54fdf77490ac2dd6c4f1c6329f2563d07577b7), excluding the temporary CI trigger. [Permanent unit tests 46691311900](https://github.com/DeltaZulu-OU/DeltaZulu.Platform/actions/runs/46691311900) passed all three hosts.

## Remaining acceptance

C03 remains open: integrate and qualify the Forward candidate, qualify current packages, implement schema-aware Kql normalization and explicit producer mapping in Agent, adopt the Agent-owned V0 persistence envelope, verify actual consumer propagation and current recovery/acknowledgement behavior, and implement the separately approved raw-only structural fallback. The existing Agent source has no common schema-aware normalization at the Forward record mapper; no declarations were invented from CLR values or source names. A passing codec test does not establish that the producer or lake emits/stores the provenance.

No package was published and no persisted data was modified. No issues or PRs were created. The two deferred datetime-precision and dynamic-representation decisions remain deferred.
