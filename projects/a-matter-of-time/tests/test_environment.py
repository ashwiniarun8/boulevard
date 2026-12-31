"""Check the research environment without running an experiment."""

import unittest
from pathlib import Path


class EnvironmentTests(unittest.TestCase):
    def test_local_package(self):
        import matter_of_time

        source = Path(__file__).resolve().parents[1] / "src"
        self.assertEqual(Path(matter_of_time.__file__).resolve().parent, source / "matter_of_time")

    def test_research_imports(self):
        import numpy, pandas, scipy.stats, matplotlib.pyplot, seaborn, sklearn, jupyterlab, ipykernel

    def test_survival_imports(self):
        from lifelines import CoxPHFitter, KaplanMeierFitter
        from lifelines.statistics import logrank_test
