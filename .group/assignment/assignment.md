\# Process Algebra Parser and Converter



\## 1. Project Overview



Develop a Python-based system that parses Process Algebra equations and converts them into three UML behavior diagram-specific Process Algebra forms:



\- Sequence Diagram (SD)

\- State Machine Diagram (SMD)

\- Activity Diagram (AD)



The system provides a Web Interface for users to input equations, check syntax, validate system completeness, and perform conversions.



\## 2. Project Requirements



The system must support:



1\. Input or import Process Algebra equations.

2\. Parse equations according to the specified Process Algebra Grammar.

3\. Detect and report syntax errors.

4\. Check references and system completeness.

5\. Convert parsed expressions into SD, SMD, and AD forms.

6\. Display converted equations.

7\. Keep original input and converted output separately.



\## 3. Parser Requirements



\- Support multiple equations.

\- Support references between equations.

\- Build an Abstract Syntax Tree (AST).

\- Follow the provided grammar without unauthorized simplification.

\- Provide syntax diagnostics, including line and position information where possible.



\### Parsing Results



\- Valid and complete

\- Valid but incomplete

\- Syntax error



Syntax errors and semantic incompleteness must be distinguished.



Undefined references are incomplete-system warnings, not syntax errors.



Incomplete systems may still be converted, but converters must not invent missing equations or continuations.



\## 4. Conversion Requirements



Implement three independent converters using a shared Parser and AST:



\### Sequence Diagram Converter

\- Preserve interaction participants and caller/receiver information.

\- Preserve concurrency and continuation semantics.

\- Handle alternative behavior appropriately.



\### State Machine Diagram Converter

\- Handle alternatives and parallel execution.

\- Preserve completion-transition semantics.

\- Consider orthogonal regions and history semantics.



\### Activity Diagram Converter

\- Preserve parallel execution and synchronization.

\- Handle interruptible regions and exception behavior.

\- Support structured activity regions and references.

\- Distinguish Merge from Join.

\- Preserve continuation semantics.



\## 5. Architecture



The recommended architecture is:



Text Input

→ Lexer

→ Parser

→ AST

→ Validator

→ Converter (SD / SMD / AD)

→ Expression Generator

→ Converted Equations



The three converters must share the same Parser and internal representation.



\## 6. Web Interface



The interface should support:



\- Equation text input.

\- File import.

\- Syntax checking.

\- Conversion selection (SD / SMD / AD).

\- Converted equation output.

\- Copying or exporting results.



\## 7. Out of Scope



This team is NOT responsible for:



\- Building the complete ITG.

\- UML diagram rendering.

\- Diagram layout.

\- SVG or image generation.



The output must be converted Process Algebra equations, not rendered UML diagrams.



\## 8. Development Principles



\- Use Python.

\- Preserve the specified grammar and behavior semantics.

\- Define shared AST and module interfaces before independent implementation.

\- Test Parser and Converter modules independently before integration.

\- Record unresolved semantic questions as design decisions rather than making unsupported assumptions.



\## 9. Team Responsibilities



\- P01: Lexer, Parser, AST, and syntax diagnostics.

\- P02: Validator, reference resolution, completeness checks, and SD Converter.

\- P03: SMD Converter, AD Converter, Expression Generator, Web Interface, and integration.



All members must coordinate changes to shared interfaces before implementation.

