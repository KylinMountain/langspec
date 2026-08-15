# Java Language Conventions and Idioms

> This file is the Java reference for the language-conventions skill. Read it through before writing or reviewing Java code; the rules are distilled from the verified authoritative documents listed below.

## Authoritative documents

- [Google Java Style Guide](https://google.github.io/styleguide/javaguide.html) — Google's official Java coding standard, currently in force; consists mainly of hard rules that "can be enforced by a person or a tool" (cited as "Google §N"). Offline copy: [`java/google-java-style-guide/INDEX.md`](../sources/java/google-java-style-guide/INDEX.md).
- [JLS §6.1 Declarations — Naming Conventions](https://docs.oracle.com/javase/specs/jls/se21/html/jls-6.html#jls-6.1) — the naming conventions built into the Java Language Specification (SE 21); language-level authority, currently in force.
- *Effective Java, 3rd Edition* (Joshua Bloch, Addison-Wesley 2018) — a book with no official online edition; the de facto collection of best practices in the Java community, cited by item number ("EJ Item N").
- [Oracle Code Conventions for Java (1999)](https://www.oracle.com/java/technologies/javase/codeconventions-contents.html) — Sun/Oracle revision of 1999-04-20, **archived for historical reference only** (the page itself states "for Archive Purposes Only"); where it conflicts with modern practice, the Google style takes precedence.

## Naming conventions

**Package names**: all lowercase letters and digits, no underscores, no camel case; words are simply concatenated (Google §5.2.1; JLS §6.1 requires reversed domain names to guarantee uniqueness).

```java
package com.example.deepspace;   // ✓
package com.example.deepSpace;   // ✗ camel case
package com.example.deep_space;  // ✗ underscores
```

**Class names**: UpperCamelCase, nouns or noun phrases; interfaces may be adjectives (Google §5.2.2, JLS §6.1).

```java
class ImmutableList {}     // ✓
interface Readable {}      // ✓ interfaces may be adjectives
class immutableList {}     // ✗
```

**Method names**: lowerCamelCase, verbs or verb phrases; JUnit test methods may use underscores to separate logical segments (Google §5.2.3). Additional conventions from JLS §6.1: property accessors `getV`/`setV`, boolean predicates `isV`, type conversions `toF` (e.g. `toString`), and `length` for lengths.

```java
void sendMessage() {}                       // ✓
boolean isInterrupted() { return false; }   // ✓ JLS convention
void transferMoney_deductsFromSource() {}   // ✓ test methods may use underscores
void SendMessage() {}                       // ✗
```

**Constants**: UPPER_SNAKE_CASE, but only when it is `static final` and its contents are **deeply immutable** and its methods have no side effects does it count as a constant (Google §5.2.4). "Intending never to change it" does not count.

```java
static final int MAX_RETRIES = 5;                                   // ✓
static final ImmutableList<String> NAMES = ImmutableList.of("Ed");  // ✓
static final Set<String> MUTABLE_SET = new HashSet<>();             // ✗ a mutable object is not a constant; write mutableSet
static final Logger LOGGER = Logger.getLogger(Foo.class.getName()); // ✗ Logger is mutable; write logger
final String nonStatic = "x";                                       // not a constant (not static); use lowerCamelCase
```

**Other identifiers** (Google §5.2.5–5.2.8):

- Non-constant fields, parameters, and local variables are all lowerCamelCase; a local variable is not a constant even if `final` — UPPER_SNAKE_CASE is forbidden for it.
- Avoid one-character parameter names in public methods.
- Type parameters: a single capital letter (`E` for container elements, `K`/`V` for maps, `X` for exceptions, `T` for general types, `S`/`T2` for several adjacent ones), or class-name style with a `T` suffix (`RequestT`).
- Hungarian-style prefixes/suffixes are forbidden: `mName`, `s_name`, `kName`, `name_` are all violations (Google §5.1).

**Treat acronyms as ordinary words** (Google §5.3): lowercase the whole word first, then capitalize as a word; the original casing is essentially ignored.

```java
class XmlHttpRequest {}     // ✓
String newCustomerId;       // ✓
class XMLHTTPRequest {}     // ✗
String newCustomerID;       // ✗
```

## Error-handling idioms

**Exceptions are for exceptional conditions only, not for control flow** (EJ Item 69):

```java
// ✗ using an exception for flow control
try { for (int i = 0; ; i++) range[i].climb(); }
catch (ArrayIndexOutOfBoundsException e) {}
// ✓ using a normal termination condition
for (Mountain m : range) { m.climb(); }
```

**Use checked exceptions for recoverable conditions, unchecked (runtime) exceptions for programming errors** (EJ Item 70); **prefer reusing standard exceptions** (EJ Item 72): `IllegalArgumentException` (bad argument), `IllegalStateException` (object state does not allow it), `NullPointerException`, `IndexOutOfBoundsException`, `UnsupportedOperationException`. Never throw a bare `Exception`/`RuntimeException`/`Throwable`.

**Never swallow exceptions** (Google §6.2, EJ Item 77): a catch block must either log, handle, or rethrow (wrap in an `AssertionError` when the situation is considered "impossible"); when doing nothing is genuinely acceptable, a comment explaining why is mandatory.

```java
try {
  return handleNumericResponse(Integer.parseInt(response));
} catch (NumberFormatException e) {
  // not a number; that's fine, treat it as text
}
return handleTextResponse(response);   // ✓ the empty handling has a comment
// ✗ catch (Exception e) {} —— silently swallowed
// ✗ catch (Exception e) { e.printStackTrace(); } —— printing and continuing amounts to swallowing
```

**Prefer try-with-resources over try-finally** (EJ Item 9); the resource must implement `AutoCloseable`:

```java
static String firstLineOfFile(String path) throws IOException {
  try (BufferedReader br = Files.newBufferedReader(Path.of(path))) {
    return br.readLine();
  }
}  // ✓ automatic closing, correct exception-suppression semantics
```

**Other hard rules**:

- Restore the interrupted status: after catching `InterruptedException`, if you don't handle it you must call `Thread.currentThread().interrupt()` — do not silently continue.
- The exception's detail message should contain the parameter values that caused the failure (EJ Item 75): `throw new IndexOutOfBoundsException(lower + ".." + upper + ", size=" + size)`.
- When a lower-level exception propagates upward, wrap it in an exception appropriate to the current abstraction level (EJ Item 73), and pass the cause to the constructor to preserve the exception chain.

## API / type-design idioms

**Minimize accessibility and mutability** (EJ Items 15–17): members are `private` by default; public classes do not expose public fields; make classes immutable whenever possible (`private final` fields, no setters, all validation done at construction time).

```java
// ✗ the "expose everything" style AI often writes
public class Point { public double x, y; }
// ✓
public final class Point {
  private final double x;
  private final double y;
  public Point(double x, double y) { this.x = x; this.y = y; }
  public double x() { return x; }
  public double y() { return y; }
}
```

**Defensive copies** (EJ Item 50): a getter that returns a reference to an internal mutable object/array breaks encapsulation.

```java
// ✗ the caller can mutate internal state
public List<String> tags() { return tags; }
// ✓
public List<String> tags() { return List.copyOf(tags); }
```

**Return empty collections/arrays, not null** (EJ Item 54); **use `Optional<T>` for return values that may have no value, but not for fields or parameters** (EJ Item 55):

```java
public List<Cheese> inStock() { return stock.isEmpty() ? List.of() : new ArrayList<>(stock); } // ✓
public Optional<User> findById(long id) { ... }   // ✓ return value
public List<Cheese> inStock() { return null; }    // ✗ forces the caller to null-check
```

**Other checkable rules**:

- `@Override` must be annotated whenever it is legal (Google §6.1), including methods implementing an interface and explicit record accessors.
- Qualify static members with the class name, not an instance expression: `Foo.aStaticMethod()` ✓, `aFoo.aStaticMethod()` ✗ (Google §6.3).
- Never override `Object.finalize` (Google §6.4, EJ Item 8).
- Validate parameters at the start of constructors/methods: `Objects.requireNonNull(x, "x")`, `if (n < 0) throw new IllegalArgumentException(...)` (EJ Item 49).
- Overloaded methods/constructors with the same name must appear consecutively, with no other members in between (Google §3.4.2.1).
- Overriding `equals` requires also overriding `hashCode` (EJ Item 11); use `instanceof` for the type check in `equals`, and don't write a sloppy one if you're not overriding.
- Do not use raw types: `List<String>` ✓, `List` ✗ (EJ Item 26).
- Use `BigDecimal` or integer smallest units for money/exact calculations, not `float`/`double` (EJ Item 60).
- Prefer primitives over boxed primitives; avoid unintentional autoboxing (EJ Item 61).
- Use only `java.time` for dates and times (`Instant`/`LocalDate`/`ZonedDateTime`), not `Date`/`Calendar`.
- Use interfaces only to define types; do not write "constant interfaces" (an interface holding a pile of `static final` fields); put constants in an associated class or use an enum (EJ Item 22).
- Modifiers follow the JLS-recommended order: `public protected private abstract default static final sealed non-sealed transient volatile synchronized native strictfp` (Google §4.8.7).
- Use uppercase `L` in long literals: `3000000000L`; lowercase `l` is forbidden (Google §4.8.8).
- Array brackets go with the type: `String[] args` ✓, `String args[]` ✗ (Google §4.8.3.2).
- Every switch must be exhaustive (add an empty `default` if needed); fall-through in an old-style switch requires a `// fall through` comment (Google §4.8.4).
- Declare local variables close to their first use; do not declare them in a block at the top (Google §4.8.2.2).

## Project layout conventions

- **Directory structure** (standard Maven/Gradle layout): `src/main/java/`, `src/main/resources/`, `src/test/java/`, `src/test/resources/`; package directory paths correspond one-to-one with package names (`com.example.foo` → `com/example/foo/`).
- **Exactly one top-level class per file**; file name = top-level class name (case-sensitive) + `.java` (Google §2.1, §3.4.1).
- **Fixed file-structure order**: license → package declaration (mandatory) → imports → top-level class, with exactly one blank line between sections (Google §3).
- **Import rules** (Google §3.3): no wildcards (`import java.util.*` ✗); no line-wrapping; static imports in one group first, normal imports in one group after, one blank line between groups, ASCII-sorted within each group; static nested classes use normal imports.
- **Package-level documentation** goes in `package-info.java`.
- Test classes end with `Test`: `HashImplTest` when testing a single class, integration tests like `HashIntegrationTest` (Google §5.2.2).
- Class members are organized in some **logical order** (one the maintainer can explain), not "piled at the end in order of addition" (Google §3.4.2).
- Formatting baseline: +2 space indentation, at least +4 for continuation lines, 100-column limit, K&R braces, braces even for single-line `if`, UTF-8 encoding (Google §4); leave all of this to google-java-format to enforce automatically instead of fussing over it by hand.

## Common AI anti-patterns

**1. Swallowing exceptions / settling for printStackTrace** — see the "Error-handling idioms" section; doubly forbidden by Google §6.2 and EJ Item 77.

**2. Closing resources manually instead of try-with-resources**:

```java
// ✗
BufferedReader br = Files.newBufferedReader(path);
try { return br.readLine(); } finally { br.close(); }
// ✓
try (BufferedReader br = Files.newBufferedReader(path)) { return br.readLine(); }
```

**3. Unvalidated pass-through setters/getters + leaking mutable internal state** (EJ Items 49/50):

```java
public void setAge(int age) { this.age = age; }                     // ✗ accepts negative values too
public Date getBirthDate() { return birthDate; }                    // ✗ reference leak
public void setAge(int age) {                                       // ✓
  if (age < 0) { throw new IllegalArgumentException("age=" + age); }
  this.age = age;
}
public Date getBirthDate() { return (Date) birthDate.clone(); }     // ✓
```

**4. Abusing null in return values and bare `Optional` as field types**: return `Optional` or an empty collection instead of null, and never use `Optional` for fields or parameters; see EJ Items 54/55.

**5. Comparing strings with `==`**:

```java
if (name == "admin") { ... }          // ✗ compares references
if ("admin".equals(name)) { ... }     // ✓ constant first also guards against NPE
```

**6. Boxed types as the default + string `+` concatenation in loops** (EJ Items 61/63):

```java
Long sum = 0L; for (long i = 0; i < n; i++) { sum += i; }  // ✗ boxes on every iteration
long sum = 0L; for (long i = 0; i < n; i++) { sum += i; }  // ✓
String s = ""; for (String x : items) { s += x; }          // ✗ O(n²)
String s = String.join("", items);                         // ✓ or use StringBuilder
```

**7. Missing `@Override` while "assuming you're overriding"** — AI often writes `public boolean equals(MyClass o)` (an overload, not an override, which silently fails when the wrong type is passed). `@Override` lets the compiler catch signature typos; it is mandatory (Google §6.1).

**8. Misusing UPPER_SNAKE_CASE**: giving all-caps names to `static final Logger` or mutable-collection "constants"; Google §5.2.4 explicitly states that Loggers and mutable objects are not constants — write `logger`.

**9. Wildcard imports / messy import ordering** (forbidden by Google §3.3; checkstyle `AvoidStarImport` can check this).

**10. Throwing/catching overly broad types**: `throws Exception`, `catch (Throwable t)`. Be precise about the specific exception types, and declare only the checked exceptions that can genuinely be recovered from (EJ Items 70/72).

**11. Using obsolete APIs**: `new Date()`, `Hashtable`, `Vector`, `StringBuffer`, `new Integer(5)` (the constructor is deprecated for removal). Use `java.time`, `HashMap`, `ArrayList`, `Integer.valueOf`.

**12. Meaningless Javadoc**: `/** Gets the name. */ String getName()` is redundant; Javadoc may be omitted for self-explanatory members — if you write it, write something informative (Google §7.3.1). Also note that the first sentence of Javadoc is a noun/verb-phrase fragment, not `This method returns...` (Google §7.2).

## Lint toolchain

- **[google-java-format](https://github.com/google/google-java-format)** — Google-style formatter, zero-configuration (by deliberate design); enforces all the formatting rules of §4 and organizes imports. CLI: `java -jar google-java-format-<ver>-all-deps.jar --replace $(git ls-files '*.java')`; use `--dry-run --set-exit-if-changed` for CI verification.
- **[Spotless](https://github.com/diffplug/spotless)** — wires formatters into Gradle/Maven builds, including `ratchetFrom` (checks only changed files). Minimal Gradle configuration:
  ```gradle
  plugins { id 'java'; id 'com.diffplug.spotless' version '<latest>' }
  spotless { java { googleJavaFormat() } }
  ```
  CI: `./gradlew spotlessCheck` (Maven: `mvn spotless:check`).
- **[Checkstyle](https://checkstyle.org/)** — configurable style/design checks; the distribution ships with `google_checks.xml` (the full Google style). Minimal CLI usage: `java -jar checkstyle-<ver>-all.jar -c /google_checks.xml src/main/java`; single-rule example: `<module name="AvoidStarImport"/>`.
- **[Error Prone](https://errorprone.info/)** — compile-time bug-pattern checking that hooks into javac (500+ patterns), turning common mistakes into compile errors; standard in Google's internal builds. Hooking into javac:
  ```bash
  javac -XDcompilePolicy=simple \
    -processorpath error_prone_core-<ver>-with-dependencies.jar \
    '-Xplugin:ErrorProne' ...
  ```
  (Plugins exist for Maven/Gradle/Bazel.)
- **[SpotBugs](https://spotbugs.github.io/)** — the community successor to FindBugs; bytecode-level static analysis with 400+ bug patterns (null pointers, resource leaks, broken equals, etc.). Maven: `com.github.spotbugs:spotbugs-maven-plugin`; CI command `mvn spotbugs:check`.
- **[PMD](https://pmd.github.io/)** — source-level rule sets (unused variables, empty catch blocks, cyclomatic complexity, etc.) plus CPD copy-paste detection. Minimal CLI (example from the v7.26.0 release page): `pmd check -d src -R rulesets/java/quickstart.xml -f text`.
