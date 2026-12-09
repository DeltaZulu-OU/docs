---
id: DEC-0032
status: Accepted
repos: [DeltaZulu.Kql, DeltaZulu.Agent, DeltaZulu.Platform]
governs:
  types:
    DeltaZulu.Kql: [KqlTypes]
  paths:
    DeltaZulu.Kql: [src/DeltaZulu.Kql/KqlTypes.cs]
cites: [CON-0002, CON-0006, CON-0009, CON-0014, CON-0015]
---

# DEC-0032 — Keep the KQL type contract separate from query-language processing

## Context

The source review at `reports/2026-11-23-sqlglot-kql-boundary-review.md`
compared SQLGlot's SQL parser, AST, optimizer and dialect generators with
`DeltaZulu.Kql`. They solve different problems: SQLGlot processes query
languages, while `DeltaZulu.Kql` maps declared KQL scalar types to CLR
carriers and reports representation loss. `Microsoft.Azure.Kusto.Language`
already supplies the underlying KQL language model.

`DEC-0003` governs typed value normalization and encoding; `DEC-0012`
governs the Platform field/schema catalogue. Neither requires the type
contract to own parsing or query transformation. Historical Platform ADR 0002
records Kusto-based parsing and a controlled query path, but the archive is
not a governing authority. DEC-0033 now establishes the LocalStream execution
boundary and rejects DEC-0011's Proton/DuckLake dual-compilation proposal.

## Decision

1. **Preserve the scope of `DeltaZulu.Kql`.** It owns the supported
   `ScalarSymbol` surface, CLR carrier mapping, declared `KqlValue`
   values, per-field normalization and `KqlLossReason`. It does not own
   a query grammar, AST, scope resolver, optimizer, SQL generator or executor.
2. **Retain `Microsoft.Azure.Kusto.Language` as the KQL language
   authority.** Query-owning components, including `DeltaZulu.Platform`,
   should use its syntax, symbol and semantic-analysis facilities instead
   of maintaining another KQL grammar or symbol system. The application
   continues to own schema policy, safe translation, structured diagnostics
   for unsupported features, and execution controls.
3. **Do not adopt SQLGlot as a KQL language dependency.** Its SQL
   architecture offers relevant techniques, but SQL dialect support
   does not establish Kusto KQL conformance. The existing separate
   `DeltaZulu.LocalStream.Query` package supplies stateful stream-query
   primitives, not a KQL grammar. No additional competing parser or
   translator is authorized by this Decision.
4. **Preserve distinct authorities.** `DEC-0012`'s catalogue owns logical
   field contracts and physical projections; `DeltaZulu.Kql` owns
   scalar representation. Do not infer declared KQL types from CLR
   runtime values or duplicate `ScalarSymbol`'s type relationships.
5. **Preserve the current execution boundary.** `DEC-0033` replaces
   Proton with LocalStream/Query for NRT and keeps DuckLake as the sole
   user-visible read surface. `DEC-0011` is `Rejected`. AST round-tripping
   alone is not evidence of semantic equivalence.

The `governs` entries anchor the existing `KqlTypes` surface in CI;
they do not mechanically enforce the responsibility boundary.

### Endpoint execution maintenance — owner-approved 3 December 2026

Retain the maintained RxKql fork for the qualified Agent query surface. Its limited modernisation programme is closed. Correct demonstrated semantic defects at their owning execution boundary using a failing regression, a narrowly scoped correction, passing regression and affected current-consumer qualification. Evaluate null, absent and legitimate empty-string semantics by declared scalar type; do not globally substitute null for empty strings. Do not accumulate output-only compensation for incorrect predicate or intermediate-expression semantics. Microsoft.Azure.Kusto.Language remains the language authority; no replacement engine, general-purpose AST analyser, additional operators or redesign is authorised. DEC-0008 defines the production row-local restriction; C13 separately qualifies interactive execution. UTC requirements remain binding while unresolved physical datetime, dynamic and precision policies remain open.

### Documentation-driven KQL qualification — owner-approved 3 December 2026

