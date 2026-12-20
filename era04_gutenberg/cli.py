"""CLI entry point for era-04-gutenberg-print-horizon."""

from __future__ import annotations

import argparse
import json
import pathlib
from typing import List, Optional

from .core import verify_era04_evidence

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent


def main(argv: Optional[List[str]] = None) -> int:
    """Parse CLI args and audit Era 04 evidence."""
    p = argparse.ArgumentParser(prog="era04-gutenberg")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("audit-evidence", help="Verify Era 04 PREREG SHA-256 pin and print verdicts.")
    args = p.parse_args(argv)
    if args.cmd == "audit-evidence":
        print(json.dumps(verify_era04_evidence(REPO_ROOT / "evidence"), indent=2))
        return 0
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
