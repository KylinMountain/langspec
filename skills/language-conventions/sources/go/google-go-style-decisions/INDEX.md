<!--
Vendored copy for offline reference. Do not edit.
Title:   Google Go Style Decisions — chunk index
Source:  https://raw.githubusercontent.com/google/styleguide/gh-pages/go/decisions.md
License: CC-BY-3.0 (google/styleguide)
Fetched: 2026-08-15
-->


# Google Go Style Decisions — chunk index

Split from the upstream document for offline reading. **Read only the chunk you
need** — each file carries its own provenance header. Grep this directory to
locate a rule, then read the single file that matched.

| Chunk | Section | Covers | Words |
|---|---|---|---|
| [`00-preamble.md`](00-preamble.md) | (preamble) | — | 60 |
| [`01-about.md`](01-about.md) | About | — | 106 |
| [`02-naming.md`](02-naming.md) | Naming | Underscores; Package names; Receiver names; Constant names; Initialisms; Getters; Variable names; Repetition | 2371 |
| [`03-commentary.md`](03-commentary.md) | Commentary | Comment line length; Doc comments; Comment sentences; Examples; Named result parameters; Package comments | 1649 |
| [`04-imports.md`](04-imports.md) | Imports | Import renaming; Import grouping; Import "blank" (`import _`); Import "dot" (`import .`) | 626 |
| [`05-errors.md`](05-errors.md) | Errors | Returning errors; Error strings; Handle errors; In-band errors; Indent error flow | 1047 |
| [`06-language/01-literal-formatting.md`](06-language/01-literal-formatting.md) | Language › Literal formatting | — | 950 |
| [`06-language/02-nil-slices.md`](06-language/02-nil-slices.md) | Language › Nil slices | — | 361 |
| [`06-language/03-indentation-confusion.md`](06-language/03-indentation-confusion.md) | Language › Indentation confusion | — | 93 |
| [`06-language/04-function-formatting.md`](06-language/04-function-formatting.md) | Language › Function formatting | — | 430 |
| [`06-language/05-conditionals-and-loops.md`](06-language/05-conditionals-and-loops.md) | Language › Conditionals and loops | — | 469 |
| [`06-language/06-copying.md`](06-language/06-copying.md) | Language › Copying | — | 226 |
| [`06-language/07-don-t-panic.md`](06-language/07-don-t-panic.md) | Language › Don't panic | — | 127 |
| [`06-language/08-must-functions.md`](06-language/08-must-functions.md) | Language › Must functions | — | 393 |
| [`06-language/09-goroutine-lifetimes.md`](06-language/09-goroutine-lifetimes.md) | Language › Goroutine lifetimes | — | 451 |
| [`06-language/10-interfaces.md`](06-language/10-interfaces.md) | Language › Interfaces | — | 290 |
| [`06-language/11-generics.md`](06-language/11-generics.md) | Language › Generics | — | 281 |
| [`06-language/12-pass-values.md`](06-language/12-pass-values.md) | Language › Pass values | — | 131 |
| [`06-language/13-receiver-type.md`](06-language/13-receiver-type.md) | Language › Receiver type | — | 651 |
| [`06-language/14-switch-and-break.md`](06-language/14-switch-and-break.md) | Language › `switch` and `break` | — | 216 |
| [`06-language/15-synchronous-functions.md`](06-language/15-synchronous-functions.md) | Language › Synchronous functions | — | 117 |
| [`06-language/16-type-aliases.md`](06-language/16-type-aliases.md) | Language › Type aliases | — | 67 |
| [`06-language/17-use-q.md`](06-language/17-use-q.md) | Language › Use %q | — | 108 |
| [`06-language/18-use-any.md`](06-language/18-use-any.md) | Language › Use any | — | 47 |
| [`07-common-libraries.md`](07-common-libraries.md) | Common libraries | Flags; Logging; Contexts; crypto/rand | 1271 |
| [`08-useful-test-failures/00-overview.md`](08-useful-test-failures/00-overview.md) | Useful test failures | — | 58 |
| [`08-useful-test-failures/01-assertion-libraries.md`](08-useful-test-failures/01-assertion-libraries.md) | Useful test failures › Assertion libraries | — | 438 |
| [`08-useful-test-failures/02-identify-the-function.md`](08-useful-test-failures/02-identify-the-function.md) | Useful test failures › Identify the function | — | 50 |
| [`08-useful-test-failures/03-identify-the-input.md`](08-useful-test-failures/03-identify-the-input.md) | Useful test failures › Identify the input | — | 62 |
| [`08-useful-test-failures/04-got-before-want.md`](08-useful-test-failures/04-got-before-want.md) | Useful test failures › Got before want | — | 114 |
| [`08-useful-test-failures/05-full-structure-comparisons.md`](08-useful-test-failures/05-full-structure-comparisons.md) | Useful test failures › Full structure comparisons | — | 203 |
| [`08-useful-test-failures/06-compare-stable-results.md`](08-useful-test-failures/06-compare-stable-results.md) | Useful test failures › Compare stable results | — | 128 |
| [`08-useful-test-failures/07-keep-going.md`](08-useful-test-failures/07-keep-going.md) | Useful test failures › Keep going | — | 284 |
| [`08-useful-test-failures/08-equality-comparison-and-diffs.md`](08-useful-test-failures/08-equality-comparison-and-diffs.md) | Useful test failures › Equality comparison and diffs | — | 518 |
| [`08-useful-test-failures/09-level-of-detail.md`](08-useful-test-failures/09-level-of-detail.md) | Useful test failures › Level of detail | — | 260 |
| [`08-useful-test-failures/10-print-diffs.md`](08-useful-test-failures/10-print-diffs.md) | Useful test failures › Print diffs | — | 311 |
| [`08-useful-test-failures/11-test-error-semantics.md`](08-useful-test-failures/11-test-error-semantics.md) | Useful test failures › Test error semantics | — | 364 |
| [`09-test-structure.md`](09-test-structure.md) | Test structure | Subtests; Table-driven tests; Test helpers; Test package; Use package `testing` | 2198 |
| [`10-non-decisions.md`](10-non-decisions.md) | Non-decisions | — | 202 |
