---
id: CON-0021
status: Accepted
subject: Kusto.Language SyntaxKind values are not stable across the version span
---

# CON-0021 — `Kusto.Language.Syntax.SyntaxKind`'s underlying values differ between 9.2.0 and 12.4.1

**The enum's integer values are not stable across the historical 9.2.0–12.4.1 version span (CON-0006).** Verified directly by reflection against both
package versions:

| `SyntaxKind` member | 9.2.0 | 12.4.1 |
|---|---:|---:|
| `StringLiteralExpression` | 439 | 348 |
| `LongLiteralExpression` | 433 | 342 |
| `EqualExpression` | 487 | 406 |
| `GreaterThanExpression` | 485 | 404 |
| `AndExpression` | 489 | 408 |

A C# `switch` (or `==`) on an enum value compiles to an integer comparison
against a constant baked in at compile time, using the *compiling* assembly's
numbering. Code that compiles against Kusto.Language 9.2.0 (the former floor
set for `DeltaZulu.Kql`) but runs in a process that loads 12.4.1
(Platform's exact pin) can silently mismatch on cases whose values differ,
because the runtime-loaded enum's members carry different integers than the
ones baked into the compiled `switch`.

This is categorically different from `ScalarTypes.All` membership (`CON-0003`)
or the `single` alias (`CON-0005`): those are differences in what a
*reference-typed* API returns, resolved by member dispatch against whichever
assembly is actually loaded at runtime — safe regardless of which version
compiled the caller. An enum comparison is not: it is a compile-time-baked
constant, indifferent to which assembly is loaded later.

## Consequences

A source-recompiled test against each version cannot demonstrate binary compatibility when enum constants differ. The estate now aligns the relevant graphs on exact 12.4.1 under CON-0006. Any future change requires recompilation of consumers of syntax enums, strongly typed packed-consumer tests against the selected host assembly and C06 query-semantic qualification. If a future supported span is introduced, verify the already-built binary against each other supported runtime version where the loading contract permits it. The evidence establishes instability for the listed members, not every member or every enumeration. Name-based comparison is a possible mitigation, not a binding policy; it requires evidence.

## Verified

The historical [September 3 report](../reports/2026-09-03-syntaxkind-version-instability.md)
records reflection and a packed-library consumer experiment on the former
compiler-extraction branches. The [28–29 November qualification](../reports/2026-11-28-dependency-compatibility-qualification.md) independently reproduced the five documented differences by reflection and verified absence of Syntax type references in the packed scalar library. The same packed binary passed reflective runtime probes across the version span. Ordinary typed Platform consumption of the former 9.2.0-built scalar package was incompatible because of the separate assembly-signing mismatch documented in CON-0006. Neither result qualifies the Platform query compiler for a new Kusto version. The experiment does not authorize the
archived compiler relocation; current DEC-0032 remains binding. The
[original Constraint wording](../archive/legacy-proposals/2026-09-03-original-CON-0021.md) is preserved verbatim as historical
evidence.

**29 November candidate evidence:** [Aligned packed consumer qualification](../reports/2026-11-29-rxkql-alignment-qualification.md) demonstrates strongly typed consumption of one 12.4.1 Kql binary in both candidate hosts. Historical SyntaxKind instability remains true; the now-integrated one-version policy removes this particular cross-version mismatch, and does not establish future version compatibility. C06 operator semantics remain separately qualified.
