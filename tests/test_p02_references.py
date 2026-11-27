
import unittest

from prototypes.p02_reference_resolution import (
    find_undefined_references
)


class TestReferenceResolution(unittest.TestCase):

    def test_no_references(self):
        equations = {"A": []}
        result = find_undefined_references(equations)
        self.assertEqual(result, [])

    def test_defined_reference(self):
        equations = {
            "A": ["B"],
            "B": []
        }
        result = find_undefined_references(equations)
        self.assertEqual(result, [])

    def test_undefined_reference(self):
        equations = {"A": ["B"]}
        result = find_undefined_references(equations)

        self.assertEqual(len(result), 1)
        self.assertEqual(
            result[0]["code"],
            "UNDEFINED_REFERENCE"
        )
        self.assertEqual(result[0]["reference"], "B")

    def test_recursive_reference(self):
        equations = {"A": ["A"]}
        result = find_undefined_references(equations)
        self.assertEqual(result, [])

    def test_mutual_recursion(self):
        equations = {
            "A": ["B"],
            "B": ["A"]
        }
        result = find_undefined_references(equations)
        self.assertEqual(result, [])


if __name__ == "__main__":
    unittest.main()
