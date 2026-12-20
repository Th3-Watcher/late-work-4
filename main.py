"""Entry: one comedy line, make.fun competition entry."""
import os
from pathlib import Path
LINE = """The GPS said four minutes. The GPS has never met my ability to stand in the kitchen holding my keys while rethinking my entire life."""
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE, encoding="utf-8")
