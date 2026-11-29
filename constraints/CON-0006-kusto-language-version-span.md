---
id: CON-0006
status: Accepted
subject: Kusto.Language aligned dependency assembly identity
---

# CON-0006 — One qualified Kusto.Language version across Rx.Kql, Kql, Agent and Platform

The owner-approved Rx.Kql modernisation removes the previous 9.2.0–12.4.1 dependency span. Use one exact qualified version of Microsoft.Azure.Kusto.Language in the affected process graphs. As of the 29 November 2026 source and package integration, that version is **12.4.1**.

| Boundary | Pin |
|---|---|
| DeltaZulu.Rx.Kql 1.0.0 | [12.4.1] exact |
| DeltaZulu.Kql 2.0.0 | [12.4.1] exact |
| Agent | [12.4.1] exact |
| Platform | [12.4.1] exact |

Libraries without a direct Kusto dependency must not introduce one merely for alignment. Existing shared libraries must resolve compatibly in their actual hosts. Agent consumes DeltaZulu.Rx.Kql instead of Microsoft.Rx.Kql; never load both in the same graph. The replacement retains the simple assembly name and namespace, but not Microsoft's strong-name identity. Rebuild consumers; rollback requires the previous complete dependency graph and rebuilt or previous product binaries.

## Consequences

- Preserve the approved scalar surface and conversion contract (CON-0003, CON-0005, DEC-0003); changing the version does not approve new scalar or datetime/dynamic semantics.
- Qualify future dependency upgrades as coordinated changes: actual package metadata and locks, same packed binary in strongly typed consumers, supported-platform regression and vulnerability audit. Recompile all code using Kusto syntax enums against the selected version (CON-0021).
- Do not rely on reflection or runtime simple-name resolution to conceal assembly-identity conflicts.
- C06, C12 and C13 retain their separate semantic and operational acceptance requirements.

## Historical evidence

The previous version span required Agent 9.2.0 and Platform 12.4.1, with Kql compiled against 9.2.0. The old signed Kusto assembly (token 829a00acde12d551) differed from unsigned 12.4.1; the actual typed Platform consumer failed CS0012 even though reflective runtime probes passed. The historical evidence remains in [August preflight](../reports/2026-08-15-kusto-language-preflight.md), [November dependency qualification](../reports/2026-11-28-dependency-compatibility-qualification.md) and [Rx.Kql modernisation and adoption](../reports/2026-11-29-rxkql-alignment-qualification.md). Final published archives were tested as identical bytes in both host graphs on all three platforms; no cross-version binary compatibility is implied.
