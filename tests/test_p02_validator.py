import unittest

from prototypes.p02_validator import validate


class TestUnifiedValidator(unittest.TestCase):

    def test_all_references_defined(self):
        equations = {
            "System": ["A"],
            "A": ["B"],
            "B": []
        }

        result = validate(equations, "System")

        self.assertEqual(result["status"], "pending")
        self.assertEqual(result["diagnostics"], [])

    def test_reachable_undefined_reference(self):
        equations = {
            "System": ["A"],
            "A": ["Missing"]
        }

        result = validate(equations, "System")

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
            "Missing"
        )

    def test_duplicate_diagnostics_are_removed(self):
        equations = {
            "System": ["A"],
            "A": ["Missing"]
        }

        result = validate(equations, "System")

        undefined_diagnostics = [
            diagnostic
            for diagnostic in result["diagnostics"]
            if diagnostic["code"] == "UNDEFINED_REFERENCE"
        ]

        self.assertEqual(len(undefined_diagnostics), 1)

    def test_undefined_reference_in_unreachable_equation(self):
        equations = {
            "System": ["A"],
            "A": [],
            "Unused": ["Missing"]
        }

        result = validate(equations, "System")

        self.assertEqual(result["status"], "incomplete")

        codes = {
            diagnostic["code"]
            for diagnostic in result["diagnostics"]
        }

        self.assertIn("UNDEFINED_REFERENCE", codes)
        self.assertIn("UNREACHABLE_EQUATION", codes)

        self.assertEqual(len(result["diagnostics"]), 2)

    def test_unreachable_equation_only(self):
        equations = {
            "System": [],
            "Unused": []
        }

        result = validate(equations, "System")

        self.assertEqual(result["status"], "pending")
        self.assertEqual(len(result["diagnostics"]), 1)

        diagnostic = result["diagnostics"][0]

        self.assertEqual(
            diagnostic["code"],
            "UNREACHABLE_EQUATION"
        )
        self.assertEqual(
            diagnostic["severity"],
            "info"
        )

    def test_missing_entry_equation(self):
        equations = {
            "A": []
        }

        result = validate(equations, "System")

        self.assertEqual(result["status"], "incomplete")
        self.assertEqual(len(result["diagnostics"]), 1)

        diagnostic = result["diagnostics"][0]

        self.assertEqual(
            diagnostic["code"],
            "UNDEFINED_ENTRY_EQUATION"
        )
        self.assertEqual(
            diagnostic["severity"],
            "warning"
        )

    def test_mutual_recursion(self):
        equations = {
            "A": ["B"],
            "B": ["A"]
        }

        result = validate(equations, "A")

        self.assertEqual(result["status"], "pending")
        self.assertEqual(result["diagnostics"], [])

    def test_multiple_undefined_references(self):
        equations = {
            "System": ["MissingA", "MissingB"]
        }

        result = validate(equations, "System")

        self.assertEqual(result["status"], "incomplete")

        missing = {
            diagnostic["reference"]
            for diagnostic in result["diagnostics"]
            if diagnostic["code"] == "UNDEFINED_REFERENCE"
        }

        self.assertEqual(
            missing,
            {"MissingA", "MissingB"}
        )

        self.assertEqual(len(result["diagnostics"]), 2)
    def test_no_entry_still_checks_undefined_references(self):
        equations = {
            "A": ["Missing"],
            "B": []
        }

        result = validate(
            equations,
            entry=None
        )

        self.assertEqual(result["status"], "incomplete")
        self.assertEqual(len(result["diagnostics"]), 1)

        diagnostic = result["diagnostics"][0]

        self.assertEqual(
            diagnostic["code"],
            "UNDEFINED_REFERENCE"
        )

        self.assertEqual(
            diagnostic["reference"],
            "Missing"
        )

    def test_no_entry_with_defined_references(self):
        equations = {
            "A": ["B"],
            "B": []
        }

        result = validate(
            equations,
            entry=None
        )

        self.assertEqual(result["status"], "pending")
        self.assertEqual(result["diagnostics"], [])


if __name__ == "__main__":
    unittest.main()