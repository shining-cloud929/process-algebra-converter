
# P02 - Integration Handoff

## 1. Overview

P02 is responsible for:

- Validator
- Reference Resolution
- Completeness Checker
- Reference Graph
- Sequence Diagram Converter

The current implementation is a tested prototype.
Integration with P01's final AST and P03's Expression Generator
is still pending.

## 2. Validator Interface

Current prototype:

`validate(equations, entry)`

Input:
- equations: dictionary mapping equation names to reference lists
- entry: designated entry equation name

Output:
- status
- diagnostics

Validation statuses:
- complete
- incomplete
- pending

The current prototype returns pending when no known
incompleteness is found because full semantic validation
has not yet been performed.

## 3. SD Converter Interface

Current prototype:

`convert_sd(equations)`

Input:
- A dictionary mapping equation names to expression nodes.

Output:
- status
- equations
- diagnostics

Conversion statuses:
- converted
- converted_with_notes
- partial

## 4. Supported Prototype Constructs

- interaction
- ref
- seq
- strict
- >>
- alt
- par
- loop
- opt

Constructs requiring further transformation:
- interrupt
- catch
- raise
- pseudo
- history
- fork
- join
- conditional_join
- activity_final
- entry
- exit
- do

Unsupported constructs are preserved and reported.

## 5. Important Interface Difference

The current Validator and SD Converter use different
prototype input formats.

Validator:
- Equation name to reference list.

SD Converter:
- Equation name to expression node dictionary.

These are temporary prototype interfaces.

They must be adapted to the common AST or IR agreed
by P01, P02, and P03.

## 6. Shared Result Formats

ValidationResult:
- status
- diagnostics

ConversionResult:
- status
- equations
- diagnostics

Diagnostics include:
- code
- severity
- message
- equation
- reference
- line
- column

## 7. Testing

Run all P02 unit tests:

`python -m unittest discover -s tests -v`

Latest verified test result:
- 76 tests passed
- 0 failures

## 8. Remaining Integration Tasks

1. Confirm P01's final AST interface.
2. Create an adapter from the common AST to P02 Validator inputs.
3. Create an adapter from the common AST to P02 SD Converter inputs.
4. Confirm P03's Expression Generator input format.
5. Connect SD conversion output to the agreed IR.
6. Test the integrated workflow.
7. Verify generated Process Algebra can be parsed again.

## 9. Current Limitations

The prototype does not yet establish full behavioral equivalence.

In particular:
- alt implicit-skip semantics
- par concurrency and shared continuation
- strict ordering across lifelines
- interrupt cancellation
- exception behavior
- SMD history and pseudostates
- AD synchronization and activity termination

These require further semantic rules and integration tests.
