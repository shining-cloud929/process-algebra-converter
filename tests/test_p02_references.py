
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


    def test_multiple_undefined_references(self):
        equations = {
            "System": ["A", "B", "C"],
            "A": []
        }

        result = find_undefined_references(equations)

        self.assertEqual(len(result), 2)

        missing = {warning["reference"] for warning in result}

        self.assertEqual(missing, {"B", "C"})

    def test_same_missing_reference_in_two_equations(self):
        equations = {
            "A": ["Missing"],
            "B": ["Missing"]
        }

        result = find_undefined_references(equations)

        self.assertEqual(len(result), 2)

        equations_with_warning = {
            warning["equation"] for warning in result
        }

        self.assertEqual(
            equations_with_warning,
            {"A", "B"}
        )

    def test_warning_message(self):
        equations = {
            "System": ["Payment"]
        }

        result = find_undefined_references(equations)

        self.assertEqual(len(result), 1)

        message = result[0]["message"]

        self.assertIn("Payment", message)
        self.assertIn("System", message)
        self.assertIn("not defined", message)


if __name__ == "__main__":
    unittest.main()
