import copy
import unittest

from prototypes.p02_sd_converter import convert_sd

from prototypes.p02_conversion_result import (
    create_conversion_result
)


class TestSDConverter(unittest.TestCase):

    def test_interaction_conversion(self):
        equations = {
            "System": {
                "kind": "interaction",
                "sender": "Client",
                "receiver": "Server",
                "message": "request"
            }
        }

        result = convert_sd(equations)

        message = result["equations"]["System"]

        self.assertEqual(result["status"], "converted")
        self.assertEqual(message["kind"], "sd_message")
        self.assertEqual(message["sender"], "Client")
        self.assertEqual(message["receiver"], "Server")
        self.assertEqual(message["message"], "request")

    def test_seq_preserves_order(self):
        equations = {
            "System": {
                "kind": "seq",
                "operands": [
                    {"kind": "interaction", "message": "first"},
                    {"kind": "interaction", "message": "second"}
                ]
            }
        }

        result = convert_sd(equations)

        sequence = result["equations"]["System"]

        self.assertEqual(sequence["kind"], "sd_seq")

        self.assertEqual(
            [
                item["message"]
                for item in sequence["operands"]
            ],
            ["first", "second"]
        )

    def test_strict_and_alias(self):
        for operator in ("strict", ">>"):

            with self.subTest(operator=operator):

                equations = {
                    "System": {
                        "kind": operator,
                        "operands": [
                            {"kind": "interaction", "message": "first"},
                            {"kind": "interaction", "message": "second"}
                        ]
                    }
                }

                result = convert_sd(equations)
                expression = result["equations"]["System"]

                self.assertEqual(expression["kind"], "sd_strict")
                self.assertEqual(
                    expression["source_operator"],
                    operator
                )

    def test_defined_reference_is_preserved(self):
        equations = {
            "System": {
                "kind": "ref",
                "target": "Payment"
            },
            "Payment": {
                "kind": "interaction",
                "message": "pay"
            }
        }

        result = convert_sd(equations)

        self.assertEqual(result["status"], "converted")

        self.assertEqual(
            result["equations"]["System"]["kind"],
            "ref"
        )

        self.assertEqual(
            result["equations"]["System"]["target"],
            "Payment"
        )

        self.assertEqual(result["diagnostics"], [])

    def test_undefined_reference_is_preserved_and_reported(self):
        equations = {
            "System": {
                "kind": "ref",
                "target": "Missing"
            }
        }

        result = convert_sd(equations)

        self.assertEqual(result["status"], "partial")

        self.assertEqual(
            result["equations"]["System"]["kind"],
            "ref"
        )

        self.assertEqual(
            result["equations"]["System"]["target"],
            "Missing"
        )

        diagnostic = result["diagnostics"][0]

        self.assertEqual(
            diagnostic["code"],
            "UNRESOLVED_REFERENCE"
        )

        self.assertEqual(
            diagnostic["severity"],
            "warning"
        )

        self.assertEqual(
            diagnostic["reference"],
            "Missing"
        )

    def test_alt_preserves_guards_and_adds_note(self):
        equations = {
            "System": {
                "kind": "alt",
                "operands": [
                    {
                        "guard": "success",
                        "expression": {
                            "kind": "interaction",
                            "message": "accept"
                        }
                    },
                    {
                        "guard": "failure",
                        "expression": {
                            "kind": "interaction",
                            "message": "reject"
                        }
                    }
                ]
            }
        }

        result = convert_sd(equations)

        alternative = result["equations"]["System"]

        self.assertEqual(alternative["kind"], "sd_alt")
        self.assertEqual(
            alternative["operands"][0]["guard"],
            "success"
        )
        self.assertEqual(
            alternative["operands"][0]["expression"]["kind"],
            "sd_message"
        )

        self.assertEqual(
            result["status"],
            "converted_with_notes"
        )

        self.assertEqual(
            result["diagnostics"][0]["code"],
            "SEMANTIC_REVIEW_REQUIRED"
        )

    def test_par_loop_and_opt_are_preserved(self):

        cases = [
            ("par", "sd_par"),
            ("loop", "sd_loop"),
            ("opt", "sd_opt")
        ]

        for source_kind, expected_kind in cases:

            with self.subTest(construct=source_kind):

                result = convert_sd({
                    "System": {
                        "kind": source_kind,
                        "operands": [
                            {"kind": "interaction", "message": "work"}
                        ],
                        "condition": "condition"
                    }
                })

                expression = result["equations"]["System"]

                self.assertEqual(
                    expression["kind"],
                    expected_kind
                )

                self.assertEqual(
                    expression["condition"],
                    "condition"
                )

                self.assertEqual(
                    result["status"],
                    "converted_with_notes"
                )

    def test_lowering_construct_is_preserved(self):
        equations = {
            "System": {
                "kind": "interrupt",
                "operands": [
                    {
                        "kind": "interaction",
                        "message": "work"
                    }
                ]
            }
        }

        result = convert_sd(equations)

        expression = result["equations"]["System"]

        self.assertEqual(
            expression["kind"],
            "unlowered_construct"
        )

        self.assertEqual(
            expression["source_kind"],
            "interrupt"
        )

        self.assertEqual(
            expression["operands"][0]["kind"],
            "sd_message"
        )

        self.assertEqual(result["status"], "partial")

        self.assertEqual(
            result["diagnostics"][0]["code"],
            "CONVERSION_LIMITATION"
        )

    def test_unknown_construct_is_preserved(self):
        equations = {
            "System": {
                "kind": "unknown_operator",
                "custom_attribute": "keep_me"
            }
        }

        result = convert_sd(equations)

        expression = result["equations"]["System"]

        self.assertEqual(
            expression["kind"],
            "unsupported_construct"
        )

        self.assertEqual(
            expression["source_kind"],
            "unknown_operator"
        )

        self.assertEqual(
            expression["custom_attribute"],
            "keep_me"
        )

        self.assertEqual(
            result["diagnostics"][0]["code"],
            "UNSUPPORTED_CONSTRUCT"
        )

    def test_nested_nodes_are_converted(self):
        equations = {
            "System": {
                "kind": "seq",
                "operands": [
                    {
                        "kind": "interaction",
                        "message": "start"
                    },
                    {
                        "kind": "alt",
                        "operands": [
                            {
                                "guard": "valid",
                                "expression": {
                                    "kind": "ref",
                                    "target": "Next"
                                }
                            }
                        ]
                    }
                ]
            },
            "Next": {
                "kind": "interaction",
                "message": "finish"
            }
        }

        result = convert_sd(equations)

        expression = result["equations"]["System"]

        self.assertEqual(expression["kind"], "sd_seq")
        self.assertEqual(
            expression["operands"][0]["kind"],
            "sd_message"
        )
        self.assertEqual(
            expression["operands"][1]["kind"],
            "sd_alt"
        )
        self.assertEqual(
            expression["operands"][1]["operands"][0]
            ["expression"]["kind"],
            "ref"
        )

    def test_original_input_is_not_modified(self):
        equations = {
            "System": {
                "kind": "seq",
                "operands": [
                    {"kind": "interaction", "message": "first"},
                    {"kind": "ref", "target": "Missing"}
                ]
            }
        }

        original = copy.deepcopy(equations)

        convert_sd(equations)

        self.assertEqual(equations, original)

    def test_multiple_equations(self):
        equations = {
            "System": {
                "kind": "ref",
                "target": "A"
            },
            "A": {
                "kind": "interaction",
                "message": "hello"
            }
        }

        result = convert_sd(equations)

        self.assertEqual(
            set(result["equations"].keys()),
            {"System", "A"}
        )

    def test_invalid_equations_type(self):
        with self.assertRaises(TypeError):
            convert_sd(["System"])

    def test_empty_equation_name(self):
        with self.assertRaises(ValueError):
            convert_sd({
                "": {"kind": "interaction"}
            })

    def test_invalid_expression_node_is_preserved(self):
        equations = {
            "System": "unexpected expression"
        }

        result = convert_sd(equations)

        self.assertEqual(result["status"], "partial")

        self.assertEqual(
            result["equations"]["System"]["kind"],
            "unsupported_construct"
        )

        self.assertEqual(
            result["diagnostics"][0]["code"],
            "INVALID_EXPRESSION_NODE"
        )

    def test_empty_equations(self):
        result = convert_sd({})

        self.assertEqual(result["status"], "converted")
        self.assertEqual(result["equations"], {})
        self.assertEqual(result["diagnostics"], [])
    def test_source_span_is_preserved_in_diagnostic(self):
        source_span = {
            "start_line": 3,
            "start_column": 5,
            "end_line": 3,
            "end_column": 12
        }

        equations = {
            "System": {
                "kind": "ref",
                "target": "Missing",
                "source_span": source_span
            }
        }

        result = convert_sd(equations)

        diagnostic = result["diagnostics"][0]

        self.assertEqual(
            diagnostic["code"],
            "UNRESOLVED_REFERENCE"
        )

        self.assertEqual(
            diagnostic["source_span"],
            source_span
        )

        self.assertEqual(diagnostic["line"], 3)
        self.assertEqual(diagnostic["column"], 5)


