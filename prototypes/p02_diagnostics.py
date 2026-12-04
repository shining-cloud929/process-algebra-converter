# P02 - Shared Diagnostic Format
#
# Provides a consistent dictionary format for P02 diagnostics.
# Supports the shared SourceSpan interface proposed by P01.


VALID_SEVERITIES = {
    "error",
    "warning",
    "info"
}


def create_diagnostic(
    code,
    severity,
    message,
    equation=None,
    reference=None,
    line=None,
    column=None,
    source_span=None
):
    """
    Create a diagnostic dictionary with a consistent structure.

    source_span:
        None, or a SourceSpan representation supplied by the caller.

    line and column:
        Legacy compatibility fields. New AST integration should
        use source_span instead.
    """

    if severity not in VALID_SEVERITIES:
        raise ValueError(
            f"Invalid diagnostic severity: {severity}"
        )

    if not code:
        raise ValueError("Diagnostic code must not be empty.")

    if not message:
        raise ValueError("Diagnostic message must not be empty.")

    return {
        "code": code,
        "severity": severity,
        "message": message,
        "equation": equation,
        "reference": reference,
        "line": line,
        "column": column,
        "source_span": source_span
    }


if __name__ == "__main__":
    example_span = {
        "start_line": 1,
        "start_column": 3,
        "end_line": 1,
        "end_column": 12
    }

    result = create_diagnostic(
        code="UNDEFINED_REFERENCE",
        severity="warning",
        message="Reference 'A' is not defined.",
        equation="System",
        reference="A",
        source_span=example_span
    )

    print(result)