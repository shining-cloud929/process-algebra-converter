# P02 - Sequence Diagram Converter
#
# Converts Process Algebra prototype expressions into an
# SD-oriented Process Algebra intermediate representation.
#
# This is a prototype adapter. It does not yet consume P01's
# final shared AST.
#
# The original input equations are never modified.

import copy

from prototypes.p02_diagnostics import create_diagnostic

from prototypes.p02_sd_rules import (
    classify_sd_construct
)

from prototypes.p02_conversion_result import (
    create_conversion_result
)


DIRECT_KIND_MAP = {
    "interaction": "sd_message",
    "ref": "ref",
    "seq": "sd_seq",
    "strict": "sd_strict",
    ">>": "sd_strict"
}


CHILD_FIELDS = {
    "operands",
    "branches",
    "body",
    "continuation",
    "left",
    "right",
    "expression"
}


def _span_value(source_span, field):
    """
    Read a SourceSpan field from either a dictionary
    or an object with matching attributes.
    """

    if source_span is None:
        return None

    if isinstance(source_span, dict):
        return source_span.get(field)

    return getattr(source_span, field, None)


def _make_diagnostic(
    code,
    severity,
    message,
    equation,
    node
):
    source_span = node.get("source_span")

    line = node.get("line")
    column = node.get("column")

    if source_span is not None:
        line = _span_value(
            source_span,
            "start_line"
        )

        column = _span_value(
            source_span,
            "start_column"
        )

    return create_diagnostic(
        code=code,
        severity=severity,
        message=message,
        equation=equation,
        reference=node.get("target"),
        line=line,
        column=column,
        source_span=source_span
    )
    return create_diagnostic(
        code=code,
        severity=severity,
        message=message,
        equation=equation,
        reference=node.get("target"),
        line=node.get("line"),
        column=node.get("column")
    )


def _convert_nested(value, equation, defined_equations, diagnostics):
    """
    Convert nested expression nodes without changing unrelated attributes.
    """

    if isinstance(value, dict):

        if "kind" in value:
            return _convert_node(
                value,
                equation,
                defined_equations,
                diagnostics
            )

        result = {}

        for key, item in value.items():

            if key == "metadata":
                result[key] = copy.deepcopy(item)

            else:
                result[key] = _convert_nested(
                    item,
                    equation,
                    defined_equations,
                    diagnostics
                )

        return result

    if isinstance(value, list):
        return [
            _convert_nested(
                item,
                equation,
                defined_equations,
                diagnostics
            )
            for item in value
        ]

    if isinstance(value, tuple):
        return tuple(
            _convert_nested(
                item,
                equation,
                defined_equations,
                diagnostics
            )
            for item in value
        )

    return copy.deepcopy(value)


