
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
        self.assertEqual(
            result["diagnostics"][0]["reference"],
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


if __name__ == "__main__":
    unittest.main()
