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

### Claude Code (plugin marketplace, recommended)

```bash
# Inside a Claude Code session
/plugin marketplace add git@home:KylinMountain/langspec.git
/plugin install language-conventions@langspec

# Or from the terminal (any git URL works; use the owner/repo shorthand once mirrored to GitHub)
claude plugin marketplace add git@home:KylinMountain/langspec.git
claude plugin install language-conventions@langspec
```

### Kimi Code

```bash
# Globally (available in all projects)
cp -r .kimi-code/skills/language-conventions ~/.kimi-code/skills/

# Or per-project: copy .kimi-code/skills/language-conventions into the target project's .kimi-code/skills/
```

### Other agent tools / manual

The skill is standard Agent Skills format (a `SKILL.md` with YAML frontmatter + markdown) — any tool compatible with that spec can load it directly:

```bash
# Manual install for Claude Code (without the marketplace)
cp -r .kimi-code/skills/language-conventions ~/.claude/skills/
```

Just browsing? Read the files under `.kimi-code/skills/language-conventions/` directly.

## Usage

- **Before writing code**: read `references/<lang>.md` and follow its rules and ✓/✗ examples
- **When reviewing code**: check against the language's "Common AI anti-patterns" section
- **Setting up a toolchain**: copy the minimal config and CI commands from the "Lint toolchain" section and let machines enforce the mechanical rules

## Repository layout

```
├── .claude-plugin/marketplace.json          # Claude Code marketplace manifest
├── .kimi-code/skills/language-conventions/  # single source of the skill (Kimi Code project-skill layout)
│   ├── SKILL.md                             # entry: cross-language principles + per-language quick looks + lint table
│   └── references/                          # per-language references (7-section structure)
│       ├── go.md  python.md  rust.md  typescript.md  java.md
├── research/                                # raw web-research material (all rule sources)
└── docs/superpowers/                        # design spec and implementation plan
```

## Sources

All rules are distilled from authoritative documents, with links actually verified during research: Effective Go, Go Code Review Comments, Uber Go Style Guide, PEP 8/20/257, Google Python Style Guide, Rust API Guidelines, Rust Style Guide, the Clippy lint list, Google TypeScript Style Guide, TypeScript Handbook, typescript-eslint, Google Java Style Guide, and Effective Java. See `research/` for the full material.

## License

TBD (to be added before publication — MIT or Apache-2.0 recommended).
