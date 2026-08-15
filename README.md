# langspec

Language conventions and idioms **beyond syntax** — packaged as an installable skill for AI coding agents (and a good read for humans too).

Syntactically correct ≠ idiomatic. Every language has a set of conventions that experienced developers take for granted but AI-generated code routinely violates: no stuttering names, idiomatic error handling, community-standard project layout… This repo systematizes those conventions — one reference per language, every rule with ✓/✗ examples — plus minimal configs for each language's lint/format toolchain. **Anything a machine can check goes to CI; the docs carry only the taste that linters can't.**

Languages covered: **Go · Python · Rust · TypeScript · Java**

## Why

- AI-generated code is always syntactically valid, yet it produces things like `TransitRouterBandwidthPackageForDescribeTransitRouterBandwidthPackagesOutput` — a fully qualified name crammed into a class name (real case: [volcengine-python-sdk#54](https://github.com/volcengine/volcengine-python-sdk/issues/54)).
- OpenAI's [Harness engineering](https://openai.com/index/harness-engineering/) describes the method: enforce conventions *mechanically* — encode what linters can check into lint configs, and keep only what they can't in documentation.

## What the rules look like

Every rule is concrete and checkable, with ✓/✗ examples:

```go
// ✗ stuttering: package name repeated in the identifier
type IOReader interface { ... }        // io.IOReader
// ✓
type Reader interface { ... }          // io.Reader
```

```python
# ✗ mutable default argument (one of the most common AI mistakes)
def f(xs=[]):
    ...
# ✓
def f(xs=None):
    xs = xs or []
```

```rust
// ✗ needlessly specific parameter type (clippy::ptr_arg)
fn greet(name: &String) { ... }
// ✓
fn greet(name: &str) { ... }
```

Each language has one reference file with a fixed 7-section structure:

1. **Authoritative documents** — rule sources with verified official links (Effective Go, PEP 8, Rust API Guidelines, Google TS/Java Style Guides, …)
2. **Naming conventions**
3. **Error-handling idioms**
4. **API / type-design idioms**
5. **Project layout conventions**
6. **Common AI anti-patterns** — the "translated-from-another-language" smell list
7. **Lint toolchain** — minimal working configs + CI commands for ruff / clippy / golangci-lint / eslint / checkstyle etc.

## Install

The skill itself is plain **Agent Skills format** — one `SKILL.md` + markdown references, zero tool-specific code. Every tool below loads the exact same files from `skills/language-conventions/`; only the install location differs.

| Tool | Install |
|---|---|
| **Claude Code** | `claude plugin marketplace add KylinMountain/langspec` then `claude plugin install language-conventions@langspec` (or copy to `~/.claude/skills/`) |
| **Codex CLI** | `cp -r skills/language-conventions ~/.codex/skills/` (or into the project's `.agents/skills/` — the shared cross-agent discovery directory) |
| **Kimi Code** | `cp -r skills/language-conventions ~/.kimi-code/skills/` (or into the project's `.kimi-code/skills/`) |
| **Any Agent-Skills-compatible tool** | Copy `skills/language-conventions/` into that tool's skills directory |
| **No skill support?** | Paste `SKILL.md` into your `AGENTS.md` / `CLAUDE.md`, or just read the files — they're plain markdown |

Claude Code users can also run everything from inside a session:

```bash
/plugin marketplace add KylinMountain/langspec
/plugin install language-conventions@langspec
```

Just browsing? Read the files under `skills/language-conventions/` directly.

## Usage

- **Before writing code**: read `references/<lang>.md` and follow its rules and ✓/✗ examples
- **When reviewing code**: check against the language's "Common AI anti-patterns" section
- **Setting up a toolchain**: copy the minimal config and CI commands from the "Lint toolchain" section and let machines enforce the mechanical rules

## Repository layout

```
├── .claude-plugin/marketplace.json  # Claude Code marketplace manifest
└── skills/language-conventions/     # the skill (standard Agent Skills layout)
    ├── SKILL.md                     # entry: cross-language principles + per-language quick looks + lint table
    ├── references/                  # per-language references (7-section structure)
    │   ├── go.md  python.md  rust.md  typescript.md  java.md
    └── sources/                     # vendored upstream documents, for offline lookup
        ├── INDEX.md                 # every document; large ones are split into chunks
        ├── NOTICE.md                # provenance + license of every vendored file
        ├── LICENSES/                # full license texts (CC-BY-3.0/4.0, Apache-2.0, MPL-2.0, MIT, BSD-3)
        └── go/ python/ rust/ typescript/ java/
```

## Sources

All rules are distilled from authoritative documents, with links actually verified during research: Effective Go, Go Code Review Comments, Uber Go Style Guide, PEP 8/20/257, Google Python Style Guide, Rust API Guidelines, Rust Style Guide, the Clippy lint list, Google TypeScript Style Guide, TypeScript Handbook, typescript-eslint, Google Java Style Guide, and Effective Java.

Those primary documents that carry an open license are **vendored verbatim** under
`skills/language-conventions/sources/`, so an agent can check the exact upstream wording
without network access. Every reference file links its local copy from the "Authoritative
documents" table.

Documents big enough to swamp an agent's context (Effective Go, the Google style guides,
PEP 484, the Rust books…) are **split into per-section chunks** — 350 files, none over
~5k tokens, each with an `INDEX.md` and its own provenance header. The lookup path is
grep → read the single chunk that matched, never a whole style guide. Sources without a redistribution license (Oracle's JLS, the archived
1999 Oracle Code Conventions, *Effective Java*) and fast-moving tool documentation
(ruff, Clippy's lint list, typescript-eslint, …) stay as links only — see
[sources/NOTICE.md](skills/language-conventions/sources/NOTICE.md).

## License

The project's own work — `SKILL.md`, `references/`, and everything else outside
`skills/language-conventions/sources/` — is [MIT](LICENSE).

Files under `skills/language-conventions/sources/` are third-party documents redistributed
under their own licenses (CC-BY-3.0/4.0, Apache-2.0, MPL-2.0, MIT OR Apache-2.0,
BSD-3-Clause, public domain). Per-file provenance and attribution are in
[sources/NOTICE.md](skills/language-conventions/sources/NOTICE.md); full license texts are
in [sources/LICENSES/](skills/language-conventions/sources/LICENSES/).
