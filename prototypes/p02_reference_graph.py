# P02 - Reference Graph Analysis
#
# Analyze references between equations.
# Entry-based reachability is optional.


from prototypes.p02_diagnostics import create_diagnostic


def analyze_reference_graph(equations, entry=None):
    """
    Analyze the equation reference graph.

    If entry is None, entry-based reachability analysis is skipped.

    Reference existence across all equations is handled separately
    by the Completeness Checker.
    """

    # No entry was provided: do not perform reachability analysis.
    if entry is None:
        return {
            "analysis_performed": False,
            "entry_defined": None,
            "reachable": [],
            "unreachable": [],
            "missing_references": [],
            "diagnostics": []
        }

    # An entry was supplied but does not exist.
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
            "analysis_performed": True,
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

    diagnostics = []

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
        "analysis_performed": True,
        "entry_defined": True,
        "reachable": reachable,
        "unreachable": unreachable,
        "missing_references": sorted(missing),
        "diagnostics": diagnostics
    }


if __name__ == "__main__":
    equations = {
        "System": ["A"],
        "A": ["B"],
        "B": [],
        "Unused": []
    }

    print(
        analyze_reference_graph(
            equations,
            entry="System"
        )
    )

    print(
        analyze_reference_graph(
            equations,
            entry=None
        )
    )