# P02 - AST Interface Requirements

## 1. Purpose

P02 is responsible for:

- Validator
- Reference Resolution
- Completeness Checker
- Sequence Diagram Converter

These modules must use the shared AST provided by P01.

This document defines P02's interface requirements. It does not define a separate AST implementation.

## 2. Required AST Information

### Program and Equations

P02 needs access to:

- All equations in the specification.
- Each equation's name.
- Each equation's root expression.
- The designated system entry equation, when known.
- Source locations for diagnostic messages.

### Reference Nodes

For every `ref A`, P02 needs:

- Target equation name (`A`).
- Source equation containing the reference.
- Source location (line and column).
- Ability to determine whether the target is defined.

### Continuation and Termination

P02 needs to distinguish:

- `C` / `©`: continuation.
- `0` / `◉`: termination.
- The enclosing expression and continuation context.

The validator must not treat every `C` as incomplete.

### Behavioral Nodes

The AST should preserve:

- `seq` and strict sequencing.
- `alt`, including operand guards.
- `par`.
- `fork` and `join`, including join conditions.
- `ref`.
- Loop and other combined fragments.

### Regions and Special Constructs

The AST should preserve:

- Explicit collected regions.
- Region attributes.
- `interrupt`, `accept`, and `catch`.
- Pseudostates and their kinds.
- `entry`, `exit`, and `do` behaviors.

These are necessary for SD conversion and semantic validation.

## 3. Proposed Validator Interface

Conceptual interface:

`validate(program_ast) -> ValidationResult`

Expected information:

- Overall validation status.
- Diagnostic code.
- Severity.
- Equation name.
- Source location, if available.
- Human-readable message.

Undefined references should generate incomplete warnings, not syntax errors.

## 4. Proposed SD Converter Interface

Conceptual interface:

`convert_sd(program_ast) -> ConversionResult`

Expected behavior:

- Accept the shared AST.
- Return a transformed AST or common intermediate representation.
- Preserve references whenever possible.
- Preserve incomplete specifications.
- Preserve behavioral semantics.
- Report unsupported transformations.
- Avoid modifying the original AST.

P03's Expression Generator will convert the transformed AST into Process Algebra text.

## 5. Questions for P01 and P03

1. What are the final AST node names and fields?
2. How will source locations be stored?
3. How will the root equation be identified?
4. How will continuation context be represented?
5. Will converters return AST nodes or a separate intermediate representation?
6. What diagnostic and conversion result formats will all modules share?

## 6. Current Status

Draft for team review.

No independent AST implementation should be created by P02 before the shared interface is approved.