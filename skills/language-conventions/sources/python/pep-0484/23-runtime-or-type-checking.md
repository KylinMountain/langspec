<!--
Vendored copy for offline reference. Do not edit.
Title:   PEP 484 — Type Hints
Source:  https://raw.githubusercontent.com/python/peps/main/peps/pep-0484.rst
License: Public domain / CC0-1.0 (see the PEP's Copyright section)
Fetched: 2026-08-15
Chunk:   24/36 — Runtime or type checking?
Index:   ./INDEX.md
-->

## Runtime or type checking?

Sometimes there's code that must be seen by a type checker (or other static analysis tools) but should not be executed. For such situations the `typing` module defines a constant, `TYPE_CHECKING`, that is considered `True` during type checking (or other static analysis) but `False` at runtime. Example:

    import typing

    if typing.TYPE_CHECKING:
        import expensive_mod

    def a_func(arg: 'expensive_mod.SomeClass') -> None:
        a_var = arg  # type: expensive_mod.SomeClass
        ...

(Note that the type annotation must be enclosed in quotes, making it a "forward reference", to hide the `expensive_mod` reference from the interpreter runtime. In the `# type` comment no quotes are needed.)

This approach may also be useful to handle import cycles.
