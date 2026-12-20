# CENTAUR Protocol: Era 04 Gutenberg Cone, Router & Quantization Dip-Stick

This mid-layer reference accompanies [README.md](README.md) and links directly to [Atlas3DSS/platos-kaleidoscope](https://github.com/Atlas3DSS/platos-kaleidoscope) and [Atlas3DSS/frm-tools](https://github.com/Atlas3DSS/frm-tools).

## 1. Two-Sided Gutenberg Noise Cone (`E4_G1 PASS`, `36` Anchor Passages)

| Model | Left Lacuna `p=0.15 / 0.30 / 0.60` (Top-1 at `0.60`) | Right Bloat `p=0.15 / 0.30 / 0.60` (Top-1 at `0.60`) |
|---|---|---|
| `Qwen3.5-0.8B` | `0.959 / 0.907 / 0.782` (`77.8%`) | `0.996 / 0.979 / 0.919` (`80.6%`) |
| `Llama-3-3B` | `0.857 / 0.761 / 0.610` (`36.1%`) | `0.990 / 0.947 / 0.815` (`61.1%`) |
| `Qwen3.5-4B` | `0.932 / 0.868 / 0.727` (`72.2%`) | `0.994 / 0.968 / 0.889` (`83.3%`) |
| `Qwen2.5-7B` | `0.956 / 0.918 / 0.832` (`66.7%`) | `0.996 / 0.983 / 0.937` (`88.9%`) |

## 2. Matched-`N=36` Kaleidoscope Calibration (`E4_G3 PASS`) & Router (`E4_G2 FLOP`)

- Unseen cross-model `k=32` (`0.562 KB` INT4) retrieval on *Quran* + *Diamond Sutra* + *Vedanta*:
  - Single-era banks: `only_bible` = `9.44%`, `only_odyssey` = `16.11%`, `only_bronze` = `24.44%` (mean **`16.67%`**).
  - Multi-era **Kaleidoscope bank (`N=36`)**: **`26.94%`** (**`+10.28 pp` / `1.62x`**).
- `0.8B -> monolith` era-bank routing: flat **`51.45%`** across `k in {16, 32, 48, 64}` (`0.156-2.125 KB`), showing `k=16` saturates linear era-centroid separation.

## 3. Era Quantization Sensitivity Dip-Stick (`1 - cos` vs FP16, MLP Fake-Quant)

| Stratum | `Llama-3-3B` INT4 / INT3 | `Qwen3.5-4B` INT4 / INT3 |
|---|---:|---:|
| Era 01 Cuneiform/Bronze | `0.0602` / `0.4022` | `0.0237` / `0.1228` |
| Era 02 Odyssey Chapman 1616 | `0.0736` / `0.4714` | `0.0283` / `0.1397` |
| Era 02 Odyssey Butler 1900 | `0.0740` / `0.4477` | `0.0276` / `0.1356` |
| Era 02 Tao Classical ZH | `0.0730` / `0.3764` | **`0.0468` / `0.2418`** |
| Era 03 Bible Vulgate Latin | `0.0815` / `0.5491` | `0.0334` / `0.1759` |
| Era 03 Bible KJV 1611 | **`0.2478` / `0.6117`** | **`0.0550` / `0.2128`** |
| Era 03 Quran Sale 1734 | `0.0892` / `0.3947` | `0.0286` / `0.1213` |

- `certifies_zero_unknowns: false`.
