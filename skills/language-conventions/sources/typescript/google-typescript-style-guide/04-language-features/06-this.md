<!--
Vendored copy for offline reference. Do not edit.
Title:   Google TypeScript Style Guide
Source:  https://raw.githubusercontent.com/google/styleguide/gh-pages/tsguide.html
License: CC-BY-3.0 (google/styleguide)
Fetched: 2026-08-15
Chunk:   11/32 — Language features › this
Index:   ./INDEX.md
-->

### this

Only use `this` in class constructors and methods, functions that have an explicit `this` type declared (e.g. `function func(this: ThisType, ...)`), or in arrow functions defined in a scope where `this` may be used.

Never use `this` to refer to the global object, the context of an `eval`, the target of an event, or unnecessarily `call()`ed or `apply()`ed functions.

``` ts
this.alert('Hello');
```