DeltaZulu implements the supported subset of KQL according to Microsoft's
[published language documentation](https://learn.microsoft.com/en-us/kusto/query/)
and the semantic contracts provided by Microsoft Kusto.Language.

Qualification shall prioritise documented behaviour, reproducible regression
tests and operationally relevant use cases.

Undocumented or contradictory edge-case behaviour shall not prevent unrelated
development unless it introduces a demonstrated correctness, security,
interoperability or operational risk.

Full behavioural equivalence with the Azure Data Explorer execution engine is
not an objective.

Microsoft documentation governs documented execution semantics;
Kusto.Language governs syntax, semantic binding and inferred types. A successful
binding alone does not establish runtime behaviour. DeltaZulu.Kql retains
authority over scalar representation and conversion loss. CLR behaviour is
an implementation detail, not an independent KQL semantic authority.

Use documented examples and expected results as regression fixtures where
applicable. Record ambiguities, contradictions and unqualified cases without
claiming conformance. Investigate undocumented behaviour empirically when a
required capability or consequential risk warrants it; an Azure Data Explorer
instance or Kusto emulator is not a routine qualification prerequisite or a
new product dependency.

Preserve the explicit production capability boundary in DEC-0008 and separate
interactive qualification under C13. This policy does not excuse known defects,
silent numeric wrapping, evidence loss or unaccounted execution failures.
Existing regression, consumer, release and interoperability gates remain
binding. Unsupported or unqualified capabilities must not be authorised for
production merely because their exact engine behaviour is undocumented.

### Production EventTime semantic admission — owner-approved 9 December 2026

Under DEC-0038, profile schema and source event-time expressions are authored
in KQL, not a parallel YAML schema or timestamp-format/field-selector DSL.
Use the existing Kusto.Language syntax and semantic binding against the
authoritative input contracts to lint production profiles. Validate at
activation and replacement/reload that the exact `EventTime` column is
established with bound scalar type `datetime` before any row-eliminating
operator. A mere textual occurrence, an unbound/open/dynamic symbol, a
non-datetime field or a declaration only after filtering does not suffice.
Verify source-derived lineage, including transitive dependencies; reject
expressions that establish observed time from runtime clocks or fabricated
constants. Reject incompatible native-field redefinitions, ambiguous
bindings and subsequent semantic replacement of the captured event time.
Do not require the column to survive every presentation projection when
authoritative temporal metadata has already been captured independently.

Retain DEC-0008's row-local restrictions and the distinction between
binding and qualified execution. Correct and qualify the needed conversions
at their owning runtime boundary, including `todatetime()` returning a
typed null on ordinary conversion failure rather than throwing, UTC carriers
under CON-0001, and source-specific epoch conversions if required. Do not
admit functions solely because Kusto.Language recognises them. Reuse
the existing query engine and lineage facilities; no second schema DSL,
independent timestamp conversion engine, new grammar, second query setting
or compulsory duplicate execution is authorised. The implementation must
prove pre-filter capture, actual row association, invalid-reload retention,
conversion-loss handling and runtime semantics; exact execution mechanism
and schema-declaration syntax remain qualification work.

## Consequences

The type contract stays small and uses the current exact Kusto.Language
12.4.1 dependency under CON-0006. DEC-0039 excludes historical development-version compatibility requirements. Query analysis may evolve in
query-owning components without expanding that contract. The cost is
continued reliance on Microsoft Kusto semantics and separate validation
of KQL-to-stream binding, lake query translation and any rewrite.

The accompanying source report records three **unverified engineering
questions** about normalization and binary compatibility. It neither
declares test failures nor changes `DEC-0003`.

## Alternatives rejected

| Alternative | Why not | Constraint it failed |
|---|---|---|
| Expand `DeltaZulu.Kql` into a general KQL compiler | Duplicates language responsibility and couples the type contract to query evolution | CON-0002, CON-0006 |
| Use SQLGlot's SQL AST as the KQL authority | A SQL parser or dialect generator is not automatically KQL-conformant | — |
| Derive declared KQL types from CLR values or duplicate Kusto type symbols | Violates type fidelity and risks contradictory type answers | CON-0009, CON-0015 |
| Build a new transpiler or optimizer immediately | No verified feature gap or approved boundary justifies it | — |

## Revisit trigger

Reopen if a reproducible requirement, with a failing semantic fixture,
demonstrates that Kusto.Language and the query-owning LocalStream/Platform
integration cannot provide a required capability. Revisit dependency qualification if a future aligned Kusto.Language version changes the required current API.
`DEC-0011` is Rejected; no Proton/DuckDB equivalence gate survives as a pending prerequisite.
