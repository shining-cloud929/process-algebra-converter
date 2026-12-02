# P02 - Completeness Checker
#
# Checks whether referenced equations are defined.
# This prototype uses mock equation data until P01's AST is ready.

from prototypes.p02_reference_resolution import (
    find_undefined_references
)

from prototypes.p02_validation_result import (
    create_validation_result
)


def check_completeness(equations):
    """
    Check whether all equation references are defined.

    Returns:
        A standardized validation result.

    Note:
        This prototype only checks reference completeness.
        It does not certify the complete behavior of the system.
    """

    diagnostics = find_undefined_references(equations)

    if diagnostics:
        status = "incomplete"
    else:
        status = "pending"

    return create_validation_result(
        status=status,
        diagnostics=diagnostics
    )


if __name__ == "__main__":
    equations = {
        "System": ["A", "B"],
        "A": [],
        "B": ["C"]
    }

    result = check_completeness(equations)
    print(result)