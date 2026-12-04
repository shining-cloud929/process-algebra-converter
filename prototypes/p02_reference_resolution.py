# P02 - Reference Resolution Prototype
#
# Check whether referenced equations are defined.
# This version uses mock data until P01's AST is ready.

from prototypes.p02_diagnostics import create_diagnostic


def find_undefined_references(equations):
    defined = set(equations.keys())
    warnings = []

    for equation_name, references in equations.items():
        for ref in references:

            if ref not in defined:
                warnings.append(
                    create_diagnostic(
                        code="UNDEFINED_REFERENCE",
                        severity="warning",
                        message=(
                            f"Reference '{ref}' used in equation "
                            f"'{equation_name}' is not defined."
                        ),
                        equation=equation_name,
                        reference=ref
                    )
                )

    return warnings


if __name__ == "__main__":
    equations = {
        "System": ["A", "B"],
        "A": [],
        "B": ["C"]
    }

    result = find_undefined_references(equations)

    for warning in result:
        print(warning["message"])