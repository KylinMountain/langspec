# Rust Language Conventions and Idioms

> This file is the Rust reference for the language-conventions skill. Read it through before writing or reviewing Rust code; the rules are distilled from the verified authoritative documents listed below.

> An idiom specification for AI coding agents: every rule is checkable and actionable, with ✓/✗ examples.

## Authoritative documents

| Document | URL | Status | Local copy |
| --- | --- | --- | --- |
| Rust API Guidelines | https://rust-lang.github.io/api-guidelines/ | Official API design guide written by the Rust library team; every rule has a C-XXX number (e.g. C-GETTER); self-described as "guidelines, not mandates" | [`rust/rust-api-guidelines/INDEX.md`](../sources/rust/rust-api-guidelines/INDEX.md) |
| Rust Style Guide | https://doc.rust-lang.org/stable/style-guide/ | Official definition of the default style, the reference standard for rustfmt; 4-space indentation, 100-column line width, trailing commas, etc. | [`rust/rust-style-guide/INDEX.md`](../sources/rust/rust-style-guide/INDEX.md) |
| Clippy documentation and lint list | https://doc.rust-lang.org/clippy/ and https://rust-lang.github.io/rust-clippy/master/index.html | The official lint tool, currently 828 lints, categorized as correctness(deny)/suspicious/style/complexity/perf(warn)/pedantic/nursery/restriction/cargo(allow) | — |
| Rust Design Patterns | https://rust-unofficial.github.io/patterns/ | Community-maintained (rust-unofficial org) collection of design patterns/idioms/anti-patterns; unofficial but the de facto standard reference | [`rust/rust-design-patterns/INDEX.md`](../sources/rust/rust-design-patterns/INDEX.md) |
| Cargo Package Layout | https://doc.rust-lang.org/cargo/guide/project-layout.html | Directory layout conventions from the official Cargo guide | [`rust/cargo-project-layout.md`](../sources/rust/cargo-project-layout.md) |

## Naming conventions

### Casing follows RFC 430 (C-CASE)

Type-level constructs use `UpperCamelCase`, value-level constructs use `snake_case`, constants/statics use `SCREAMING_SNAKE_CASE`, and lifetimes use a short lowercase name like `'a`.

```rust
// ✓
struct HttpServer;
fn parse_config() {}
const MAX_RETRIES: u32 = 3;
// ✗
struct http_server;
fn ParseConfig() {}
const max_retries: u32 = 3;
```

Acronyms count as one word: `Uuid` not `UUID`, `Usize` not `USize`, `is_xid_start` not `is_x_id_start`.
In snake_case a word must not be a single letter (unless it is the last word): `btree_map` not `b_tree_map`, but `PI_2` not `PI2`.
Crate names must not use `-rs`/`-rust` prefixes or suffixes — "every crate is Rust".

### Conversion method prefixes `as_` / `to_` / `into_` (C-CONV)

| Prefix | Cost | Ownership |
| --- | --- | --- |
| `as_` | free | borrowed → borrowed |
| `to_` | expensive | borrowed → borrowed/owned |
| `into_` | varies | owned → owned (consumes self) |

```rust
// ✓: as_ for free views, to_ for expensive conversions, into_ for consuming conversions
s.as_bytes()        // &str -> &[u8], zero cost
path.to_str()       // carries a UTF-8 validation cost, so it cannot be called as_str
string.into_bytes() // String -> Vec<u8>, transfers ownership
// ✗: naming an expensive UTF-8 validation as_str (implies it is free)
```

Wrapper types use `into_inner()` to extract the inner value (e.g. `BufReader::into_inner`).

### Getters take no `get_` prefix (C-GETTER)

```rust
// ✓
pub fn first(&self) -> &First { &self.first }
pub fn first_mut(&mut self) -> &mut First { &mut self.first }
// ✗
pub fn get_first(&self) -> &First { &self.first }
pub fn get_first_mut(&mut self) -> &mut First { &mut self.first }
```

### The iterator method trio (C-ITER / C-ITER-TY)

Collection types provide `iter()` (`Item = &U`), `iter_mut()` (`Item = &mut U`), and `into_iter()` (`Item = U`); the return type names correspond to the methods: `iter()` returns `Iter`, `into_iter()` returns `IntoIter`.

### Other naming rules

- **C-FEATURE**: feature names contain no placeholder words — use `std` not `use-std`/`with-std`; features must be additive, and negative names like `no-abc` are forbidden.
- **C-WORD-ORDER**: keep word order consistent and aligned with std; error types use "verb-object-Error": `ParseIntError` not `IntParseError`.
- Constructors are named `new` or `with_more_details`; conversion constructors use `from_some_other_type`.

## Error-handling idioms

### Recoverable errors return `Result<T, E>`; error types must be "well-behaved" (C-GOOD-ERR)

The error type of a public function must implement `std::error::Error` + `Display`, and should be `Send + Sync` (otherwise it cannot cross threads or be boxed into `io::Error`). **Never use `()` as an error type** — it implements neither `Error` nor `Display`, so it cannot work with `?` or error libraries.

