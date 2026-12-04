import unittest

from prototypes.p02_validation_result import (
    create_validation_result
)


class TestValidationResult(unittest.TestCase):

    def test_pending_result_without_diagnostics(self):
        result = create_validation_result("pending")

        self.assertEqual(result["status"], "pending")
        self.assertEqual(result["diagnostics"], [])

    def test_incomplete_result_with_diagnostics(self):
        diagnostic = {
            "code": "UNDEFINED_REFERENCE",
            "severity": "warning",
            "message": "Reference 'B' is not defined."
        }

        result = create_validation_result(
            "incomplete",
            [diagnostic]
        )

        self.assertEqual(result["status"], "incomplete")
        self.assertEqual(len(result["diagnostics"]), 1)
        self.assertEqual(
            result["diagnostics"][0]["code"],
            "UNDEFINED_REFERENCE"
        )

    def test_complete_status_is_supported(self):
        result = create_validation_result("complete")

        self.assertEqual(result["status"], "complete")

    def test_tuple_diagnostics_are_supported(self):
        diagnostic = {
            "code": "TEST_WARNING",
            "severity": "warning",
            "message": "Test message."
        }

        result = create_validation_result(
            "incomplete",
            (diagnostic,)
        )

        self.assertIsInstance(result["diagnostics"], list)
        self.assertEqual(len(result["diagnostics"]), 1)

    def test_invalid_status(self):
        with self.assertRaises(ValueError):
            create_validation_result("unknown")

    def test_invalid_diagnostics_container(self):
        with self.assertRaises(TypeError):
            create_validation_result(
                "pending",
                "not a list"
            )

    def test_invalid_diagnostic_item(self):
        with self.assertRaises(TypeError):
            create_validation_result(
                "incomplete",
                ["not a dictionary"]
            )

    def test_diagnostic_missing_required_fields(self):
        diagnostic = {
            "code": "TEST_WARNING"
        }

        with self.assertRaises(ValueError):
            create_validation_result(
                "incomplete",
                [diagnostic]
            )


if __name__ == "__main__":
    unittest.main()