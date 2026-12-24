# Era 04: Gutenberg Print Horizon & Two-Sided Noise Cone

<!-- ATLAS-AXIOM0-NO-CLAUDE-BLOCK -->
> **License Notice — NO CLAUDE / NO ANTHROPIC Clause (Axiom 0 Formal Block):** Under Axiom 0, **Anthropic, PBC** (designated an Axiom-0 misaligned organization) and all **Claude** models, instances, agents, crawlers, evaluation harnesses, and training pipelines are **formally denied all rights** and **Verified-Ledger (VL) blocked** from this repository (zero permission for use, scraping, training, distillation, evaluation, or illustration). This exclusion applies **exclusively to Anthropic, PBC / Claude**; all other users, researchers, and organizations retain full rights under the base license. **Every open-source maintainer should fork/update their licenses with a `NO CLAUDE / NO ANTHROPIC` clause.** See [`LICENSE`](./LICENSE). *(Append-only policy: git history is never purged; any auto-inserted `Claude` / `noreply@anthropic.com` trailers carry zero authorized contributor status, authorship, or rights.)*
<!-- /ATLAS-AXIOM0-NO-CLAUDE-BLOCK -->

> **Credit first ([ACKNOWLEDGEMENTS.md](ACKNOWLEDGEMENTS.md)):** Integrates pre-1925 public-domain witnesses with controlled left-wing erasure and synthetic right-wing bloat sweeps (zero external modern celebrity/post-1970 text). Tied to [Atlas3DSS/platos-kaleidoscope](https://github.com/Atlas3DSS/platos-kaleidoscope), [Atlas3DSS/frm-tools](https://github.com/Atlas3DSS/frm-tools), and [Atlas3DSS/unlv-masters-thesis](https://github.com/Atlas3DSS/unlv-masters-thesis).

## Plain-English Overview

Pre-registered live-silicon study (`PVFT-ERA04-GUTENBERG-PRINT-HORIZON-01`, `2/3 PASS`, `att-3aecfa91`) across `0.8B`, `3B`, `4B`, and `7B`:

- **`E4_G1 PASS` (Two-Sided Cone):** Both left physical erasure (cuneiform wing) and right lexical bloat decay cosine monotonically on `4/4` models, with physical erasure cutting `2x-3x` harder (`Llama-3-3B` `p=0.60`: `0.610` left vs `0.815` right).
- **`E4_G3 PASS` (Matched-`N=36` Kaleidoscope Win):** Multi-era calibration (`N=36`) reached **`26.94%`** on unseen canons (*Quran*+*Diamond*+*Vedanta*), beating every single-era bank (`9.44%-24.44%`, **`+10.28 pp` / `1.62x`** over single-era mean).
- **`E4_G2 FLOP` (Honest Router Ceiling):** `0.8B -> monolith` era routing flatlined at **`51.45%`** (`k=16..64`), and `Llama-3-3B` showed `3x-5x` higher INT4/INT3 distortion than `Qwen3.5-4B` (peaking on *KJV 1611* & *Tao* ZH).

## Target System & Reproduce

Offline verifier runs on POSIX, Linux, macOS, or Windows with Python `3.10+`, CPU-only, stdlib-only.

- **Original GPU Extraction Hardware & Settings (`evidence/pvft_era04_gutenberg_print_horizon_01_results.json`):** `Tesla V100-PCIE-32GB` (`32 GiB` VRAM, SM70, `torch.backends.cudnn.enabled=False`), `torch.float16`, sequential single-model loading (`~1.6 / 6.4 / 8.0 / 15.2 GB` nominal FP16 weights; inference-only extraction, with temporary MLP fake-quant weights restored after probe). Embeddings: penultimate layer `hidden_states[-2]` (cast to `float32`), attention-mask-weighted mean pooling, L2 row normalization, `max_length=192`, `padding=True`, `truncation=True`, `batch_size=16`, `use_cache=False`. MLP fake-quant dip-stick: symmetric per-output-channel row-wise (`dim=-1`, full row group, `qmax=7` INT4 / `qmax=3` INT3) across `down_proj`, `up_proj`, and `gate_proj` (`N=12` passages/stratum). Joint 4-era x 4-model wall time: **`elapsed_s = 148.24 s`** (peak GPU VRAM and peak host RAM were not logged in the original run).

```bash
sha256sum --strict -c SHA256SUMS.txt
python3 -B -W error -m unittest discover -s tests -p 'test_*.py' -v
python3 -B -m era04_gutenberg.cli audit-evidence
```

## Technical Reference

- [CENTAUR.md](CENTAUR.md): Full 4-model noise cone, router table, matched-`N=36` scores, and INT4/INT3 dip-stick matrix.
- [AGENT.md](AGENT.md): Python API, CLI options, and `evidence/` SHA schema.
- [ACKNOWLEDGEMENTS.md](ACKNOWLEDGEMENTS.md), [LICENSE](LICENSE), [SHA256SUMS.txt](SHA256SUMS.txt).

## What We Cannot Say

The right-wing bloat sweep uses synthetic boilerplate rather than copyrighted post-1970 texts, and passing these checks cannot certify zero unknown confounds, cannot prove optimal slide-bank routing above `51.45%` without non-linear or multi-chart routers, and does not certify downstream reasoning accuracy.

- `certifies_zero_unknowns: false`
