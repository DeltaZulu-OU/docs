# Current Forward adoption and Agent V0 persistence — 1 December 2026

## Branch cleanup verification and historical disposition

The owner ran the SHA-pinned deletion script. Live GitHub reference inspection verified all 105 planned refs absent, all ten default refs and all six retained refs unchanged, no unexpected or missing retained refs, and zero open PRs across ten repositories. Twelve obsolete bot refs had already been removed following closure of their PRs. Historical manifest and its evidence remain unchanged.

The old LocalStream branch `claude/extract-kql-relational-ast-nsi1g4` (0f1c9ba773ba6d10b3eb03effe6206360528521b) has been reviewed against current main 65456b2be3e6ef42b828fc4c80a74c5e81443e45. Useful checkpoint validation, file-data flushes, consumer interface documentation and exact atomic cap admission are already integrated. Old ADR links are superseded by correct master links. The residual implementation is not suitable for integration:

- Best-effort native directory fsync swallows open/fsync errors, has no Windows implementation and does not establish ancestor-directory persistence. It must not be interpreted as a durable acceptance guarantee.
- The old minimum-cap check (partition count times MaxSegmentBytes) is neither sufficient nor necessary for retention progress. Segment size is a rotation threshold, not a maximum frame size; admission can reject the next record before rotation and retention cannot remove the newest segment. Source inspection establishes the limitation; no new power-loss or retention-liveness runtime qualification was performed.
- The estimated-byte admission and separate cache lock are superseded by the exact frame admission and serialized topic gate. Do not merge the older estimator or restore its configuration constraint.

Disposition: the historical ref is a deletion candidate at the pinned SHA, with useful work preserved in integrated commits and remaining durability/retention-liveness obligations recorded under C05. No automatic retention change or unsupported filesystem durability claim is authorized.

## Integrated Platform NRT branch