def _convert_node(
    node,
    equation,
    defined_equations,
    diagnostics
):
    """
    Convert one expression node.

    Constructs requiring unsupported transformations are retained
    explicitly instead of being deleted.
    """

    if not isinstance(node, dict):

        diagnostics.append(
            create_diagnostic(
                code="INVALID_EXPRESSION_NODE",
                severity="warning",
                message=(
                    "Expression node is not a dictionary. "
                    "The original value was preserved."
                ),
                equation=equation
            )
        )

        return {
            "kind": "unsupported_construct",
            "source": copy.deepcopy(node)
        }

    source_kind = node.get("kind")

    if not isinstance(source_kind, str) or not source_kind:

        diagnostics.append(
            _make_diagnostic(
                code="MISSING_CONSTRUCT_KIND",
                severity="warning",
                message="Expression node has no valid construct kind.",
                equation=equation,
                node=node
            )
        )

        return {
            "kind": "unsupported_construct",
            "source": copy.deepcopy(node)
        }

    # First copy all fields and recursively convert child expressions.
    converted = {}

    for key, value in node.items():

        if key in CHILD_FIELDS:
            converted[key] = _convert_nested(
                value,
                equation,
                defined_equations,
                diagnostics
            )

        elif key == "metadata":
            converted[key] = copy.deepcopy(value)

        else:
            converted[key] = copy.deepcopy(value)

    classification = classify_sd_construct(source_kind)
    rule_status = classification["status"]

    # 1. Constructs with direct structural mappings.
    if rule_status == "direct_candidate":

        converted["kind"] = DIRECT_KIND_MAP[source_kind]

        if source_kind in {"strict", ">>"}:
            converted["source_operator"] = source_kind

        # References must remain references.
        if source_kind == "ref":

            target = node.get("target")

            if not isinstance(target, str) or target not in defined_equations:

                diagnostics.append(
                    _make_diagnostic(
                        code="UNRESOLVED_REFERENCE",
                        severity="warning",
                        message=(
                            f"Reference target '{target}' in equation "
                            f"'{equation}' is not defined. "
                            "The reference was preserved."
                        ),
                        equation=equation,
                        node=node
                    )
                )

        return converted

    # 2. Constructs that can be structurally preserved,
    #    but still require semantic review.
    if rule_status == "semantic_review":

        converted["kind"] = f"sd_{source_kind}"

        diagnostics.append(
            _make_diagnostic(
                code="SEMANTIC_REVIEW_REQUIRED",
                severity="info",
                message=(
                    f"Construct '{source_kind}' was preserved in the "
                    f"SD representation. {classification['message']}"
                ),
                equation=equation,
                node=node
            )
        )

        return converted

    # 3. Constructs that need semantic lowering.
    #    Keep their information rather than deleting them.
    if rule_status == "requires_lowering":

        converted["kind"] = "unlowered_construct"
        converted["source_kind"] = source_kind

        diagnostics.append(
            _make_diagnostic(
                code="CONVERSION_LIMITATION",
                severity="warning",
                message=(
                    f"Construct '{source_kind}' has not been lowered. "
                    f"{classification['message']} "
                    "The construct was preserved."
                ),
                equation=equation,
                node=node
            )
        )

        return converted

    # 4. Unknown constructs are also preserved explicitly.
    converted["kind"] = "unsupported_construct"
    converted["source_kind"] = source_kind

    diagnostics.append(
        _make_diagnostic(
            code="UNSUPPORTED_CONSTRUCT",
            severity="warning",
            message=(
                f"Construct '{source_kind}' is not supported "
                "by the current SD conversion rules. "
                "The construct was preserved."
            ),
            equation=equation,
            node=node
        )
    )

    return converted


def convert_sd(equations):
    """
    Convert an equation dictionary into an SD-oriented representation.

    Input:
        {
            "System": {
                "kind": "seq",
                "operands": [...]
            }
        }

    Output:
        {
            "status": "converted | converted_with_notes | partial",
            "equations": {...},
            "diagnostics": [...]
        }

    References are never expanded.
    Undefined references are preserved and reported.
    The original equations are never modified.
    """

    if not isinstance(equations, dict):
        raise TypeError(
            "Equations must be provided as a dictionary."
        )

    for equation_name in equations:

        if not isinstance(equation_name, str) or not equation_name:
            raise ValueError(
                "Equation names must be non-empty strings."
            )

    defined_equations = set(equations.keys())

    converted_equations = {}
    diagnostics = []

    for equation_name, expression in equations.items():

        converted_equations[equation_name] = _convert_node(
            expression,
            equation_name,
            defined_equations,
            diagnostics
        )

    has_warning_or_error = any(
        diagnostic["severity"] in {"warning", "error"}
        for diagnostic in diagnostics
    )

    has_info = any(
        diagnostic["severity"] == "info"
        for diagnostic in diagnostics
    )

    if has_warning_or_error:
        status = "partial"

    elif has_info:
        status = "converted_with_notes"

    else:
        status = "converted"

    return create_conversion_result(
        status=status,
        equations=converted_equations,
        diagnostics=diagnostics
    )


if __name__ == "__main__":
    equations = {
        "System": {
            "kind": "seq",
            "operands": [
                {
                    "kind": "interaction",
                    "sender": "Client",
                    "receiver": "Server",
                    "message": "request"
                },
                {
                    "kind": "ref",
                    "target": "Auth"
                }
            ]
        },
        "Auth": {
            "kind": "interaction",
            "sender": "Server",
            "receiver": "Database",
            "message": "verify"
        }
    }

    result = convert_sd(equations)

    print(result)