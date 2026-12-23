from unittest import TestCase
from lab.dataset import load
from lab.features import features
import numpy as np


class FeatureTests(TestCase):
    def test_features(self):
        d = load()

        from lab.geometry import neighborhoods

        graph = neighborhoods(d, 250)
        self.assertEqual((graph != graph.T).nnz, 0)
        self.assertTrue((graph.diagonal() == 1).all())
