# P02 - Demonstration Script
#
# Demonstrates Validator and SD Converter prototype features.
#
# Note:
# Validator and SD Converter currently use separate prototype
# input formats. They are not yet connected through P01's AST.

from pprint import pprint

from prototypes.p02_validator import validate
from prototypes.p02_sd_converter import convert_sd


def demonstrate_validator():
    print("=" * 60)
    print("P02 VALIDATOR DEMONSTRATION")
    print("=" * 60)

    equations = {
        "System": ["Payment"],
        "Payment": ["Database"],
        "Database": [],
        "Unused": []
    }

    result = validate(
        equations,
        entry="System"
    )

    pprint(result)


def demonstrate_sd_converter():
    print("=" * 60)
    print("P02 SD CONVERTER DEMONSTRATION")
    print("=" * 60)

    equations = {
        "System": {
            "kind": "seq",
            "operands": [
                {
                    "kind": "interaction",
                    "sender": "Client",
                    "receiver": "Server",
                    "message": "request"
                },
                {
                    "kind": "ref",
                    "target": "Authentication"
                }
            ]
        },
        "Authentication": {
            "kind": "interaction",
            "sender": "Server",
            "receiver": "Database",
            "message": "verify"
        }
    }

    result = convert_sd(equations)

    pprint(result)


if __name__ == "__main__":
    demonstrate_validator()
    demonstrate_sd_converter()