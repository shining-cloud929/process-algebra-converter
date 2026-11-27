# P02 - Completeness Test Cases

## Purpose

Test whether a syntactically valid Process Algebra specification is complete or incomplete.

The validator must distinguish incomplete specifications from syntax errors.

## Test 1: Normal Termination

**Input:**
```
System = i1 . 0
```

**Expected:** Complete.

**Reason:** `0` represents normal flow termination.

## Test 2: Undefined Reference

**Input:**
```
System = i1 . ref B
```

**Expected:** Incomplete.

**Warning:** `UNDEFINED_REFERENCE`

**Reason:** Equation `B` is not defined.

## Test 3: Unresolved Continuation

**Input:**
```
System = i1 . C
```

**Expected:** Incomplete, assuming `System` is the top-level execution entry with no enclosing continuation.

**Warning:** `UNRESOLVED_CONTINUATION`

**Reason:** `C` requires a continuation, but none is available.

## Test 4: Resolved Continuation

**Input:**
```
System = (i1 . C) >> i2 . 0
```

**Expected:** Complete.

**Reason:** The continuation of the first expression is connected to `i2`.

## Test 5: Reference with Continuation

**Input:**
```
System = ref A >> i3 . 0
A = i2 . C
```

**Expected:** Complete.

**Reason:** `A` is defined and its successful continuation returns to the enclosing process, which continues with `i3`.

## Test 6: Recursive Reference

**Input:**
```
System = i1 . ref System
```

**Expected:** No undefined-reference warning.

**Reason:** Recursive references are allowed. Additional execution-progress checks are separate from reference resolution.

## Test 7: Multiple Missing References

**Input:**
```
System = ref A alt ref B
```

**Expected:** Incomplete.

**Warnings:**
- `UNDEFINED_REFERENCE` for `A`
- `UNDEFINED_REFERENCE` for `B`

## Test 8: Syntax Error

**Input:**
```
System = i1 alt
```

**Expected:** Syntax error, handled by P01's Parser.

**Reason:** This is not an incomplete but syntactically valid specification.

## Open Questions

1. How will P01's AST represent `C` and its enclosing continuation?
2. How is the top-level equation selected?
3. How do referenced equations inherit their caller's continuation?
4. How will the validator distinguish unresolved continuations from valid termination inside nested regions?

These questions must be resolved through the shared AST and semantic specification before implementing the final completeness checker.