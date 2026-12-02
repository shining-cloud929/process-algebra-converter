# P02 - Reference Graph Analysis
#
# Analyze references between equations.
# This prototype uses mock data until the shared AST is ready.

from prototypes.p02_diagnostics import create_diagnostic


def analyze_reference_graph(equations, entry):
    """
    Analyze the equation reference graph starting from an entry equation.

    Returns:
        A dictionary containing:
        - entry_defined
        - reachable
        - unreachable
        - missing_references
        - diagnostics

    Notes:
        Only references reachable from the entry equation are included
        in this graph's missing_references.

        The Completeness Checker separately checks all equations.
    """

    if entry not in equations:
        diagnostic = create_diagnostic(
            code="UNDEFINED_ENTRY_EQUATION",
            severity="warning",
            message=(
                f"Entry equation '{entry}' is not defined."
            ),
            equation=entry
        )

        return {
            "entry_defined": False,
            "reachable": [],
            "unreachable": [],
            "missing_references": [],
            "diagnostics": [diagnostic]
        }

    visited = set()
    missing = set()
    missing_pairs = set()
    stack = [entry]

    while stack:
        current = stack.pop()

        if current in visited:
            continue

        visited.add(current)

        for target in equations[current]:

            if target not in equations:
                missing.add(target)
                missing_pairs.add((current, target))

            elif target not in visited:
                stack.append(target)

    reachable = sorted(visited)

    unreachable = sorted(
        set(equations.keys()) - visited
    )

    missing_references = sorted(missing)

    diagnostics = []

    # Report undefined references found in the reachable graph.
    for equation_name, reference in sorted(missing_pairs):
        diagnostics.append(
            create_diagnostic(
                code="UNDEFINED_REFERENCE",
                severity="warning",
                message=(
                    f"Reference '{reference}' used in equation "
                    f"'{equation_name}' is not defined."
                ),
                equation=equation_name,
                reference=reference
            )
        )

    # Unreachable equations are informational, not errors.
    for equation_name in unreachable:
        diagnostics.append(
            create_diagnostic(
                code="UNREACHABLE_EQUATION",
                severity="info",
                message=(
                    f"Equation '{equation_name}' is not reachable "
                    f"from entry equation '{entry}'."
                ),
                equation=equation_name
            )
        )

    return {
        "entry_defined": True,
        "reachable": reachable,
        "unreachable": unreachable,
        "missing_references": missing_references,
        "diagnostics": diagnostics
    }


if __name__ == "__main__":
    equations = {
        "System": ["A"],
        "A": ["B"],
        "B": [],
        "Unused": []
    }

    result = analyze_reference_graph(
        equations,
        entry="System"
    )

    print(result)