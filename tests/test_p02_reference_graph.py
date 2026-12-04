import unittest

from prototypes.p02_reference_graph import (
    analyze_reference_graph
)


class TestReferenceGraph(unittest.TestCase):

    def test_simple_chain(self):
        equations = {
            "System": ["A"],
            "A": ["B"],
            "B": []
        }

        result = analyze_reference_graph(
            equations, "System"
        )

        self.assertTrue(result["entry_defined"])

        self.assertEqual(
            result["reachable"],
            ["A", "B", "System"]
        )

        self.assertEqual(result["unreachable"], [])
        self.assertEqual(result["missing_references"], [])
        self.assertEqual(result["diagnostics"], [])

    def test_undefined_reference(self):
        equations = {
            "System": ["A"],
            "A": ["Missing"]
        }

        result = analyze_reference_graph(
            equations, "System"
        )

        self.assertEqual(
            result["missing_references"],
            ["Missing"]
        )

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

        self.assertEqual(diagnostic["equation"], "A")
        self.assertEqual(diagnostic["reference"], "Missing")

    def test_recursive_reference(self):
        equations = {
            "System": ["System"]
        }

        result = analyze_reference_graph(
            equations, "System"
        )

        self.assertEqual(
            result["reachable"],
            ["System"]
        )

        self.assertEqual(result["unreachable"], [])

    def test_mutual_recursion(self):
        equations = {
            "A": ["B"],
            "B": ["A"]
        }

        result = analyze_reference_graph(
            equations, "A"
        )

        self.assertEqual(
            result["reachable"],
            ["A", "B"]
        )

    def test_unreachable_equation(self):
        equations = {
            "System": ["A"],
            "A": [],
            "Unused": ["Missing"]
        }

        result = analyze_reference_graph(
            equations, "System"
        )

        self.assertEqual(
            result["reachable"],
            ["A", "System"]
        )

        self.assertEqual(
            result["unreachable"],
            ["Unused"]
        )

        # The graph only checks missing references in reachable equations.
        self.assertEqual(
            result["missing_references"],
            []
        )

        diagnostic = result["diagnostics"][0]

        self.assertEqual(
            diagnostic["code"],
            "UNREACHABLE_EQUATION"
        )

        self.assertEqual(
            diagnostic["severity"],
            "info"
        )

    def test_missing_entry(self):
        equations = {
            "A": []
        }

        result = analyze_reference_graph(
            equations, "System"
        )

        self.assertFalse(result["entry_defined"])
        self.assertEqual(result["reachable"], [])
        self.assertEqual(result["unreachable"], [])

        self.assertEqual(len(result["diagnostics"]), 1)

        self.assertEqual(
            result["diagnostics"][0]["code"],
            "UNDEFINED_ENTRY_EQUATION"
        )

        self.assertEqual(
            result["diagnostics"][0]["severity"],
            "warning"
        )

    def test_multiple_missing_references(self):
        equations = {
            "System": ["MissingA", "MissingB"]
        }

        result = analyze_reference_graph(
            equations, "System"
        )

        self.assertEqual(
            result["missing_references"],
            ["MissingA", "MissingB"]
        )

        self.assertEqual(len(result["diagnostics"]), 2)

    def test_multiple_unreachable_equations(self):
        equations = {
            "System": [],
            "UnusedA": [],
            "UnusedB": []
        }

        result = analyze_reference_graph(
            equations, "System"
        )

        self.assertEqual(
            result["unreachable"],
            ["UnusedA", "UnusedB"]
        )

        self.assertEqual(len(result["diagnostics"]), 2)

        for diagnostic in result["diagnostics"]:
            self.assertEqual(
                diagnostic["code"],
                "UNREACHABLE_EQUATION"
            )

            self.assertEqual(
                diagnostic["severity"],
                "info"
            )
    def test_no_entry_skips_reachability_analysis(self):
        equations = {
            "A": ["B"],
            "B": [],
            "Unused": []
        }

        result = analyze_reference_graph(
            equations,
            entry=None
        )

        self.assertFalse(result["analysis_performed"])
        self.assertIsNone(result["entry_defined"])

        self.assertEqual(result["reachable"], [])
        self.assertEqual(result["unreachable"], [])
        self.assertEqual(result["missing_references"], [])
        self.assertEqual(result["diagnostics"], [])


if __name__ == "__main__":
    unittest.main()