class TestConversionResult(unittest.TestCase):

    def test_create_converted_result(self):
        result = create_conversion_result(
            "converted",
            {"System": {"kind": "sd_message"}}
        )

        self.assertEqual(result["status"], "converted")
        self.assertIn("System", result["equations"])
        self.assertEqual(result["diagnostics"], [])

    def test_create_partial_result(self):
        diagnostic = {
            "code": "CONVERSION_LIMITATION",
            "severity": "warning",
            "message": "Conversion is incomplete."
        }

        result = create_conversion_result(
            "partial",
            {},
            [diagnostic]
        )

        self.assertEqual(result["status"], "partial")
        self.assertEqual(len(result["diagnostics"]), 1)

    def test_invalid_conversion_status(self):
        with self.assertRaises(ValueError):
            create_conversion_result(
                "unknown",
                {}
            )

    def test_invalid_equations(self):
        with self.assertRaises(TypeError):
            create_conversion_result(
                "converted",
                []
            )

    def test_invalid_diagnostic_item(self):
        with self.assertRaises(TypeError):
            create_conversion_result(
                "partial",
                {},
                ["invalid"]
            )

    def test_diagnostic_missing_fields(self):
        with self.assertRaises(ValueError):
            create_conversion_result(
                "partial",
                {},
                [{"code": "TEST"}]
            )


if __name__ == "__main__":
    unittest.main()