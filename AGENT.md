# AGENT Contract: Era 04 CLI & Evidence Verification

## 1. Python API (`era04_gutenberg`)

- `cone_asymmetry_ratio(left_cos_at_p, right_cos_at_p)`: compares matched-rate degradation on left (lacuna) vs right (bloat) wings.
- `verify_era04_evidence(evidence_dir)`: checks 1:1 `PREREG_ERA04_GUTENBERG_PRINT_HORIZON_01.json` SHA-256 pin against bundled results.

## 2. CLI Subcommands

Entry point: `python3 -B -m era04_gutenberg.cli <command>`.

| Command | Behavior | Exit Code |
|---|---|---|
| `audit-evidence` | Verifies Era 04 PREREG SHA-256 link and verdicts | `0` |

## 3. Reproducibility Verification

```bash
sha256sum --strict -c SHA256SUMS.txt
python3 -B -W error -m unittest discover -s tests -p 'test_*.py' -v
```

- `certifies_zero_unknowns: false`.
