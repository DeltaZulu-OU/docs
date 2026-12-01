#!/usr/bin/env python3
"""Check Forward's explicit conversion-loss projection against current Kql source.

This is a fail-closed source-shape guard, not a C# compiler or executable
packed-consumer test. A declaration refactor requires updating this guard and
its fixtures rather than silently accepting an unverified projection.
"""
from __future__ import annotations

import argparse
import pathlib
import re
import sys


def uncomment(source: str) -> str:
    return re.sub(r"(?m)^\s*//[^\n]*", "", source)


def required(pattern: str, source: str, label: str) -> str:
    matches = re.findall(pattern, source, re.S)
    if len(matches) != 1:
        raise ValueError(f"{label}: expected exactly one matching declaration")
    return matches[0]


def names(expression: str) -> set[str]:
    parts = re.split(r"\s+or\s+", expression.strip())
    if not parts or any(not re.fullmatch(r'"[A-Za-z][A-Za-z0-9]*"', p) for p in parts):
        raise ValueError("unrecognised Forward literal pattern")
    values = {p[1:-1] for p in parts}
    if len(values) != len(parts):
        raise ValueError("duplicate Forward literal")
    return values


def compare(enum_source: str, types_source: str, wire_source: str) -> None:
    enum_body = required(r"\bpublic\s+enum\s+KqlLossReason\s*\{([^}]+)\}", uncomment(enum_source), "KqlLossReason")
    members = [p.strip() for p in enum_body.split(",") if p.strip()]
    if not members or any(not re.fullmatch(r"[A-Za-z]\w*(?:\s*=\s*\d+)?", p) for p in members):
        raise ValueError("unrecognised KqlLossReason member")
    reasons = {p.split("=")[0].strip() for p in members}
    if len(reasons) != len(members) or "None" not in reasons:
        raise ValueError("invalid KqlLossReason membership")

    body = required(r"Carriers\s*=\s*new\s+Dictionary<string,\s*Type>\(StringComparer\.Ordinal\)\s*\{(.*?)\}\.ToFrozenDictionary", uncomment(types_source), "Kql carrier catalogue")
    entries = [p.strip() for p in body.split(",") if p.strip()]
    if not entries or any(not re.fullmatch(r'\["[A-Za-z]\w*"\]\s*=\s*typeof\(\w+\)', p) for p in entries):
        raise ValueError("unrecognised Kql carrier declaration")
    scalar_types = {re.match(r'\["(\w+)"\]', p).group(1) for p in entries}
    if len(scalar_types) != len(entries):
        raise ValueError("duplicate Kql scalar declaration")

    wire = uncomment(wire_source)
    declared_types = names(required(r"loss\.DeclaredType\s+is\s+not\s+\((.*?)\)\s*\)", wire, "Forward declared types"))
    narrowed = names(required(r'(?m)^\s*if\s*\(loss\.Reason\s+is\s+("[A-Za-z]\w*")\s*\)', wire, "Forward retained loss"))
    failed = names(required(r"else\s+if\s*\(loss\.Reason\s+is\s+(.*?)\)\s*\{", wire, "Forward failed losses"))
    if narrowed != {"Narrowed"} or narrowed & failed:
        raise ValueError("invalid retained/failed conversion-loss separation")
    if reasons - {"None"} != narrowed | failed:
        raise ValueError(f"loss reason mismatch: Kql={sorted(reasons - {'None'})}, Forward={sorted(narrowed | failed)}")
    if scalar_types != declared_types:
        raise ValueError(f"scalar type mismatch: Kql={sorted(scalar_types)}, Forward={sorted(declared_types)}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=pathlib.Path, required=True)
    args = parser.parse_args()
    kql = args.root / "DeltaZulu.Kql" / "src" / "DeltaZulu.Kql"
    forward = args.root / "DeltaZulu.Forward" / "src" / "DeltaZulu.Forward"
    try:
        compare(
            (kql / "KqlLossReason.cs").read_text(encoding="utf-8"),
            (kql / "KqlTypes.cs").read_text(encoding="utf-8"),
            (forward / "ForwardConversionLoss.cs").read_text(encoding="utf-8"),
        )
    except (OSError, ValueError) as exc:
        print(f"Conversion-loss projection check failed: {exc}", file=sys.stderr)
        return 1
    print("Forward conversion-loss names and declared scalar types match current Kql source.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
