"""Keep the authoring receipts and the packaged research assets in sync."""

from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data"
PACKAGED = ROOT / "src" / "py_cipro" / "research_data"
SHARED = (
    "atlas-comparison.json",
    "bicubic-exact.json",
    "chern-audit.json",
    "cubic-refinement.json",
    "index-divisibility.json",
    "integral-invariants.json",
    "manuscript-analysis.json",
)


class ResearchDataDriftTests(unittest.TestCase):
    def test_packaged_copies_match_authoring_data(self):
        shared = {
            path.name
            for path in SOURCE.glob("*.json")
            if (PACKAGED / path.name).is_file()
        }
        self.assertEqual(shared, set(SHARED))
        for name in sorted(shared):
            with self.subTest(name=name):
                self.assertEqual(
                    (SOURCE / name).read_bytes(),
                    (PACKAGED / name).read_bytes(),
                    f"{name} differs between data/ and src/py_cipro/research_data/",
                )


if __name__ == "__main__":
    unittest.main()
