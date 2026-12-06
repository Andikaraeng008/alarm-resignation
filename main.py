#!/usr/bin/env python3
# Your Alarm Clock's Resignation Letter, In One Line — one-liner entry for make.fun (program/v1).
# Deterministic: writes the exact entry text to /output/entry.txt.
# Stdlib only, no network, no clock, no randomness, no file reads.
# Entry text is the approved answer, written verbatim (no trailing newline).
import os

ENTRY = "Effective today, I resign: five years of 6 a.m. loyalty, repaid in snooze buttons — the kettle can wake you now."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
