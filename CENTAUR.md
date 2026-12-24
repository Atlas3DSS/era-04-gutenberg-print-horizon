# CENTAUR Protocol: Era 04 Gutenberg Cone, Router & Quantization Dip-Stick

This mid-layer reference accompanies [README.md](README.md) and links directly to [Atlas3DSS/platos-kaleidoscope](https://github.com/Atlas3DSS/platos-kaleidoscope) and [Atlas3DSS/frm-tools](https://github.com/Atlas3DSS/frm-tools).

## 1. Two-Sided Gutenberg Noise Cone (`E4_G1 PASS`, `N=36` Anchor Passages)

Top-1 retrieval rates at `p=0.60` include exact 95% Wilson score confidence intervals (`N=36`). Per-passage cosine vectors were not stored in the aggregate evidence JSON, so cosine drops are `N=36` sample means without retroactive bootstrap SEs.

| Model | Left Lacuna `p=0.15 / 0.30 / 0.60` (Top-1 at `0.60`, `N=36` 95% Wilson CI) | Right Bloat `p=0.15 / 0.30 / 0.60` (Top-1 at `0.60`, `N=36` 95% Wilson CI) |
|---|---|---|
| `Qwen3.5-0.8B` | `0.959 / 0.907 / 0.782` (`77.8%`, `[61.9%, 88.3%]`) | `0.996 / 0.979 / 0.919` (`80.6%`, `[65.0%, 90.2%]`) |
| `Llama-3-3B` | `0.857 / 0.761 / 0.610` (`36.1%`, `[22.5%, 52.4%]`) | `0.990 / 0.947 / 0.815` (`61.1%`, `[44.9%, 75.2%]`) |
| `Qwen3.5-4B` | `0.932 / 0.868 / 0.727` (`72.2%`, `[56.0%, 84.2%]`) | `0.994 / 0.968 / 0.889` (`83.3%`, `[68.1%, 92.1%]`) |
| `Qwen2.5-7B` | `0.956 / 0.918 / 0.832` (`66.7%`, `[50.3%, 79.8%]`) | `0.996 / 0.983 / 0.937` (`88.9%`, `[74.7%, 95.6%]`) |

## 2. Matched-`N=36` Kaleidoscope Calibration (`E4_G3 PASS`) & Router (`E4_G2 FLOP`)

- Unseen cross-model `k=32` (`0.562 KB` INT4) retrieval on *Quran* + *Diamond Sutra* + *Vedanta* (`30` passages x `12` directed pairs = `N=360` queries):
  - Single-era banks: `only_bible` = `9.44%`, `only_odyssey` = `16.11%`, `only_bronze` = `24.44%` (mean **`16.67%`**, 95% Wilson CI `[13.2%, 20.9%]`).
  - Multi-era **Kaleidoscope bank (`N=36`)**: **`26.94%`** (95% Wilson CI `[22.6%, 31.8%]`; **`+10.28 pp` / `1.62x`**).
- `0.8B -> monolith` era-bank routing (`N=46` held-out passages per monolith, `N=138` pooled across 3 monoliths): flat **`51.45%`** (pooled 95% Wilson CI `[43.2%, 59.6%]`) across `k in {16, 32, 48, 64}` (`0.156–2.125 KB`):
  - `0.8B -> Llama-3-3B`: `63.04%` (`29/46`, 95% Wilson CI `[48.6%, 75.5%]`)
  - `0.8B -> Qwen3.5-4B`: `60.87%` (`28/46`, 95% Wilson CI `[46.5%, 73.6%]`)
  - `0.8B -> Qwen2.5-7B`: `30.43%` (`14/46`, 95% Wilson CI `[19.1%, 44.8%]`)
  - Shows `k=16` saturates linear era-centroid separation.

## 3. Era Quantization Sensitivity Dip-Stick (`1 - cos` vs FP16, MLP Fake-Quant, `N=12` Passages/Stratum)

Symmetric per-output-channel row-wise fake quantization (`dim=-1`, full row group, no sub-channel `group_size`, `qmax=7` INT4 / `qmax=3` INT3) on 2D `down_proj`, `up_proj`, `gate_proj` weights (weights restored immediately after probe). Values are `N=12` sample means per stratum; per-passage distortions were not stored in the aggregate JSON so bootstrap SEs cannot be reconstructed retroactively.

| Stratum (`N=12` passages each) | `Llama-3-3B` INT4 / INT3 | `Qwen3.5-4B` INT4 / INT3 |
|---|---:|---:|
| Era 01 Cuneiform/Bronze | `0.0602` / `0.4022` | `0.0237` / `0.1228` |
| Era 02 Odyssey Chapman 1616 | `0.0736` / `0.4714` | `0.0283` / `0.1397` |
| Era 02 Odyssey Butler 1900 | `0.0740` / `0.4477` | `0.0276` / `0.1356` |
| Era 02 Tao Classical ZH | `0.0730` / `0.3764` | **`0.0468` / `0.2418`** |
| Era 03 Bible Vulgate Latin | `0.0815` / `0.5491` | `0.0334` / `0.1759` |
| Era 03 Bible KJV 1611 | **`0.2478` / `0.6117`** | **`0.0550` / `0.2128`** |
| Era 03 Quran Sale 1734 | `0.0892` / `0.3947` | `0.0286` / `0.1213` |

## 4. Hardware, Runtime & Extraction Settings

- **GPU / Dtype:** `Tesla V100-PCIE-32GB` (`32 GiB` VRAM, SM70, `cudnn=False`), `torch.float16`, sequential single-model loading (`~1.6 / 6.4 / 8.0 / 15.2 GB` nominal FP16 weights).
- **Wall Time & Memory:** Joint 4-era x 4-model run `elapsed_s = 148.24 s`; peak GPU VRAM and peak host RAM were not logged in the original run (recorded in `evidence/pvft_era04_gutenberg_print_horizon_01_results.json` under `runtime_metadata`).
- **Embedding Extraction:** Penultimate layer `hidden_states[-2]` (cast to `float32`), attention-mask-weighted mean pooling, L2 unit normalization, `max_length=192`, `padding=True`, `truncation=True`, `batch_size=16`, `use_cache=False`.
- `certifies_zero_unknowns: false`.
