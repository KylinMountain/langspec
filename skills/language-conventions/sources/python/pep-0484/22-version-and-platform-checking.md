<!--
Vendored copy for offline reference. Do not edit.
Title:   PEP 484 — Type Hints
Source:  https://raw.githubusercontent.com/python/peps/main/peps/pep-0484.rst
License: Public domain / CC0-1.0 (see the PEP's Copyright section)
Fetched: 2026-08-15
Chunk:   23/36 — Version and platform checking
Index:   ./INDEX.md
-->

## Version and platform checking

Type checkers are expected to understand simple version and platform checks, e.g.:

    import sys

    if sys.version_info[0] >= 3:
        # Python 3 specific definitions
    else:
        # Python 2 specific definitions

    if sys.platform == 'win32':
        # Windows specific definitions
    else:
        # Posix specific definitions

Don't expect a checker to understand obfuscations like `"".join(reversed(sys.platform)) == "xunil"`.
