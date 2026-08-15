<!--
Vendored copy for offline reference. Do not edit.
Title:   Google Java Style Guide
Source:  https://raw.githubusercontent.com/google/styleguide/gh-pages/javaguide.html
License: CC-BY-3.0 (google/styleguide)
Fetched: 2026-08-15
Chunk:   9/15 — 4 Formatting › 4.5 Line-wrapping
Index:   ./INDEX.md
-->

### 4.5 Line-wrapping

**Terminology Note:** When code that might otherwise occupy a single line is divided into multiple lines, this activity is called *line-wrapping*.

There is no comprehensive, deterministic formula showing *exactly* how to line-wrap in every situation. Very often there are several valid ways to line-wrap the same piece of code.

**Note:** While the typical reason for line-wrapping is to avoid overflowing the column limit, even code that would in fact fit within the column limit *may* be line-wrapped at the author's discretion.

**Tip:** Extracting a method or local variable may solve the problem without the need to line-wrap.

#### 4.5.1 Where to break

The prime directive of line-wrapping is: prefer to break at a **higher syntactic level**. Also:

1.  When a line is broken at a *non-assignment* operator the break comes *before* the symbol. (Note that this is not the same practice used in Google style for other languages, such as C++ and JavaScript.)
    - This also applies to the following "operator-like" symbols:
      - the dot separator (`.`)
      - the two colons of a method reference (`::`)
      - an ampersand in a type bound (`<T extends Foo & Bar>`)
      - a pipe in a catch block (`catch (FooException | BarException e)`).

2.  When a line is broken at an *assignment* operator the break typically comes *after* the symbol, but either way is acceptable.
    - This also applies to the colon in an enhanced `for` ("foreach") statement.

3.  A method, constructor, or record-class name stays attached to the open parenthesis (`(`) that follows it.

4.  A comma (`,`) stays attached to the token that precedes it.

5.  A line is never broken adjacent to the arrow in a lambda or a switch rule, except that a break may come immediately after the arrow if the text following it consists of a single unbraced expression. Examples:

    ``` prettyprint
    MyLambda<String, Long, Object> lambda =
        (String label, Long value, Object obj) -> {
          ...
        };

    Predicate<String> predicate = str ->
        longExpressionInvolving(str);

    switch (x) {
      case ColorPoint(Color color, Point(int x, int y)) ->
          handleColorPoint(color, x, y);
      ...
    }
    ```

**Note:** The primary goal for line wrapping is to have clear code, *not necessarily* code that fits in the smallest number of lines.

<span id="indentation"></span>

#### 4.5.2 Indent continuation lines at least +4 spaces

When line-wrapping, each line after the first (each *continuation line*) is indented at least +4 from the original line.

When there are multiple continuation lines, indentation may be varied beyond +4 as desired. In general, two continuation lines use the same indentation level if and only if they begin with syntactically parallel elements.

Section 4.6.3 on [Horizontal alignment](#s4.6.3-horizontal-alignment) addresses the discouraged practice of using a variable number of spaces to align certain tokens with previous lines.
