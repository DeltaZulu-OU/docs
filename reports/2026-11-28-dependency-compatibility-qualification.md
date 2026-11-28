# Dependency compatibility qualification

## MessagePack

The reviewed advisory [GHSA-qhrr-8q5h-9q3h](https://github.com/advisories/GHSA-qhrr-8q5h-9q3h), CVE-2026-92707, CVSS 5.3, covers MessagePack 3.0.0 through versions below 3.1.9. At the historical baseline Forward declared 3.1.8; prior Agent restore logs showed NU1902. Version exposure is confirmed, reachable PrimitiveObjectFormatter use is not. Review resolver fallbacks and object members; select a compatible patched version (at least 3.1.9, subject to current advisory review), test typed wire fixtures, malformed input and bounded allocation, pack under a fresh release identifier and verify downstream resolution. No new wire format is authorized.

## Kusto.Language

The [August preflight](2026-08-15-kusto-language-preflight.md) compiled separate probes against 9.2.0 and 12.4.1. Four inspected API shapes and widening relations matched. The single alias and All membership differed; the older version lacks ScalarTypes.Null. These were source compilation probes, not binary compatibility tests. Build Kql once against its declared minimum, pack once, restore that same package into two isolated consumer projects with exact Kusto version pins. Verify actual assembly resolution, supported ten types, aliases, typed null behavior, coercion and diagnostics. Include Agent Rx.Kql and Platform integration separately. Any unsupported runtime combination requires explicit CON-0021 reconciliation rather than silent fallback.

## Native publication

The [November lineage report](2026-11-25-package-lineage.md) records NU1004 on RID-specific locked publish for portable LogCluster and Suggester references. Host-native publish without another restore progressed to ILLink task-host MSB4216 in the restricted executor. Neither result establishes native publication success. Inspect project-specific effective restore properties, preserve portable lock coverage, qualify RID-specific restore and publish on authorized runners, execute native CLI smoke tests, and compare output with managed CLI fixtures. Do not disable locked restore merely to obtain a passing publish.

## Integration gates

Reconcile existing restore branches against current defaults without changing dependency versions during lock capture. Verify clean restores, unchanged tracked locks and exact SDK selection; test on Linux, Windows and macOS where supported. Verify publication metadata and package content hashes independently; retain LocalStream 1.1.0 archive digest as archive evidence only. Refresh other release lineage when authenticated artifact access is available. No new build, restore, package download or branch CI was executed in this pass. The previous report documents limitations of the available runner and package feed. Historical Rx.Kql transitive vulnerability findings require fresh resolved-graph audit, not an assertion of present exploitability.

## Forward integration evidence — 28 November 2026

Forward upgraded MessagePack to 3.1.12, pinned the SDK and committed lockfiles. Candidate qualification covered locked restore, vulnerability audit and three-platform regression. The Windows Agent candidate consumer qualification passed ([run 46082563468](https://github.com/DeltaZulu-OU/DeltaZulu.Forward/actions/runs/46082563468)). Temporary qualification infrastructure was removed and the candidate integrated at [4f1f25b8](https://github.com/DeltaZulu-OU/DeltaZulu.Forward/commit/4f1f25b8d12e1f23ada70f8d96eae9b99db0eeb2). Permanent [Unit Tests](https://github.com/DeltaZulu-OU/DeltaZulu.Forward/actions/runs/46082936530) and [Push](https://github.com/DeltaZulu-OU/DeltaZulu.Forward/actions/runs/46082936564) workflows passed. No production package was published; downstream production package resolution remains a separate release gate.

## Kql integration evidence — 28 November 2026

Candidate [956006f](https://github.com/DeltaZulu-OU/DeltaZulu.Kql/commit/956006f425d1b55d41a13861c64f991be9dfc7cd), [qualification run 46193257491](https://github.com/DeltaZulu-OU/DeltaZulu.Kql/actions/runs/46193257491): SDK 10.0.404, locked restore and unchanged lockfiles, no vulnerable packages reported for the three projects on all three hosts, release build and pack, 64 tests per version per host (384 executions, zero failures/skips). Package version 1.1.0 (SemVer); minimum Kusto.Language 9.2.0 retained. Two isolated consumers loaded the identical Ubuntu-built package (SHA-256 `7e53f177cebd547eb2e38b04b9644012b61fd3cd792e79bdd494a6fc0ade9f32`) with actual Kusto assemblies 9.2.0.0 and 12.4.1.0. The ten-type surface, CLR carriers, symbol identity, typed nulls, unsupported names, representative widening and full widening lattice passed. CON-0021's five documented enum differences reproduced by reflection; the packed scalar assembly has no Kusto.Language.Syntax type references. This is scoped scalar-library evidence, not downstream query compiler or consumer integration qualification.

The candidate's recursive JSON dynamic-to-string policy was removed to preserve the current baseline pending the separately deferred semantic decision. The inherited invariant-culture formatter may invoke arbitrary CLR formatting and throw, contrary to DEC-0003's non-throwing contract; this residual C03 obligation remains open. No new dynamic serialization or provider workaround was authorized. The earlier 396-execution candidate is superseded.

Temporary workflow removed in [08df152](https://github.com/DeltaZulu-OU/DeltaZulu.Kql/commit/08df1527d79af68fe774e4bec81971b33d0859a1); verified cleanup-only delta and fast-forward ancestry (17 ahead, zero behind), integrated into main without force. Permanent [Unit Tests](https://github.com/DeltaZulu-OU/DeltaZulu.Kql/actions/runs/46193399273) and [Push](https://github.com/DeltaZulu-OU/DeltaZulu.Kql/actions/runs/46193399897) pending final verification. No package publication; production consumer resolution, published version collision check and Agent/Platform integration remain open.

C14 remains open. This is a corrective test specification, not approval to modify product code or publish packages.
