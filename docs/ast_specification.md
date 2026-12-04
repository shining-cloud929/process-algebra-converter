# AST Specification

Version: 1.0 (Team Review Draft)

## 1. Purpose

The AST (Abstract Syntax Tree) is the shared internal representation used by the Parser, Validator, and all three Diagram Converters.

All converters must use the same AST. They must not independently parse or directly replace the original source text.

## 2. Top-Level Structure

### ProcessAlgebraProgram

Represents the complete input program.

Fields:
- `equations`: list of EquationDefinition
- `source_text`: original input text

### EquationDefinition

Represents one equation.

Fields:
- `name`: equation identifier
- `expression`: root Expression node
- `source_span`: source location

## 3. Expression Nodes

All expression nodes should inherit from a common Expression base class.

The following node types are proposed:

| Node | Purpose |
|---|---|
| `Interaction` | Represents an interaction or action |
| `Sequence` | Represents sequential composition using the corresponding grammar operator |
| `Alternative` | Represents alternative branches such as `alt` |
| `Parallel` | Represents parallel execution such as `par` |
| `Reference` | Represents a reference to another equation |
| `Continuation` | Represents continuation composition if it is a distinct grammar construct |
| `Group` | Represents ordinary syntactic grouping |
| `StructuredGroup` | Represents an explicitly structured group |
| `SpecialConstruct` | Preserves constructs requiring special semantic handling |

Each node should preserve its relevant operands, attributes, and source location.

Exact fields must follow the official grammar once available. Do not assume that different operators have identical semantics.

## 4. Special Constructs

The AST must preserve the original construct and its semantic information for:

- `join`
- `interrupt`
- `accept`
- `catch`
- `raise`
- `entryP`
- `exitP`
- `shallowH`
- `deepH`
- Activity final

These constructs must not be silently discarded during conversion.

Their exact node structures are subject to grammar and semantic review.

## 5. Source Location

Every expression node should support source-location information.

Proposed SourceSpan:

- `start_line`
- `start_column`
- `end_line`
- `end_column`

This information supports syntax diagnostics.

## 6. Semantic Requirements

### 6.1 References

A Reference node must preserve the referenced equation name.

Undefined references are reported by the Validator as incompleteness warnings, not syntax errors.

### 6.2 Continuation

Continuation semantics must be preserved.

Converters must not invent missing continuations or assume that all continuation operators have identical behavior.

### 6.3 Parallel Execution

Parallel execution must preserve its original behavior.

For example:

`((i1 . C) par (i2 . C)) >> i3 . C`

must not automatically become a single AND-join followed by one execution of `i3 . C`.

### 6.4 Grouping

Ordinary parentheses are used for syntax and precedence. They must not automatically become UML structured nodes.

Explicit structured groups must preserve their structural information for AD conversion.

### 6.5 Syntax and Completeness

The AST represents syntactically parsed expressions.

Reference resolution and completeness checking belong to the Validator, not the Parser.

An incomplete but syntactically valid program must remain representable in the AST.

## 7. Source Preservation

The original source text must remain separate from converted output.

The AST should preserve sufficient information for diagnostics and expression generation.

## 8. Out of Scope

The AST is not a complete ITG or LTS.

It does not implement:
- Complete ITG construction
- Complete LTS construction
- UML diagram rendering
- Diagram layout
- SVG generation

Parse-tree nodes, inferred nodes, and ITG states are distinct concepts.

## 9. Pending Decisions

The following must be confirmed before finalizing the implementation details:

1. Exact grammar productions and operator precedence.
2. Exact meaning and representation of each sequencing operator.
3. Whether continuation is an independent node or part of another expression.
4. Exact syntax and fields of Interaction.
5. Exact representation of special constructs.
6. Whether ordinary grouping needs to retain explicit parentheses in the AST.

## 10. Team Review

- P01: Verify that Lexer and Parser can produce this AST.
- P02: Verify that references and completeness can be validated using this AST.
- P03: Verify that SD/SMD/AD conversion can preserve required semantic information.

This specification defines the shared AST contract. Unconfirmed grammar details must not be implemented based on unsupported assumptions.

## 11. Confirmed Interface Decisions

This section records the current interface decisions agreed upon by P01 and P02.

### 11.1 Canonical IR

- `ProcessAlgebraProgram` is the shared Canonical IR for all three converters: SD, SMD, and AD.
- Validator and all converters should use `ProcessAlgebraProgram` as their formal input.
- The team should maintain one shared AST representation instead of creating separate AST structures for individual converters.

### 11.2 Entry Equation

- `entry_equation` may be `None`.
- If `entry_equation` is `None`, entry-based reachability analysis is skipped.
- Undefined reference validation must still be performed for all defined equations, regardless of whether an entry equation is provided.

### 11.3 Reference and Continuation

- The exact relationship between `Reference` and continuation expressions is not finalized.
- Do not assume that continuation must be stored directly inside a `Reference` node.
- The final structure must follow the official Process Algebra Grammar and preserve the original semantics.

### 11.4 Diagnostic and SourceSpan

- Diagnostics should preserve the complete `SourceSpan` whenever source location information is available.
- `SourceSpan` contains:
  - `start_line`
  - `start_column`
  - `end_line`
  - `end_column`
- `source_span` may be `None` if the source location cannot be determined.
- Implementations must not invent or guess missing source locations.

### 11.5 P02 Prototype Adapter

- P02's existing dictionary-based prototype is not the official AST.
- An Adapter should convert the prototype input into the shared `ProcessAlgebraProgram` representation.
- The prototype dictionary must not become a separate permanent AST structure.

### 11.6 Interface Stability

The decisions in this section are confirmed for the initial integration.

The following details remain provisional until the official Process Algebra Grammar and semantics are confirmed:

- Exact Expression node types and fields.
- Operator precedence and associativity.
- Sequence and continuation structure.
- Reference and continuation composition.
- Special construct parameters and semantics.

Implementations must not treat these provisional details as finalized requirements. Any change to the confirmed shared interfaces should be discussed among team members before implementation.
