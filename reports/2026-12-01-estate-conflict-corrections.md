# Estate conflict corrections — 1 December 2026

## Scope

Read-only review identified CR01–CR19 and documented implementation gaps IG01–IG12. These identifiers are temporary review labels, not additional roadmap items. The corrective pass keeps existing C-series ownership. No live data was deleted, no package was published and no issue or PR was created.

## Integrated documentation

Current exact Kusto.Language 12.4.1 instructions, DEC-0039 and the separate collection/conversion provenance contract replace the obsolete version-span instructions in central docs and seven component repositories. Forward's instruction correction is on its active candidate.

| Repository | Revision |
|---|---|
| docs | [80adc507](https://github.com/DeltaZulu-OU/docs/commit/80adc507143f1c4927f1a176d882722986ba8ee1) |
| Kql | [a1ed5f6b](https://github.com/DeltaZulu-OU/DeltaZulu.Kql/commit/a1ed5f6b88b6c9a39c4a130a7ceac41200286256) |
| Parse | [d43e6206](https://github.com/DeltaZulu-OU/DeltaZulu.Parse/commit/d43e620670240a7de114e8a0b473efb5a86e699c) |
| DurableBuffer | [c926fe57](https://github.com/DeltaZulu-OU/DeltaZulu.DurableBuffer/commit/c926fe57be5a6c8dd94fe18a98cadce0f7f5ed9f) |
| LocalStream | [0678a53c](https://github.com/DeltaZulu-OU/DeltaZulu.LocalStream/commit/0678a53c908f7631a01408df117117e8d7116f58) |
| LogCluster | [ec92df81](https://github.com/DeltaZulu-OU/DeltaZulu.LogCluster/commit/ec92df81b633359e2791f6be67d3481fc7003e9d) |
| Agent | [1ab16bbb](https://github.com/DeltaZulu-OU/DeltaZulu.Agent/commit/1ab16bbbba95ea331faf6c6eba2ce80cf3cc9aea) |
| Platform | [72a926f0](https://github.com/DeltaZulu-OU/DeltaZulu.Platform/commit/72a926f029fb9867b2a932a4ea7e11b713fab3a1) |

Central governance [46695716548](https://github.com/DeltaZulu-OU/docs/actions/runs/46695716548) passed. This follow-up clarifies constraint mutability (immutable factual evidence versus editable applicability notes), adds the existing ForwardLogRecordCodec to DEC-0003 governing metadata, and states the candidate Int32 encoding and per-field producer/codec rejection boundaries. Add new conversion-loss governed symbols only after their source is integrated; the existence check must not point at candidate-only paths. LogCluster now points to the active consolidated plan, with asynchronous Platform-side analysis as target, not a deployed capability.

## Source candidates and status at recording

| Finding | Candidate / qualification | Disposition |
|---|---|---|
| CR04, CR06, CR11, CR13, CR14, CR15 | Forward [d73d5457](https://github.com/DeltaZulu-OU/DeltaZulu.Forward/commit/d73d54579ec5e22487edf2f0e46f78da38659213), [46696137887](https://github.com/DeltaZulu-OU/DeltaZulu.Forward/actions/runs/46696137887) | Preserve canonical Int32 with tag 10, shared required-field checks, reject trailing batch bytes and duplicate nested-map keys, collision-resistant dictionary handling. Linux and Windows passed; macOS pending. |
| CR01, partial CR03, CR16 | Agent [eb2012fe](https://github.com/DeltaZulu-OU/DeltaZulu.Agent/commit/eb2012fe8ef450f924390abdd30bc57175325e38), [46696592077](https://github.com/DeltaZulu-OU/DeltaZulu.Agent/actions/runs/46696592077) | Reject unsupported raw envelopes instead of acknowledging them; no unverified RawPreserved=true claim; correct obsolete datetime specification and describe candidate Int32 encoding. Linux passed; full matrix pending. Typed ACK still unsafe. |
| CR08 | Platform [5858b6f0](https://github.com/DeltaZulu-OU/DeltaZulu.Platform/commit/5858b6f01591ff4364d51719e1266b7352c654d5) | Stop trimming RawLog and RawText; verify original text through LocalStream replay and Bronze persistence. Initial test build failed CS0411 (mixed generic assertion types); corrected with explicit string assertion; final qualification pending. |

These code changes remain isolated on their qualification branches until full regression and clean integration are verified. No claim is made that the new Forward package has been adopted by Agent or that the new raw representation provides original-byte equality across all sources.

## Open corrective work

- C03/C14: permanent packed-consumer conformance of reason/type projection (CR12); complete candidate qualification, governance metadata and coordinated package adoption; ordinary typed nulls, producer schema-aware normalization and exact field identity (CR05); Agent V0 persistence and complete provenance.
- C05/C12: CR02 requires a true durable receipt rather than Rx observer return, with buffer rejection propagated. CR03 requires complete acquisition identity, time, parser and loss lineage. CR07 requires stable caller-assigned transport batch identity and safe in-flight versus committed deduplication; changing only the UUID can expose the existing shared-window admission race. Neither a false success nor silent rejection should be described as durable delivery.
- C08/C05: CR09/10 are known active Proton registrations and missing separate collector implementation; remove only with current composition and replacement verification.
- C10: CR08 candidate does not settle byte-level evidence representation, typed source evidence lineage or remaining Bronze/Silver mapping requirements.
- C08: finish current Forward governance declarations after integration and remaining active-document navigation audit (CR17/19). Do not alter historical imports.
- C15: Platform asynchronous LogCluster execution remains unimplemented; DEC-0035 remains Proposed.
- No new dynamic representation, DuckDB precision policy, source identity semantics or unsupported external dependency contract has been decided.

## Subsequent evidence — same corrective pass

Forward candidate [46696137887](https://github.com/DeltaZulu-OU/DeltaZulu.Forward/actions/runs/46696137887) passed Linux, Windows and macOS. Integrated source at [c6eb7eb9](https://github.com/DeltaZulu-OU/DeltaZulu.Forward/commit/c6eb7eb973e4eb47e4b8b1d7c2b54d63b26c5f65) with the temporary workflow trigger removed; the tree was compared blob-for-blob against the qualified candidate. Permanent default-branch CI and current-package adoption are distinct gates. The current Forward codec and conversion-loss validator are now listed in DEC-0003 governance. A permanent source-shape parity guard in central governance checks the current Kql loss enum and carrier catalogue against Forward's explicit reason/type projection; executable packed-consumer conformance remains open.
