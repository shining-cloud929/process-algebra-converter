import unittest

from prototypes.p02_completeness_checker import (
    check_completeness
)


class TestCompletenessChecker(unittest.TestCase):

    def test_incomplete_reference(self):
        equations = {
            "System": ["A"],
            "A": ["B"]
        }

        result = check_completeness(equations)

        self.assertEqual(result["status"], "incomplete")
        self.assertEqual(len(result["diagnostics"]), 1)

        diagnostic = result["diagnostics"][0]

        self.assertEqual(
            diagnostic["code"],
            "UNDEFINED_REFERENCE"
        )
        self.assertEqual(
            diagnostic["severity"],
            "warning"
        )
        self.assertEqual(
            diagnostic["reference"],
            "B"
        )

    def test_all_references_defined(self):
        equations = {
            "System": ["A"],
            "A": []
        }

        result = check_completeness(equations)

        self.assertEqual(result["status"], "pending")
        self.assertEqual(result["diagnostics"], [])

    def test_multiple_undefined_references(self):
        equations = {
            "System": ["A", "B", "C"],
            "A": [],
            "B": []
        }

        result = check_completeness(equations)

        self.assertEqual(result["status"], "incomplete")
        self.assertEqual(len(result["diagnostics"]), 1)

        self.assertEqual(
            result["diagnostics"][0]["reference"],
            "C"
        )

    def test_recursive_reference(self):
        equations = {
            "System": ["A"],
            "A": ["A"]
        }

        result = check_completeness(equations)

        self.assertEqual(result["status"], "pending")
        self.assertEqual(result["diagnostics"], [])

    def test_empty_equations(self):
        equations = {}

        result = check_completeness(equations)

        self.assertEqual(result["status"], "pending")
        self.assertEqual(result["diagnostics"], [])

    def test_undefined_reference_in_unreachable_equation(self):
        equations = {
            "System": ["A"],
            "A": [],
            "Unused": ["Missing"]
        }

        result = check_completeness(equations)

        self.assertEqual(result["status"], "incomplete")
        self.assertEqual(len(result["diagnostics"]), 1)

        self.assertEqual(
            result["diagnostics"][0]["equation"],
            "Unused"
        )

        self.assertEqual(
            result["diagnostics"][0]["reference"],
            "Missing"
        )


if __name__ == "__main__":
    unittest.main()