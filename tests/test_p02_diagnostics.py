import unittest

from prototypes.p02_diagnostics import create_diagnostic


class TestDiagnostics(unittest.TestCase):

    def test_create_basic_diagnostic(self):
        result = create_diagnostic(
            code="UNDEFINED_REFERENCE",
            severity="warning",
            message="Reference 'B' is not defined."
        )

        self.assertEqual(
            result["code"],
            "UNDEFINED_REFERENCE"
        )
        self.assertEqual(result["severity"], "warning")
        self.assertEqual(
            result["message"],
            "Reference 'B' is not defined."
        )

    def test_optional_fields_default_to_none(self):
        result = create_diagnostic(
            code="UNDEFINED_REFERENCE",
            severity="warning",
            message="Reference 'B' is not defined."
        )

        self.assertIsNone(result["equation"])
        self.assertIsNone(result["reference"])
        self.assertIsNone(result["line"])
        self.assertIsNone(result["column"])

    def test_create_diagnostic_with_source_information(self):
        result = create_diagnostic(
            code="UNDEFINED_REFERENCE",
            severity="warning",
            message="Reference 'B' is not defined.",
            equation="System",
            reference="B",
            line=3,
            column=8
        )

        self.assertEqual(result["equation"], "System")
        self.assertEqual(result["reference"], "B")
        self.assertEqual(result["line"], 3)
        self.assertEqual(result["column"], 8)

    def test_invalid_severity(self):
        with self.assertRaises(ValueError):
            create_diagnostic(
                code="TEST_ERROR",
                severity="critical",
                message="Invalid severity."
            )

    def test_empty_code(self):
        with self.assertRaises(ValueError):
            create_diagnostic(
                code="",
                severity="warning",
                message="Missing code."
            )

    def test_empty_message(self):
        with self.assertRaises(ValueError):
            create_diagnostic(
                code="TEST_WARNING",
                severity="warning",
                message=""
            )


if __name__ == "__main__":
    unittest.main()