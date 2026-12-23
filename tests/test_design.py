from unittest import TestCase
import numpy as np
from lab.design import greedy, coverage


class DesignTests(TestCase):
    def test_small_system(self):

        from scipy.sparse import csr_matrix

        graph = csr_matrix([[1, 1, 0], [1, 1, 0], [0, 0, 1]])
        w = np.array([3.0, 4.0, 1.0])
        picked = greedy(graph, w, 2)
        self.assertEqual(picked, [0, 2])
        self.assertEqual(coverage(graph, w, picked), (100, 3))
        self.assertEqual(coverage(graph, w, [0, 1]), (87.5, 2))
