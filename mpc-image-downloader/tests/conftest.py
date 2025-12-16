from __future__ import annotations

import sys
from pathlib import Path


# Allow running tests without `pip install -e .`.
_ROOT = Path(__file__).resolve().parents[1]
_SRC = _ROOT / "src"
sys.path.insert(0, str(_SRC))

