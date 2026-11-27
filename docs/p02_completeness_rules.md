# P02 - Completeness Validation Rules

## Purpose

Determine whether a syntactically valid Process Algebra specification is complete or incomplete.

## Rule 1: Undefined Reference

If an equation references another equation that has not been defined, report an `UNDEFINED_REFERENCE` warning.

## Rule 2: Unresolved Continuation

If `C` or `©` requires an enclosing continuation but none is available, report an `UNRESOLVED_CONTINUATION` warning.

The validator must examine the context of the continuation. Not every occurrence of `C` is incomplete.

## Rule 3: Termination

`0` and `◉` represent ordinary termination and do not require another continuation.

## Rule 4: Recursive References

A reference to the same equation, or mutual references between equations, are not automatically incomplete.

## Rule 5: Conversion of Incomplete Systems

Incomplete specifications must still be eligible for conversion. Missing references or continuations must not be invented.

## Open Questions

- How will the AST represent continuation context?
- How will the validator identify the root equation?
- How will nested regions and referenced equations pass continuations to one another?