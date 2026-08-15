<!--
Vendored copy for offline reference. Do not edit.
Title:   PEP 484 — Type Hints
Source:  https://raw.githubusercontent.com/python/peps/main/peps/pep-0484.rst
License: Public domain / CC0-1.0 (see the PEP's Copyright section)
Fetched: 2026-08-15
Chunk:   19/36 — The `Any` type
Index:   ./INDEX.md
-->

## The `Any` type

A special kind of type is `Any`. Every type is consistent with `Any`. It can be considered a type that has all values and all methods. Note that `Any` and builtin type `object` are completely different.

When the type of a value is `object`, the type checker will reject almost all operations on it, and assigning it to a variable (or using it as a return value) of a more specialized type is a type error. On the other hand, when a value has type `Any`, the type checker will allow all operations on it, and a value of type `Any` can be assigned to a variable (or used as a return value) of a more constrained type.

A function parameter without an annotation is assumed to be annotated with `Any`. If a generic type is used without specifying type parameters, they are assumed to be `Any`:

    from typing import Mapping

    def use_map(m: Mapping) -> None:  # Same as Mapping[Any, Any]
        ...

This rule also applies to `Tuple`, in annotation context it is equivalent to `Tuple[Any, ...]` and, in turn, to `tuple`. As well, a bare `Callable` in an annotation is equivalent to `Callable[..., Any]` and, in turn, to `collections.abc.Callable`:

    from typing import Tuple, List, Callable

    def check_args(args: Tuple) -> bool:
        ...

    check_args(())           # OK
    check_args((42, 'abc'))  # Also OK
    check_args(3.14)         # Flagged as error by a type checker

    # A list of arbitrary callables is accepted by this function
    def apply_callbacks(cbs: List[Callable]) -> None:
        ...
