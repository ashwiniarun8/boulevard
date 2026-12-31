import unittest
from pathlib import Path
import numpy as np
from matter_of_time.analysis import read,prepare,analyse,TIME,STATUS


@unittest.skipUnless(Path('data/raw/source.zip').exists(),'Requires original local Kaggle archive')
class Survival(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.raw,_=read('data/raw/source.zip')
        cls.d=prepare(cls.raw)

    def test_endpoint(self):
        d=self.d
        self.assertEqual((len(d),d.event.sum()),(1978,1144))
        self.assertTrue((d.event==d[STATUS].eq('Deceased')).all())
        self.assertTrue((d[TIME]>0).all())

    def test_rejection(self):
        for col,value in [(STATUS,'unknown'),(TIME,-1)]:
            with self.assertRaises(ValueError):
                prepare(self.raw.assign(**{col:value}))

    def test_estimators(self):
        curves,test,x,model,ph=analyse(self.d)
        km=curves['Overall']
        table=km.event_table
        manual=(1-table.observed/table.at_risk).cumprod()
        np.testing.assert_allclose(manual,km.survival_function_.iloc[:,0])
        self.assertTrue((np.diff(manual)<=0).all())
        self.assertAlmostEqual(test.test_statistic,4.583119,places=5)
        self.assertEqual(len(x),1833)
        np.testing.assert_allclose(np.exp(model.params_),model.hazard_ratios_)
        self.assertLess(ph.loc['ER_positive','p'],.001)