```rust
// ✗
fn do_the_thing() -> Result<Wow, ()> { todo!() }
// ✓
#[derive(Debug)]
struct DoError;
impl std::fmt::Display for DoError { /* ... */ }
impl std::error::Error for DoError {}
fn do_the_thing() -> Result<Wow, DoError> { todo!() }
```

Error message convention: **lowercase initial, no trailing punctuation, concise**, e.g. `"invalid IP address syntax"`. Do not implement the deprecated `Error::description()`.

### Use `?` in doc examples, not `unwrap`/`try!` (C-QUESTION-MARK)

```rust
/// ```
/// # fn main() -> Result<(), Box<dyn std::error::Error>> {
/// let f = std::fs::File::open("x")?;   // ✓ hidden lines wrap main; the example uses ?
/// # Ok(()) }
/// ```
```

### The three documentation sections (C-FAILURE)

Functions that can fail get `# Errors`; functions that can panic get `# Panics`; an `unsafe fn` must have `# Safety` stating the invariants the caller must uphold.

### Layering in practice

Library crates typically derive structured error enums with `thiserror`; applications/bins use `anyhow` for error propagation and context attachment (the community de facto standard). Panics are reserved for program bugs (broken invariants); caller errors always go through `Result`.

## API / type-design idioms

### Implement common traits eagerly (C-COMMON-TRAITS)

The orphan rule prevents downstream crates from adding impls, so public types should proactively implement: `Copy`, `Clone`, `Eq`, `PartialEq`, `Ord`, `PartialOrd`, `Hash`, `Debug`, `Display`, `Default`. When a no-argument constructor makes sense, provide both `new()` and `Default` (C-CTOR: `new` is the convention users expect to exist).

### Use the standard conversion traits — and implement only half of them (C-CONV-TRAITS)

```rust
// ✓: implement From; Into comes for free from the blanket impl
impl From<Ipv6Addr> for IpAddr { /* ... */ }
// ✗: implementing Into directly — explicitly forbidden by the API Guidelines
impl Into<IpAddr> for Ipv6Addr { /* ... */ }
```

Same rule: `From`/`TryFrom`/`AsRef`/`AsMut` may be implemented; `Into`/`TryInto` are never written by hand.

### Narrow parameter types; put semantics into types (C-CUSTOM-TYPE / C-NEWTYPE / C-BITFLAG)

```rust
// ✗: bool/Option parameters are meaningless at the call site
fn connect(addr: &str, retry: bool, timeout: Option<u64>) {}
// ✓: use types to convey meaning
enum Retry { No, Yes }
struct Timeout(Duration);
fn connect(addr: &str, retry: Retry, timeout: Timeout) {}
```

Newtypes provide static distinction (`struct UserId(u64)` prevents mixing with `OrderId`); use the `bitflags` crate for sets of flags instead of enums; use the Builder pattern for complex construction (C-BUILDER).

### Other hard rules (all from the checklist)

- **C-DEBUG**: every public type must implement `Debug` (usually `#[derive(Debug)]` suffices), and its `Debug` output must not be empty.
- **C-STRUCT-PRIVATE**: struct fields are private, leaving room to evolve.
- **C-NO-OUT**: functions take no out-parameters; return multiple values as a tuple/struct.
- **C-DEREF**: only smart pointers may implement `Deref`/`DerefMut`; using Deref to simulate inheritance is forbidden (the "Deref polymorphism" anti-pattern).
- **C-RW-VALUE**: generic read/write functions take `R: Read` / `W: Write` by value (std implements the corresponding traits for `&mut R`, so callers can still pass mutable references).
- **C-SERDE**: data structures implement `Serialize`/`Deserialize`, gated behind an optional feature named `serde`, written as `#[cfg_attr(feature = "serde", derive(Serialize, Deserialize))]`.
- **C-COLLECT**: collections implement `FromIterator` and `Extend` to work with `collect()`.
- **C-SEND-SYNC**: types containing raw pointers guard their `Send`/`Sync` status with compile-time assertion tests: `fn assert_send<T: Send>() {}`.
- **C-METHOD / C-OVERLOAD / C-SMART-PTR**: anything with a clear receiver is made a method; operator overloads must not be surprising; smart pointers carry no inherent methods (to avoid clashing with methods of the inner type).

## Project layout conventions

Official Cargo conventions (see the project-layout document):

```text
.
├── Cargo.toml      # package manifest at the root
├── Cargo.lock
├── src/
│   ├── lib.rs      # default library entry point
│   ├── main.rs     # default executable entry point
│   └── bin/        # extra executables: foo.rs or multi-file foo/main.rs
├── benches/        # benchmarks
├── examples/       # examples (cargo run --example simple)
└── tests/          # integration tests (each .rs compiles to a separate crate)
```

