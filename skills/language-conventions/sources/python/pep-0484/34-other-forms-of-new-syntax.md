<!--
Vendored copy for offline reference. Do not edit.
Title:   PEP 484 — Type Hints
Source:  https://raw.githubusercontent.com/python/peps/main/peps/pep-0484.rst
License: Public domain / CC0-1.0 (see the PEP's Copyright section)
Fetched: 2026-08-15
Chunk:   35/36 — Other forms of new syntax
Index:   ./INDEX.md
-->

## Other forms of new syntax

A few other forms of alternative syntax have been proposed, e.g. [the introduction](https://aroberge.blogspot.com/2015/01/type-hinting-in-python-focus-on.html) of a `where` keyword, and Cobra-inspired `requires` clauses. But these all share a problem with the double colon: they won't work for earlier versions of Python 3. The same would apply to a new `__future__` import.
