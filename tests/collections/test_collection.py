import unittest
from src.collections import Collection


class TestCollection(unittest.TestCase):

    def test_contains_existing_element(self):
        self.assertEqual(Collection.contains([1, 2, 3], 2), 1)

    def test_contains_repeated_element(self):
        self.assertEqual(Collection.contains([1, 2, 2, 3, 2], 2), 3)

    def test_contains_missing_element(self):
        self.assertEqual(Collection.contains([1, 2, 3], 5), 0)

    def test_contains_empty_collection(self):
        self.assertEqual(Collection.contains([], 1), 0)

    def test_zip_equal_collections(self):
        self.assertEqual(
            Collection.zip([1, 2, 3], ["a", "b", "c"]),
            [(1, "a"), (2, "b"), (3, "c")]
        )

    def test_zip_different_lengths(self):
        self.assertEqual(
            Collection.zip([1, 2, 3], ["a", "b"]),
            [(1, "a"), (2, "b")]
        )
