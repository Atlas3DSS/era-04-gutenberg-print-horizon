"""Offline unit tests for era-04-gutenberg-print-horizon."""

from __future__ import annotations

import ast
import contextlib
import io
import pathlib
import unittest

from era04_gutenberg import cone_asymmetry_ratio, verify_era04_evidence
from era04_gutenberg.cli import main as cli_main

ROOT = pathlib.Path(__file__).resolve().parent.parent


class TestEra04Gutenberg(unittest.TestCase):
    """Verify two-sided Gutenberg cone ratio, 1:1 PREREG SHA pin, and code hygiene."""

    def test_cone_asymmetry_ratio(self) -> None:
        """Confirm matched-rate drop ratio computes exact right/left degradation."""
        res = cone_asymmetry_ratio(0.90, 0.80)
        self.assertAlmostEqual(res["left_drop"], 0.10, places=6)
        self.assertAlmostEqual(res["right_drop"], 0.20, places=6)
        self.assertAlmostEqual(res["right_over_left_ratio"], 2.0, places=4)

    def test_evidence_cli_and_pep257(self) -> None:
        """Confirm Era 04 PREREG SHA pin matches, CLI succeeds, and docstrings/paths are clean."""
        rep = verify_era04_evidence(ROOT / "evidence")
        self.assertFalse(rep["certifies_zero_unknowns"])
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            self.assertEqual(cli_main(["audit-evidence"]), 0)
        self.assertIn("PVFT-ERA04", buf.getvalue())
        for p in sorted(ROOT.rglob("*.py")):
            if "__pycache__" in p.parts:
                continue
            txt = p.read_text(encoding="utf-8")
            self.assertNotIn("/home/" + "orwel", txt)
            tree = ast.parse(txt, filename=str(p))
            self.assertIsNotNone(ast.get_docstring(tree), msg=str(p))
            for node in ast.walk(tree):
                if isinstance(node, (ast.FunctionDef, ast.ClassDef)) and not node.name.startswith("_"):
                    self.assertIsNotNone(ast.get_docstring(node), msg=f"{p}:{node.name}")


if __name__ == "__main__":
    unittest.main()
