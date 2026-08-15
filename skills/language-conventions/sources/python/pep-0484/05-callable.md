<!--
Vendored copy for offline reference. Do not edit.
Title:   PEP 484 — Type Hints
Source:  https://raw.githubusercontent.com/python/peps/main/peps/pep-0484.rst
License: Public domain / CC0-1.0 (see the PEP's Copyright section)
Fetched: 2026-08-15
Chunk:   6/36 — Callable
Index:   ./INDEX.md
-->

## Callable

Frameworks expecting callback functions of specific signatures might be type hinted using `Callable[[Arg1Type, Arg2Type], ReturnType]`. Examples:

    from typing import Callable

    def feeder(get_next_item: Callable[[], str]) -> None:
        # Body

    def async_query(on_success: Callable[[int], None],
                    on_error: Callable[[int, Exception], None]) -> None:
        # Body

It is possible to declare the return type of a callable without specifying the call signature by substituting a literal ellipsis (three dots) for the list of arguments:

    def partial(func: Callable[..., str], *args) -> Callable[..., str]:
        # Body

Note that there are no square brackets around the ellipsis. The arguments of the callback are completely unconstrained in this case (and keyword arguments are acceptable).

Since using callbacks with keyword arguments is not perceived as a common use case, there is currently no support for specifying keyword arguments with `Callable`. Similarly, there is no support for specifying callback signatures with a variable number of arguments of a specific type.

Because `typing.Callable` does double-duty as a replacement for `collections.abc.Callable`, `isinstance(x, typing.Callable)` is implemented by deferring to `isinstance(x, collections.abc.Callable)`. However, `isinstance(x, typing.Callable[...])` is not supported.
