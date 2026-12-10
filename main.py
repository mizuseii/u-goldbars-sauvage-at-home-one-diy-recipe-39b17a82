#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe — make.fun entry.

Writes the DIY inspired-by Eau de Toilette recipe to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Deterministic, stdlib only, no network.
"""

import os

ENTRY = """SAUVAGE AT HOME - DIY inspired-by Eau de Toilette (20 ml, 15%)
CONCENTRATE (3.0 ml oils): Calabrian bergamot 20 drops (1.0 ml); lavender 12 drops (0.6 ml); Sichuan pepper 6 drops (0.3 ml); star anise 4 drops (0.2 ml); ambroxan 10% dilution 10 drops (0.5 ml); vanilla absolute 10% dilution 8 drops (0.4 ml).
MIX: in a 30 ml amber glass bottle, add ambroxan and vanilla first, then lavender, pepper and star anise, bergamot last; swirl 30 seconds.
MACERATE: cap, rest 14 days in a cool dark place, swirl daily.
DILUTE: add 17 ml perfumer's alcohol (190 proof), shake 30 seconds; rest 48 hours.
RESULT: 20 ml at 15% - fresh bergamot opening, peppered lavender heart, warm ambroxan-vanilla base.
SAFETY: patch-test on inner arm, wait 24 h; alcohol is flammable - no flames, mix with ventilation; keep away from eyes; store cool, dark, upright, out of children's reach."""


def main() -> None:
    text = ENTRY
    assert text.strip(), "entry must be non-whitespace"
    assert 1 <= len(text) <= 1000, "entry must be 1-1000 chars"
    raw = text.encode("utf-8")
    assert 1 <= len(raw) <= 1000, "entry must be 1-1000 bytes in UTF-8"
    assert not text.endswith("\n"), "no trailing newline"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
