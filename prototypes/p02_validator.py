# P02 - Unified Validator
#
# Combines completeness checking and reference graph analysis.
# This prototype uses mock equation data until P01's AST is ready.

from prototypes.p02_completeness_checker import (
    check_completeness
)

from prototypes.p02_reference_graph import (
    analyze_reference_graph
)

from prototypes.p02_validation_result import (
    create_validation_result
)


def _diagnostic_key(diagnostic):
    """
    Build a key used to identify duplicate diagnostics.
    """

    return (
        diagnostic.get("code"),
        diagnostic.get("severity"),
        diagnostic.get("message"),
        diagnostic.get("equation"),
        diagnostic.get("reference"),
        diagnostic.get("line"),
        diagnostic.get("column")
    )


def validate(equations, entry):
    """
    Run the available P02 validation checks.

    Checks:
    1. Reference completeness across all equations.
    2. Reference graph reachability from the entry equation.

    Returns:
        A standardized validation result.
    """

    completeness_result = check_completeness(equations)

    graph_result = analyze_reference_graph(
        equations,
        entry
    )

    all_diagnostics = (
        completeness_result["diagnostics"]
        + graph_result["diagnostics"]
    )

    diagnostics = []
    seen = set()

    for diagnostic in all_diagnostics:
        key = _diagnostic_key(diagnostic)

        if key not in seen:
            seen.add(key)
            diagnostics.append(diagnostic)

    has_warning_or_error = any(
        diagnostic["severity"] in {"warning", "error"}
        for diagnostic in diagnostics
    )

    if has_warning_or_error:
        status = "incomplete"
    else:
        status = "pending"

    return create_validation_result(
        status=status,
        diagnostics=diagnostics
    )


if __name__ == "__main__":
    equations = {
        "System": ["A"],
        "A": ["B"],
        "B": [],
        "Unused": []
    }

    result = validate(
        equations,
        entry="System"
    )

    print(result)