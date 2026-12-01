# Estate branch reconciliation — 1 December 2026

## Scope and disposition

Owner approved the eight-phase branch cleanup and integration. Initial inventory: 114 non-default refs across ten repositories; 68 exact ancestry merges, nine tree-equivalent/qualification branches, six superseded branches, 16 obsolete Dependabot branches, 15 retained for review. Review classified exact ancestry separately from tree equivalence and semantic supersession. No issue or PR was created. Sixteen existing obsolete Dependabot PRs were closed, and GitHub/Dependabot removed twelve refs automatically. The connector does not expose a branch deletion endpoint; remaining deletions are not claimed. Current source and qualification branches were kept separate, and experimental work was preserved under exact archive refs.

## Integrated changes

| Repository | Integrated source | Qualification |
|---|---|---|
| Agent | [34055c2b](https://github.com/DeltaZulu-OU/DeltaZulu.Agent/commit/34055c2b174bc95e5f616ed2b641629fec4092f5) | [46696592077](https://github.com/DeltaZulu-OU/DeltaZulu.Agent/actions/runs/46696592077), three hosts after rerun: reject unsupported raw envelope, no false RawPreserved claim. Typed durable receipt remains open. |
| Platform | [c8e6e7ca](https://github.com/DeltaZulu-OU/DeltaZulu.Platform/commit/c8e6e7ca2b9c21bc5964296d14fbf7f71b593801) | [46697711901](https://github.com/DeltaZulu-OU/DeltaZulu.Platform/actions/runs/46697711901), three hosts after rerun: preserve raw text without trimming. |
| Agent | [5bab0e89](https://github.com/DeltaZulu-OU/DeltaZulu.Agent/commit/5bab0e89813a6dfa45cc2faa7d36c8ef94f36743) | [46715800586](https://github.com/DeltaZulu-OU/DeltaZulu.Agent/actions/runs/46715800586), all hosts passed: old retry identity/source-shaped acquisition tests reapplied on current master. |
| Forward | [10af3b52](https://github.com/DeltaZulu-OU/DeltaZulu.Forward/commit/10af3b528105eeb2300267913469b5fc24979219) | [46698496939](https://github.com/DeltaZulu-OU/DeltaZulu.Forward/actions/runs/46698496939) and [actual packed Agent graph 46715992255](https://github.com/DeltaZulu-OU/DeltaZulu.Agent/actions/runs/46715992255) passed three hosts. Caller-assigned stable outer ID; separate pending/committed admissions. Integrated tree matches candidate except temporary CI trigger. Agent current package adoption remains open. |
| LocalStream | [db835eea](https://github.com/DeltaZulu-OU/DeltaZulu.LocalStream/commit/db835eea5da21856805bdfca8791fc0cbdfbd638) | [46716591156](https://github.com/DeltaZulu-OU/DeltaZulu.LocalStream/actions/runs/46716591156), all hosts passed: file-data flushes, reject malformed/incomplete checkpoint documents, diagnostic and repair tests. This is not power-loss proof of directory/ancestor metadata durability. |
| LogCluster | [13147d07](https://github.com/DeltaZulu-OU/DeltaZulu.LogCluster/commit/13147d070aefed7c4ddb2813fb701ea8f5849193) | [46716896278](https://github.com/DeltaZulu-OU/DeltaZulu.LogCluster/actions/runs/46716896278) and [46718249526](https://github.com/DeltaZulu-OU/DeltaZulu.LogCluster/actions/runs/46718249526) passed all hosts. Cumulative stale merge groups, target reuse, growing append-only prefix and sequence-independent support reconciled. Preserve current RID lock graph and remove obsolete ignore rule. No new default heuristic under Proposed DEC-0035. |
| Kql | [d819b2b0](https://github.com/DeltaZulu-OU/DeltaZulu.Kql/commit/d819b2b01c4992c158c49c3d3256ea54c59b4453) | [46717460322](https://github.com/DeltaZulu-OU/DeltaZulu.Kql/actions/runs/46717460322), [46717738764](https://github.com/DeltaZulu-OU/DeltaZulu.Kql/actions/runs/46717738764) and [46717738523](https://github.com/DeltaZulu-OU/DeltaZulu.Kql/actions/runs/46717738523) passed. Fail-closed actual-feed/tag identity guard; no package published. |

Source trees were compared against qualified candidates with only branch-specific workflow changes excluded. Some permanent default-branch macOS runs were still queued at recording. Original qualification refs are eligible for removal only after retaining this evidence; no unintegrated source is discarded.

## Pending branch work and limitations

- LocalStream `fix/atomic-topic-capacity` at [b4ad60fc](https://github.com/DeltaZulu-OU/DeltaZulu.LocalStream/commit/b4ad60fc248f0fe3044993c0e1da54cb8a5da834), [46718086952](https://github.com/DeltaZulu-OU/DeltaZulu.LocalStream/actions/runs/46718086952): exact framed-byte admission serialized with writes and retention; capped write faults fail closed until recovery; rejected records do not consume offsets. Tests inspect actual segment-file lengths including escaped metadata and concurrent writes. Linux/Windows passed, macOS queued. Capped batches use per-record flush; uncapped batches retain grouped partition writes. Do not equate exact segment cap with total filesystem capacity or guarantee retention progress for every configuration. The old estimated-size and best-effort native directory fsync implementation is not integrated; directory/ancestor power-loss qualification and retention liveness remain C05. Retain the old branch until final disposition.
- Platform `feat/reconcile-localstream-nrt-plan` at [16d0ee9e](https://github.com/DeltaZulu-OU/DeltaZulu.Platform/commit/16d0ee9eb38ea853a6ebefd5b8452cc0b26db6a7), [46717279633](https://github.com/DeltaZulu-OU/DeltaZulu.Platform/actions/runs/46717279633): old stateless compiler/evaluator reapplied with additional filter/projection and rejection tests; Linux/Windows passed, macOS queued. No deployment wiring, stateful operator binding or removal of Proton claimed. Retain original branch until final qualification/integration.
- Agent `test/forward-current-consumer` at [6458be5f](https://github.com/DeltaZulu-OU/DeltaZulu.Agent/commit/6458be5f3feb6129a739dda77617b47c0e5f0d5c), [46718442414](https://github.com/DeltaZulu-OU/DeltaZulu.Agent/actions/runs/46718442414): rebased transport onto current Agent master and pinned the integrated Forward source for isolated package qualification. Pack/Linux passed, Windows running, macOS queued. Existing Agent package 0.3.1 remains pinned; actual new package publication and adoption require separate release work. No package published, version reuse, or incompatible Agent master change.
- Archive exact original experiments: Kql `archive/relational-kql-experiment` at `d4af0c0b9543ecdaece98cbcff1024cf01c35cf2`; Agent `archive/doom-display-poc` at `a7a73345f1525fc3dd871fec4838bd1f9fe2a482`. No relational compiler moved into Kql (DEC-0032); no DOOM POC in Agent production source.

## Branch cleanup manifest

At this updated snapshot 105 remaining non-default refs are deletion candidates, 6 retained (including two archive refs); 12 obsolete bot refs already absent. Treat the manifest as a pinned review snapshot, not an instruction to delete changed or newly created refs. Before deletion verify the default branch contains the reviewed head, the target branch still points to the exact recorded SHA, no open PR uses it, and any archive reference retains its exact commit. Use force-with-lease for deletion, never force-delete a changed ref. Do not delete the default branch or archives. Original reports and CI links preserve historical qualification evidence.

| Repository | Delete candidates | Retain |
|---|---:|---:|
| DeltaZulu-OU/docs | 25 | 0 |
| DeltaZulu-OU/DeltaZulu.Kql | 10 | 1 |
| DeltaZulu-OU/DeltaZulu.Forward | 7 | 0 |
| DeltaZulu-OU/DeltaZulu.Parse | 4 | 0 |
| DeltaZulu-OU/DeltaZulu.DurableBuffer | 6 | 0 |
| DeltaZulu-OU/DeltaZulu.LocalStream | 12 | 1 |
| DeltaZulu-OU/DeltaZulu.LogCluster | 10 | 0 |
| DeltaZulu-OU/DeltaZulu.Agent | 14 | 2 |
| DeltaZulu-OU/DeltaZulu.Platform | 15 | 2 |
| DeltaZulu-OU/RxKql | 2 | 0 |
| Total | 105 | 6 |

The structured manifest below records reviewed branch identities for an external authenticated Git client. No live branch deletion is performed by this document.

```json
{
  "review_date": "2026-12-01",
  "repositories": [
    {
      "repository": "DeltaZulu-OU/docs",
      "default_branch": "master",
      "reviewed_head": "c13923e7a4ee00a1101780cf55bf1c9e10d8672c",
      "delete": [
        {
          "branch": "docs/agent-documentation-reconciliation",
          "sha": "44c65200a2fc3d547609812a3f8a041a37009cf6"
        },
        {
          "branch": "docs/c08-authority-audit",
          "sha": "692d1b14ec8f643cb2f0d925772072bb2c9538ac"
        },
        {
          "branch": "docs/close-governance-items",
          "sha": "bb3fddb2f6545839c3e94f824ba9cc5601254702"
        },
        {
          "branch": "docs/component-documentation-reconciliation",
          "sha": "49692767de2bc91bede895d77bd8eb5c15f6ae1f"
        },
        {
          "branch": "docs/consolidated-localstream-qualification",
          "sha": "a66dc591fecc79e4e4406b15877e6c1b71fa2cbb"
        },
        {
          "branch": "docs/dependency-compatibility-qualification",
          "sha": "54b560f5396c1856716a3ee04aa2d954eefdf233"
        },
        {
          "branch": "docs/documentation-consolidation",
          "sha": "fd458b153297091cb286be36104c637818a4e2b2"
        },
        {
          "branch": "docs/documentation-first-boundary",
          "sha": "fa855d75f1673c3422328bd8ff8853f72df9abae"
        },
        {
          "branch": "docs/duckdb-conversion-findings",
          "sha": "848c56d34aaebc4cdcae3858155b335b3d8988fa"
        },
        {
          "branch": "docs/forward-utc-wire-qualification",
          "sha": "af2a23cb67f065902b6f46e5f035437d5d3c7e03"
        },
        {
          "branch": "docs/kql-semantic-contract",
          "sha": "b59a344a69b10407f4e3bdf5128307b57bc905fd"
        },
        {
          "branch": "docs/localstream-execution-contract",
          "sha": "22177ed98d259287de8685241bce3d9cc968e260"
        },
        {
          "branch": "docs/localstream-recovery-invariants",
          "sha": "efbbd03ffbf79c722dcce748c620cc3544343f86"
        },
        {
          "branch": "docs/package-lineage-verification",
          "sha": "aac3c436a4208381dc99f97476337b82e3ed3bdc"
        },
        {
          "branch": "docs/packed-consumer-qualification",
          "sha": "3b3110d5d9c5f0fa252046c67fad02f6ce4fb7a5"
        },
        {
          "branch": "docs/platform-documentation-reconciliation",
          "sha": "a5abd776f3bf5cf2dae0d5208e16c89f75e2e3a3"
        },
        {
          "branch": "docs/pre-release-compatibility-policy",
          "sha": "83a2c992d7d7caee0de38e730665795f3a3adbd2"
        },
        {
          "branch": "docs/reconcile-development-compatibility",
          "sha": "9579a3ca03bdf6cf19fe532520257926bbab5954"
        },
        {
          "branch": "docs/repository-baseline-verification",
          "sha": "843b5016bcd1d84104a08adc007bcf562fc9bb41"
        },
        {
          "branch": "docs/resource-qualification",
          "sha": "d6a5acffb04a07905d0b149e5b62e9c2c063826f"
        },
        {
          "branch": "docs/result-provenance-contract",
          "sha": "66b30dd20b4ceb4511611e29e1cf9dd7a625bb7b"
        },
        {
          "branch": "docs/rxkql-alignment-qualification",
          "sha": "8082bb94d27402661629d2d610269c48dca0012f"
        },
        {
          "branch": "docs/rxkql-release-adoption",
          "sha": "c955108e30e6dffbe56b97bfd2625dcda03df6ee"
        },
        {
          "branch": "docs/temporal-execution-contract",
          "sha": "7d8d23361ebb68327887f6ad6578e12af6d4a913"
        },
        {
          "branch": "docs/utc-and-correctness-follow-up",
          "sha": "c41f73bf0074a0e30e17f98508eb330f4d89234f"
        }
      ],
      "retain": []
    },
    {
      "repository": "DeltaZulu-OU/DeltaZulu.Kql",
      "default_branch": "main",
      "reviewed_head": "d819b2b01c4992c158c49c3d3256ea54c59b4453",
      "delete": [
        {
          "branch": "build/align-kusto-language",
          "sha": "1cc86c5e2b7ff6da9e06cf361522560e70026ed6"
        },
        {
          "branch": "build/align-sdk-setup",
          "sha": "4fc763a413363f46d0a57144536accc37d6c5f7e"
        },
        {
          "branch": "build/retire-qualified-release-workflow",
          "sha": "509fcbcf37ade36d11b91ae00526266609e839cf"
        },
        {
          "branch": "build/update-nuget-dependencies",
          "sha": "08df1527d79af68fe774e4bec81971b33d0859a1"
        },
        {
          "branch": "claude/deltazulu-corrections-waves-l7ly9k",
          "sha": "26c3a6fd2c3a83697491ea3ea37bb7e138f2f4dc"
        },
        {
          "branch": "claude/extract-kql-relational-ast-nsi1g4",
          "sha": "d4af0c0b9543ecdaece98cbcff1024cf01c35cf2",
          "archive": "archive/relational-kql-experiment"
        },
        {
          "branch": "dependabot/nuget/Microsoft.Azure.Kusto.Language-12.4.1",
          "sha": "626049b0aaef1a3c230a9320f98cbf9e4ba47aad"
        },
        {
          "branch": "dependabot/nuget/multi-bdf97341ca",
          "sha": "685b5817917ecd8e737b59ed77b07cf530eec195"
        },
        {
          "branch": "fix/authoritative-package-version-guard",
          "sha": "0fd31a64799dbfa6ac3e2570fa28e276b41ca0aa"
        },
        {
          "branch": "fix/scalar-rendering-failure",
          "sha": "f9cb347c0556cf24b8e5121c51c44b0e8168f698"
        }
      ],
      "retain": [
        {
          "branch": "archive/relational-kql-experiment",
          "sha": "d4af0c0b9543ecdaece98cbcff1024cf01c35cf2"
        }
      ]
    },
    {
      "repository": "DeltaZulu-OU/DeltaZulu.Forward",
      "default_branch": "master",
      "reviewed_head": "10af3b528105eeb2300267913469b5fc24979219",
      "delete": [
        {
          "branch": "build/update-nuget-dependencies",
          "sha": "4f1f25b8d12e1f23ada70f8d96eae9b99db0eeb2"
        },
        {
          "branch": "claude/deltazulu-corrections-waves-l7ly9k",
          "sha": "09c184fa4a5b0830e63db4b02f66525fbcab87b9"
        },
        {
          "branch": "dependabot/nuget/Microsoft.NET.Test.Sdk-18.10.0",
          "sha": "5734b58fe3e67c137f121c51e74423df559496ad"
        },
        {
          "branch": "feat/separate-conversion-loss-provenance",
          "sha": "d73d54579ec5e22487edf2f0e46f78da38659213"
        },
        {
          "branch": "feat/tagged-record-codec",
          "sha": "5135a80f8f550cecfc02ea072864cfaf76e768bb"
        },
        {
          "branch": "fix/stable-batch-identity-and-dedup",
          "sha": "da9173bfc48d4b791d8c0717b4a0070d1dabb770"
        },
        {
          "branch": "fix/utc-datetime-carrier",
          "sha": "3e252f68d8179b1edf51355ee6aca7e9f24e877b"
        }
      ],
      "retain": []
    },
    {
      "repository": "DeltaZulu-OU/DeltaZulu.Parse",
      "default_branch": "master",
      "reviewed_head": "d43e620670240a7de114e8a0b473efb5a86e699c",
      "delete": [
        {
          "branch": "build/qualify-dependencies",
          "sha": "f84cf6f6a39d810da760e41132d0f9a13384e997"
        },
        {
          "branch": "claude/deltazulu-corrections-waves-l7ly9k",
          "sha": "f6317f3c2a2bd287d24025dafcd86438a112036c"
        },
        {
          "branch": "dependabot/nuget/Microsoft.NET.Test.Sdk-18.11.0",
          "sha": "f89f43d1692be762d74603773174eb385bd9e3a1"
        },
        {
          "branch": "fix/rfc5424-fractional-overflow",
          "sha": "b23e4fb2b6abf4367dcd3e9430e5a4cb6b97ccad"
        }
      ],
      "retain": []
    },
    {
      "repository": "DeltaZulu-OU/DeltaZulu.DurableBuffer",
      "default_branch": "master",
      "reviewed_head": "c926fe57be5a6c8dd94fe18a98cadce0f7f5ed9f",
      "delete": [
        {
          "branch": "build/align-sdk-setup",
          "sha": "4addba4d5427abf3ca4a056cac14c9a239c09c3b"
        },
        {
          "branch": "build/qualify-runtime-dependencies",
          "sha": "f7ca9cdf2bae1fb3805a44ad14109e9041d2afc4"
        },
        {
          "branch": "build/track-portable-restore-graph",
          "sha": "954c418e92827faf7b905bfddd335d375ace7eec"
        },
        {
          "branch": "build/update-test-dependencies",
          "sha": "c021c33bef67a31e74238d5a448b8ceedd4b7dbb"
        },
        {
          "branch": "claude/deltazulu-corrections-waves-l7ly9k",
          "sha": "071de55e083d1727ded371ca016664df95f010c4"
        },
        {
          "branch": "fix/remove-legacy-buffer-migration",
          "sha": "3df663e72868f969a37f82d8d124a1f84a8df48d"
        }
      ],
      "retain": []
    },
    {
      "repository": "DeltaZulu-OU/DeltaZulu.LocalStream",
      "default_branch": "main",
      "reviewed_head": "65456b2be3e6ef42b828fc4c80a74c5e81443e45",
      "delete": [
        {
          "branch": "build/align-sdk-setup",
          "sha": "ed1b00bf7f083cb7d91011ab8fb778fe491e1cd5"
        },
        {
          "branch": "build/qualify-runtime-dependencies",
          "sha": "929e1c86946acf24662da374b1cd386e52efb2af"
        },
        {
          "branch": "build/track-portable-restore-graph",
          "sha": "1cf08512ddd4234bb0754b566d313a71f2e8b195"
        },
        {
          "branch": "build/update-test-dependencies",
          "sha": "a293c4bb6f023797405b855f5870c449554e30f1"
        },
        {
          "branch": "fix/atomic-topic-capacity",
          "sha": "b4ad60fc248f0fe3044993c0e1da54cb8a5da834"
        },
        {
          "branch": "fix/checkpoint-storage-integrity",
          "sha": "ebce5c013038778e31b71ed2c81a5368ad773b8b"
        },
        {
          "branch": "fix/checkpoint-watermark-preservation",
          "sha": "3a975f86f8d53fa77e3bb0b99d10277a94aa8bcc"
        },
        {
          "branch": "fix/distinct-rejection-allocation",
          "sha": "470190c1151b70c96d31bd310a758df18fb4f45b"
        },
        {
          "branch": "fix/query-package-publication",
          "sha": "b900684308248a83a08550e0d66a8c52adad62fd"
        },
        {
          "branch": "test/packed-state-upgrade",
          "sha": "f97615bf76d6fa3eeca6bfabc51af97cd1e451a0"
        },
        {
          "branch": "test/query-output-recovery",
          "sha": "4d365eea2cc30bdd9b4ab5e1c47ab5f1be887972"
        },
        {
          "branch": "test/resource-qualification",
          "sha": "f318b9fbcaca546308f29c75fdaafcc353917407"
        }
      ],
      "retain": [
        {
          "branch": "claude/extract-kql-relational-ast-nsi1g4",
          "sha": "0f1c9ba773ba6d10b3eb03effe6206360528521b"
        }
      ]
    },
    {
      "repository": "DeltaZulu-OU/DeltaZulu.LogCluster",
      "default_branch": "master",
      "reviewed_head": "13147d070aefed7c4ddb2813fb701ea8f5849193",
      "delete": [
        {
          "branch": "build/update-test-dependencies",
          "sha": "f7b88f5688ca1703eac3a5439a9bc809d41b0872"
        },
        {
          "branch": "claude/deltazulu-corrections-waves-l7ly9k",
          "sha": "de0b619c7bd6845bd3faae715bd9a0fb9ae419a0"
        },
        {
          "branch": "fix/miner-record-count-boundaries",
          "sha": "6b9f524f22c577363808fadc89f5634b9b7c22ca"
        },
        {
          "branch": "fix/reconcile-mining-invariants",
          "sha": "8f46f255ab355976d3c6538af7d235ccf3b86514"
        },
        {
          "branch": "fix/0-1-clean-restore",
          "sha": "e3465fb979327f8eb96064eb11a42854684919a0"
        },
        {
          "branch": "fix/1-1-stale-merge-groups",
          "sha": "0c2d5c81f9c7e1f81a32388677972c58d75ed357"
        },
        {
          "branch": "fix/1-2-merge-target-reuse",
          "sha": "29acf70c1d7bc6636d0f80fe40d913f02d28c183"
        },
        {
          "branch": "fix/1-3-growing-stream",
          "sha": "1c43771beb2a2b4c5e3f8dd2449984b3b97235c2"
        },
        {
          "branch": "fix/1-4-support-sequence",
          "sha": "246ed8de5572d2403bf0a8550734742a77c92466"
        },
        {
          "branch": "test/0-3-mining-invariants",
          "sha": "a7e1172bf29092d3ae04e9887ac3a52551a23ccf"
        }
      ],
      "retain": []
    },
    {
      "repository": "DeltaZulu-OU/DeltaZulu.Agent",
      "default_branch": "master",
      "reviewed_head": "5bab0e89813a6dfa45cc2faa7d36c8ef94f36743",
      "delete": [
        {
          "branch": "build/adopt-aligned-kusto",
          "sha": "9f703d30aafa938206daa3173b6d5571ea2e8807"
        },
        {
          "branch": "build/audit-dependency-versions",
          "sha": "f06c3563ab4fa3aa80a861bade341a94cc0976d8"
        },
        {
          "branch": "build/qualify-runtime-dependencies",
          "sha": "68035d27d9b199ece5f44e4ab307fc4c882158f9"
        },
        {
          "branch": "build/track-portable-restore-graph",
          "sha": "1c5a1289c210a56dac9b0ce60f39dc35c03ad941"
        },
        {
          "branch": "build/update-stable-dependencies",
          "sha": "33cd31eabe3c50e11ff469b799a59399f57cc486"
        },
        {
          "branch": "claude/deltazulu-agent-forward-protocol-vyfrwc",
          "sha": "a7a73345f1525fc3dd871fec4838bd1f9fe2a482",
          "archive": "archive/doom-display-poc"
        },
        {
          "branch": "claude/deltazulu-corrections-waves-l7ly9k",
          "sha": "a5886f61ba9ac82f55b091e6b01b69d3f6b20ebf"
        },
        {
          "branch": "fix/acquisition-and-retry-identity",
          "sha": "5ce5dc1158f11900123043b9ccf8facaf7879ff6"
        },
        {
          "branch": "fix/forward-legacy-timestamp-text",
          "sha": "96d2de9db0eaae2a48241255cecfcd836980206f"
        },
        {
          "branch": "fix/fuzz-container-restore",
          "sha": "2dbc307e28d16a7154004e3ea893a771cb1e415b"
        },
        {
          "branch": "fix/reject-unsupported-raw-envelopes",
          "sha": "b23bb6080f90457c147416d59bebadd972d38aa8"
        },
        {
          "branch": "test/forward-retry-identity",
          "sha": "94af445c0a3c5243282f9997e58e037feb764006"
        },
        {
          "branch": "test/packed-estate-consumers",
          "sha": "de94ba4c184217252678fceebeb0ec596e0fd502"
        },
        {
          "branch": "test/packed-runtime-consumers",
          "sha": "3a567410027fc8f62bf9e621be627df2d22a84ed"
        }
      ],
      "retain": [
        {
          "branch": "archive/doom-display-poc",
          "sha": "a7a73345f1525fc3dd871fec4838bd1f9fe2a482"
        },
        {
          "branch": "test/forward-current-consumer",
          "sha": "6458be5f3feb6129a739dda77617b47c0e5f0d5c"
        }
      ]
    },
    {
      "repository": "DeltaZulu-OU/DeltaZulu.Platform",
      "default_branch": "master",
      "reviewed_head": "c8e6e7ca2b9c21bc5964296d14fbf7f71b593801",
      "delete": [
        {
          "branch": "build/adopt-aligned-kusto",
          "sha": "4e5df0068773bada6c0e9b5d3731122376c3c149"
        },
        {
          "branch": "build/qualify-dependency-contract",
          "sha": "86754f1b04356fabf218b99420607e6bb04e3483"
        },
        {
          "branch": "build/qualify-duckdb-conversions",
          "sha": "55bde60f71bf4f083b02201999b9e2df0e0d7d6d"
        },
        {
          "branch": "build/qualify-runtime-dependencies",
          "sha": "3b5a5b3cf7cdaf813e7422c58d3a1bb8f30bd127"
        },
        {
          "branch": "build/update-stable-dependencies",
          "sha": "3d16e92003e0bb3072019e1f8633e0c631cb61d2"
        },
        {
          "branch": "feat/localstream-bronze-consumer",
          "sha": "07054231b4f30f297a01a82ba1bd1cbc72943b8b"
        },
        {
          "branch": "feat/localstream-bronze-idempotency",
          "sha": "3989946e7e8d7b999f0ca881773fd81708106fb6"
        },
        {
          "branch": "feat/localstream-nuget-restore",
          "sha": "6b7e0d3299d98f607f0a547136bbeab2424440df"
        },
        {
          "branch": "feat/localstream-query-packages",
          "sha": "d6b3a435466d57317e4c70a26948ea5d68075675"
        },
        {
          "branch": "feat/localstream-raw-log-publisher",
          "sha": "458f57e6d9d7625b9745adffc0bf95f33b99aedd"
        },
        {
          "branch": "feat/localstream-runtime",
          "sha": "4a1c235ef60629a25b6968cd400d806b01709407"
        },
        {
          "branch": "fix/localstream-package-restore",
          "sha": "4669492fb82fc379868fa208293926e241b160cd"
        },
        {
          "branch": "fix/preserve-raw-evidence",
          "sha": "04b5ce0f808de616feb4af33987727880ba69c11"
        },
        {
          "branch": "fix/remove-development-schema-migrations",
          "sha": "a9f5e7082848fcd409a1a2d3756428a4274c91f8"
        },
        {
          "branch": "fix/schema-and-query-correctness",
          "sha": "24c135a7420011b3216319764ea66dd10fd396a4"
        }
      ],
      "retain": [
        {
          "branch": "feat/localstream-nrt-plan",
          "sha": "9923f4ebce65235ae79920c5fb1e6489055f29c7"
        },
        {
          "branch": "feat/reconcile-localstream-nrt-plan",
          "sha": "16d0ee9eb38ea853a6ebefd5b8452cc0b26db6a7"
        }
      ]
    },
    {
      "repository": "DeltaZulu-OU/RxKql",
      "default_branch": "main",
      "reviewed_head": "be325037810633e1a8c8cc88ea6202f270d992e7",
      "delete": [
        {
          "branch": "build/modernize-dependencies",
          "sha": "3d01d9648f5c8650231835def1d5d1a9c81a3e38"
        },
        {
          "branch": "build/retire-qualified-release-workflow",
          "sha": "be325037810633e1a8c8cc88ea6202f270d992e7"
        }
      ],
      "retain": []
    }
  ]
}
```

## Subsequent evidence — same execution pass

LocalStream exact-byte capacity qualification [46718086952](https://github.com/DeltaZulu-OU/DeltaZulu.LocalStream/actions/runs/46718086952) passed Linux, Windows and macOS. Integrated unchanged source at [65456b2b](https://github.com/DeltaZulu-OU/DeltaZulu.LocalStream/commit/65456b2be3e6ef42b828fc4c80a74c5e81443e45), excluding the temporary trigger; manifest now includes its qualified branch. The historical LocalStream branch remains retained for the unresolved directory/ancestor metadata durability and retention-liveness review rather than merging best-effort native synchronization. Current capped admission is strict for framed segment bytes under the single-host gate; capped writes stop after a storage fault until recovery. This is not a full filesystem/power-loss guarantee.

Agent permanent [46716180134](https://github.com/DeltaZulu-OU/DeltaZulu.Agent/actions/runs/46716180134) passed Linux/Windows; cancelled macOS job rerun requested. Rebased packed Agent qualification [46718442414](https://github.com/DeltaZulu-OU/DeltaZulu.Agent/actions/runs/46718442414) pack, Linux and Windows passed; macOS queued. Platform NRT candidate Linux/Windows passed; macOS queued. No unqualified default-branch merge or publication. Central [governance 46719143538](https://github.com/DeltaZulu-OU/docs/actions/runs/46719143538) passed the earlier reconciliation snapshot.
