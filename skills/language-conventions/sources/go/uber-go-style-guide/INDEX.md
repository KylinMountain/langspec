<!--
Vendored copy for offline reference. Do not edit.
Title:   Uber Go Style Guide — chunk index
Source:  https://raw.githubusercontent.com/uber-go/guide/master/style.md
License: Apache-2.0 (Uber Technologies)
Fetched: 2026-08-15
-->


# Uber Go Style Guide — chunk index

Split from the upstream document for offline reading. **Read only the chunk you
need** — each file carries its own provenance header. Grep this directory to
locate a rule, then read the single file that matched.

| Chunk | Section | Covers | Words |
|---|---|---|---|
| [`00-preamble.md`](00-preamble.md) | (preamble) | — | 301 |
| [`01-introduction.md`](01-introduction.md) | Introduction | — | 217 |
| [`02-guidelines/01-pointers-to-interfaces.md`](02-guidelines/01-pointers-to-interfaces.md) | Guidelines › Pointers to Interfaces | — | 89 |
| [`02-guidelines/02-verify-interface-compliance.md`](02-guidelines/02-verify-interface-compliance.md) | Guidelines › Verify Interface Compliance | — | 194 |
| [`02-guidelines/03-receivers-and-interfaces.md`](02-guidelines/03-receivers-and-interfaces.md) | Guidelines › Receivers and Interfaces | — | 270 |
| [`02-guidelines/04-zero-value-mutexes-are-valid.md`](02-guidelines/04-zero-value-mutexes-are-valid.md) | Guidelines › Zero-value Mutexes are Valid | — | 183 |
| [`02-guidelines/05-copy-slices-and-maps-at-boundaries.md`](02-guidelines/05-copy-slices-and-maps-at-boundaries.md) | Guidelines › Copy Slices and Maps at Boundaries | — | 249 |
| [`02-guidelines/06-defer-to-clean-up.md`](02-guidelines/06-defer-to-clean-up.md) | Guidelines › Defer to Clean Up | — | 134 |
| [`02-guidelines/07-channel-size-is-one-or-none.md`](02-guidelines/07-channel-size-is-one-or-none.md) | Guidelines › Channel Size is One or None | — | 109 |
| [`02-guidelines/08-start-enums-at-one.md`](02-guidelines/08-start-enums-at-one.md) | Guidelines › Start Enums at One | — | 136 |
| [`02-guidelines/09-use-time-to-handle-time.md`](02-guidelines/09-use-time-to-handle-time.md) | Guidelines › Use `"time"` to handle time | — | 558 |
| [`02-guidelines/10-errors.md`](02-guidelines/10-errors.md) | Guidelines › Errors | — | 1407 |
| [`02-guidelines/11-handle-type-assertion-failures.md`](02-guidelines/11-handle-type-assertion-failures.md) | Guidelines › Handle Type Assertion Failures | — | 69 |
| [`02-guidelines/12-don-t-panic.md`](02-guidelines/12-don-t-panic.md) | Guidelines › Don't Panic | — | 224 |
| [`02-guidelines/13-use-go-uber-org-atomic.md`](02-guidelines/13-use-go-uber-org-atomic.md) | Guidelines › Use go.uber.org/atomic | — | 141 |
| [`02-guidelines/14-avoid-mutable-globals.md`](02-guidelines/14-avoid-mutable-globals.md) | Guidelines › Avoid Mutable Globals | — | 144 |
| [`02-guidelines/15-avoid-embedding-types-in-public-structs.md`](02-guidelines/15-avoid-embedding-types-in-public-structs.md) | Guidelines › Avoid Embedding Types in Public Structs | — | 485 |
| [`02-guidelines/16-avoid-using-built-in-names.md`](02-guidelines/16-avoid-using-built-in-names.md) | Guidelines › Avoid Using Built-In Names | — | 257 |
| [`02-guidelines/17-avoid-init.md`](02-guidelines/17-avoid-init.md) | Guidelines › Avoid `init()` | — | 332 |
| [`02-guidelines/18-exit-in-main.md`](02-guidelines/18-exit-in-main.md) | Guidelines › Exit in Main | — | 630 |
| [`02-guidelines/19-use-field-tags-in-marshaled-structs.md`](02-guidelines/19-use-field-tags-in-marshaled-structs.md) | Guidelines › Use field tags in marshaled structs | — | 134 |
| [`02-guidelines/20-don-t-fire-and-forget-goroutines.md`](02-guidelines/20-don-t-fire-and-forget-goroutines.md) | Guidelines › Don't fire-and-forget goroutines | — | 617 |
| [`03-performance.md`](03-performance.md) | Performance | Prefer strconv over fmt; Avoid repeated string-to-byte conversions; Prefer Specifying Container Capacity | 522 |
| [`04-style/01-avoid-overly-long-lines.md`](04-style/01-avoid-overly-long-lines.md) | Style › Avoid overly long lines | — | 55 |
| [`04-style/02-be-consistent.md`](04-style/02-be-consistent.md) | Style › Be Consistent | — | 126 |
| [`04-style/03-group-similar-declarations.md`](04-style/03-group-similar-declarations.md) | Style › Group Similar Declarations | — | 298 |
| [`04-style/04-import-group-ordering.md`](04-style/04-import-group-ordering.md) | Style › Import Group Ordering | — | 50 |
| [`04-style/05-package-names.md`](04-style/05-package-names.md) | Style › Package Names | — | 78 |
| [`04-style/06-function-names.md`](04-style/06-function-names.md) | Style › Function Names | — | 36 |
| [`04-style/07-import-aliasing.md`](04-style/07-import-aliasing.md) | Style › Import Aliasing | — | 77 |
| [`04-style/08-function-grouping-and-ordering.md`](04-style/08-function-grouping-and-ordering.md) | Style › Function Grouping and Ordering | — | 145 |
| [`04-style/09-reduce-nesting.md`](04-style/09-reduce-nesting.md) | Style › Reduce Nesting | — | 116 |
| [`04-style/10-unnecessary-else.md`](04-style/10-unnecessary-else.md) | Style › Unnecessary Else | — | 59 |
| [`04-style/11-top-level-variable-declarations.md`](04-style/11-top-level-variable-declarations.md) | Style › Top-level Variable Declarations | — | 134 |
| [`04-style/12-prefix-unexported-globals-with.md`](04-style/12-prefix-unexported-globals-with.md) | Style › Prefix Unexported Globals with _ | — | 131 |
| [`04-style/13-embedding-in-structs.md`](04-style/13-embedding-in-structs.md) | Style › Embedding in Structs | — | 466 |
| [`04-style/14-local-variable-declarations.md`](04-style/14-local-variable-declarations.md) | Style › Local Variable Declarations | — | 123 |
| [`04-style/15-nil-is-a-valid-slice.md`](04-style/15-nil-is-a-valid-slice.md) | Style › nil is a valid slice | — | 219 |
| [`04-style/16-reduce-scope-of-variables.md`](04-style/16-reduce-scope-of-variables.md) | Style › Reduce Scope of Variables | — | 218 |
| [`04-style/17-avoid-naked-parameters.md`](04-style/17-avoid-naked-parameters.md) | Style › Avoid Naked Parameters | — | 136 |
| [`04-style/18-use-raw-string-literals-to-avoid-escaping.md`](04-style/18-use-raw-string-literals-to-avoid-escaping.md) | Style › Use Raw String Literals to Avoid Escaping | — | 52 |
| [`04-style/19-initializing-structs.md`](04-style/19-initializing-structs.md) | Style › Initializing Structs | — | 336 |
| [`04-style/20-initializing-maps.md`](04-style/20-initializing-maps.md) | Style › Initializing Maps | — | 204 |
| [`04-style/21-format-strings-outside-printf.md`](04-style/21-format-strings-outside-printf.md) | Style › Format Strings outside Printf | — | 62 |
| [`04-style/22-naming-printf-style-functions.md`](04-style/22-naming-printf-style-functions.md) | Style › Naming Printf-style Functions | — | 95 |
| [`05-patterns.md`](05-patterns.md) | Patterns | Test Tables; Functional Options | 1356 |
| [`06-linting.md`](06-linting.md) | Linting | Lint Runners | 178 |