- Multi-file bin/example/bench/test targets: put a `main.rs` plus module files in a subdirectory; the target name is the directory name.
- Naming: bin/example/bench/test targets use `kebab-case`; their internal modules follow `snake_case`.
- Module file layout: since the 2018 edition, prefer `foo.rs` + a `foo/` subdirectory over `foo/mod.rs`.
- Unit tests go in a `#[cfg(test)] mod tests` in the same file; integration tests go in `tests/` (they can only access the public API).
- `Cargo.toml` metadata is complete (C-METADATA): `authors`, `description`, `license`, `repository`, `keywords`, `categories`.

## Common AI anti-patterns

### 1. Placating the borrow checker with `.clone()` (official anti-pattern)

The AI's most common "fix" for a borrow error is cloning, which desynchronizes data and masks design problems.

```rust
// ✗: cloning just to silence the compiler
let y = &mut (x.clone());
println!("{x}");
// ✓: restructure ownership — shrink borrow scopes, reorder operations, or use Rc/Arc deliberately (their clone only bumps the refcount)
let y = &mut x;
*y += 1;
println!("{x}");
```

Telltale sign: if removing a `.clone()` fails the borrow check and adding it back passes, suspect this anti-pattern first. `cargo clippy` catches some unnecessary clones (e.g. `clone_on_copy`).

### 2. Overusing `.unwrap()`/`.expect()` in library code and doc examples

```rust
// ✗ (in library functions and doc examples)
let v = serde_json::from_str(s).unwrap();
// ✓: propagate the error
let v = serde_json::from_str(s)?;
```

unwrap should be a conscious decision by the caller; in CI you can enable `unwrap_used = "deny"` for library code (a restriction lint, enabled on demand).

### 3. `get_`-prefixed getters and boolean parameters (naming ported from Java/Python)

See C-GETTER and C-CUSTOM-TYPE under Naming conventions: AI often generates interfaces like `get_name()` and `set_flag(true)`, which are non-idiomatic in Rust.

### 4. Implementing `Into` directly instead of `From`

See C-CONV-TRAITS: AI-generated `impl Into<X> for Y` violates the explicit official prohibition and loses `TryFrom` consistency.

### 5. Parameter types like `&String` / `&Vec<T>` / `&Box<T>`

```rust
// ✗
fn greet(name: &String) {}
fn total(xs: &Vec<i32>) {}
// ✓: take slices/borrows — accepts more callers (String/&str, Vec/array literals all work)
fn greet(name: &str) {}
fn total(xs: &[i32]) {}
```

Clippy's `ptr_arg` / `borrowed_box` detect these automatically.

### 6. Hand-written `match` reinventing `Option`/`Result` combinators

```rust
// ✗
match opt {
    Some(x) => Some(x + 1),
    None => None,
}
// ✓
opt.map(|x| x + 1)
```

Clippy's style/complexity lints target exactly these high-frequency AI redundancies: `manual_map`, `bind_instead_of_map` (`and_then(|x| Some(y))` should be `map`), `bool_comparison` (`if x == true`), etc.

### 7. Writing `#![deny(warnings)]` in code (official anti-pattern)

Any new rustc/Clippy release that introduces a new warning breaks the build, throwing away Rust's stability dividend.

```rust
// ✗: hard-coded in the source
#![deny(warnings)]
```

```bash
# ✓: decouple build settings from code; control them in CI
RUSTFLAGS="-D warnings" cargo build
```

### 8. Returning `()` as the error type / public types missing `Debug`

See C-GOOD-ERR and C-DEBUG: AI often generates `Result<T, ()>` and public structs without `#[derive(Debug)]`; both are explicitly called out and forbidden by the official guidelines.

## Lint toolchain

- **rustfmt**: the official formatter, implementing the Rust Style Guide defaults (4 spaces, 100-column width, block indent preferred over visual indent, trailing commas on multi-line lists). Check command: `cargo fmt --all -- --check`. Minimal `rustfmt.toml` config:

  ```toml
  edition = "2021"
  max_width = 100
  ```

- **Clippy**: the official lint suite (828 lints); correctness(deny)/suspicious/style/complexity/perf are on by default; pedantic/nursery/restriction/cargo are allow-by-default and must be enabled on demand — **never enable the restriction group wholesale** (its lints can contradict each other). Check command: `cargo clippy --all-targets --all-features -- -D warnings`. Recommended config goes in `Cargo.toml` (rustc 1.74+):

  ```toml
  [lints.rust]
  missing_docs = "warn"
  unsafe_code = "forbid"

  [lints.clippy]
  pedantic = { level = "warn", priority = -1 }
  unwrap_used = "deny"   # library code only; bins usually keep allow
  ```

  Threshold settings for individual lints (e.g. `too-many-arguments-threshold`) go in `clippy.toml`.

- **cargo doc / rustdoc**: builds documentation and validates intra-doc links; ```` ``` ```` examples in doc comments are actually compiled and run by `cargo test` as doctests — so example code must compile (C-EXAMPLE). Command: `cargo doc --no-deps --document-private-items`.
- **Minimal CI combination**:

  ```bash
  cargo fmt --all -- --check
  cargo clippy --all-targets --all-features -- -D warnings
  cargo test --all-features        # includes doctests
  cargo doc --no-deps
  ```
