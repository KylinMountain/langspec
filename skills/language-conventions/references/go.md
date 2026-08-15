# Go Conventions and Idioms

> This file is the Go reference for the language-conventions skill. Read it through before writing or reviewing Go code; the rules are distilled from the verified authoritative documents listed below.

A summary of Go conventions for AI coding agents. ✓/✗ mark good/bad examples.

## Authoritative documents

| Document | URL | Standing/status | Local copy |
|---|---|---| --- |
| Effective Go | https://go.dev/doc/effective_go | Official. States at the top that it was written in 2009 and is no longer actively updated (no generics/modules), yet remains the baseline for core language conventions | [`go/effective-go/INDEX.md`](../sources/go/effective-go/INDEX.md) |
| Go Code Review Comments | https://go.dev/wiki/CodeReviewComments | Official wiki. Positions itself as a supplement to Effective Go, a "shorthand checklist" of code review comments | [`go/go-code-review-comments.md`](../sources/go/go-code-review-comments.md) |
| Go Doc Comments | https://go.dev/doc/comment | Official. The specification of doc comment syntax and conventions (gofmt since Go 1.19 reformats doc comments) | [`go/go-doc-comments.md`](../sources/go/go-doc-comments.md) |
| Google Go Style Guide | https://google.github.io/styleguide/go/guide | Google's official Go style guide, self-described as **normative and canonical** | [`go/google-go-style-guide.md`](../sources/go/google-go-style-guide.md) |
| Google Go Style Decisions | https://google.github.io/styleguide/go/decisions | Companion to the above, normative but not canonical, subordinate to the guide; naming details live mostly here | [`go/google-go-style-decisions/INDEX.md`](../sources/go/google-go-style-decisions/INDEX.md) |
| Google Go Best Practices | https://google.github.io/styleguide/go/best-practices | Auxiliary document in the same series, self-described as neither normative nor canonical | [`go/google-go-best-practices/INDEX.md`](../sources/go/google-go-best-practices/INDEX.md) |
| Uber Go Style Guide | https://github.com/uber-go/guide | Uber's corporate standard, extends Effective Go / CodeReviewComments, the most widely cited third-party guide (raw markdown: raw.githubusercontent.com/uber-go/guide/master/style.md) | [`go/uber-go-style-guide/INDEX.md`](../sources/go/uber-go-style-guide/INDEX.md) |
| golang-standards/project-layout | https://github.com/golang-standards/project-layout | Community collection of layout conventions; its README explicitly states it is **not an official Go standard** | — |
| golangci-lint | https://golangci-lint.run/ | Official site of the mainstream lint aggregator | — |

## Naming conventions

1. **MixedCaps, no underscores or all-caps** — even when this conflicts with conventions from other languages (normative entry in the Google guide; CRC "Mixed Caps").
```go
const MAX_LENGTH = 100   // ✗
var user_name string     // ✗
const maxLength = 100    // ✓ unexported constants don't use MAX_LENGTH either
```
2. **Consistent case for initialisms**: URL, ID, HTTP are all-caps or all-lowercase; Url/Id are forbidden (CRC "Initialisms"; Google decisions gives a mapping table: `xmlAPI`/`XMLAPI`, `appID`, `ServeHTTP`).
```go
func ServeHttp(w, r)     // ✗
var appId string         // ✗
func ServeHTTP(w, r)     // ✓
var appID string         // ✓
```
3. **Package names**: all-lowercase single words, no underscores, no mixedCaps, as short as possible; package name = base name of the source directory (the package in `encoding/base64` is named `base64`). Meaningless package names like `util`/`common`/`misc`/`api`/`types`/`helpers` are forbidden (Effective Go; CRC "Package Names"; Google decisions).
4. **No stuttering**: exported names do not repeat the package name, because callers always refer to them as `pkg.Name` (Effective Go; CRC; Google decisions "Repetition").
```go
type ChubbyFile struct{}  // ✗ chubby.ChubbyFile
func NewWidget() *Widget  // ✗ widget.NewWidget
type File struct{}        // ✓ chubby.File
func New() *Widget        // ✓ the constructor is called New when the package exports only one type
```
5. **Getters have no Get prefix**; setters use the Set prefix (Effective Go "Getters"; Google decisions).
```go
func (o *Obj) GetOwner() string  // ✗
func (o *Obj) Owner() string     // ✓
func (o *Obj) SetOwner(u string) // ✓
```
6. **Single-method interfaces take the -er suffix** (`Reader`/`Writer`/`Stringer`); methods synonymous with a well-known interface keep the same name and signature — string conversion is called `String`, not `ToString` (Effective Go "Interface names").
7. **Variable name length proportional to scope** (CRC "Variable Names"; Google decisions: short names for small scopes of 1–7 lines). Receivers can be one or two letters.
```go
for sliceIndex, item := range items { _ = sliceIndex; _ = item } // ✗
for i, item := range items { _, _ = i, item }                    // ✓
```
8. **Receiver names**: 1–2 letter abbreviation of the type, consistent across all methods of the same type; `this`/`self`/`me` are forbidden (CRC "Receiver Names"; Google decisions).
```go
func (this *Client) Get() {}  // ✗
func (c *Client) Get() {}     // ✓ (use c in the other methods too, don't switch to cl)
```
9. **Name constants by role, not by value**; Hungarian-style `k` prefixes are forbidden (Google decisions "Constant names").
```go
const Twelve = 12         // ✗
const kMaxBufferSize = 64 // ✗
const maxPacketSize = 512 // ✓
```
10. **Error naming**: sentinel error variables take an `Err`/`err` prefix, custom error types take an `Error` suffix (Uber "Error Naming").
```go
var ErrNotFound = errors.New("not found")
type NotFoundError struct{ File string }
```
11. **Doc comments**: required for every exported top-level name; starts with the name of the thing described, a complete sentence ending in a period (Go Doc Comments; CRC "Comment Sentences"/"Doc Comments"). A package comment sits directly above the `package` clause with no blank line, starts with `Package x`, and appears in only one file of a multi-file package; functions returning bool use "reports whether"; a type's concurrency safety and the meaning of its zero value must be documented.
```go
// Request represents a request to run a command.  // ✓
type Request struct{}
// handles requests.                               // ✗ doesn't start with the name, not a full sentence
```

