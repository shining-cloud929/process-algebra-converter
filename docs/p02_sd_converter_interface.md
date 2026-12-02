# P02 - SD Converter Interface

## 1. Purpose

The SD Converter transforms Process Algebra expressions into
an SD-oriented Process Algebra intermediate representation.

It does not generate graphical UML diagrams.

The original AST or input data must not be modified.

## 2. Prototype Input Format

The prototype accepts an equation dictionary.

Each equation name maps to an expression node.

Example:

{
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
                "target": "Auth"
            }
        ]
    },
    "Auth": {
        "kind": "interaction",
        "sender": "Server",
        "receiver": "Database",
        "message": "verify"
    }
}

## 3. Input Node Fields

- kind: construct name
- operands: child expressions
- branches: alternative or parallel branches
- guards: guard information
- sender: interaction sender
- receiver: interaction receiver
- message: interaction label
- target: reference target
- line / column: optional source location

Additional attributes must be preserved.

## 4. Output Node Kinds

- sd_message
- ref
- sd_seq
- sd_strict
- sd_alt
- sd_par
- sd_loop
- sd_opt
- other sd-prefixed review constructs
- unlowered_construct
- unsupported_construct

## 5. Conversion Rules

- interaction becomes sd_message.
- seq preserves weak ordering.
- strict and >> preserve strict ordering.
- ref remains a reference and is not expanded.
- alt preserves guards and branches.
- par preserves branch structure.
- loop and opt preserve their conditions and operands.
- constructs requiring lowering are retained explicitly.
- unknown constructs are retained and reported.

## 6. Conversion Result

The converter returns:

- status
- equations
- diagnostics

Statuses:

- converted
- converted_with_notes
- partial

## 7. Semantic Limitations

Preserving a construct does not prove semantic equivalence.

Constructs requiring semantic review or lowering must be reported.

The converter must not silently delete unsupported constructs.

## 8. AST Integration

This dictionary format is a temporary prototype interface.

The final converter must use the shared AST or IR agreed by P01,
P02, and P03.