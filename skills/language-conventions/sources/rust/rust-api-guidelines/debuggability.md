<!--
Vendored copy for offline reference. Do not edit.
Title:   Rust API Guidelines
Source:  https://rust-lang.github.io/api-guidelines/debuggability.html
License: MIT OR Apache-2.0 (The Rust Project Developers)
Fetched: 2026-08-15
Index:   see INDEX.md at the root of this directory
-->

# Debuggability


<a id="c-debug"></a>
## All public types implement `Debug` (C-DEBUG)

If there are exceptions, they are rare.


<a id="c-debug-nonempty"></a>
## `Debug` representation is never empty (C-DEBUG-NONEMPTY)

Even for conceptually empty values, the `Debug` representation should never be
empty.

```rust
let empty_str = "";
assert_eq!(format!("{:?}", empty_str), "\"\"");

let empty_vec = Vec::<bool>::new();
assert_eq!(format!("{:?}", empty_vec), "[]");
```
