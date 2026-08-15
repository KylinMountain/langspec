<!--
Vendored copy for offline reference. Do not edit.
Title:   Google Go Style Decisions
Source:  https://raw.githubusercontent.com/google/styleguide/gh-pages/go/decisions.md
License: CC-BY-3.0 (google/styleguide)
Fetched: 2026-08-15
Chunk:   9/39 — Language › Indentation confusion
Index:   ./INDEX.md
-->

### Indentation confusion

Avoid introducing a line break if it would align the rest of the line with an
indented code block. If this is unavoidable, leave a space to separate the code
in the block from the wrapped line.

```go
// Bad:
if longCondition1 && longCondition2 &&
    // Conditions 3 and 4 have the same indentation as the code within the if.
    longCondition3 && longCondition4 {
    log.Info("all conditions met")
}
```

See the following sections for specific guidelines and examples:

*   [Function formatting](#func-formatting)
*   [Conditionals and loops](#conditional-formatting)
*   [Literal formatting](#literal-formatting)

<a id="func-formatting"></a>
