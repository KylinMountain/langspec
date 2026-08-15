---
name: language-conventions
description: Beyond-the-syntax coding conventions and idioms per language (Go/Python/Rust/TypeScript/Java) — naming, error handling, API design, project layout, lint toolchains. Use when writing or reviewing code in these languages, judging whether naming is idiomatic (e.g. Go package names do not stutter, Python class names are not overlong), or configuring checks such as ruff/clippy/golangci-lint/eslint/checkstyle for a project.
---

# Language Conventions — Idiomatic Usage Rules

Syntactically correct ≠ idiomatic. This skill answers "what are this language's conventions/idioms", covering the taste that linters can't enforce, and delegates mechanically checkable rules to tools.

## When to use

- **Before writing code**: read the corresponding language's `references/<lang>.md` and follow its rules and ✓/✗ examples
- **When reviewing code**: check item by item against the "Common AI anti-patterns" section of that language's file
- **When configuring the toolchain**: copy the minimal config and CI commands from the "Lint toolchain" section of that language's file
- **When you need the exact upstream wording**: the primary documents are vendored under `sources/` — read them from disk instead of fetching them from the network. See "Looking up a primary source" below.

## Looking up a primary source

`references/<lang>.md` is the distilled answer and is usually enough. Go to `sources/` only
to quote or verify exact upstream wording. Large documents there are **split into
per-section chunks** (350 files, none over ~5k tokens) precisely so you never have to load
a whole style guide:

1. `grep -ri "<the rule>" sources/<lang>/` — the path of the match tells you the section.
2. Read **only the file that matched.** Its header names the document, section, and source URL.
3. Browsing rather than searching? Open the document's `INDEX.md` (section list with word
   counts) and pick one chunk. [sources/INDEX.md](sources/INDEX.md) lists every document.

Never read a whole document directory, and never cat multiple chunks "for context" — one
chunk is self-contained and attributable. [sources/NOTICE.md](sources/NOTICE.md) records
provenance, licenses, and the sources that are deliberately link-only (Oracle's JLS, tool
docs, and others).

## Cross-language principles (the six categories AI-generated code violates most often)

1. **Naming that doesn't stutter or pile up context**: Go `io.Reader`, not `io.IOReader`; no `I` prefix on TS interfaces; don't cram fully-qualified names into class names (counterexample: `TransitRouterBandwidthPackageForDescribeTransitRouterBandwidthPackagesOutput`)
2. **Error handling follows the language's own idioms**: in Go, handle `if err != nil` immediately; in Rust library code, return `Result` and propagate with `?`, no `unwrap()`; in Python, catch specific exceptions, no bare `except:`; in Java, don't swallow exceptions or use them for control flow; in TS, values caught by `catch` are `unknown` and need narrowing
3. **Don't let Java/C# habits spill over**: no `Get`/`get_` prefix on getters in Go/Rust; Python has no true private — the single-underscore convention is enough
4. **Truthiness and comparisons per language**: Python `is None`, not `== None`; TS defaults use `??`, not `||`; Go error strings are lowercase with no trailing punctuation
5. **Loops use high-level abstractions**: Python comprehensions, Rust iterator adapters, Go `range` — avoid hand-written index loops
6. **Layout follows community standards**: don't bring Java's `com.example.deep` package trees into Go/Python projects

## Per-language quick look

- **Go** — short package names that aren't repeated inside identifiers; getters without `Get`; `ctx context.Context` as the first parameter; initialisms stay all-caps (`userID`, not `userId`). See [references/go.md](references/go.md)
- **Python** — functions and variables `snake_case`, classes `PascalCase`; `is None`; no mutable default arguments; resources managed with `with`; modern type syntax `X | None`, `list[int]`. See [references/python.md](references/python.md)
- **Rust** — conversion prefixes `as_`/`to_`/`into_` carry meaning; parameters take `&str`, not `&String`; no `unwrap()` in library code (tests/bins as needed); implement common traits like `Debug` on public types early. See [references/rust.md](references/rust.md)
- **TypeScript** — no `any`, use `unknown` + narrowing; named exports, no default export; no `I` prefix on interfaces; `??`/`?.`; string-literal unions over enums. See [references/typescript.md](references/typescript.md)
- **Java** — immutable classes + defensive copies; return empty collections instead of null, `Optional` only as a return type; always annotate `@Override`; `try-with-resources`; no wildcard imports. See [references/java.md](references/java.md)

## Lint toolchain cheat sheet

| Language | Formatter | Linter | Type checker |
|---|---|---|---|
| Go | gofmt / goimports | go vet, staticcheck, golangci-lint | compiler |
| Python | ruff format / black | ruff, bandit | mypy / pyright |
| Rust | rustfmt | clippy | compiler |
| TypeScript | prettier / biome | eslint + typescript-eslint | tsc --strict |
| Java | google-java-format / spotless | checkstyle, Error Prone, SpotBugs | compiler |

The minimal working config and CI commands for each tool are in the "Lint toolchain" section of the corresponding references file. Principle: hand every mechanically enforceable rule to CI; humans/agents only maintain the taste that linters can't cover.
