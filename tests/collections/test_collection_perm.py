import unittest
from src.collections import Collection


class TestCollectionPerm(unittest.TestCase):

    def test_perm_empty(self):
        self.assertEqual(Collection.perm([]), [()])

    def test_perm_single_element(self):
        self.assertEqual(Collection.perm([1]), [(1,)])

    def test_perm_two_elements(self):
        self.assertEqual(
            Collection.perm([1, 2]),
            [(1, 2), (2, 1)]
        )

    def test_perm_three_elements_count(self):
        self.assertEqual(len(Collection.perm([1, 2, 3])), 6)

    def test_perm_generator(self):
        self.assertEqual(
            list(Collection.perm_gen([1, 2])),
            Collection.perm([1, 2])
        )

    def test_perm_does_not_modify_input(self):
        values = [1, 2, 3]
        Collection.perm(values)
        self.assertEqual(values, [1, 2, 3])
