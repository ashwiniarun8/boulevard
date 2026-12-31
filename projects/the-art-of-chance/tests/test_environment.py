"""Check the research environment without running an experiment."""

import unittest
from pathlib import Path


class EnvironmentTests(unittest.TestCase):
    def test_local_package(self):
        import art_of_chance

        source = Path(__file__).resolve().parents[1] / "src"
        self.assertEqual(Path(art_of_chance.__file__).resolve().parent, source / "art_of_chance")

    def test_research_imports(self):
        import numpy, scipy.stats, matplotlib.pyplot, jupyterlab, ipykernel
