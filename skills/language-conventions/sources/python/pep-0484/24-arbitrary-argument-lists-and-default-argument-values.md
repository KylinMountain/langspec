<!--
Vendored copy for offline reference. Do not edit.
Title:   PEP 484 — Type Hints
Source:  https://raw.githubusercontent.com/python/peps/main/peps/pep-0484.rst
License: Public domain / CC0-1.0 (see the PEP's Copyright section)
Fetched: 2026-08-15
Chunk:   25/36 — Arbitrary argument lists and default argument values
Index:   ./INDEX.md
-->

## Arbitrary argument lists and default argument values

Arbitrary argument lists can as well be type annotated, so that the definition:

    def foo(*args: str, **kwds: int): ...

is acceptable and it means that, e.g., all of the following represent function calls with valid types of arguments:

    foo('a', 'b', 'c')
    foo(x=1, y=2)
    foo('', z=0)

In the body of function `foo`, the type of variable `args` is deduced as `Tuple[str, ...]` and the type of variable `kwds` is `Dict[str, int]`.

In stubs it may be useful to declare an argument as having a default without specifying the actual default value. For example:

    def foo(x: AnyStr, y: AnyStr = ...) -> AnyStr: ...

What should the default value look like? Any of the options `""`, `b""` or `None` fails to satisfy the type constraint.

In such cases the default value may be specified as a literal ellipsis, i.e. the above example is literally what you would write.
