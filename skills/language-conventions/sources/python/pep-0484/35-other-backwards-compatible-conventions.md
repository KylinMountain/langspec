<!--
Vendored copy for offline reference. Do not edit.
Title:   PEP 484 — Type Hints
Source:  https://raw.githubusercontent.com/python/peps/main/peps/pep-0484.rst
License: Public domain / CC0-1.0 (see the PEP's Copyright section)
Fetched: 2026-08-15
Chunk:   36/36 — Other backwards compatible conventions
Index:   ./INDEX.md
-->

## Other backwards compatible conventions

The ideas put forward include:

- A decorator, e.g. `@typehints(name=str, returns=str)`. This could work, but it's pretty verbose (an extra line, and the argument names must be repeated), and a far cry in elegance from the `3107` notation.
- Stub files. We do want stub files, but they are primarily useful for adding type hints to existing code that doesn't lend itself to adding type hints, e.g. 3rd party packages, code that needs to support both Python 2 and Python 3, and especially extension modules. For most situations, having the annotations in line with the function definitions makes them much more useful.
- Docstrings. There is an existing convention for docstrings, based on the Sphinx notation (`:type arg1: description`). This is pretty verbose (an extra line per parameter), and not very elegant. We could also make up something new, but the annotation syntax is hard to beat (because it was designed for this very purpose).

It's also been proposed to simply wait another release. But what problem would that solve? It would just be procrastination.

# PEP Development Process

A live draft for this PEP lives on [GitHub](https://github.com/python/typing). There is also an [issue tracker](https://github.com/python/typing/issues), where much of the technical discussion takes place.

The draft on GitHub is updated regularly in small increments. The [official PEPS repo](https://hg.python.org/peps/file/tip/pep-0484.txt) is (usually) only updated when a new draft is posted to python-dev.

# Acknowledgements

This document could not be completed without valuable input, encouragement and advice from Jim Baker, Jeremy Siek, Michael Matson Vitousek, Andrey Vlasovskikh, Radomir Dopieralski, Peter Ludemann, and the BDFL-Delegate, Mark Shannon.

Influences include existing languages, libraries and frameworks mentioned in `482`. Many thanks to their creators, in alphabetical order: Stefan Behnel, William Edwards, Greg Ewing, Larry Hastings, Anders Hejlsberg, Alok Menghrajani, Travis E. Oliphant, Joe Pamer, Raoul-Gabriel Urma, and Julien Verlaguet.

# Copyright

This document has been placed in the public domain.
