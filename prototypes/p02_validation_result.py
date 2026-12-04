# P02 - Shared Validation Result
#
# Provides a consistent result format for validation modules.
# This module does not perform validation by itself.


VALIDATION_STATUSES = {
    "complete",
    "incomplete",
    "pending"
}


def create_validation_result(status, diagnostics=None):
    """
    Create a standardized validation result.

    Status meanings:
    - complete: Required validation checks passed.
    - incomplete: Known incompleteness was found.
    - pending: More validation is needed before confirming completeness.
    """

    if not isinstance(status, str) or status not in VALIDATION_STATUSES:
        raise ValueError(
            f"Invalid validation status: {status}"
        )

    if diagnostics is None:
        diagnostics = []

    if not isinstance(diagnostics, (list, tuple)):
        raise TypeError(
            "Diagnostics must be a list or tuple."
        )

    normalized_diagnostics = list(diagnostics)

    for diagnostic in normalized_diagnostics:
        if not isinstance(diagnostic, dict):
            raise TypeError(
                "Each diagnostic must be a dictionary."
            )

        required_fields = {
            "code",
            "severity",
            "message"
        }

        if not required_fields.issubset(diagnostic.keys()):
            raise ValueError(
                "Diagnostic is missing required fields."
            )

    return {
        "status": status,
        "diagnostics": normalized_diagnostics
    }