<!--
Vendored copy for offline reference. Do not edit.
Title:   Google TypeScript Style Guide
Source:  https://raw.githubusercontent.com/google/styleguide/gh-pages/tsguide.html
License: CC-BY-3.0 (google/styleguide)
Fetched: 2026-08-15
Chunk:   30/32 — Toolchain requirements
Index:   ./INDEX.md
-->

## Toolchain requirements

Google style requires using a number of tools in specific ways, outlined here.

<span id="clang-format"></span> <span id="google-format"></span> <span id="use-the-google3-formatter"></span> <span id="source-code-formatting"></span> <span id="appendices-clang-format"></span> <span id="formatting"></span> <span id="formatting-array-literals"></span> <span id="formatting-block-indentation"></span> <span id="formatting-column-limit"></span> <span id="formatting-empty-blocks"></span> <span id="formatting-function-expressions"></span> <span id="formatting-nonempty-blocks"></span> <span id="formatting-object-literals"></span> <span id="formatting-one-statement-perline"></span> <span id="formatting-statements"></span> <span id="formatting-switch-statements"></span> <span id="formatting-vertical-whitespace"></span> <span id="formatting-whitespace"></span>

### TypeScript compiler

All TypeScript files must pass type checking using the standard tool chain.

#### @ts-ignore

Do not use `@ts-ignore` nor the variants `@ts-expect-error` or `@ts-nocheck`.

<div class="section zippy">

Why?

They superficially seem to be an easy way to “fix” a compiler error, but in practice, a specific compiler error is often caused by a larger problem that can be fixed more directly.

For example, if you are using `@ts-ignore` to suppress a type error, then it's hard to predict what types the surrounding code will end up seeing. For many type errors, the advice in [how to best use `any`](#any) is useful.

</div>

You may use `@ts-expect-error` in unit tests, though you generally *should not*. `@ts-expect-error` suppresses all errors. It's easy to accidentally over-match and suppress more serious errors. Consider one of:

- When testing APIs that need to deal with unchecked values at runtime, add casts to the expected type or to `any` and add an explanatory comment. This limits error suppression to a single expression.
- Suppress the lint warning and document why, similar to [suppressing `any` lint warnings](#any-suppress).

### Conformance

Google TypeScript includes several *conformance frameworks*, [tsetse](https://tsetse.info) and [tsec](https://github.com/google/tsec).

These rules are commonly used to enforce critical restrictions (such as defining globals, which could break the codebase) and security patterns (such as using `eval` or assigning to `innerHTML`), or more loosely to improve code quality.

Google-style TypeScript must abide by any applicable global or framework-local conformance rules.

<span id="jsdoc"></span> <span id="formatting-comments"></span>
