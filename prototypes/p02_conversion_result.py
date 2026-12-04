# P02 - Shared Conversion Result
#
# Provides a consistent result format for conversion modules.


CONVERSION_STATUSES = {
    "converted",
    "converted_with_notes",
    "partial"
}


def create_conversion_result(
    status,
    equations,
    diagnostics=None
):
    """
    Create a standardized conversion result.

    Status meanings:
    - converted: Converted without reported limitations.
    - converted_with_notes: Converted with informational notes.
    - partial: One or more conversion limitations were found.
    """

    if not isinstance(status, str) or status not in CONVERSION_STATUSES:
        raise ValueError(
            f"Invalid conversion status: {status}"
        )

    if not isinstance(equations, dict):
        raise TypeError(
            "Converted equations must be a dictionary."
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

        if not required_fields.issubset(diagnostic):
            raise ValueError(
                "Diagnostic is missing required fields."
            )

    return {
        "status": status,
        "equations": equations,
        "diagnostics": normalized_diagnostics
    }