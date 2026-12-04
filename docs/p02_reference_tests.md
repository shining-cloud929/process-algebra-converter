# P02 - Reference Resolution Test Cases

## Purpose
Verify that the validator can identify defined and undefined references.

## Test 1: No references
Input:
A = i1 . 0
Expected: Valid; no undefined references.

## Test 2: Defined reference
Input:
A = i1 . ref B
B = i2 . 0
Expected: Valid; reference B is resolved.

## Test 3: Undefined reference
Input:
A = i1 . ref B
Expected: Incomplete warning: UNDEFINED_REFERENCE (B).

## Test 4: Recursive reference
Input:
A = i1 . ref A
Expected: Reference A is resolved; recursion alone is not an error.

## Test 5: Mutual recursion
Input:
A = i1 . ref B
B = i2 . ref A
Expected: Both references resolve; recursion alone is not an error.

## Test 6: Multiple undefined references
Input:
A = ref B alt ref C
Expected: Two incomplete warnings, for B and C.

## Notes
- Undefined references are warnings, not syntax errors.
- Do not automatically create missing equations.
- These tests focus on reference resolution, not full behavioral completeness.
