import unittest
from src.collections import Collection


class TestCollectionPset(unittest.TestCase):

    def test_pset_empty(self):
        self.assertEqual(Collection.pset([]), [[]])

    def test_pset_single_element(self):
        self.assertEqual(Collection.pset([1]), [[], [1]])

    def test_pset_two_elements(self):
        self.assertEqual(
            Collection.pset([1, 2]),
            [[], [1], [2], [1, 2]]
        )

    def test_pset_three_elements_count(self):
        self.assertEqual(len(Collection.pset([1, 2, 3])), 8)

    def test_pset_generator(self):
        self.assertEqual(
            list(Collection.pset_gen([1, 2])),
            Collection.pset([1, 2])
        )

    def test_pset_does_not_modify_input(self):
        values = [1, 2, 3]
        Collection.pset(values)
        self.assertEqual(values, [1, 2, 3])
