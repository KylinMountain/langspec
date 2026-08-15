<!--
Vendored copy for offline reference. Do not edit.
Title:   PEP 8 — Style Guide for Python Code
Source:  https://raw.githubusercontent.com/python/peps/main/peps/pep-0008.rst
License: Public domain / CC0-1.0 (see the PEP's Copyright section)
Fetched: 2026-08-15
Chunk:   20/20 — Variable Annotations
Index:   ./INDEX.md
-->

## Variable Annotations

`526` introduced variable annotations. The style recommendations for them are similar to those on function annotations described above:

- Annotations for module level variables, class and instance variables, and local variables should have a single space after the colon.

- There should be no space before the colon.

- If an assignment has a right hand side, then the equality sign should have exactly one space on both sides:

  ``` 
  # Correct:

  code: int

  class Point:
      coords: Tuple[int, int]
      label: str = '<unknown>'
  ```

  ``` 
  # Wrong:

  code:int  # No space after colon
  code : int  # Space before colon

  class Test:
      result: int=0  # No spaces around equality sign
  ```

- Although the `526` is accepted for Python 3.6, the variable annotation syntax is the preferred syntax for stub files on all versions of Python (see `484` for details).

**Footnotes**

# References

# Copyright

This document has been placed in the public domain.

[^1]: Barry's GNU Mailman style guide <http://barry.warsaw.us/software/STYLEGUIDE.txt>

[^2]: *Hanging indentation* is a type-setting style where all the lines in a paragraph are indented except the first line. In the context of Python, the term is used to describe a style where the opening parenthesis of a parenthesized statement is the last non-whitespace character of the line, with subsequent lines being indented until the closing parenthesis.

[^3]: Donald Knuth's *The TeXBook*, pages 195 and 196.

[^4]: <http://www.wikipedia.com/wiki/Camel_case>

[^5]: Typeshed repo <https://github.com/python/typeshed>
