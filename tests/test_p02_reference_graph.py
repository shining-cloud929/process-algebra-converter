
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

        self.assertEqual(
            result["reachable"],
            ["A", "B", "System"]
        )
        self.assertEqual(
            result["missing_references"], []
        )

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
            result["missing_references"],
            []
        )

    def test_missing_entry(self):
        equations = {
            "A": []
        }

        result = analyze_reference_graph(
            equations, "System"
        )

        self.assertFalse(result["entry_defined"])


if __name__ == "__main__":
    unittest.main()
