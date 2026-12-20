"""Pure-stdlib two-sided Gutenberg noise-cone asymmetry check and 1:1 PREREG auditor for Era 04."""

from __future__ import annotations

import hashlib
import json
import pathlib
from typing import Any, Dict


def cone_asymmetry_ratio(left_cos_at_p: float, right_cos_at_p: float) -> Dict[str, float]:
    """Compare cosine drop on left (cuneiform lacuna) vs right (modern bloat) wings at matched rate p."""
    left_drop = max(0.0, 1.0 - left_cos_at_p)
    right_drop = max(0.0, 1.0 - right_cos_at_p)
    ratio = right_drop / max(1e-9, left_drop)
    return {
        "left_drop": round(left_drop, 6),
        "right_drop": round(right_drop, 6),
        "right_over_left_ratio": round(ratio, 4),
    }


def verify_era04_evidence(evidence_dir: pathlib.Path) -> Dict[str, Any]:
    """Verify 1:1 PREREG SHA-256 linkage and non-certifying caveats in evidence_dir."""
    p_path = evidence_dir / "PREREG_ERA04_GUTENBERG_PRINT_HORIZON_01.json"
    r_path = evidence_dir / "pvft_era04_gutenberg_print_horizon_01_results.json"
    expected_sha = hashlib.sha256(p_path.read_bytes()).hexdigest()
    data = json.loads(r_path.read_text(encoding="utf-8"))
    if data.get("prereg_sha256") != expected_sha:
        raise ValueError("PREREG SHA-256 mismatch for Era 04.")
    if data.get("certifies_zero_unknowns") is not False:
        raise ValueError("certifies_zero_unknowns must be strictly False.")
    return {
        "certifies_zero_unknowns": False,
        "study_id": data["study_id"],
        "prereg_sha256": expected_sha,
        "verdicts": data["verdicts"],
    }
