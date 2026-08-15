# Vendored sources — provenance and licenses

The files under this directory are **verbatim copies of upstream documents**, vendored so
that an agent using this skill can consult the primary sources without network access.
They are not part of this project's own work and are not covered by the repository's
MIT license — each retains the license of its upstream project, recorded below and in the
HTML comment at the top of every file.

Do not edit these files. To refresh them, run `python3 tools/vendor-sources.py` from the
repository root (requires `pandoc`), then update the fetch date below.

All copies were fetched on **2026-08-15**. Full license texts are in [`LICENSES/`](LICENSES/).

## Layout

A document large enough to blow up an agent's context (over ~6000 words) is **split into
per-section chunks** and becomes a directory with its own `INDEX.md`; smaller ones stay a
single file. [`INDEX.md`](INDEX.md) at this level lists every document. The `Local copy`
column below points at the entry file — the `INDEX.md` for a split document, the file
itself otherwise.

Splitting is mechanical: `##` sections, with a second level of `###` splitting for any
section still over ~2500 words. Each chunk keeps the full provenance header plus its
`Chunk: i/n — Section` line, so a chunk read on its own is still attributable.

Links *inside* these documents that point at the upstream site's other pages do not
resolve locally — follow the `Source:` URL in the file's header. The exception is the
three Rust mdBooks, which keep the upstream file tree, so their cross-chapter links work.

## Go

| Local copy | Upstream | License |
|---|---|---|
| `go/effective-go/INDEX.md` | [Effective Go](https://go.dev/doc/effective_go) (`golang/website`) | BSD-3-Clause (code) + CC-BY-3.0 (text) — © The Go Authors |
| `go/go-doc-comments.md` | [Go Doc Comments](https://go.dev/doc/comment) (`golang/website`) | BSD-3-Clause + CC-BY-3.0 — © The Go Authors |
| `go/go-code-review-comments.md` | [Go Code Review Comments](https://go.dev/wiki/CodeReviewComments) (`golang/wiki`) | BSD-3-Clause + CC-BY-3.0 — © The Go Authors |
| `go/google-go-style-guide.md` | [Google Go Style Guide](https://google.github.io/styleguide/go/guide) | CC-BY-3.0 — © Google |
| `go/google-go-style-decisions/INDEX.md` | [Google Go Style Decisions](https://google.github.io/styleguide/go/decisions) | CC-BY-3.0 — © Google |
| `go/google-go-best-practices/INDEX.md` | [Google Go Best Practices](https://google.github.io/styleguide/go/best-practices) | CC-BY-3.0 — © Google |
| `go/uber-go-style-guide/INDEX.md` | [Uber Go Style Guide](https://github.com/uber-go/guide) | Apache-2.0 — © Uber Technologies |

## Python

| Local copy | Upstream | License |
|---|---|---|
| `python/pep-0008/INDEX.md` | [PEP 8](https://peps.python.org/pep-0008/) | Public domain (per the PEP's own Copyright section) |
| `python/pep-0020.md` | [PEP 20](https://peps.python.org/pep-0020/) | Public domain |
| `python/pep-0257.md` | [PEP 257](https://peps.python.org/pep-0257/) | Public domain |
| `python/pep-0484/INDEX.md` | [PEP 484](https://peps.python.org/pep-0484/) | Public domain |
| `python/pep-0604.md` | [PEP 604](https://peps.python.org/pep-0604/) | Public domain or CC0-1.0, "whichever is more permissive" |
| `python/google-python-style-guide/INDEX.md` | [Google Python Style Guide](https://google.github.io/styleguide/pyguide.html) | CC-BY-3.0 — © Google |

## Rust

| Local copy | Upstream | License |
|---|---|---|
| `rust/rust-api-guidelines/INDEX.md` | [Rust API Guidelines](https://rust-lang.github.io/api-guidelines/) | MIT OR Apache-2.0 — © The Rust Project Developers |
| `rust/rust-style-guide/INDEX.md` | [Rust Style Guide](https://doc.rust-lang.org/stable/style-guide/) (`rust-lang/rust`) | MIT OR Apache-2.0 — © The Rust Project Developers |
| `rust/rust-design-patterns/INDEX.md` | [Rust Design Patterns](https://rust-unofficial.github.io/patterns/) | MPL-2.0 — © rust-unofficial contributors |
| `rust/cargo-project-layout.md` | [Cargo Package Layout](https://doc.rust-lang.org/cargo/guide/project-layout.html) | MIT OR Apache-2.0 — © The Rust Project Developers |

The three mdBook sources keep one file per upstream chapter in the original directory
tree; their `INDEX.md` is the upstream `SUMMARY.md`, annotated with per-chapter word
counts. Because the tree is preserved, the books' own cross-chapter links resolve locally.

## TypeScript

| Local copy | Upstream | License |
|---|---|---|
| `typescript/google-typescript-style-guide/INDEX.md` | [Google TypeScript Style Guide](https://google.github.io/styleguide/tsguide.html) | CC-BY-3.0 — © Google |
| `typescript/handbook-narrowing.md` | [TS Handbook — Narrowing](https://www.typescriptlang.org/docs/handbook/2/narrowing.html) | CC-BY-4.0 — © Microsoft (`microsoft/TypeScript-Website`) |
| `typescript/declaration-files-dos-and-donts.md` | [TS — Do's and Don'ts](https://www.typescriptlang.org/docs/handbook/declaration-files/do-s-and-don-ts.html) | CC-BY-4.0 — © Microsoft |

## Java

| Local copy | Upstream | License |
|---|---|---|
| `java/google-java-style-guide/INDEX.md` | [Google Java Style Guide](https://google.github.io/styleguide/javaguide.html) | CC-BY-3.0 — © Google |

## Deliberately not vendored

These sources stay as links only in `references/*.md`:

| Source | Why |
|---|---|
| [JLS §6.1 Naming Conventions](https://docs.oracle.com/javase/specs/jls/se21/html/jls-6.html#jls-6.1) | Oracle copyright, no redistribution license. |
| [Oracle Code Conventions for Java (1999)](https://www.oracle.com/java/technologies/javase/codeconventions-contents.html) | Oracle copyright, archival page. |
| *Effective Java, 3rd Edition* | Copyrighted book, no online edition. |
| [golang-standards/project-layout](https://github.com/golang-standards/project-layout) | Its `LICENSE.md` reads only "Hacker license!" — no actual grant, so redistribution terms are undefined. |
| [pyproject.toml specification](https://packaging.python.org/en/latest/specifications/pyproject-toml/) | `pypa/packaging.python.org` ships no LICENSE file. |
| Tool documentation — golangci-lint, ruff, black, isort, mypy, pyright, pylint, bandit, Clippy lint list, typescript-eslint, tsconfig reference, Prettier, Biome, google-java-format, Spotless, Checkstyle, Error Prone, SpotBugs, PMD | Version-specific and fast-moving; an offline snapshot would go stale and mislead. Consult the live docs for flags and rule names. |

## Attribution required by the CC-BY licenses

The Google style guides (Go, Python, TypeScript, Java) are © Google, licensed
[CC-BY-3.0](LICENSES/CC-BY-3.0.txt); the TypeScript Handbook pages are © Microsoft,
licensed [CC-BY-4.0](LICENSES/CC-BY-4.0.txt). The copies here are unmodified except for
HTML→Markdown conversion (via pandoc), the split into per-section chunk files, and the
provenance header added at the top of each file. No wording was changed.
