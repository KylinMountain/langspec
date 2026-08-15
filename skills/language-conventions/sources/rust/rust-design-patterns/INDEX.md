<!--
Vendored copy for offline reference. Do not edit.
Title:   Rust Design Patterns — chapter index
Source:  https://rust-unofficial.github.io/patterns/
License: MPL-2.0 (rust-unofficial contributors)
Fetched: 2026-08-15
-->

# Rust Design Patterns — chapter index

One file per upstream chapter, in the original tree (so the chapters'
own relative links resolve locally). **Read only the chapter you need.**

- [Introduction](./intro.md) — 328w
  - [Translations](./translations.md) — 70w
- [Idioms](./idioms/index.md) — 147w
  - [Use borrowed types for arguments](./idioms/coercion-arguments.md) — 753w
  - [Concatenating Strings with format!](./idioms/concat-format.md) — 174w
  - [Constructor](./idioms/ctor.md) — 414w
  - [The Default Trait](./idioms/default.md) — 316w
  - [Collections Are Smart Pointers](./idioms/deref.md) — 450w
  - [Finalisation in Destructors](./idioms/dtor-finally.md) — 633w
  - [`mem::{take(_), replace(_)}`](./idioms/mem-replace.md) — 697w
  - [On-Stack Dynamic Dispatch](./idioms/on-stack-dyn-dispatch.md) — 454w
  - [Foreign function interface (FFI)](./idioms/ffi/intro.md) — 104w
    - [Idiomatic Errors](./idioms/ffi/errors.md) — 479w
    - [Accepting Strings](./idioms/ffi/accepting-strings.md) — 690w
    - [Passing Strings](./idioms/ffi/passing-strings.md) — 482w
  - [Iterating over an Option](./idioms/option-iter.md) — 263w
  - [Pass Variables to Closure](./idioms/pass-var-to-closure.md) — 241w
  - [Privacy For Extensibility](./idioms/priv-extend.md) — 701w
  - [Easy doc initialization](./idioms/rustdoc-init.md) — 424w
  - [Temporary mutability](./idioms/temporary-mutability.md) — 171w
  - [Return consumed arg on error](./idioms/return-consumed-arg-on-error.md) — 245w

- [Design Patterns](./patterns/index.md) — 236w
  - [Behavioural](./patterns/behavioural/intro.md) — 58w
    - [Command](./patterns/behavioural/command.md) — 861w
    - [Interpreter](./patterns/behavioural/interpreter.md) — 619w
    - [Newtype](./patterns/behavioural/newtype.md) — 522w
    - [RAII Guards](./patterns/behavioural/RAII.md) — 583w
    - [Strategy](./patterns/behavioural/strategy.md) — 834w
    - [Visitor](./patterns/behavioural/visitor.md) — 467w
  - [Creational](./patterns/creational/intro.md) — 90w
    - [Builder](./patterns/creational/builder.md) — 509w
    - [Fold](./patterns/creational/fold.md) — 731w
  - [Structural](./patterns/structural/intro.md) — 54w
    - [Compose Structs](./patterns/structural/compose-structs.md) — 567w
    - [Prefer Small Crates](./patterns/structural/small-crates.md) — 330w
    - [Contain unsafety in small modules](./patterns/structural/unsafe-mods.md) — 242w
    - [Avoid complex type bounds with custom traits](./patterns/structural/trait-for-bounds.md) — 611w
  - [Foreign function interface (FFI)](./patterns/ffi/intro.md) — 112w
    - [Object-Based APIs](./patterns/ffi/export.md) — 1691w
    - [Type Consolidation into Wrappers](./patterns/ffi/wrappers.md) — 916w

- [Anti-patterns](./anti_patterns/index.md) — 94w
  - [Clone to satisfy the borrow checker](./anti_patterns/borrow_clone.md) — 454w
  - [`#[deny(warnings)]`](./anti_patterns/deny-warnings.md)
  - [Deref Polymorphism](./anti_patterns/deref.md) — 669w

- [Functional Programming](./functional/index.md) — 104w
  - [Programming paradigms](./functional/paradigms.md) — 448w
  - [Generics as Type Classes](./functional/generics-type-classes.md) — 1409w
  - [Functional Optics](./functional/optics.md) — 2454w

- [Additional Resources](./additional_resources/index.md) — 84w
  - [Design principles](./additional_resources/design-principles.md) — 579w
