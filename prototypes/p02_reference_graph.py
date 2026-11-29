
# P02 - Reference Graph Analysis Prototype
#
# Analyze references between equations.
# This uses mock data until the shared AST is ready.


def analyze_reference_graph(equations, entry):
    if entry not in equations:
        return {
            "entry_defined": False,
            "reachable": [],
            "missing_references": []
        }

    visited = set()
    missing = set()
    stack = [entry]

    while stack:
        current = stack.pop()

        if current in visited:
            continue

        visited.add(current)

        for target in equations[current]:
            if target not in equations:
                missing.add(target)
            elif target not in visited:
                stack.append(target)

    return {
        "entry_defined": True,
        "reachable": sorted(visited),
        "missing_references": sorted(missing)
    }


if __name__ == "__main__":
    equations = {
        "System": ["A"],
        "A": ["B"],
        "B": []
    }

    result = analyze_reference_graph(
        equations,
        entry="System"
    )

    print(result)
