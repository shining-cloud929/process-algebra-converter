# P02 - Shared Diagnostic Format
#
# Provides a consistent dictionary format for P02 diagnostics.
# This module does not perform validation by itself.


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
    column=None
):
    """
    Create a diagnostic dictionary with a consistent structure.

    Optional fields are kept as None when they are unavailable.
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
        "column": column
    }