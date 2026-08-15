<!--
Vendored copy for offline reference. Do not edit.
Title:   PEP 8 — Style Guide for Python Code
Source:  https://raw.githubusercontent.com/python/peps/main/peps/pep-0008.rst
License: Public domain / CC0-1.0 (see the PEP's Copyright section)
Fetched: 2026-08-15
Chunk:   13/20 — Inline Comments
Index:   ./INDEX.md
-->

## Inline Comments

Use inline comments sparingly.

An inline comment is a comment on the same line as a statement. Inline comments should be separated by at least two spaces from the statement. They should start with a \# and a single space.

Inline comments are unnecessary and in fact distracting if they state the obvious. Don't do this:

``` 
x = x + 1                 # Increment x
```

But sometimes, this is useful:

``` 
x = x + 1                 # Compensate for border
```
