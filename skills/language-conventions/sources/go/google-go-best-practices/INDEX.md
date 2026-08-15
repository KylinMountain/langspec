<!--
Vendored copy for offline reference. Do not edit.
Title:   Google Go Best Practices — chunk index
Source:  https://raw.githubusercontent.com/google/styleguide/gh-pages/go/best-practices.md
License: CC-BY-3.0 (google/styleguide)
Fetched: 2026-08-15
-->


# Google Go Best Practices — chunk index

Split from the upstream document for offline reading. **Read only the chunk you
need** — each file carries its own provenance header. Grep this directory to
locate a rule, then read the single file that matched.

| Chunk | Section | Covers | Words |
|---|---|---|---|
| [`00-preamble.md`](00-preamble.md) | (preamble) | — | 63 |
| [`01-about.md`](01-about.md) | About | — | 69 |
| [`02-naming.md`](02-naming.md) | Naming | Function and method names; Test double and helper packages; Shadowing; Util packages | 2011 |
| [`03-package-size.md`](03-package-size.md) | Package size | — | 725 |
| [`04-imports.md`](04-imports.md) | Imports | Protocol Buffer Messages and Stubs; Import ordering | 176 |
| [`05-error-handling/00-overview.md`](05-error-handling/00-overview.md) | Error handling | — | 270 |
| [`05-error-handling/01-error-structure.md`](05-error-handling/01-error-structure.md) | Error handling › Error structure | — | 411 |
| [`05-error-handling/02-adding-information-to-errors.md`](05-error-handling/02-adding-information-to-errors.md) | Error handling › Adding information to errors | — | 752 |
| [`05-error-handling/03-placement-of-w-in-errors.md`](05-error-handling/03-placement-of-w-in-errors.md) | Error handling › Placement of %w in errors | — | 618 |
| [`05-error-handling/04-logging-errors.md`](05-error-handling/04-logging-errors.md) | Error handling › Logging errors | — | 407 |
| [`05-error-handling/05-program-initialization.md`](05-error-handling/05-program-initialization.md) | Error handling › Program initialization | — | 64 |
| [`05-error-handling/06-program-checks-and-panics.md`](05-error-handling/06-program-checks-and-panics.md) | Error handling › Program checks and panics | — | 270 |
| [`05-error-handling/07-when-to-panic.md`](05-error-handling/07-when-to-panic.md) | Error handling › When to panic | — | 496 |
| [`06-documentation.md`](06-documentation.md) | Documentation | Conventions; Preview; Godoc formatting; Signal boosting | 2062 |
| [`07-variable-declarations.md`](07-variable-declarations.md) | Variable declarations | Initialization; Declaring variables with zero values; Composite literals; Size hints; Channel direction | 980 |
| [`08-function-argument-lists.md`](08-function-argument-lists.md) | Function argument lists | Option structure; Variadic options | 1244 |
| [`09-complex-command-line-interfaces.md`](09-complex-command-line-interfaces.md) | Complex command-line interfaces | — | 264 |
| [`10-tests/01-leave-testing-to-the-test-function.md`](10-tests/01-leave-testing-to-the-test-function.md) | Tests › Leave testing to the `Test` function | — | 844 |
| [`10-tests/02-designing-extensible-validation-apis.md`](10-tests/02-designing-extensible-validation-apis.md) | Tests › Designing extensible validation APIs | — | 830 |
| [`10-tests/03-use-real-transports.md`](10-tests/03-use-real-transports.md) | Tests › Use real transports | — | 158 |
| [`10-tests/04-t-error-vs-t-fatal.md`](10-tests/04-t-error-vs-t-fatal.md) | Tests › `t.Error` vs. `t.Fatal` | — | 170 |
| [`10-tests/05-error-handling-in-test-helpers.md`](10-tests/05-error-handling-in-test-helpers.md) | Tests › Error handling in test helpers | — | 615 |
| [`10-tests/06-don-t-call-t-fatal-from-separate-goroutines.md`](10-tests/06-don-t-call-t-fatal-from-separate-goroutines.md) | Tests › Don't call `t.Fatal` from separate goroutines | — | 275 |
| [`10-tests/07-use-field-names-in-struct-literals.md`](10-tests/07-use-field-names-in-struct-literals.md) | Tests › Use field names in struct literals | — | 117 |
| [`10-tests/08-keep-setup-code-scoped-to-specific-tests.md`](10-tests/08-keep-setup-code-scoped-to-specific-tests.md) | Tests › Keep setup code scoped to specific tests | — | 951 |
| [`11-string-concatenation.md`](11-string-concatenation.md) | String concatenation | Prefer "+" for simple cases; Prefer `fmt.Sprintf` when formatting; Prefer `strings.Builder` for constructing a string piecemeal; Constant strings | 315 |
| [`12-global-state.md`](12-global-state.md) | Global state | Major forms of package state APIs; Litmus tests; Providing a default instance | 1821 |
| [`13-interfaces.md`](13-interfaces.md) | Interfaces | Avoid unnecessary interfaces; Interface ownership and visibility; Designing effective interfaces | 1753 |
