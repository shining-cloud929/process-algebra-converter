# P02 - Sequence Diagram Conversion Rules

## 1. Purpose

The SD Converter converts Process Algebra expressions into equivalent expressions suitable for UML Sequence Diagrams (SD).

The output is Process Algebra equations, not graphical UML diagrams.

The converter must preserve the intended behavior of the original specification.

## 2. Basic Conversion Rules

| Construct | SD Interpretation | Implementation Status |
|---|---|---|
| `seq` | Weak sequencing of interactions | TODO |
| `strict` / `>>` | Strict ordering | TODO |
| `alt` | Alternative combined fragment with guards | TODO |
| `par` | Parallel combined fragment | TODO |
| `ref A` | Reference to another defined expression | TODO |
| `loop` | Loop combined fragment | TODO |
| `opt` | Optional combined fragment | TODO |

## 3. Important Semantic Rules

### Rule 1: References

References should be preserved whenever possible.

Undefined references must not be automatically replaced with invented equations.

### Rule 2: Alternative Behavior

The general Process Algebra `alt` operator does not automatically continue when no guard is satisfied.

UML Sequence Diagram alternatives may have implicit skipping behavior.

The converter must preserve the original behavior and must not accidentally introduce additional execution paths.

### Rule 3: Parallel Behavior

Parallel branches must preserve their permitted concurrency and ordering constraints.

A shared continuation must not accidentally become multiple independent continuations, or vice versa.

### Rule 4: Strict and Weak Sequencing

Strict sequencing requires stronger ordering constraints than weak sequencing.

The converter must preserve the required ordering of message occurrences.

### Rule 5: Incomplete Specifications

Conversion must remain possible for syntactically valid but incomplete specifications.

Unresolved references and continuations must remain identifiable.

## 4. Diagram-Specific Constructs Requiring Transformation

Some Process Algebra constructs cannot be represented directly using ordinary SD notation.

These require further semantic transformation.

| Construct | Conversion Requirement |
|---|---|
| `interrupt` | Preserve event-triggered interruption and cancellation behavior |
| `catch` / `raise` | Preserve exception behavior |
| SMD pseudostates | Translate into equivalent ordering and branching behavior |
| SMD history | Preserve history-dependent behavior |
| AD conditional join | Preserve synchronization requirements |
| AD activity final | Preserve activity-wide termination |

Do not delete unsupported constructs.

If equivalent conversion has not been implemented, report an explicit conversion limitation.

## 5. Open Questions

1. How should interrupt cancellation be represented in SD-oriented Process Algebra?
2. Which SD constructs require internal expansion before conversion?
3. How should strict sequencing be enforced across different lifelines?
4. How should history and event-handling semantics be preserved?
5. What additional metadata will be required from P01's AST?

## 6. Implementation Notes

- Use the common AST or intermediate representation shared by P01, P02, and P03.
- Do not convert by direct string replacement.
- Preserve references whenever possible.
- Do not modify the original AST.
- Record unsupported transformations.
- Validate that generated equations can be parsed again.

## 7. Current Progress

Status: Initial structural conversion prototype implemented.

### Implemented Prototype Features

- Interaction to SD message representation.
- Weak sequencing preservation.
- Strict sequencing preservation.
- Reference preservation without expansion.
- Alternative structure preservation.
- Parallel structure preservation.
- Loop and optional structure preservation.
- Explicit conversion limitation diagnostics.
- Unknown construct preservation.
- Standardized conversion result.

### Not Yet Behaviorally Verified

- Full behavioral equivalence of alternative fragments.
- Full concurrency and synchronization preservation.
- Strict ordering across different lifelines.
- Interrupt cancellation transformation.
- Exception handling transformation.
- SMD pseudostate and history transformation.
- AD conditional join and activity final transformation.
- Re-parsing of generated Process Algebra equations.
- Integration with P01's final shared AST.

The current converter uses a documented prototype dictionary format.

The final implementation must use the shared AST or IR agreed by P01, P02, and P03.