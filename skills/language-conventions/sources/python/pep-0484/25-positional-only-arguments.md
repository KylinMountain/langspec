<!--
Vendored copy for offline reference. Do not edit.
Title:   PEP 484 — Type Hints
Source:  https://raw.githubusercontent.com/python/peps/main/peps/pep-0484.rst
License: Public domain / CC0-1.0 (see the PEP's Copyright section)
Fetched: 2026-08-15
Chunk:   26/36 — Positional-only arguments
Index:   ./INDEX.md
-->

## Positional-only arguments

Some functions are designed to take their arguments only positionally, and expect their callers never to use the argument's name to provide that argument by keyword. All arguments with names beginning with `__` are assumed to be positional-only, except if their names also end with `__`:

    def quux(__x: int, __y__: int = 0) -> None: ...

    quux(3, __y__=1)  # This call is fine.

    quux(__x=3)  # This call is an error.
