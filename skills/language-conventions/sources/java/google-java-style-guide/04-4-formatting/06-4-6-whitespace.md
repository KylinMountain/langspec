<!--
Vendored copy for offline reference. Do not edit.
Title:   Google Java Style Guide
Source:  https://raw.githubusercontent.com/google/styleguide/gh-pages/javaguide.html
License: CC-BY-3.0 (google/styleguide)
Fetched: 2026-08-15
Chunk:   10/15 — 4 Formatting › 4.6 Whitespace
Index:   ./INDEX.md
-->

### 4.6 Whitespace

#### 4.6.1 Vertical whitespace (blank lines)

A single blank line always appears:

1.  *Between* consecutive members or initializers of a class: fields, constructors, methods, nested classes, static initializers, and instance initializers.
    - <span class="exception">**Exception:** A blank line between two consecutive fields (having no other code between them) is optional. Such blank lines are used as needed to create *logical groupings* of fields.</span>
    - <span class="exception">**Exception:** Blank lines between enum constants are covered in [Section 4.8.1](#s4.8.1-enum-classes).</span>
2.  As required by other sections of this document (such as Section 3, [Source file structure](#s3-source-file-structure), and Section 3.3, [Imports](#s3.3-import-statements)).

A single blank line may also appear anywhere it improves readability, for example between statements to organize the code into logical subsections. A blank line before the first member or initializer, or after the last member or initializer of the class, is neither encouraged nor discouraged.

*Multiple* consecutive blank lines are permitted, but never required (or encouraged).

#### 4.6.2 Horizontal whitespace

Beyond where required by the language or other style rules, and apart from within literals, comments and Javadoc, a single ASCII space also appears in the following places **only**.

1.  Separating any keyword, such as `if`, `for` or `catch`, from an open parenthesis (`(`) that follows it on that line
2.  Separating any keyword, such as `else` or `catch`, from a closing curly brace (`}`) that precedes it on that line
3.  Before any open curly brace (`{`), with two exceptions:
    - `@SomeAnnotation({a, b})` (no space is used)
    - `String[][] x = {{"foo"}};` (no space is required between `{{`, by item 10 below)
4.  On both sides of any binary or ternary operator. This also applies to the following "operator-like" symbols:
    - the ampersand that separates multiple type bounds: `<T extends Foo & Bar>`
    - the pipe for a catch block that handles multiple exceptions: `catch (FooException | BarException e)`
    - the colon (`:`) in an enhanced `for` ("foreach") statement
    - the arrow in a lambda expression: `(String str) -> str.length()`  
      or switch rule: `case "FOO" -> bar();`

    but not
    - the two colons (`::`) of a method reference, which is written like `Object::toString`
    - the dot separator (`.`), which is written like `object.toString()`
5.  After `,:;` or the closing parenthesis (`)`) of a cast
6.  Between any content and a double slash (`//`) which begins a comment. Multiple spaces are allowed.
7.  Between a double slash (`//`) which begins a comment and the comment's text. Multiple spaces are allowed.
8.  Between the type and identifier of a declaration: `List<String> list`
9.  *Optional* just inside both braces of an array initializer
    - `new int[] {5, 6}` and `new int[] { 5, 6 }` are both valid
10. Between a type annotation and `[]` or `...`.

This rule is never interpreted as requiring or forbidding additional space at the start or end of a line; it addresses only *interior* space.

#### 4.6.3 Horizontal alignment: never required

**Terminology Note:** *Horizontal alignment* is the practice of adding a variable number of additional spaces in your code with the goal of making certain tokens appear directly below certain other tokens on previous lines.

This practice is permitted, but is **never required** by Google Style. It is not even required to *maintain* horizontal alignment in places where it was already used.

Here is an example without alignment, then using alignment:

``` prettyprint
private int x; // this is fine
private Color color; // this too

private int   x;      // permitted, but future edits
private Color color;  // may leave it unaligned
```

**Tip:** Alignment can aid readability, but attempting to preserve alignment for its own sake creates future problems. For example, consider a change that touches only one line. If that change disrupts the previous alignment, it's important \*\*not\*\* to introduce additional changes on nearby lines simply to realign them. Introducing formatting changes on otherwise unaffected lines corrupts version history, slows down reviewers, and exacerbates merge conflicts. These practical concerns take priority over alignment.

<span id="parentheses"></span>
