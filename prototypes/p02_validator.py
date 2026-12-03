# P02 - Unified Validator
#
# Combines completeness checking and optional reference graph analysis.
# The final input will be ProcessAlgebraProgram after AST integration.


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


def validate(equations, entry=None):
    """
    Run the available P02 validation checks.

    Checks:
    1. Reference completeness across all equations.
    2. Reference graph reachability when an entry is provided.

    If entry is None, reachability analysis is skipped.
    Reference completeness is still checked across all equations.
    """

    # Always inspect references in every defined equation.
    completeness_result = check_completeness(equations)

    all_diagnostics = list(
        completeness_result["diagnostics"]
    )

    # Only run entry-based graph analysis when entry is provided.
    if entry is not None:
        graph_result = analyze_reference_graph(
            equations,
            entry
        )

        all_diagnostics.extend(
            graph_result["diagnostics"]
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
        "A": ["Missing"],
        "B": []
    }

    # No entry is supplied, but all references are still checked.
    result = validate(equations, entry=None)

    print(result)