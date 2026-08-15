<!--
Vendored copy for offline reference. Do not edit.
Title:   Google TypeScript Style Guide
Source:  https://raw.githubusercontent.com/google/styleguide/gh-pages/tsguide.html
License: CC-BY-3.0 (google/styleguide)
Fetched: 2026-08-15
Chunk:   6/32 — Language features › Local variable declarations
Index:   ./INDEX.md
-->

### Local variable declarations

<span id="variables"></span> <span id="features-use-const-and-let"></span>

#### Use const and let

Always use `const` or `let` to declare variables. Use `const` by default, unless a variable needs to be reassigned. Never use `var`.

``` ts
const foo = otherValue;  // Use if "foo" never changes.
let bar = someValue;     // Use if "bar" is ever assigned into later on.
```

`const` and `let` are block scoped, like variables in most other languages. `var` in JavaScript is function scoped, which can cause difficult to understand bugs. Don't use it.

``` ts
var foo = someValue;     // Don't use - var scoping is complex and causes bugs.
```

Variables *must not* be used before their declaration.

<span id="features-one-variable-per-declaration"></span>

#### One variable per declaration

Every local variable declaration declares only one variable: declarations such as `let a = 1, b = 2;` are not used.

<span id="features-array-literals"></span>
