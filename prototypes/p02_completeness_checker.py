
from prototypes.p02_reference_resolution import (
    find_undefined_references
)


def check_completeness(equations):
    warnings = find_undefined_references(equations)

    if warnings:
        status = "incomplete"
    else:
        status = "pending"

    return {
        "status": status,
        "diagnostics": warnings
    }


if __name__ == "__main__":
    equations = {
        "System": ["A", "B"],
        "A": [],
        "B": ["C"]
    }

    result = check_completeness(equations)
    print(result)
