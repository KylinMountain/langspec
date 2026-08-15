<!--
Vendored copy for offline reference. Do not edit.
Title:   PEP 8 — Style Guide for Python Code
Source:  https://raw.githubusercontent.com/python/peps/main/peps/pep-0008.rst
License: Public domain / CC0-1.0 (see the PEP's Copyright section)
Fetched: 2026-08-15
Chunk:   14/20 — Documentation Strings
Index:   ./INDEX.md
-->

## Documentation Strings

Conventions for writing good documentation strings (a.k.a. "docstrings") are immortalized in `257`.

- Write docstrings for all public modules, functions, classes, and methods. Docstrings are not necessary for non-public methods, but you should have a comment that describes what the method does. This comment should appear after the `def` line.

- `257` describes good docstring conventions. Note that most importantly, the `"""` that ends a multiline docstring should be on a line by itself:

  ``` 
  """Return a foobang

  Optional plotz says to frobnicate the bizbaz first.
  """
  ```

- For one liner docstrings, please keep the closing `"""` on the same line:

  ``` 
  """Return an ex-parrot."""
  ```

# Naming Conventions

The naming conventions of Python's library are a bit of a mess, so we'll never get this completely consistent -- nevertheless, here are the currently recommended naming standards. New modules and packages (including third party frameworks) should be written to these standards, but where an existing library has a different style, internal consistency is preferred.