- Candidate 16d0ee9eb38ea853a6ebefd5b8452cc0b26db6a7 passed all three hosts after macOS rerun ([46717279633](https://github.com/DeltaZulu-OU/DeltaZulu.Platform/actions/runs/46717279633)).
- Integrated [a92dc986](https://github.com/DeltaZulu-OU/DeltaZulu.Platform/commit/a92dc9868aaa5ce1e97c8870412b20e67092016a), source tree identical except removal of temporary CI trigger. Permanent [46739566719](https://github.com/DeltaZulu-OU/DeltaZulu.Platform/actions/runs/46739566719) passed all three hosts.
- `feat/localstream-nrt-plan` (9923f4ebce65235ae79920c5fb1e6489055f29c7) and `feat/reconcile-localstream-nrt-plan` (16d0ee9eb38ea853a6ebefd5b8452cc0b26db6a7) are deletion candidates. The original evaluator is blob-identical to integrated source; the compiler and tests have been extended, and historical temporary validation workflow is superseded.
- This is stateless adapter qualification only, not production query binding, stateful execution, result persistence or Proton removal.

## Forward release preparation

Current integrated Forward retry and codec source 10af3b528105eeb2300267913469b5fc24979219 was qualified against actual packed Agent consumers on all three hosts ([46718442414](https://github.com/DeltaZulu-OU/DeltaZulu.Agent/actions/runs/46718442414), exact candidate 6458be5f3feb6129a739dda77617b47c0e5f0d5c). The second cancelled macOS job passed on rerun.

Proposed package identity 0.3.2 was qualified against actual feed and tags using the already-qualified Kql version-check implementation, with source-specific feed identity. [Read-only package qualification 46739910651](https://github.com/DeltaZulu-OU/DeltaZulu.Forward/actions/runs/46739910651) passed, including guard tests, package creation and inspection. [Three-host unit qualification 46739910407](https://github.com/DeltaZulu-OU/DeltaZulu.Forward/actions/runs/46739910407) passed. Integrated [5191251d](https://github.com/DeltaZulu-OU/DeltaZulu.Forward/commit/5191251d572537c8325d5c65227d64f241db278d) on master after comparing exact tree blobs; only temporary qualification workflows were excluded. Publication workflow refuses reuse and older identities, serializes publication across refs, excludes only its matching triggering tag from tag precedence for tag-triggered publication, and no longer silently skips duplicate pushes. Actual feed verification occurs at publication. Permanent [CodeQL run 46740215722](https://github.com/DeltaZulu-OU/DeltaZulu.Forward/actions/runs/46740215722) passed. A separate default-branch unit-test run for this exact revision has not yet been observed; the three-host candidate qualification is complete.

No package was published. The connected interface does not expose workflow dispatch or release-tag creation; actual package publication must use the existing authorized workflow and then verify the installed archive bytes and committed current consumer lock graph. Do not replace 0.3.1 or claim that a candidate archive is the published 0.3.2 package. Current Agent remains pinned to the published package until adoption.

## Agent V0 candidate

[Candidate dfd26339](https://github.com/DeltaZulu-OU/DeltaZulu.Agent/commit/dfd26339eea3d2ca1a0583fa70c93aca1a9a26cf), branch `feat/tagged-v0-agent-persistence`, extends the current-consumer qualification branch. The Agent-owned persisted-record envelope is four ASCII magic bytes DZFR, one version byte 0, and exactly one ForwardLogRecordCodec payload. DurableBuffer framing stays unchanged. Legacy JSON persisted-record serializer/options and reader removed; unsupported format/version rejected explicitly, existing chunk decode failure path dead-letters the chunk without sending it. No reader/writer transition, migration, automatic deletion or historical support. Do not interpret existing development-only data as V0; operational disposal or relocation requires explicit approval.

Existing untyped source JSON value materialization precedes persistence; retain literal strings, use ordinal dictionaries and reject exact duplicate JSON property names. Exact event/enrichment name overrides retain the preexisting tested behavior; case-distinct names no longer collapse at this forwarding boundary. This does not resolve upstream field-map construction or establish schema-aware normalization.

Tests cover exact UTC ticks, timestamp-shaped strings, int/long distinction, signed duration ticks, decimal and distinct provenance maps through real DurableBuffer chunk decoding and worker send; unsupported persisted formats are not acknowledged or sent. [Packed qualification 46739485178](https://github.com/DeltaZulu-OU/DeltaZulu.Agent/actions/runs/46739485178) pack/Linux/Windows passed, macOS queued at recording. No integration into Agent master before final qualification, published-package adoption, reproducible lockfiles and actual-feed verification.

## Remaining work

- Complete Forward permanent CI and publish the qualified new package using the normal release workflow; actual-feed Agent adoption and lockfiles, including current V0 candidate final qualification.
- C03/C05: schema-aware Kql normalization and explicit conversion-loss producer mapping, raw-only structural rejection fallback, complete evidence provenance, actual typed durable ACK/receipt path and crash/replay qualification. Existing JSON source materialization is not schema-aware conversion; codec fidelity is not proof of durable commitment.
- C05: directory/ancestor metadata durability and retention progress under cap pressure. Do not import best-effort or estimated-cap fixes from the superseded historical branch.
- C06/C07: qualify Platform production query binding, result identity, event-time windows and durable result persistence. Existing Proton path remains explicitly unresolved.
- No new dynamic representation, precision policy, production deployment, package publication, data deletion, issue or PR was initiated.

## Owner-approved qualification exception — 1 December 2026

The owner explicitly accepts the risk of outstanding macOS test failure for Forward 0.3.2 publication and Agent V0 integration. Linux and Windows qualification remain mandatory, including actual published-package adoption in Agent. The outstanding macOS jobs remain active and are not classified as passed; any later failure requires investigation. This is a bounded release-gate exception, not removal of permanent three-platform CI. It supersedes the requirement above to await all three hosts before publication or integration. Actual-feed identity, reproducible lockfiles and consumer qualification remain mandatory. At approval, Forward permanent unit run 46740217225 and Agent packed-consumer run 46739485178 had passed Linux and Windows, with macOS queued. Publication still requires dispatch of the existing workflow by an authenticated operator.

## Publication and integration outcome

Forward 0.3.2 publication run 46741766920 succeeded at 5191251d; permanent unit run 46740217225 passed all three hosts. Agent candidate run 46739485178 passed all three hosts. Actual-feed run 46742333118 failed archive equality on Linux and Windows; corrected redirect handling and diagnostics at 240303b1. Run 46743154734 passed Linux and Windows: archive 80,804 bytes, SHA-256 b178dbfdfea99f04f315e64e8ca19f0ed44ad29f540426db254a47b52a2886d6, 14 Forward lock entries on each host, 699 tests passed, one skipped, no failures or reported vulnerabilities. Owner reconfirmed macOS is non-blocking. Linux and Windows lock diffs agree; all eleven regenerated lockfiles reconstructed against CI diff blob identifiers. Agent master fast-forwarded from 5bab0e89813a6dfa45cc2faa7d36c8ef94f36743 to ada40e7f22adaecd949bda82e5b2a95a6f8a1039 after verifying no net workflow changes. Exact Forward version committed, direct MessagePack dependency retained, temporary qualification workflow removed. Permanent Agent CI remains to be verified; no claim of completion for schema-aware normalization, conversion-loss producers, raw-only fallback or durable acknowledgements.
