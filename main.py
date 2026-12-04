"""SOL Tomorrow: The Sharpest Call Wins — entry program.

Writes one short SOL price call for tomorrow to /output/entry.txt.
The call is a fixed text, grounded in live market data fetched at build
time (4 Dec 2026 ~17:00 WIB): SOL $66.46 (+2.2% 24h), BTC $50,454
(-4.6% 24h), SOL 7-day low $63.20, 24h high $69.76. No network, no
clock, no randomness at run time: the output is byte-identical every run.
"""
import os

CALL = (
    "SOL closes tomorrow at $68-70: it held the $63.20 weekly low and is "
    "outrunning BTC, down 4.6% today, as buyers defend the flush low. "
    "Invalid below a $63.20 close."
)


def main():
    # Gate self-check (mirrors the sealed scorer): 1-300 chars, 2 sentences.
    assert 1 <= len(CALL) <= 300, "call must be 1-300 characters"
    # Exactly two sentences: one ". " boundary plus a final period.
    assert CALL.count(". ") == 1 and CALL.endswith("."), "call must be exactly two sentences"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CALL)
    os.chmod(path, 0o644)
    # Read-back verification: what was written is exactly the call.
    with open(path, encoding="utf-8") as f:
        assert f.read() == CALL


if __name__ == "__main__":
    main()
