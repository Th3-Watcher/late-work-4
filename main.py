"""Entry: funniest one-line excuse for being late to work (make.fun, round 4).

Writes the single judged line to $MAKEFUN_OUTPUT_DIR/entry.txt so the grader's
text-judge harness can read it back. Default /output matches the sandbox layout.
"""
import os
from pathlib import Path

# One line: GPS optimism vs. the kitchen void stare.
LINE = "The GPS said four minutes. The GPS has never met my ability to stand in the kitchen holding my keys while rethinking my entire life."

outdir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
outdir.mkdir(parents=True, exist_ok=True)
target = outdir / "entry.txt"
target.write_text(LINE, encoding="utf-8")
