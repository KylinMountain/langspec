<!--
Vendored copy for offline reference. Do not edit.
Title:   Google Go Style Decisions
Source:  https://raw.githubusercontent.com/google/styleguide/gh-pages/go/decisions.md
License: CC-BY-3.0 (google/styleguide)
Fetched: 2026-08-15
Chunk:   22/39 — Language › Type aliases
Index:   ./INDEX.md
-->

### Type aliases

<a id="TOC-TypeAliases"></a>

Use a *type definition*, `type T1 T2`, to define a new type. Use a
[*type alias*], `type T1 = T2`, to refer to an existing type without defining a
new type. Type aliases are rare; their primary use is to aid migrating packages
to new source code locations. Don't use type aliasing when it is not needed.

[*type alias*]: http://golang.org/ref/spec#Type_declarations

<a id="use-percent-q"></a>