<!-- primary-sources: naming -->

**Primary sources for this section** (full list: [`sources/go/BY-TOPIC.md`](../sources/go/BY-TOPIC.md)):

- Code Review Comments — Initialisms → [`go-code-review-comments.md#initialisms`](../sources/go/go-code-review-comments.md#initialisms)
- Effective Go — Names → [`effective-go/04-names.md`](../sources/go/effective-go/04-names.md)
- Google Style Decisions — Naming → [`google-go-style-decisions/02-naming.md`](../sources/go/google-go-style-decisions/02-naming.md)
- Google Best Practices — Naming → [`google-go-best-practices/02-naming.md`](../sources/go/google-go-best-practices/02-naming.md)
- Uber Style Guide — Guidelines › Avoid Using Built-In Names → [`uber-go-style-guide/02-guidelines/16-avoid-using-built-in-names.md`](../sources/go/uber-go-style-guide/02-guidelines/16-avoid-using-built-in-names.md)

<!-- /primary-sources -->

## Error-handling idioms

1. **error is always the last return value**; no in-band error values (-1/""/null to signal failure). When no explanation is needed, use the `(v, ok)` boolean form (CRC "In-Band Errors").
2. **Never discard an error with `_`**: handle it, return it, or panic in genuinely exceptional cases (CRC "Handle Errors"; Google decisions requires a comment explaining why ignoring it is safe when truly necessary, e.g. `bytes.Buffer.Write`).
3. **Guard-clause indentation (indent error flow)**: indent the error branch and return early, keeping the happy path at minimal indentation, with no dangling else (CRC "Indent Error Flow").
```go
if err != nil {          // ✗
    return err
} else {
    use(f)
}
f, err := os.Open(name)  // ✓
if err != nil {
    return err
}
use(f)
```
4. **Error strings start lowercase, no trailing punctuation** (except proper nouns/initialisms), because errors are embedded into other messages when printed (CRC "Error Strings").
```go
fmt.Errorf("Something bad.") // ✗
fmt.Errorf("something bad")  // ✓
```
5. **Choose the error construction by need** (Uber "Error Types" decision table): no matching + static message → `errors.New`; no matching + dynamic → `fmt.Errorf`; need `errors.Is` matching → exported `var Err...`; need `errors.As` extraction → custom error type. Exported errors are public API.
6. **Wrap errors with `%w` by default** to preserve the causal chain for upstream matching; use `%v` only when you want to hide the underlying error. Drop filler wording like "failed to" from the context (Uber "Error Wrapping").
```go
return fmt.Errorf("failed to create new store: %w", err) // ✗
return fmt.Errorf("new store: %w", err)                  // ✓
```
7. **Handle each error only once**: if you logged it, degrade gracefully and don't return it; if you return it, wrap it first — don't both log and return, which produces duplicate logs (Uber "Handle Errors Once").
8. **Match errors with `errors.Is`/`errors.As`**, not `==` or type assertions — after wrapping, `==` is always false.
```go
if err == io.EOF { }        // ✗
if errors.Is(err, io.EOF) { } // ✓
```
9. **No panic in production code**; `os.Exit`/`log.Fatal` appear only in `main`, ideally once — put business logic in testable functions that return error (CRC "Don't Panic"; Uber "Exit in Main").
```go
func main() {
    if err := run(os.Args[1:]); err != nil {
        fmt.Fprintln(os.Stderr, err)
        os.Exit(1) // note: log.Fatal does not run deferred functions
    }
}
func run(args []string) error { /* ... */ return nil }
```
10. **Use comma-ok for type assertions, map lookups, and channel receives**; the single-return-value assertion panics on failure (Uber "Handle Type Assertion Failures").
```go
t := i.(string)            // ✗ panics on failure
t, ok := i.(string)        // ✓
if !ok { /* ... */ }
```
11. **Exported functions return the `error` interface, not a concrete error type** (such as `*os.PathError`) — a concrete nil pointer boxed into an interface becomes a non-nil interface, a classic trap (Google decisions "Returning errors").

<!-- primary-sources: errors -->

**Primary sources for this section** (full list: [`sources/go/BY-TOPIC.md`](../sources/go/BY-TOPIC.md)):

- Code Review Comments — Don't Panic → [`go-code-review-comments.md#don-t-panic`](../sources/go/go-code-review-comments.md#don-t-panic)
- Effective Go — Errors → [`effective-go/15-errors.md`](../sources/go/effective-go/15-errors.md)
- Google Style Decisions — Errors → [`google-go-style-decisions/05-errors.md`](../sources/go/google-go-style-decisions/05-errors.md)
- Google Best Practices — Error handling › Adding information to errors → [`google-go-best-practices/05-error-handling/02-adding-information-to-errors.md`](../sources/go/google-go-best-practices/05-error-handling/02-adding-information-to-errors.md)
- Uber Style Guide — Guidelines › Errors → [`uber-go-style-guide/02-guidelines/10-errors.md`](../sources/go/uber-go-style-guide/02-guidelines/10-errors.md)

<!-- /primary-sources -->

## API / type-design idioms

1. **Interfaces are defined by the consumer; implementations return concrete types**. Defining interfaces on the implementation side "for mocking" is forbidden; don't define an interface before it has a real user; constructors return concrete types (CRC "Interfaces").
```go
func NewThinger() Thinger  { return thinger{} } // ✗ producer side returns an interface
func NewThinger() *Thinger { return &Thinger{} } // ✓ the consumer defines its own interface
```
2. **Make the zero value useful**: `sync.Mutex` and `bytes.Buffer` are ready to use at their zero value; design your own types to follow this principle (Effective Go).
```go
mu := new(sync.Mutex) // ✗
var mu sync.Mutex     // ✓
mu.Lock()
```
3. **Pointer vs value receivers** (CRC "Receiver Type"): if the method mutates the receiver, or the struct contains synchronization fields like `sync.Mutex` → pointer is required; don't use pointer receivers when the receiver is a map/func/chan; don't mix the two kinds on the same type; when in doubt, use a pointer.
4. **Don't pass pointers to interfaces**; pass small value types like `string` and `io.Reader` by value, not by pointer (Uber "Pointers to Interfaces"; CRC "Pass Values").
```go
func read(r *io.Reader)  // ✗
func read(r io.Reader)   // ✓
```
5. **`context.Context` as the first parameter**, never stored in a struct (CRC "Contexts").
```go
func F(ctx context.Context, arg string) error // ✓
type Server struct{ ctx context.Context }      // ✗
```
6. **Compile-time interface compliance assertions** (Uber "Verify Interface Compliance").
```go
var _ http.Handler = (*Handler)(nil)
```
7. **Struct literals**: field names are mandatory for types from other packages (field order/set is not public API); omit zero-value fields; use `var` for an all-zero struct (Google decisions "Field names"/"Zero-value fields"; Uber "Initializing Structs").
```go
r := csv.Reader{',', '#', 4}                            // ✗
r := csv.Reader{Comma: ',', Comment: '#', FieldsPerRecord: 4} // ✓
t := Time{}                                             // ✗ when all fields are zero
var t Time                                              // ✓
```
8. **Declare empty slices as nil**; APIs do not distinguish nil from empty slices — test emptiness with `len(s)==0`, not `s==nil` (CRC "Declaring Empty Slices"; Google decisions "Nil slices").
```go
t := []string{} // ✗ (justified only when JSON must encode as [] rather than null)
var t []string  // ✓
```
9. **Start enums at 1**, unless the zero value is a meaningful default (Uber "Start Enums at One").
```go
const (
    Add Operation = iota + 1
    Subtract
    Multiply
)
```
10. **Struct fields that participate in serialization must have tags**, making the wire contract explicit and protecting the protocol from refactor-renames (Uber "Use field tags").
```go
type Stock struct {
    Price int    `json:"price"`
    Name  string `json:"name"`
}
```
11. **Copy slices/maps at boundaries**: copy before storing a parameter or returning internal state, to prevent aliasing mutations by the caller (Uber "Copy Slices and Maps at Boundaries").
12. **Prefer synchronous functions**; every goroutine must have a predictable exit time and a way to wait for it — fire-and-forget is forbidden (CRC "Synchronous Functions"/"Goroutine Lifetimes"; Uber "Don't fire-and-forget goroutines").
13. **Use the functional options pattern for optional parameters** (Uber "Functional Options").
```go
type Option func(*options)
func WithTimeout(d time.Duration) Option { return func(o *options) { o.timeout = d } }
func NewServer(addr string, opts ...Option) *Server { /* ... */ }
```
14. **Avoid mutable global variables** (use dependency injection instead); `init()` does no I/O, depends on no environment, and starts no goroutines (Uber "Avoid Mutable Globals"/"Avoid init()"/"No goroutines in init()").
15. **Exported structs do not embed exported types** (leaks implementation, hinders evolution); a mutex is a field, not an embedding (Uber "Avoid Embedding Types in Public Structs"/"Zero-value Mutexes").
```go
type SMap struct {     // ✗ embedding makes Lock/Unlock part of the public API
    sync.Mutex
    data map[string]string
}
type SMap struct {     // ✓
    mu   sync.Mutex
    data map[string]string
}
```
16. **Define `String() string` for types you format-print**, and inside `String` never print the receiver itself with `%s`/`%v` (infinite recursion; convert with `string(m)` first) (Effective Go "Printing").

<!-- primary-sources: api-design -->

**Primary sources for this section** (full list: [`sources/go/BY-TOPIC.md`](../sources/go/BY-TOPIC.md)):

- Code Review Comments — Contexts → [`go-code-review-comments.md#contexts`](../sources/go/go-code-review-comments.md#contexts)
- Effective Go — Interfaces and other types → [`effective-go/11-interfaces-and-other-types.md`](../sources/go/effective-go/11-interfaces-and-other-types.md)
- Google Style Decisions — Language › Receiver type → [`google-go-style-decisions/06-language/13-receiver-type.md`](../sources/go/google-go-style-decisions/06-language/13-receiver-type.md)
- Google Best Practices — Interfaces → [`google-go-best-practices/13-interfaces.md`](../sources/go/google-go-best-practices/13-interfaces.md)
- Uber Style Guide — Patterns → [`uber-go-style-guide/05-patterns.md`](../sources/go/uber-go-style-guide/05-patterns.md)

<!-- /primary-sources -->

## Project layout conventions

Go has **no official layout standard** (the project-layout README states it is unofficial, and that it is overkill for small projects/PoCs). Common community conventions:

- Root at `go.mod`; for a small project, one `main.go` + `go.mod` is enough.
- `cmd/<app>/`: executable entry points; directory name = binary name; keep `main` thin — only imports and calls.
- `internal/`: private code; the Go compiler **enforces** that external modules cannot import it (the only directory name specially treated by the compiler).
- `pkg/`: library code available for external import (a convention, disputed in the community, not required).
- Do not create a `src/` directory (a Java habit); `vendor/` is generated by `go mod vendor`, and library projects don't commit vendor.
- One package per directory; package name = directory base name.
- Tests live next to the source as `foo_test.go`; black-box tests (testing only the exported API) go in `package foo_test`; test data goes in `testdata/` (automatically ignored by the go toolchain), and files/directories starting with `.`/`_` are likewise ignored.
- Import grouping: standard library first, remaining groups separated by blank lines, done automatically by `goimports`; `import _` side-effect imports appear only in main packages and tests; `import .` is forbidden except in tests working around circular dependencies (CRC "Imports").

<!-- primary-sources: layout -->

**Primary sources for this section** (full list: [`sources/go/BY-TOPIC.md`](../sources/go/BY-TOPIC.md)):

- Code Review Comments — Import Blank → [`go-code-review-comments.md#import-blank`](../sources/go/go-code-review-comments.md#import-blank)
- Google Style Decisions — Common libraries → [`google-go-style-decisions/07-common-libraries.md`](../sources/go/google-go-style-decisions/07-common-libraries.md)
- Google Best Practices — Package size → [`google-go-best-practices/03-package-size.md`](../sources/go/google-go-best-practices/03-package-size.md)
- Uber Style Guide — Style › Package Names → [`uber-go-style-guide/04-style/05-package-names.md`](../sources/go/uber-go-style-guide/04-style/05-package-names.md)

<!-- /primary-sources -->

## Common AI anti-patterns

1. **Cargo-culted Java-style naming**: getters with `Get`, interfaces named `IThing`, types with `Struct`/`Manager` suffixes, stuttering package names (`user.User`). → See naming 4/5.
2. **Underscores and all-caps constants**: `max_retries`, `MAX_RETRIES`, `kTimeout`. → Always `maxRetries` (see naming 1/9).
3. **Discarding errors**: `f, _ := os.Open(p)` or `if err != nil {}`. → Every error must be handled or returned (error handling 2).
4. **panic / log.Fatal in library code**: a deeply nested function calling `log.Fatal(err)` directly. → Return error; exiting happens only in main (error handling 9).
5. **Capitalized error strings with punctuation**: `fmt.Errorf("Failed to open file.")`. → `fmt.Errorf("open file: %w", err)` (error handling 4/6).
6. **Log-and-return double handling**: `log.Printf(...); return err`, then upstream logs again. → Wrap and return, or log and degrade — handle only once (error handling 7).
7. **Comparing errors with `==`**: `if err == sql.ErrNoRows`, which breaks after wrapping. → `errors.Is`/`errors.As` (error handling 8).
8. **Interfaces on the implementation side / constructors returning interfaces**: defining a `Thinger` interface in the producer package for mocking. → Return concrete types; interfaces belong to the consumer (API design 1).
9. **else after return**:
```go
if err != nil { // ✗
    return err
} else {
    process(f)
}
```
→ Guard-clause indentation (error handling 3).
10. **`this`/`self` receivers**. → 1–2 letter type abbreviation, consistent across the type (naming 8).
11. **Positional initialization of cross-package structs**: `http.Server{":8080", nil, 0, ...}`. → Named fields (API design 7).
12. **Declaring empty slices with `t := []string{}` / `make([]string, 0)`**. → `var t []string` (API design 8).
13. **`utils`/`helpers`/`common` packages**. → Name packages by domain semantics (naming 3).
14. **Storing context in a struct field**. → Pass it as the first method parameter (API design 5).
15. **Exported symbols without doc comments, or comments not starting with the symbol name** (`// this function ...`). → Complete sentences starting with the name (naming 11).
16. **Mutable global config + `init()` reading files/environment**. → Explicit load functions + dependency injection (API design 14).
17. **Passing `*string`, `*io.Reader`**. → Pass by value (API design 4).
18. **Using `math/rand` for keys/tokens** (even seeded with `time.Now` it has very little entropy). → `crypto/rand`; for text use `crypto/rand.Text()` (CRC "Crypto Rand").

## Lint toolchain

- **gofmt**: the one and only official formatting standard, followed by "virtually all Go code" (CRC). Tab indentation, no line-length limit. CI: `test -z "$(gofmt -l .)"`; fix with `gofmt -w .`
- **goimports**: a superset of gofmt; automatically adds/removes imports and groups them (standard library first). `golang.org/x/tools/cmd/goimports`, run on save in the editor.
- **go vet**: official suspicious-construct checker (Printf argument mismatches, shadowing builtins, etc.). `go vet ./...`
- **staticcheck**: the de facto standard static analyzer after `golint` was deprecated (also recommended by the project-layout README). Check families: SA (bugs), S (simplifications), ST (style: ST1000 package comments, ST1003 naming, ST1020 and other doc comment rules), QF. `staticcheck ./...`
- **golangci-lint**: an aggregator that runs dozens of linters — vet/staticcheck/errcheck/revive and more — in a single command.
- **revive**: the configurable successor to golint, covering style rules such as `exported` (doc comments), `package-comments`, and `var-naming`.

Minimal `.golangci.yml` (v2 format; default: standard already includes errcheck/govet/ineffassign/staticcheck/unused):

```yaml
version: "2"
linters:
  default: standard
  enable:
    - revive
formatters:
  enable:
    - gofmt
    - goimports
```

CI command sequence:

```bash
test -z "$(gofmt -l .)" && go vet ./... && staticcheck ./... && golangci-lint run ./...
```
